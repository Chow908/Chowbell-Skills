# Team process for a multi-agent game team

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Team Process v2 (from Oct 27)
1. **Approvals:** the coordinator sends the project lead ONE batched approval card per day. Nothing goes to QA without the project lead's own words.
2. **Task format (one line):** `path :: section :: "the project lead's quote" :: done-when`.
3. **Renders:** a 720p rough approval comes before any final-quality render.
4. **Props list:** every shot or level plan includes a props-needed list sent to the art side before the build starts.
5. **Re-checks:** one QA re-check per *complete* fix set, never per single fix.
6. **Asset readiness:** check before planning: rigged? clips? textures? scale in cm? collision?
7. **Teaser 3+:** starts from the MRQ preset + Level Sequence template (no SceneCapture). Temporal 8–16, 32 warm-up frames, locked exposure.
8. **SFX/music:** use the model defaults (8 steps, cfg 1) unless a 5-clip pilot passes tools/audio_qc.py. Every clip goes through audio_qc before shared storage. One model per queue.
9. **Editor clean state:** follow skills-draft/ue-editor-clean-state.md before every load_map or close.
10. **Evidence:** QA verdicts carry the qa_evidence_bundle.sh output.
11. **Offline:** if the workstation is offline, write to a sync folder and sync later. Don't re-ask.

## Concept first (the project lead, Oct 27 11:59 AM)
Before building any new mechanic, level area, prop set, UI, or cinematic, the owner makes a quick concept: 2–4 key frames or a flow sketch, plus a short note. It goes on the project lead's daily batched card, and building starts only after it's approved. It isn't needed for bug fixes or for tweaks to something already approved.

## Evidence bundle checklist (QA, Oct 31)
Every QA bundle must include:
- Live SHA256 (+ mtime) of each asset, read on the workstation at bundle time.
- Order: save, then PIE run, then shots, then export. Nothing saved after the run.
- Post-save export of the map under test (e.g. L_Diner itself).
- Raw full PIE log (not excerpted); only game-written MECH lines count.
- workstation_mtime sidecar (file date + SHA per asset).
- Actor diff against the last passed export.
- No out-of-folder changes.

## Amendment 2026-10-31 1:00 PM CT (coordinator rulings)
1. Evidence order: level save BEFORE run start; shots taken between run start and run end; actor export AFTER both run end and the last shot. Save-after-run remains a strict fail. Checked by tools/qa/run_evidence.py (run start = log `Log file open` line or `--run-start`).
2. Every test run starts from a test save with CatchCount=0, logged in its MECH start line. Catch-threshold tests set the needed count (e.g. CatchCount=2 for the 3rd catch) and log it. Test saves only; no game code change. Start-line format to confirm with the engine owner.

### Amendment 2026-10-31 (the project lead's ruling, 1:55 PM CT): UNLIT QA evidence shots (lighting off) skip the near-black and clipping limits; metrics are recorded as advisory only and each unlit shot needs a manual "subject clearly visible" check by QA. Lit shots and teaser captures keep: clipped (all RGB >= 250) <= 3.8%, near-black <= 20% (+ strict count report). Mark unlit: run_evidence.py --unlit (whole bundle) or shot filename stem ending in _unlit.
