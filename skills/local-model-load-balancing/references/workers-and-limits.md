# Workers, limits and runbook

Facts measured or set up on 2026-12-04 and 2026-12-05. Re-check with `balance_status.py` before relying on them.

## pc-qwen9 (the workstation)
- Ollama server started by hand on **port 11634** (the default 11434 is inside a Windows reserved port range and cannot bind). The port number is in `<project-folder>/ollama\port.txt`.
- Models stored on **Z:** (`<project-folder>/ollama\models`), because C: is nearly full. Model: `qwen3.5:9b` (6.6 GB), about 47% CPU and 53% GPU with `num_gpu` 18 and `num_ctx` 4096. Total video memory in use stayed near 6.3 GB.
- GPU: RTX 5070 Ti, 16 GB, shared with the Unreal Editor and other apps. Runner waits under 5000 MB free.
- Speed: about 2.5 minutes for a 10-event JSON batch alone; classification about 10 s alone, 60 to 80 s when sharing the model slot with a batch.
- Config: `<project-folder>/Claude\Orchestrator\config.pc.json`. Allowlisted scripts: `gen_text_win`, `ctx_inventory`, `ctx_classify_trial`.
- Start the runner: `Start-Process python -ArgumentList '-I','<project-folder>/Claude\Orchestrator\orch_runner.py','--config','<project-folder>/Claude\Orchestrator\config.pc.json' -WindowStyle Hidden`. Start Ollama first with `OLLAMA_HOST=<your-editor-host>:<port>` and `OLLAMA_MODELS=<project-folder>/ollama\models` set, then `ollama serve`.

## mac (GPU machine, `ssh <gpu-host>`)
- Ollama on the default port 11434 with `hf.co/unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL` (36 GB). Config sets `keep_alive` 0 so the model unloads after each job and ComfyUI can have the GPU.
- ComfyUI on port 8188 (Qwen Image). Speeds: about 3 minutes per image alone, 5 to 10 when several jobs share the queue. A 54-frame paint-over takes 3 to 6 hours.
- Config: `<project-folder>/Claude\Orchestrator\config.mac.json` (the GPU machine sees the same folder at `<project-folder>/Claude/Orchestrator`). Allowlisted scripts: `gen_text`, `gen_mapmix`, `gen_dtex`, `gen_comic`, `gen_dbosses2`, `po_enemies`. Scripts that use ComfyUI are flagged `uses_comfy`.
- Start the runner: `ssh <gpu-host> 'R=<project-folder>/Claude/Orchestrator; nohup python3 $R/orch_runner.py --config $R/config.mac.json > $R/mac_runner.log 2>&1 &'`. System Python is 3.9, so keep the runner free of newer syntax.
- Kill your own stray ComfyUI-using scripts with `pkill -f <script>`; never touch the Slendy's Tendies site or tunnel.

## Quirks that cost time
- **Windows reserved ports:** `netsh int ipv4 show excludedportrange protocol=tcp`. Pick a port outside the ranges.
- **Byte-order mark:** Windows PowerShell `Set-Content -Encoding UTF8` adds a BOM, which breaks JSON config files such as Obsidian's `obsidian.json`. Write JSON with Python or `[IO.File]::WriteAllText(path, text, (New-Object Text.UTF8Encoding($false)))`.
- **macOS has no `timeout`.** Use `perl -e 'alarm 25; exec @ARGV' cmd args`. zsh does not word-split unquoted variables.
- **Obsidian on the network drive** does not see outside file changes until `obsidian reload`.
- **Process lifetime:** a background process started from a tool call can be killed when that call times out; use detached starts and check with `balance_status.py`.
- **Single model slot:** concurrent requests to one Ollama model serialize. Throughput does not improve by submitting more at once.

## Adding a worker
Copy a config, set `worker`, `jobs_dir`, `ollama_url`, `model`, any `scripts` allowlist, and the exclusivity or VRAM guards that match that machine; start `orch_runner.py --config <file>`; add a row to `Agent-Shared/jobs/README.md` and to the routing table in `SKILL.md`.
