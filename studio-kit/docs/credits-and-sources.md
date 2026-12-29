# Credits and sources

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

Everything in this playbook stands on other people's work. This page links to each tool, skill, model and reference we use, so you can go to the source, check the licence yourself and support the authors.

> **Licences:** the "Licence as shown" column is what the project's own page displays. We have not read every licence file, and licences change. **Read the licence yourself before shipping anything commercially.** Where a model licence is research-only or has regional limits, we say so. We do not redistribute any third-party skill or workflow whose repository has no licence: we link to it instead.

## Game engine and editor automation
| Tool | What we use it for | Licence as shown | Notes |
|---|---|---|---|
| [Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine) (Epic Games) | The game engine (5.8 and 5.9 Preview) | Epic's engine licence | Documentation links below |
| Epic's built-in Unreal MCP (UE 5.8+) | Lets an AI agent drive the open editor over MCP | Part of Unreal Engine | Enable the Unreal MCP, Toolset Registry and Editor Tools plugins |
| [VibeUE](https://github.com/kevinpbuckley/VibeUE) (kevinpbuckley) | Editor toolset on top of Epic's MCP: 1000+ Python-callable methods, services and its own agent skills | MIT | [Docs](https://vibe-ue-com.vercel.app/docs), [forum thread](https://forums.unrealengine.com/t/latest-version-of-free-vibeue-mcp-tool-pushed-to-fab/2723425). A fork exists at chillyflow/VibeUE |
| [Unreal-MCP](https://github.com/IvanMurzak/Unreal-MCP) (IvanMurzak) | Earlier approach we tried (v0.19.1) before moving to Epic's MCP plus VibeUE | Apache-2.0 | Some bundled parts use PolyForm Shield 1.0.0, which restricts competing game-dev AI tools. Read it |
| [GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server) (IvanMurzak) | The planned server for the Unreal-MCP plugin | Not checked | We did not adopt it |
| [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) (Anthropic) | The AI engineer that does the work | Anthropic terms | |

## Skills we pulled from others
| Skill set | What we use it for | Licence as shown | Do we redistribute it? |
|---|---|---|---|
| [Epic's Unreal skills plugin](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | The `unreal-mcp`, `create-toolset` and `unreal-skill` skills | MIT | No: install it from the source |
| [kevinpbuckley/unreal-engine-skills](https://github.com/kevinpbuckley/unreal-engine-skills) | About 83 Unreal reference skills (we copied 8: actors, levels, landscape, lighting, UMG, save/load, editor scripting, profiling) | No licence file when we copied it | **No.** Personal use only. Go to the source |
| [quodsoler/unreal-engine-skills](https://github.com/quodsoler/unreal-engine-skills) | 31 C++ skills, including Mass Entity and procedural generation. A reference we recommend | MIT | No: install from the source |
| [Blender-MCP-Assembly-Skill](https://github.com/ProfRino/Blender-MCP-Assembly-Skill) (ProfRino) | A skill for assembling 3D models in Blender through MCP | No licence file | **No.** Go to the source |
| VibeUE's built-in skills | Level actors, foliage, PCG, landscape, viewport, play testing and blockout skills that ship inside VibeUE | MIT (part of VibeUE) | No: they come with the plugin |

## Image, 3D and sound models
| Model or tool | What we use it for | Licence as shown | Notes |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | The node-based engine that runs all our local image, 3D and audio models | GPL-3.0 | Copyleft |
| [Qwen Image 2.1](https://huggingface.co/Qwen/Qwen-Image-2.1) (Qwen) | Concept paintings | `qwen-research` (Qwen Research License) | **Its licence page was unreadable when we checked. Confirm whether generated images may be used commercially before you ship them** |
| [Qwen Image 2.1 Turbo LoRA](https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo) (Viggle) | Fast draft images | Qwen research licence | Card says research or evaluation only; commercial use needs a separate licence |
| [Consistency LoRA](https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA) and [Outpaint LoRA](https://huggingface.co/ausboss/Qwen-Image-2.1-Outpaint-LoRA) (ausboss) | Consistent props and outpainting | Defers to the Qwen licence | |
| [Qwen prompt enhancers](https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I) | Rewriting short prompts | See page | |
| [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) (Tencent) | Image to 3D mesh | Tencent Hunyuan 3D 2.1 Community License | Does not apply in the EU, UK or South Korea. Over 1M monthly users needs Tencent approval. Military use barred. [Model files](https://huggingface.co/tencent/Hunyuan3D-2.1) |
| [ComfyUI-Hunyuan3DWrapper](https://github.com/kijai/ComfyUI-Hunyuan3DWrapper) (kijai) | A ComfyUI wrapper for Hunyuan3D | Tencent Hunyuan 3D 2.0 licence text | Same regional limits |
| [TRELLIS](https://github.com/microsoft/TRELLIS) and [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) (Microsoft) | Shape generation (we use it for shape only) | MIT | Some submodules carry their own licences |
| [trellis-mac](https://github.com/shivampkumar/trellis-mac) (shivampkumar), [ComfyUI-TrellisMac](https://github.com/dmvvilela/ComfyUI-TrellisMac) (dmvvilela), [trellis2-apple](https://github.com/pedronaugusto/trellis2-apple) (pedronaugusto), [ComfyUI-Trellis2](https://github.com/visualbruno/ComfyUI-Trellis2) (visualbruno) | Apple Silicon ports of TRELLIS | MIT (porting code) | Upstream weights keep their own terms |
| [RMBG-2.0](https://huggingface.co/briaai/RMBG-2.0) (BRIA AI) | Background removal inside the TRELLIS path | CC BY-NC 4.0 | **Non-commercial only.** Commercial use needs a BRIA agreement |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m) (Meta) | Image features used by TRELLIS | Meta custom licence | |
| [xatlas](https://github.com/jpcy/xatlas) | UV atlas generation | See page | |
| [MMAudio](https://github.com/hkchengrex/MMAudio) | Video to sound | See page | |
| [MiniMax Music 3 for ComfyUI](https://huggingface.co/Comfy-Org/MiniMax-Music-3) (Comfy-Org) | Music generation | See page | |
| [Z-Image Turbo](https://huggingface.co/Comfy-Org/z_image_turbo) (Comfy-Org) | A fast image model in ComfyUI's default workflow | See page | |
| [Tripo](https://www.tripo3d.ai) | Paid image-to-mesh. We only use it when the project lead says so | Paid service terms | |
| [Ollama](https://ollama.com) | Running small local language models | MIT | |
| [Blender](https://www.blender.org) | Mesh cleanup, UVs, collision and FBX export | GPL | |

## Workflows from others
| Source | What we use it for | Do we redistribute it? |
|---|---|---|
| [Pixaroma's ComfyUI workflows](https://workflows.pixaroma.com) ([YouTube](https://www.youtube.com/@pixaroma)) | The Qwen Image 2.1 workflow templates we learned from and use locally | **No.** They are the author's work. Get them from the source. The workflows we do share are our own, built from stock ComfyUI nodes |

## Notes and hosting
| Tool | What we use it for | Licence as shown |
|---|---|---|
| [Obsidian](https://obsidian.md) | The notes vault our agents share | Free for personal use; see their terms |
| [cloudflared](https://github.com/cloudflare/cloudflared) (Cloudflare) | Publishes our local sites through a tunnel | Apache-2.0 |

## Reference reading we rely on
- Epic's documentation for [Python scripting](https://dev.epicgames.com/documentation/unreal-engine/scripting-the-unreal-editor-using-python), [World Partition](https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine), [Landscape](https://dev.epicgames.com/documentation/unreal-engine/landscape-outdoor-terrain-in-unreal-engine), [Lumen](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine), [UMG and Slate](https://dev.epicgames.com/documentation/unreal-engine/creating-user-interfaces-with-umg-and-slate-in-unreal-engine), [saving and loading](https://dev.epicgames.com/documentation/unreal-engine/saving-and-loading-your-game-in-unreal-engine) and [Unreal Insights](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights-in-unreal-engine).
- [UMG-Slate-Compendium](https://github.com/YawLighthouse/UMG-Slate-Compendium) (YawLighthouse), [UI performance tutorial](https://unreal-garden.com/tutorials/ui-performance/) (Unreal Garden), [Common UI in Lyra](https://x157.github.io/UE5/LyraStarterGame/CommonUI/) and [UMG ViewModel notes](https://miltoncandelero.github.io/unreal-viewmodel).

## One thing we never use
Animation checkpoints under CC BY-NC (UniMate) stay out of any game we ship.

## Corrections
Spot a wrong link or licence? Tell us and we will fix it.
