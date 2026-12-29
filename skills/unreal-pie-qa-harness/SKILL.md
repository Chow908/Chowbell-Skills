---
name: unreal-pie-qa-harness
description: "[Any Unreal 5] Use when running an automated QA or playtest sweep of an Unreal game in Play-In-Editor: interact with every prop, drive minigames and dialogue through dev hooks, capture evidence frames, diff logs, and write a QA report."
---

# Play In Editor sweep

Example: this method was used on Slendy's Tendies.

## Tools
Use the project's own playtest scripts and dev hooks. If a hook does not exist, do not invent a console command. Ask for the hook, or drive the control the player would use.

## Driving the game
1. Start from a known map and a known save, or from a fresh start the team agreed.
2. Walk the interactions the change can break: props, conversations, jobs, minigames, and the fail states.
3. Capture a frame at each step that a person would look at. Save the log for the same span of time.
4. Diff the log against a passing run. A new error line is a failure even if the frame looks fine.

## Report
Write pass or fail per check, with the frame and the log lines. A pass without evidence is not a pass.

