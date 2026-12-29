#!/usr/bin/env python3
"""Two MMAudio takes per sound through ComfyUI. Usage: mmaudio_takes.py spec.json
COMFY_URL (default http://127.0.0.1:8188) and COMFY_OUT (default ~/ComfyUI/output) point at your ComfyUI."""
import json, os, shutil, sys, time, urllib.request

API = os.environ.get("COMFY_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT = os.path.expanduser(os.environ.get("COMFY_OUT", "~/ComfyUI/output"))


def call(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(API + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def graph(prompt, secs, seed, name):
    return {"1": {"class_type": "MMAudioModelLoader", "inputs": {"mmaudio_model": "mmaudio_large_44k_v2_fp16.safetensors", "base_precision": "fp16"}},
            "2": {"class_type": "MMAudioFeatureUtilsLoader", "inputs": {"vae_model": "mmaudio_vae_44k_fp16.safetensors", "synchformer_model": "mmaudio_synchformer_fp16.safetensors", "clip_model": "apple_DFN5B-CLIP-ViT-H-14-384_fp16.safetensors", "mode": "44k", "precision": "fp16"}},
            "3": {"class_type": "MMAudioSampler", "inputs": {"mmaudio_model": ["1", 0], "feature_utils": ["2", 0], "duration": float(secs), "steps": 25, "cfg": 4.5, "seed": seed, "prompt": prompt, "negative_prompt": "music, speech, talking, noise, hiss", "mask_away_clip": False, "force_offload": True}},
            "4": {"class_type": "SaveAudioMP3", "inputs": {"audio": ["3", 0], "filename_prefix": "sfx_" + name, "quality": "V0"}}}


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    out = spec["out"]
    os.makedirs(out, exist_ok=True)
    takes = [(n + v, p, s) for n, (p, s) in spec["sounds"].items() for v in "12"]
    failed = 0
    for i, (name, prompt, secs) in enumerate(takes):
        dst = os.path.join(out, name + ".mp3")
        if os.path.exists(dst):
            continue
        pid = call("/prompt", {"prompt": graph(prompt, secs, 9400 + i, name)}).get("prompt_id")
        t0 = time.time()
        while pid and time.time() - t0 < 900:
            time.sleep(2)
            done = call("/history/" + pid)
            if pid in done:
                for o in done[pid].get("outputs", {}).values():
                    for a in o.get("audio", []):
                        shutil.move(os.path.join(COMFY_OUT, a.get("subfolder", ""), a["filename"]), dst)
                break
        ok = os.path.exists(dst)
        failed += not ok
        print(name, "ok" if ok else "FAILED", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
