# Our workflows, step by step

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

# Our workflows, step by step

Each workflow lists the skills (in `playbook/skills/`) and scripts (in `playbook/scripts/`) that carry it.

## 1. Concept art to a final prop
1. **Check what exists** (`asset-inventory-check`). Only make what has no usable version.
2. **Paint concepts locally.** Qwen Image 2.1 in ComfyUI on our own hardware gives free, fast iteration (`local-ai-art-tools`).
3. **Pick favourites.** One project used love and pass buttons on the gallery; loved images were repainted at full quality and varied.
4. **Image to mesh.** Hunyuan3D turns a clean single-object image into a mesh.
5. **Clean in Blender** (`blender-asset-pipeline`, `scripts/blender_lib.py`): real-world scale, pivot at the base, separate moving parts, LODs, simple collision, clean materials.
6. **Import to Unreal** (`unreal-asset-import`, `art-pipeline-blender-to-unreal`): scale and collision checks, flat-colour material instances.
7. **Sweep** for null materials and floating props (`scripts/model_sweep.py`, `scripts/floater_scan.py`).
See also `quality-prop-pipeline`.

## 2. Engine work loop (every task)
1. Read the notes and look at what exists.
2. Load the matching skill.
3. Edit through the editor's MCP or editor Python (`unreal-live-edit-via-mcp`, `unreal-editor-python-over-http`, `scripts/mcp_py.py`).
4. Test in play-in-editor and capture evidence (`unreal-pie-test-recipes`).
5. Save only what you touched. Check nothing else is dirty.
6. Write the journal line, and the lesson back into the skill (`skill-improvement`).

## 3. C++ build and restart cycle
Stop play, check nothing is dirty, quit the editor gracefully, build, relaunch with the map as an argument, poll MCP until it answers, wait for the level to load, run the setup script. See `unreal-cpp-build-restart-cycle` and `build-test-loop`.

## 4. Level design loop
Bird's-eye review first, then lighting, landmarks, paths, terrain, corridors, ground, atmosphere. One change at a time, a measured score, revert if worse (`level-review-method`, `ambient-life-system`).

## 5. QA loop
Run an automated play-in-editor sweep (`unreal-pie-qa-harness`): touch every prop, drive minigames, capture frames, diff logs. Write the report as fixed, not fixed, what to look for, with an evidence bundle (`qa-evidence-bundle`, `qa-and-playtest-method`). Playtest notes follow `playtest-feedback-loop`.

## 6. Sound loop
Generate procedural effects in plain Python (`scripts/make_sfx_today.py`), QC them for peaks, silence and length (`audio-qc`, `scripts/sfx_qc.py`), import, place, then verify in the log (`procedural-audio-sfx`).

## 7. Trailer and teaser loop
Plan shots, build in Sequencer with cine cameras, light for camera, render with Movie Render Queue, edit and sound (`unreal-teaser-shot-pipeline`, `unreal-trailer-cinematics`).

## 8. The dream loop (concept brainstorming that never stops)
1. A runner on a local machine paints quick Turbo drafts and full-quality finals, one at a time.
2. New images appear on the concept site automatically.
3. The project lead presses love or pass.
4. Loved images are promoted, varied, and used to steer new prompts. Passed ideas are never repeated.
5. A STOP file, a disk-space floor and an image cap end the loop safely.

## 9. Paper prototypes on the web
Before engine work, we turn mechanics into small playable web demos (a push-your-luck road, a turn-based battle, a front-line defence, a town planner, a real-time dungeon). They are tested headlessly with random play. They make the rules concrete cheaply and let us feel them before building them in Unreal.

## 10. Notes to website to the internet
1. The vault holds the truth (`memory-system.md`). Only notes marked `public: true` are published.
2. A small standard-library builder turns them into a static site.
3. A small web server publishes it.
4. Share-ready: `llms.txt`, `llms-full.txt` and a JSON index so another AI can read the playbook.
