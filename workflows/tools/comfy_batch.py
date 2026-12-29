#!/usr/bin/env python3
"""Run a list of prompts through any ComfyUI image workflow. Resumable.

1. In ComfyUI, export your workflow with "Export (API)".
2. Write a batch file:
   {"workflow": "workflow_api.json", "prompt_node": "7", "prompt_input": "prompt",
    "seed_node": "10", "seed_input": "seed", "out": "pictures", "style": "painted concept art",
    "seed": 100, "items": [["hero", "a lighthouse keeper, full body"]]}
3. python comfy_batch.py batch.json

A picture that already exists is skipped, so run it again after any stop. Failures wait and retry.
COMFY_URL (default http://127.0.0.1:8188) and COMFY_OUT (default ~/ComfyUI/output) point at your ComfyUI."""
import json, os, shutil, sys, time, urllib.request

API = os.environ.get("COMFY_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT = os.path.expanduser(os.environ.get("COMFY_OUT", "~/ComfyUI/output"))
TRIES, TIMEOUT = 3, 2400
POLL = float(os.environ.get("COMFY_POLL", "5"))


def call(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(API + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def attempt(graph, dst):
    """Returns "" on success, else why not."""
    pid = call("/prompt", {"prompt": graph}).get("prompt_id")
    if not pid:
        return "rejected"
    t0 = time.time()
    while time.time() - t0 < TIMEOUT:
        time.sleep(POLL)
        done = call("/history/" + pid)
        if pid not in done:
            continue
        if done[pid].get("status", {}).get("status_str") == "error":
            return "execution error (see the ComfyUI window)"
        images = [i for o in done[pid].get("outputs", {}).values() for i in o.get("images", [])]
        if not images:
            return "finished with no image"
        src = os.path.join(COMFY_OUT, images[0].get("subfolder", ""), images[0]["filename"])
        shutil.copy(src, dst + ".part")
        os.replace(dst + ".part", dst)
        return ""
    return "timed out"


def main():
    path = os.path.abspath(sys.argv[1])
    here = os.path.dirname(path)
    with open(path, encoding="utf-8") as f:
        b = json.load(f)
    with open(os.path.join(here, b["workflow"]), encoding="utf-8") as f:
        workflow = json.load(f)
    out = os.path.join(here, b.get("out", "pictures"))
    os.makedirs(out, exist_ok=True)
    failed = []
    for i, (name, prompt) in enumerate(b["items"]):
        dst = os.path.join(out, os.path.basename(name) + ".png")
        if os.path.exists(dst):
            continue
        for n in range(TRIES):
            graph = json.loads(json.dumps(workflow))
            style = b.get("style")
            graph[b["prompt_node"]]["inputs"][b["prompt_input"]] = prompt + (". " + style if style else "")
            if "seed_node" in b:
                graph[b["seed_node"]]["inputs"][b["seed_input"]] = b.get("seed", 1) + i * 41 + n * 100003
            try:
                why = attempt(graph, dst)
            except (OSError, ValueError) as e:
                why = str(e)
            if not why:
                print("done", name, flush=True)
                break
            print("failed", name, "try", n + 1, "-", why, flush=True)
            time.sleep(POLL * 2 ** n)
        else:
            failed.append(name)
    print("finished,", len(failed), "missing", " ".join(failed))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
