---
name: unreal-cpp-build-restart-cycle
description: "[Any Unreal 5] Use when C++ in an Unreal project changed and the editor has to be saved, closed, rebuilt and relaunched safely. On 5.9, try Live Coding first and use this full cycle when it fails (see unreal-5-9-editor-agent)."
---

# C++ change, rebuild, relaunch

Example: these calls were checked on Unreal 5.8 while making Slendy's Tendies.

On an editor that has Live Coding, try that first. Use this full cycle when Live Coding is missing or the change does not show up.

## Steps
1. Save every dirty package. Stop Play In Editor. Close modal dialogs.
2. Close the editor. Do not build the game module while that editor is open. Two editors on one project file corrupt it.
3. Build the game target from the project's build script. Read the log. A warning you did not read is still a failure if the next launch crashes.
4. Relaunch the same project. Open the map you were testing. Run the smallest check that proves the C++ change, then the playtest you already use.
5. If the launch fails, do not start a second editor to "try again" on the same project file. Read the log, fix, and repeat from step 1.

