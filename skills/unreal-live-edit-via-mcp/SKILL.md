---
name: unreal-live-edit-via-mcp
description: "[Any Unreal 5] Use when editing an open Unreal editor live through Epic's Unreal MCP with the VibeUE plugin: foliage and instanced-mesh edits, floater checks, snapping to landscape, traces, lighting tweaks, targeted saves."
---

# Live edits in an open Unreal editor

Example: these calls were checked on Unreal 5.8 while making Slendy's Tendies.

The steps below are for any Unreal editor you can script. The tool names depend on the plugins that editor has loaded. Discover the tool, then call it. Do not invent a tool name.

## Before you edit
1. One editor on the project. No play session running. No modal dialog.
2. Know which map is open.

## Session
1. Make the edit in one script. Mark the actor and the component as modified before you change them.
2. Save dirty packages and check that the file time changed.
3. Prove the edit in a play session: start play, look, capture a frame, stop play.

## Placement
- Snap to the landscape or the floor the player stands on. A prop in the air is not placed.
- After a terrain edit, instances that were sitting on the old surface need to be placed again. The terrain edit does not move them.
- Trace before you spawn, so you do not stack a second copy inside the first.

