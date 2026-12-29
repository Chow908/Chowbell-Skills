---
name: unreal-editor-clean-state
description: "[Any Unreal 5] Use before loading a map, closing the editor, or starting a task in a shared Unreal project: no PIE, no dirty packages, no modal dialogs, one editor per project."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. List dirty packages and save only the ones in your task's scope. Choose Don't Save for anything else, and note it in the handoff.
2. Never touch protected levels unless assigned.
3. Before any save, back up the .uasset/.umap with a timestamp.
4. If switching levels inside the editor is unstable (crashes or world-memory-leak hangs), relaunch the editor straight into the target level: `UnrealEditor.exe <project>.uproject /Game/<path>/<Level>`.
5. After loading, confirm the level reloaded clean.
