#!/usr/bin/env python3
"""Asset factory: paint concept art for a list of briefs on your own GPU with ComfyUI, overnight, then learn from love / pass.
Python 3.8+, standard library only. From Chowbell Games (https://chowbellgames.com/for-ai.html).
Free to copy, change, rebrand and ship: MIT No Attribution.

    python factory.py --dry-run --once      # no GPU needed: placeholder images, proves the loop end to end
    python factory.py --once                # one pass against ComfyUI at http://127.0.0.1:8188
    python factory.py                       # keep going: a pass, then sleep, until you create the STOP file
    python gallery.py --dir out             # review in the browser: love or pass each image

Each pass, in order:
  1. Every brief with no drafts yet gets --drafts drafts (random seeds).
  2. Every loved draft with no final yet is repainted at full quality (same seed, more steps, bigger size)
     and gets --variations variations (nearby seeds, a variation hint in the prompt).
  3. Passed images are never repainted, and their seed + prompt pair is never used again.
Files land in out/<category>/<brief>/..., and every image is recorded in out/manifest.json, which gallery.py reads and writes.

Setup: copy briefs.example.json to briefs.json and style.example.json to style.json and edit them.
Export your own ComfyUI workflow with "Save (API)" and give the nodes these titles: POSITIVE and NEGATIVE (text encoders),
SAMPLER (KSampler), LATENT (Empty Latent Image), SAVE (Save Image). workflow_api.example.json is a plain checkpoint example;
workflow_api.qwen-image-2.1.json is the Qwen Image 2.1 graph our own loop uses (one encoder node holds both prompts, so no NEGATIVE node).
Nothing here pays for anything or uploads anything: it talks only to the ComfyUI address you give it."""
import argparse, copy, hashlib, json, os, random, sys, time, urllib.parse, urllib.request, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gallery import png_bytes  # noqa: E402  (same folder)


def jload(p, default=None):
    if os.path.exists(p):
        return json.load(open(p, encoding="utf8"))
    if default is not None:
        return default
    sys.exit("Missing %s. Copy the .example.json next to it and edit it." % p)


def jsave(p, d):
    tmp = p + ".tmp"
    open(tmp, "w", encoding="utf8").write(json.dumps(d, indent=1, ensure_ascii=False))
    os.replace(tmp, p)


def slug(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")[:60] or "item"


def key(prompt, seed):
    return hashlib.sha1(("%s|%d" % (prompt, seed)).encode()).hexdigest()[:16]


# ---------------- ComfyUI ----------------
def find(wf, title, optional=False):
    for nid, n in wf.items():
        if n.get("_meta", {}).get("title", "").upper() == title:
            return n
    if optional:
        return None
    sys.exit("The workflow has no node titled %s. Rename the node in ComfyUI and export again with Save (API)." % title)


def comfy_paint(a, wf_base, prompt, negative, seed, steps, w, h, prefix):
    wf = copy.deepcopy(wf_base)
    pos = find(wf, "POSITIVE")["inputs"]
    if "prompt" in pos:  # Qwen Image 2.1 style: one encoder node holds both prompts
        pos["prompt"] = prompt
        if "negative_prompt" in pos:
            pos["negative_prompt"] = negative
    else:
        pos["text"] = prompt
    neg = find(wf, "NEGATIVE", optional="negative_prompt" in pos)
    if neg is not None:
        neg["inputs"]["text"] = negative
    s = find(wf, "SAMPLER")["inputs"]
    s["seed"] = seed
    s["steps"] = steps
    lat = find(wf, "LATENT")["inputs"]
    lat["width"], lat["height"] = w, h
    find(wf, "SAVE")["inputs"]["filename_prefix"] = prefix
    body = json.dumps({"prompt": wf, "client_id": str(uuid.uuid4())}).encode()
    req = urllib.request.Request(a.comfy + "/prompt", body, {"Content-Type": "application/json"})
    pid = json.loads(urllib.request.urlopen(req, timeout=30).read())["prompt_id"]
    t0 = time.time()
    while time.time() - t0 < a.timeout:
        hist = json.loads(urllib.request.urlopen("%s/history/%s" % (a.comfy, pid), timeout=30).read())
        if pid in hist:
            for out in hist[pid].get("outputs", {}).values():
                for im in out.get("images", []):
                    q = urllib.parse.urlencode({"filename": im["filename"], "subfolder": im.get("subfolder", ""), "type": im.get("type", "output")})
                    return urllib.request.urlopen("%s/view?%s" % (a.comfy, q), timeout=60).read()
            raise RuntimeError("ComfyUI finished with no image")
        time.sleep(2)
    raise TimeoutError("ComfyUI took longer than %d s" % a.timeout)


def dry_paint(seed, w, h, final):
    r = random.Random(seed)
    col = (r.randrange(90, 255), r.randrange(60, 200), r.randrange(90, 255))
    cx, cy, rad = r.randrange(w // 4, 3 * w // 4), r.randrange(h // 4, 3 * h // 4), r.randrange(w // 8, w // 3)
    rim = 6 if final else 0
    def px(x, y):
        d = (x - cx) ** 2 + (y - cy) ** 2
        if d < rad * rad:
            return col
        if rim and d < (rad + rim) ** 2:
            return (244, 239, 230)
        return (13 + y * 20 // h, 10, 23 + y * 30 // h)
    return png_bytes(w // 4, h // 4, lambda x, y: px(x * 4, y * 4))


# ---------------- one pass ----------------
def one_pass(a):
    briefs = jload(a.briefs)["briefs"]
    style = jload(a.style)
    wf = None if a.dry_run else jload(a.workflow)
    os.makedirs(a.out, exist_ok=True)
    mp = os.path.join(a.out, "manifest.json")
    man = jload(mp, {"items": []})
    items = man["items"]
    used = {i.get("key") for i in items}
    banned = {i.get("key") for i in items if i.get("status") == "passed"}
    made = 0

    def paint(b, prompt, seed, steps, w, h, kind, parent=None):
        nonlocal made
        k = key(prompt if kind == "draft" else prompt + "|" + kind, seed)
        if k in used or k in banned:
            return None
        cat = slug(b.get("category", "misc"))
        rel = "%s/%s/%s_%s_%d.png" % (cat, slug(b["id"]), kind, k[:6], seed)
        dst = os.path.join(a.out, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if a.dry_run:
            data = dry_paint(seed, w, h, kind == "final")
        else:
            data = comfy_paint(a, wf, prompt, style.get("negative", ""), seed, steps, w, h, "factory/%s" % slug(b["id"]))
        open(dst, "wb").write(data)
        it = {"id": rel, "path": rel, "brief": b["id"], "category": b.get("category", "misc"), "kind": kind, "seed": seed,
              "prompt": prompt, "key": k, "status": "new", "round": 1 if kind == "draft" else 2, "parent": parent,
              "made": time.strftime("%Y-%m-%d %H:%M")}
        items.append(it)
        used.add(k)
        jsave(mp, man)  # save after every image so the gallery sees it at once
        made += 1
        print("  painted", rel)
        return it

    for b in briefs:
        if os.path.exists(a.stop):
            break
        w, h = b.get("size", style.get("size", [1024, 1024]))
        prompt = "%s, %s" % (b["prompt"], style.get("style", ""))
        mine = [i for i in items if i["brief"] == b["id"]]
        # 1. drafts for briefs that have none
        if not mine:
            print("brief %s: %d drafts" % (b["id"], a.drafts))
            for _ in range(a.drafts):
                paint(b, prompt, random.randrange(1, 2 ** 31), style.get("draft_steps", 20), w, h, "draft")
        # 2. loved drafts: one full-quality repaint (same seed) plus variations (nearby seeds)
        for d in [i for i in mine if i["status"] == "loved" and i["kind"] == "draft"]:
            if any(i.get("parent") == d["id"] for i in items):
                continue
            print("loved %s: final + %d variations" % (d["id"], a.variations))
            fw, fh = style.get("final_size", [w, h])
            paint(b, d["prompt"], d["seed"], style.get("final_steps", 40), fw, fh, "final", d["id"])
            for v in range(a.variations):
                paint(b, d["prompt"] + ", " + style.get("variation_hint", "alternate take"), d["seed"] + 101 * (v + 1),
                      style.get("final_steps", 40), fw, fh, "variation", d["id"])
    print("pass done: %d new images. Review: python gallery.py --dir %s" % (made, a.out))
    return made


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--briefs", default=os.path.join(HERE, "briefs.json"))
    ap.add_argument("--style", default=os.path.join(HERE, "style.json"))
    ap.add_argument("--workflow", default=os.path.join(HERE, "workflow_api.json"))
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--comfy", default="http://127.0.0.1:8188")
    ap.add_argument("--drafts", type=int, default=4)
    ap.add_argument("--variations", type=int, default=2)
    ap.add_argument("--timeout", type=int, default=600, help="seconds to wait for one image")
    ap.add_argument("--sleep", type=int, default=600, help="seconds between passes when looping")
    ap.add_argument("--stop", default=os.path.join(HERE, "STOP"), help="create this file to stop after the current image")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="placeholder images, no ComfyUI")
    a = ap.parse_args(argv)
    if a.dry_run:
        for p, ex in ((a.briefs, "briefs.example.json"), (a.style, "style.example.json")):
            if not os.path.exists(p):
                a.briefs = os.path.join(HERE, "briefs.example.json") if p == a.briefs else a.briefs
                a.style = os.path.join(HERE, "style.example.json") if p == a.style else a.style
    while True:
        if os.path.exists(a.stop):
            print("STOP file present (%s): not starting. Delete it to run." % a.stop)
            return
        one_pass(a)
        if a.once:
            return
        time.sleep(a.sleep)


if __name__ == "__main__":
    main()
