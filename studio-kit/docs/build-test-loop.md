# The build and test loop

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Build / test loop

## One iteration (C++ change), ~6-8 minutes
1. `pie_end.py`, wait until the game world is gone.
2. `quit_ed.py` (refuses unless 0 dirty packages), wait for the process to exit.
3. Build in the background (PowerShell, `-WaitMutex`); read the one-line result; fix compile errors (most are typed-narrowing or typos).
4. Relaunch on the map you need; poll MCP; sleep ~45 s.
5. Run the setup script that places/tunes content (Python, idempotent: deletes its own actors first).
6. `pie_start.py`; wait for a log line that proves the world is up (we grep a startup log line of our own system).
7. Test; `pie_end.py`; `p2_save.py` (saves only project packages and prints anything else dirty); commit in the background.
Batch several C++ changes into one loop. Prefer data in the level (properties on a placed actor, console variables) so tuning needs no rebuild: the rod-grip position became `Fish.AnchorX/Y/Z` cvars once.

## The verification ladder (use the cheapest rung that proves it)
1. **Compile + log**: add a `UE_LOG(LogTemp, Display, TEXT("MECH ..."))` line to every behaviour so a grep proves it ran (we prefix `MECH`).
2. **Numeric probe in PIE**: a tiny Python script that prints state (positions over time, `is_playing`, component visibility, tags). It found the beach turtles all at z 126 (box collision), the crows flying (two moved in 54 s), and 24/24 sound loops playing.
3. **Screenshot**: `capture_image` game viewport (includes UI) or editor viewport; contact sheets with PIL; keep one decisive frame per question (each image costs tokens).
4. **Audio log**: `log LogAudio VeryVerbose`, grep asset names.
5. **Human**: mouse feel, real input, loudness, looks. Always say which claims are only at rung 1-4.

## Helper scripts (scripts/reusable/)
`mcp_py.py` run a .py in the editor · `pie_start.py`/`pie_end.py` · `quit_ed.py` · `p2_save.py` · `pie_cap.py x y z pitch yaw out.png [wait]` teleport + capture · `tp_only.py` · `ed_cam.py` editor camera + capture (also `game` source) · `patch_util.py` CRLF-safe source patch · `model_sweep.py` null/default materials · `qa_static.py` static map audit · `q_snd.py` loop status.

## Packaging (verified Nov 29 2026)
- **Command** (editor closed, ~25-40 min, ~4.3 GB; `Package-Dev.bat` in the project wraps it with a log): `RunUAT.bat BuildCookRun -project=<uproject> -noP4 -platform=Win64 -clientconfig=Development -build -cook -stage -pak -iostore -archive -archivedirectory=<project>\Builds\Dev-<date> -unattended -utf8output`. Never `BuildAndLaunchGame.ps1`.
- **Memory:** the cook plus its shader workers needs ~15+ GB free; Claude Code kills background jobs when the machine is critically low on RAM (twice, at ~73%). Run it from your own terminal with browsers/Discord/Epic Launcher closed, or start Claude Code with `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1`.
- **Compile the game target first** (`Build.bat <Project> Win64 Development`, minutes): editor-only APIs (`GetActorLabel`, anything under `WITH_EDITOR`) compile in the editor target and break the game target. Wrap them or use `GetName()`.
- **Always-cook list** (`Config/DefaultGame.ini`, `DirectoriesToAlwaysCook`): add every folder whose assets code loads by a path string (audio folder, ambient meshes/materials, fishing props) plus `/Engine/BasicShapes` if code loads shapes by path. Check the staged `Manifest_UFSFiles_Win64.txt` for your new folders.
- **Read the cook log**: `scripts/reusable/cook_failed_mats.py <log>` lists materials whose shader compile failed (they render default grey in the game) and `cook_mat_errors.py` prints the reasons. Typical causes: a texture's compression does not match the sampler node (ORM as Masks vs Linear Color), a master material whose parameter nodes have no matching default texture (the cook compiles masters standalone, the editor never shows it), a node with a missing input, a missing Nanite usage flag on a parent (engine materials: turn Nanite off on the mesh instead of editing the engine asset).
- **Smoke test**: `timeout 90 ./<Build>/Windows/<Game>/Binaries/Win64/<Game>.exe "/Game/<Map>?Portal=Dock" -windowed -stdout -FullStdOutLogOutput -nosplash > log.txt`. Grep it for fatal/crash, `Error:`, `missing usage flag`, `will use default material`, `invalid ShaderMap`, then your own init log lines. Launching with `Start-Process` or `cmd start` from a tool call hangs the tool; run it with `timeout` and redirected output instead.
- The result for Slendy's Tendies: cook 6312/6312, 0 errors; smoke run clean; remaining known issues: shader-preload hitches (add a bundled PSO cache) and two unused broken materials.

## Commit hygiene
Commit after each verified chunk with a message that names what was verified; end with the attribution trailers the session asks for. Generated FBX/WAV outputs and `Content/` assets are committed with the scripts that produced them so a rebuild is possible.
