---
name: unreal-5-9-editor-agent
description: "[Unreal 5.9] Steps for an AI agent driving an Unreal editor through the tools that editor exposes: Python, play sessions and viewport captures. Use this when that is the editor you have open. The older editor channel is unreal-5-8-editor-agent."
---

# Driving an Unreal editor from an agent

Example: this editor channel was checked on Unreal 5.9.

Use the channel this editor actually exposes. Discover it before you call it. The steps are the same on any recent Unreal editor: read, change, save, play, capture, stop.

## The editor channel
1. List the tools. Read the schema for the one call you need. Then call it.
2. Python runs inside the editor. A script that assumes a different engine version will fail. Read the error and fix the call. Do not retry a blind variation.
3. Viewport captures and play sessions are separate from editing. Stop play before you create assets.

## Play
1. Start play from the map under test.
2. Act, then capture. A capture of the editor window is not a capture of the game.
3. Stop play before the next edit.

## C++
Try the editor's hot reload or live coding first if it has one. If the change does not appear, save, close, build and relaunch. Never build the module while that editor is open.

## From another tool
Meshes from Blender still need the import checks: scale, pivot, collision, materials. A Python spawn does not fix a bad file.

