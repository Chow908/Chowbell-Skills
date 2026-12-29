# Tools and tech stack

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

# Tools and tech stack

## Engine
- **Unreal Engine 5.8** (Slendy's Tendies) and **5.9 Preview 2** (Dark Gloom).
- **Epic's Unreal MCP** plus the **VibeUE** editor plugin. With the editor open, an HTTP MCP server lets an agent run editor Python, capture screenshots and call toolsets.
- Editor Python (the `unreal` module), C++ gameplay code, Blueprints.
- Epic's official Claude Code plugin: https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
- Community skill libraries we use for reference: https://github.com/kevinpbuckley/unreal-engine-skills (about 83 skills for 5.9, no licence, so check before reusing) and https://github.com/quodsoler/unreal-engine-skills (MIT).

## AI agents
- **Claude Code** is the main engineer. Skills load for each kind of task.
- Local models on our own hardware keep image and mesh work free and fast.

## Art, 3D and sound
- **Blender** (headless scripts and a live MCP bridge) for cleanup, UVs, collision and FBX export.
- **ComfyUI** with **Qwen Image 2.1** for concept paintings (full quality: 25 steps; Turbo drafts: a 6-step LoRA).
- **Hunyuan3D 2.1** for image-to-mesh. Trellis is shape-only for us.
- **MMAudio** and **MiniMax Music** models; procedural effects in plain Python.

## Notes and memory
- An **Obsidian** vault shared by every agent: journal, decisions log, context packs, mistakes log (`memory-system.md`).

## Testing
- Automated play-in-editor sweeps, screenshots and log evidence, static scans for floating props and null materials, headless browser-script tests for web prototypes.

## Hosting
- Static sites built with standard-library Python from vault notes.
- Small local web servers published through **Cloudflare tunnels**.
- AI-ready export: `llms.txt`, `llms-full.txt`, `playbook/index.json` and an installer.

