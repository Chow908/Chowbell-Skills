#!/usr/bin/env python3
"""Live view for load balancing: queue counts, each worker's health, and a routing suggestion.
Usage:
  python balance_status.py                      # queue + PC + Mac health
  python balance_status.py --suggest ollama_prompt --size long --quality high
  python balance_status.py --suggest script --comfy
Standard library only. The Mac is reached over ssh (host alias '<gpu-host>'); the workstation is this machine. Read-only."""
import os, re, sys, json, glob, subprocess, urllib.request, collections
def arg(n, d=None): return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
JOBS = os.environ.get("JOBS_DIR", "Z:/Obsidian/The Constilation/Agent-Shared/jobs")
PC_OLLAMA = os.environ.get("PC_OLLAMA", "http://<your-editor-host>:<port>:" + (open("Z:/ollama/port.txt").read().strip() if os.path.exists("Z:/ollama/port.txt") else "11634"))
def get(url, t=6):
    try: return json.load(urllib.request.urlopen(url, timeout=t))
    except Exception: return None
def sh(cmd, t=30):
    try: return subprocess.run(cmd, capture_output=True, text=True, timeout=t, shell=isinstance(cmd, str)).stdout.strip()
    except Exception: return ""
def fm(p):
    try: t = open(p, encoding="utf-8", errors="ignore").read(4000)
    except Exception: return {}
    m = re.match(r"---\r?\n(.*?)\r?\n---", t, re.S); d = {}
    if m:
        for l in m.group(1).splitlines():
            k = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", l)
            if k: d[k.group(1)] = k.group(2).strip().strip('"')
    return d
# queue
jobs = [fm(p) for p in glob.glob(os.path.join(JOBS, "*.md")) if not os.path.basename(p).startswith("README")]
jobs = [j for j in jobs if j.get("type") == "job"]
by = collections.Counter((j.get("worker", "?"), j.get("status", "?")) for j in jobs)
# PC
ps = get(PC_OLLAMA + "/api/ps"); pc_models = [m.get("name") for m in (ps or {}).get("models", [])]
vram = sh(["nvidia-smi", "--query-gpu=memory.free,memory.total", "--format=csv,noheader,nounits"]).splitlines()
vfree, vtot = (int(x) for x in vram[0].split(",")) if vram else (None, None)
unreal = "UnrealEditor.exe" in sh("tasklist /FI \"IMAGENAME eq UnrealEditor.exe\" /NH")
pc_runner = "orch_runner" in sh(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | ForEach-Object CommandLine) -join \"`n\""], 20) or None
# Mac
mac_raw = sh(["ssh", "-o", "ConnectTimeout=8", "<gpu-host>", "curl -s -m 5 <your-editor-host>:<port>/queue | python3 -c \"import sys,json;q=json.load(sys.stdin);print('comfy',len(q['queue_running']),len(q['queue_pending']))\" 2>/dev/null; curl -s -m 5 <your-editor-host>:<port>/api/ps | python3 -c \"import sys,json;print('ollama',','.join(m['name'][:30] for m in json.load(sys.stdin).get('models',[])) or '-')\" 2>/dev/null; pgrep -f orch_runner.py >/dev/null && echo runner up || echo runner down"], 40)
mac = dict(l.split(" ", 1) for l in mac_raw.splitlines() if " " in l); comfy = mac.get("comfy", "? ?").split()
comfy_busy = comfy[0] != "0" or comfy[1] != "0" if len(comfy) == 2 and comfy[0] != "?" else None
mac_model = mac.get("ollama", "-") != "-"
def line(k, v): print("  %-22s %s" % (k, v))
print("QUEUE (%s)" % JOBS)
for (w, s), c in sorted(by.items()): line("%s / %s" % (w, s), c)
print("PC (pc-qwen9)"); line("ollama model loaded", ", ".join(pc_models) or "none"); line("video memory free", "%s of %s MB" % (vfree, vtot) if vfree is not None else "unknown"); line("Unreal Editor open", unreal); line("runner process", "up" if pc_runner else "not seen")
print("MAC (mac)"); line("ComfyUI", "busy (%s running, %s pending)" % tuple(comfy) if comfy_busy else ("idle" if comfy_busy is False else "unreachable")); line("Ollama model loaded", mac.get("ollama", "?")); line("runner", mac.get("runner", "?"))
if "--suggest" in sys.argv:
    kind = arg("--suggest"); size = arg("--size", "short"); quality = arg("--quality", "normal"); comfy_job = "--comfy" in sys.argv
    print("\nSUGGESTION")
    if comfy_job:
        if comfy_busy: print("  -> mac (script, ComfyUI): queue it behind the running ComfyUI work; do NOT start a Qwen4 job on the GPU machine until ComfyUI is idle.")
        elif mac_model: print("  -> mac (script, ComfyUI): an Ollama model is loaded on the GPU machine; the runner will wait for it to unload.")
        else: print("  -> mac (script, ComfyUI): Mac is free, go.")
    elif kind == "ollama_prompt":
        pc_ok = vfree is None or vfree >= 5000
        if quality == "high" or size == "long":
            if comfy_busy is False and not mac_model: print("  -> mac (Qwen4): long or high-quality text, and ComfyUI is idle.")
            elif comfy_busy: print("  -> mac is busy with ComfyUI. Either wait for it, or run on pc-qwen9 and accept lower quality; for long jobs prefer waiting.")
            else: print("  -> mac (Qwen4) is the better model; its Ollama is occupied, queue it.")
        else:
            if pc_ok: print("  -> pc-qwen9: short or bulk structured text.%s" % (" Unreal is open, so the runner keeps GPU layers capped." if unreal else ""))
            else: print("  -> pc-qwen9 is short of video memory (%s MB free). Queue it anyway (the runner waits) or use the GPU machine if ComfyUI is idle." % vfree)
        if pc_models: print("  note: the workstation model is already serving a job; a second job will queue behind it (one slot), not run in parallel.")
    else: print("  -> script jobs run on the machine whose allowlist names them (see config.pc.json / config.mac.json).")
