# QA and playtest method

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# QA and playtest method

## Layers (cheap to expensive)
1. **Static audit** of the map (`qa_static.py`): odd scale, out of bounds, null materials, stacked duplicates, PlayerStarts, interactables. Compare against the last run.
2. **Log scan**: grep the session log for `Error`, `Accessed None`, `Failed to load`, `Missing`, `ensure`, `Fatal` and for warning *types* (normalise numbers with sed, `sort | uniq -c`). Today's clean sessions had only plugin noise; the useful finds were a Fab foliage material that fails to compile and two missing Niagara package references.
3. **Map check** (`MapCheck` line in the log): errors/warnings.
4. **Interaction sweep**: for each talkable/inspectable tag, teleport, aim, read the focus verb, press the interact key, capture. The harness approach spot can fall into landscape holes: confirm manually before calling something broken.
5. **Beat-by-beat** with the game's dev hooks (`DevDiner <cmd>`, `Pt.*`): force state (offer made, noise walk done), then exercise the next beat. Gated beats should refuse correctly ("Not yet. Diner first.").
6. **Route tests**: straight-line `WalkTo` only proves a straight line (it ran into the lake); use real routes (road, ferry) instead. Ferry check: turn on playtest mode, force the gate beat, press the interact key at the boat, read the log line and the new pawn position.
7. **Packaged build** and a human run (mouse feel, audio, performance, load time).

## Playtest mode
A single console flag (`play.Playtest 1`) switches the game to the one-day scope: objectives on the clipboard for every step, talk restrictions, the ferry, opt-in data consent. Turning it on mid-PIE raises the consent popup (it blocks input): answer it or write `Saved/Playtest/consent.txt` ("no") first.

## Is it playable for a stranger?
Check at each step: is the next goal on the clipboard? Is the interact prompt visible and unambiguous? Can the player get stuck (locked door with no hint, a quest item they cannot find)? Is there an optional branch (an Easter egg) that could confuse the main path? (Example: a perch quest from the same NPC who hands over the part; it only triggers on the second talk, after the part was given.) Is there guidance when it is dark or foggy? Are there save checkpoints?

## Honest reporting
Findings table with ID, severity, area, finding, evidence, status. Separate "verified in PIE" from "needs a human". Never claim real-input behaviour from an autopilot or injected key. Call out what was skipped (a test command that did not exist, a blocked cleanup).

## Lock-in checklist (before a build the user will QA)
- [ ] Nothing dirty; level saved; committed.
- [ ] Static audit and model sweep: no null materials on visible props; stray default-material props fixed.
- [ ] Log scan clean for the exercised content; map check 0/0.
- [ ] Every new feature has: a placement script, a log line, a sound, an inspect/hint if the player must act, a note in the vault.
- [ ] Interaction sweep + the gated beats + route/ferry tested.
- [ ] Packaged build starts, loads the main map in under a minute, no missing-asset warnings.
- [ ] Report: fixed / not fixed / what to look for, with the not-human-verified list.
