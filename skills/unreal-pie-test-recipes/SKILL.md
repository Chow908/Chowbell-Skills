---
name: unreal-pie-test-recipes
description: "[Any Unreal 5] Use when play-testing a change in the Unreal editor's Play-In-Editor yourself: starting PIE, aiming and interacting, capturing frames, slow motion, reading logs, test hooks."
---

# Play-testing one change

Example: this method was used on Slendy's Tendies.

## Steps
1. Save, and know which map is open. Stop any play session already running.
2. Start Play In Editor from that map, at the start the change cares about.
3. Aim and interact the way a player would. Use a dev hook only when the player path cannot reach the change in this pass, and say that you did.
4. Capture a frame of the result. Read the output log for the same moment.
5. Slow the game down only when the event is too fast to see. Put the speed back before you call it done.
6. Stop play before you edit assets or code.

