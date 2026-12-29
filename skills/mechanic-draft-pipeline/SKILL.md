---
name: mechanic-draft-pipeline
description: "[Any engine] Use when planning and building game mechanics (interactions, tasks, puzzles, scripted scenes) as rough drafts before polish."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Plan first. Each mechanic gets a short spec (rules, player loop, inputs, fail and catch states, the values it needs) and a QA checklist before any building starts. The user approves concepts in one batch.
2. Narrative decides story details from canon (amounts, items, codes, text) rather than asking the user. Only the user's own picks override those calls.
3. Build the rough draft in a sandbox level, unless the mechanic belongs in the main level. Simple animation only (spins, tweens, slides, fades, simple moves). Montages, IK, AnimBP and character animation wait for polish.
4. Values and text come from DataTables, never hardcoded.
5. Each mechanic gets one QA pass plus one re-check. QA fails only what's in the ticket's scope. Anything else goes to an out-of-scope backlog for polish.
6. Evidence comes from one fresh play run: save, then export, then capture, in that order. Never reuse frames from earlier runs.
7. After the mechanics pass, wire sounds onto items using the sound-to-item map, skipping anything the user rejected.
8. Then the polish pass: animation, the out-of-scope backlog, and asset quality.
