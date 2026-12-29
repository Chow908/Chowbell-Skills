---
name: qa-evidence-bundle
description: "[Any engine] Use when QA gives a PASS or FAIL on an engine asset, level or mechanic in a small game team: what evidence each verdict must carry."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. No bundle, no PASS. A bundle (tgz plus SHA256) holds:
   - the post-save .uasset/.umap hashes
   - shots or exports taken after the save, from one fresh play run
   - the raw play log
   - an actor diff
   - a protected-level hash and mtime proving it wasn't touched
2. QA checks the bundle against the checklist written before the build. Enforce image thresholds directly rather than trusting a script's own pass field.
3. Fail only what's in the ticket's scope. Log out-of-scope findings to an out-of-scope backlog file for polish.
4. Allow one re-check per complete fix set. Any further re-check needs a ruling from the project coordinator.
5. Actor changes outside the ticket folder are flagged for the project coordinator to sign off.

# Building the bundle with one script
If the team has a bundle script (for example `run_evidence.py` with a `mechanics.json` that lists each mechanic's required events), the engine owner runs it after the save and the fresh play run:

`python run_evidence.py <MECH_ID> --shots <shots_dir> --log <full_play.log> --content-root <Content> --export LEVEL=before,after [--protected <path>]...`

It hashes the saved assets, diffs actors per level, checks the shots against the image limits, checks the log for the required events, writes `<ID>-<timestamp>.tgz` plus a `.sha256`, and appends out-of-scope findings to the backlog file.

# Log-line rule
The game code itself must write one line per mechanic event, in the form `[t=<seconds>] MECH <Name> <event> key=value ...`. Lines written by a test or probe script don't count as evidence. A required event that is missing from the raw log is a FAIL.

# Lessons
- A metrics script's own pass field can be looser than the team's limit, so re-apply the limit yourself.
- Probe-script log lines once stood in for game behavior. Only accept log lines that the game code writes.
- An export made before the save proves nothing. Order is save, then play, then shots, then export.
- Check the real file mtime of every hashed asset against the run start. A manually entered save time in a manifest is not evidence. Any asset saved after the run voids the run.
- Timing slack for shots is fine only inside the run; it never covers a save that came after the run.
- Regression runs on other levels must come after the same save; ideally the log prints the asset hashes at startup.
