---
name: unreal-5-8-editor-agent
description: "[Any Unreal 5] Steps for an AI agent driving an Unreal editor: discover tools, run Python, test in play, and rebuild C++ safely. Use unreal-5-9-editor-agent when that is the editor you have open."
---

# Driving an Unreal editor from an agent

Example: these calls were checked on Unreal 5.8 while making Slendy's Tendies.

Match the tool channel to the editor you have open. One generation of the editor exposes tools through a plugin. A later generation ships its own. Discover the tools. Do not call a name you have not listed.

## Setup
1. One editor per project file. Two editors on one project corrupt it.
2. Discover tools, read the one you need, then call it. Use the full tool name the editor listed.
3. Run Python with autosave off, then save on purpose. If the editor tools are not attached, use the playbook skill for Python over HTTP.
4. For a C++ change, save, close, build and relaunch. Do not build the module while its editor is open.
5. Read the errata skill after the vendor notes. Where they disagree, re-check on your editor and keep the line that matched.

## Any editor task
1. Idle editor: no play session, no modal, and you know the open map.
2. Stop play before you create or save an asset.
3. One script for the change. Mark the actor and component modified first.
4. Save and confirm the package file's time changed.
5. Prove it in play: start, act, capture, read the log, stop.

## Re-check on your version
- Play-world actors and editor-world actors are different lists.
- Rotator argument order. Use keywords if the API has them.
- Foliage queries on a world-partition map.
- A material compile failure that only shows in the log.
- A data-table import that opens a modal when a column is missing.

