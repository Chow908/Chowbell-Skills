# Start a new game (checklist)

# Start a new game (checklist)

Shared by Chowbell Games. This is the order we follow when a new game starts. Adapt names and paths.

## 0. Decide
- Engine and version. Preview builds change underneath you, so plan for instability.
- Team shape: one project lead plus AI agents. Name one owner of the editor so two agents never fight over assets.

## 1. A home for notes (outside the engine project)
Create a notes folder (we use an Obsidian vault) with:
- `AGENTS.md`: the game in one paragraph, hard rules, where to write.
- ten small context packs (story, level, art, gameplay, ui, sound, lighting and vfx, characters, tools, production) so an agent loads only what its task needs.
- a daily journal (one tagged line per event), a decisions log (one dated line per decision the project lead makes) and a tools registry.
See `memory-system.md`.

## 2. Engine project and MCP
- Create the project and enable the engine's MCP plugin (and any editor plugin you use). With the editor open, the MCP server answers over local HTTP.
- MCP tools can detach after an editor restart. Keep a plain-HTTP helper (`playbook/scripts/mcp_py.py`) that works either way.
- Never kill the editor. Quit it gracefully when nothing is unsaved.
- Never run a script that force-closes the editor.

## 3. Install skills
`python install.py <project_dir>` downloads the skills from https://chowbellgames.com/playbook/ into `.claude/skills/`. Start with: `asset-inventory-check`, `mechanic-draft-pipeline`, `unreal-live-edit-via-mcp`, `unreal-editor-clean-state`, `unreal-editor-python-over-http`, `unreal-pie-test-recipes`, `qa-evidence-bundle`, `skill-improvement`.

## 4. A rules file for the agent (CLAUDE.md or AGENTS.md)
Include: what to read first, the MCP address, safety rules (wait for compiles, one edit per asset at a time, stop play-in-editor before creating assets, ask to save before and after bulk changes), where the notes live, and "report back before changing anything" as the first task.

## 5. Memory seed
Write down standing preferences as short memories: search before building, be honest about what was not verified, how the project lead likes to be reported to.

## 6. First week, in order
1. Inventory what exists (`asset-inventory-check`).
2. Graybox the map and the core loop (`mechanic-draft-pipeline`): rough drafts first.
3. Stand up the test loop on day one (`build-test-loop`): start and end play, a teleport-and-capture helper, a log grep, a save script, a build script.
4. Art pipeline: concept, image-to-mesh, Blender cleanup, import (`art-pipeline-blender-to-unreal`).
5. Ambient life, audio and the bird's-eye review habit (`ambient-life-system`, `procedural-audio-sfx`, `level-review-method`).
6. QA early and honestly (`qa-and-playtest-method`).

## Habits that paid off
- Write the working note and daily note as you go. After a context reset, resume from those two files, not the transcript.
- Commit after each verified chunk.
- Report in three buckets: fixed, not fixed, what to look for. Say what was only machine-verified.
