# Chowbell Games: AI and tools

Skills, prompts and workflows for making games with AI agents. Also at [chowbellgames.com/setup](https://chowbellgames.com/setup/).

## What is here

| Section | Folder | Website |
|---|---|---|
| Studio skills | [skills/](skills) | [setup](https://chowbellgames.com/setup/) |
| Studio kit | [studio-kit/](studio-kit), [workflows/](workflows) | [studio kit](https://chowbellgames.com/studio-kit.html) |
| ComfyUI workflows | [comfyui/](comfyui) | [ComfyUI](https://chowbellgames.com/comfyui-workflows.html) |
| Family Tree Kit | [family-tree-kit/](family-tree-kit) | [family tree](https://chowbellgames.com/family-tree-kit.html) |
| BusinessOps | [business/](business) and [Business-Kits](https://github.com/Chow908/Business-Kits) | [BusinessOps](https://businessops.chowbellgames.com) |

## Start here

Paste [the setup prompt](prompts/setup.md) to your AI. It looks at your setup, games and goals and adds only what you say yes to.

- `skills/`: 99 skills, one folder each
- `workflows/`: how we work, the context strategy and the art pipeline
- `prompts/`: the setup prompt

## Sources

What these skills, workflows and prompts are built on.


- Ours: the game-making skills, stage and notes skills, setup prompt and art pipeline notes come from making Chowbell's games with AI agents, except where listed below.
- Working habits: prove-it-works, correct, attack-the-premise, blast-radius and ketchup are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT). design-principles, project-goals and empirical-research are our own versions of an idea in Lauren Tan's post of December 28, 2026.
- Video and posting skills: eight are based on skills by Charlie Hills (MIT), and each of those folders carries the licence. Rules 1 to 10 of answer-first come from the i-have-adhd project by Ayoub Ghriss (MIT). The rest are our own, some written from short descriptions of ideas we saw on [charliehills.ai](https://charliehills.ai) and elsewhere.
- Unreal 5.9: [unreal-5.9-skill](https://github.com/chongdashu/unreal-5.9-skill) by Chong-U Lim (MIT).
- Obsidian and web reading: defuddle, json-canvas, obsidian-bases and obsidian-markdown from [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) by Steph Ango (MIT). obsidian-notes by Mark Rogers (MIT).
- Image, model and sound workflows: [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [Qwen-Image](https://huggingface.co/Qwen/Qwen-Image-2.1), [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1), [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) and [MMAudio](https://github.com/hkchengrex/MMAudio).Every tool, model and reference, with the licence each one shows: [Credits and sources](https://chowbellgames.com/credits.html). Model licences vary, so read them before shipping anything commercial.

Skills last updated December 29, 2026.

## Skills

### Art, 3D and assets

| Skill | Source |
|---|---|
| [asset-inventory-check](skills/asset-inventory-check/SKILL.md) | Chowbell Games (MIT) |
| [blender-asset-pipeline](skills/blender-asset-pipeline/SKILL.md) | Chowbell Games (MIT) |
| [local-ai-art-tools](skills/local-ai-art-tools/SKILL.md) | Chowbell Games (MIT) |
| [quality-prop-pipeline](skills/quality-prop-pipeline/SKILL.md) | Chowbell Games (MIT) |
| [game-vfx](skills/game-vfx/SKILL.md) | Chowbell Games (MIT) |
| [interior-lighting](skills/interior-lighting/SKILL.md) | Chowbell Games (MIT) |

### Audio

| Skill | Source |
|---|---|
| [audio-qc](skills/audio-qc/SKILL.md) | Chowbell Games (MIT) |
| [game-sound-effects](skills/game-sound-effects/SKILL.md) | Chowbell Games (MIT) |

### Team, process and local AI

| Skill | Source |
|---|---|
| [engine-handoff](skills/engine-handoff/SKILL.md) | Chowbell Games (MIT) |
| [pm-daily-batch](skills/pm-daily-batch/SKILL.md) | Chowbell Games (MIT) |
| [skill-improvement](skills/skill-improvement/SKILL.md) | Chowbell Games (MIT) |
| [local-model-load-balancing](skills/local-model-load-balancing/SKILL.md) | Chowbell Games (MIT) |

### Design and mechanics

| Skill | Source |
|---|---|
| [mechanic-draft-pipeline](skills/mechanic-draft-pipeline/SKILL.md) | Chowbell Games (MIT) |
| [goal-loop](skills/goal-loop/SKILL.md) | Chowbell Games (MIT) |
| [design-md](skills/design-md/SKILL.md) | Chowbell Games (MIT) |

### Testing and QA

| Skill | Source |
|---|---|
| [playtest-feedback-loop](skills/playtest-feedback-loop/SKILL.md) | Chowbell Games (MIT) |
| [qa-evidence-bundle](skills/qa-evidence-bundle/SKILL.md) | Chowbell Games (MIT) |
| [unreal-pie-qa-harness](skills/unreal-pie-qa-harness/SKILL.md) | Chowbell Games (MIT) |
| [unreal-pie-test-recipes](skills/unreal-pie-test-recipes/SKILL.md) | Chowbell Games (MIT) |

### Unreal editor and engine

| Skill | Source |
|---|---|
| [unreal-asset-import](skills/unreal-asset-import/SKILL.md) | Chowbell Games (MIT) |
| [unreal-cpp-build-restart-cycle](skills/unreal-cpp-build-restart-cycle/SKILL.md) | Chowbell Games (MIT) |
| [unreal-editor-clean-state](skills/unreal-editor-clean-state/SKILL.md) | Chowbell Games (MIT) |
| [unreal-editor-python-over-http](skills/unreal-editor-python-over-http/SKILL.md) | Chowbell Games (MIT) |
| [unreal-gpu-crash-triage](skills/unreal-gpu-crash-triage/SKILL.md) | Chowbell Games (MIT) |
| [unreal-live-edit-via-mcp](skills/unreal-live-edit-via-mcp/SKILL.md) | Chowbell Games (MIT) |
| [vibeue-errata](skills/vibeue-errata/SKILL.md) | Chowbell Games (MIT) |

### Trailers and cinematics

| Skill | Source |
|---|---|
| [unreal-teaser-shot-pipeline](skills/unreal-teaser-shot-pipeline/SKILL.md) | Chowbell Games (MIT) |
| [unreal-trailer-cinematics](skills/unreal-trailer-cinematics/SKILL.md) | Chowbell Games (MIT) |

### Notes and agent memory (Obsidian)

| Skill | Source |
|---|---|
| [defuddle](skills/defuddle/SKILL.md) | Steph Ango (MIT) |
| [json-canvas](skills/json-canvas/SKILL.md) | Steph Ango (MIT) |
| [obsidian-agent-memory](skills/obsidian-agent-memory/SKILL.md) | Chowbell Games (MIT) |
| [obsidian-bases](skills/obsidian-bases/SKILL.md) | Steph Ango (MIT) |
| [obsidian-markdown](skills/obsidian-markdown/SKILL.md) | Steph Ango (MIT) |
| [obsidian-notes](skills/obsidian-notes/SKILL.md) | Mark Rogers (MIT) |

### Start here: drive the Unreal editor

| Skill | Source |
|---|---|
| [unreal-5-8-editor-agent](skills/unreal-5-8-editor-agent/SKILL.md) | Chowbell Games (MIT) |
| [unreal-5-9](skills/unreal-5-9/SKILL.md) | Chong-U Lim (MIT) |
| [unreal-5-9-editor-agent](skills/unreal-5-9-editor-agent/SKILL.md) | Chowbell Games (MIT) |

### Working habits

| Skill | Source |
|---|---|
| [design-principles](skills/design-principles/SKILL.md) | Lauren Tan's post, our own wording |
| [project-goals](skills/project-goals/SKILL.md) | Lauren Tan's post, our own wording |
| [empirical-research](skills/empirical-research/SKILL.md) | Lauren Tan's post, our own wording |
| [prove-it-works](skills/prove-it-works/SKILL.md) | Lauren Tan (MIT) |
| [correct](skills/correct/SKILL.md) | Lauren Tan (MIT) |
| [attack-the-premise](skills/attack-the-premise/SKILL.md) | Lauren Tan (MIT) |
| [blast-radius](skills/blast-radius/SKILL.md) | Lauren Tan (MIT) |
| [ketchup](skills/ketchup/SKILL.md) | Lauren Tan (MIT) |

### Game stages, concept to release

| Skill | Source |
|---|---|
| [game-1-concept](skills/game-1-concept/SKILL.md) | Chowbell Games (MIT) |
| [game-2-preproduction](skills/game-2-preproduction/SKILL.md) | Chowbell Games (MIT) |
| [game-3-production](skills/game-3-production/SKILL.md) | Chowbell Games (MIT) |
| [game-4-polish](skills/game-4-polish/SKILL.md) | Chowbell Games (MIT) |

### Project notes and feedback

| Skill | Source |
|---|---|
| [project-log](skills/project-log/SKILL.md) | Chowbell Games (MIT) |
| [project-notes](skills/project-notes/SKILL.md) | Chowbell Games (MIT) |

### Video, motion and posting

| Skill | Source |
|---|---|
| [animated-chart](skills/animated-chart/SKILL.md) | Chowbell Games (MIT) |
| [animated-numbers](skills/animated-numbers/SKILL.md) | Chowbell Games (MIT) |
| [answer-first](skills/answer-first/SKILL.md) | Charlie Hills, Ayoub Ghriss (MIT) |
| [behind-the-speaker](skills/behind-the-speaker/SKILL.md) | Chowbell Games (MIT) |
| [brand-sheet](skills/brand-sheet/SKILL.md) | Chowbell Games (MIT) |
| [clean-motion-style](skills/clean-motion-style/SKILL.md) | Chowbell Games (MIT) |
| [clip-finder](skills/clip-finder/SKILL.md) | Chowbell Games (MIT) |
| [close](skills/close/SKILL.md) | Charlie Hills (MIT) |
| [design-cleanup](skills/design-cleanup/SKILL.md) | Chowbell Games (MIT) |
| [devlog-post](skills/devlog-post/SKILL.md) | Chowbell Games (MIT) |
| [devlog-promo](skills/devlog-promo/SKILL.md) | Chowbell Games (MIT) |
| [end-card](skills/end-card/SKILL.md) | Chowbell Games (MIT) |
| [every-format](skills/every-format/SKILL.md) | Chowbell Games (MIT) |
| [gameplay-demo](skills/gameplay-demo/SKILL.md) | Chowbell Games (MIT) |
| [gradient-motion-style](skills/gradient-motion-style/SKILL.md) | Chowbell Games (MIT) |
| [improve-system](skills/improve-system/SKILL.md) | Charlie Hills (MIT) |
| [launch-film-clean](skills/launch-film-clean/SKILL.md) | Chowbell Games (MIT) |
| [launch-video](skills/launch-video/SKILL.md) | Chowbell Games (MIT) |
| [loop-cover](skills/loop-cover/SKILL.md) | Chowbell Games (MIT) |
| [metaphor-video](skills/metaphor-video/SKILL.md) | Chowbell Games (MIT) |
| [milestone-reveal](skills/milestone-reveal/SKILL.md) | Chowbell Games (MIT) |
| [motion-brief](skills/motion-brief/SKILL.md) | Chowbell Games (MIT) |
| [motion-compare](skills/motion-compare/SKILL.md) | Chowbell Games (MIT) |
| [motion-prompt](skills/motion-prompt/SKILL.md) | Chowbell Games (MIT) |
| [news-reaction](skills/news-reaction/SKILL.md) | Chowbell Games (MIT) |
| [opening-hook](skills/opening-hook/SKILL.md) | Chowbell Games (MIT) |
| [paper-explainer](skills/paper-explainer/SKILL.md) | Chowbell Games (MIT) |
| [project-wiki](skills/project-wiki/SKILL.md) | Chowbell Games (MIT) |
| [prompt-lab](skills/prompt-lab/SKILL.md) | Charlie Hills (MIT) |
| [push-check](skills/push-check/SKILL.md) | Charlie Hills (MIT) |
| [reel-export](skills/reel-export/SKILL.md) | Chowbell Games (MIT) |
| [reel-script](skills/reel-script/SKILL.md) | Chowbell Games (MIT) |
| [reference-to-motion](skills/reference-to-motion/SKILL.md) | Chowbell Games (MIT) |
| [save-progress](skills/save-progress/SKILL.md) | Charlie Hills (MIT) |
| [show-me](skills/show-me/SKILL.md) | Charlie Hills (MIT) |
| [studio-voice](skills/studio-voice/SKILL.md) | Chowbell Games (MIT) |
| [talking-explainer](skills/talking-explainer/SKILL.md) | Chowbell Games (MIT) |
| [thumbnail-maker](skills/thumbnail-maker/SKILL.md) | Chowbell Games (MIT) |
| [tier-list-video](skills/tier-list-video/SKILL.md) | Chowbell Games (MIT) |
| [title-sequence](skills/title-sequence/SKILL.md) | Chowbell Games (MIT) |
| [toolkit-montage](skills/toolkit-montage/SKILL.md) | Chowbell Games (MIT) |
| [video-captions](skills/video-captions/SKILL.md) | Chowbell Games (MIT) |
| [video-check](skills/video-check/SKILL.md) | Chowbell Games (MIT) |
| [video-effects](skills/video-effects/SKILL.md) | Chowbell Games (MIT) |
| [video-intake](skills/video-intake/SKILL.md) | Chowbell Games (MIT) |
| [video-sound](skills/video-sound/SKILL.md) | Chowbell Games (MIT) |
| [word-highlight](skills/word-highlight/SKILL.md) | Chowbell Games (MIT) |
| [workflow-maker](skills/workflow-maker/SKILL.md) | Charlie Hills (MIT) |

## Licence

MIT for our own work (see LICENSE). Skills from other people keep their own notices in their folders.
