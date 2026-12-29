---
name: local-ai-art-tools
description: "[Any engine] Use when a game asset needs local AI generation on a GPU machine (concept paint with Qwen Image in ComfyUI, image-to-mesh with Hunyuan3D 2.1 or Trellis, overnight batch jobs, MMAudio and music): what runs where, how to start it safely, and the traps."
---

# Local GPU art tools

Example: this method was used on Slendy's Tendies.

## What runs where
1. Concept paint, image-to-mesh and music run on a GPU machine the project already uses. The Unreal editor stays on the workstation.
2. Read the model's own guide and the workflow files before the first job. Do not guess flags.
3. One heavy GPU job at a time. Do not run it beside the Unreal editor or another large model on the same GPU.

## Permission
Looking is fine. Starting a job, editing workflows, or changing how the machine starts needs the project lead's yes in that conversation.

## Traps
- A job that shares the GPU with the editor will stall or crash one of them. Wait until the editor is closed, or use another machine.
- Keep outputs in the project's art folder with the prompt and the settings written next to the file.
- A picture the lead has not accepted is not an asset yet. It does not get imported.

