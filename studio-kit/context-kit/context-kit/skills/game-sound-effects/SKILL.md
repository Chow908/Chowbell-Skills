---
name: game-sound-effects
description: Use to make game sound effects locally with MMAudio in ComfyUI - queue takes, pick the best, trim and level.
---
# Sound effects with MMAudio
Needs ComfyUI with the MMAudio nodes and models, Python 3 and ffmpeg. Check the model licence before shipping anything: some MMAudio weights are non-commercial.

1. Write a spec: `{"out": "takes", "sounds": {"door": ["old wooden door creaks open, small room", 3]}}`
2. `python scripts/mmaudio_takes.py spec.json` makes two takes of each. Set `COMFY_URL` and `COMFY_OUT` if ComfyUI is not at the defaults.
3. `python scripts/pick_takes.py takes` picks one per name, trims leading silence, sets the peak and writes `takes/out/`.
4. A source peak under -15 dB is usually a failed take. Say that nobody has listened unless someone has.
