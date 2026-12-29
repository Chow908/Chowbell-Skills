# Unreal editor, Python and MCP checks

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Unreal editor, Python and MCP gotchas (all verified on UE 5.8.3 + VibeUE)

## Talking to the editor
- **MCP tools detach after an editor restart.** Plain HTTP works regardless: `POST http://<your-editor-host>:<port>/mcp` with `initialize`, then `tools/call` `execute_python_code` / `capture_image`. Template: `scripts/reusable/mcp_py.py` (runs a .py file in the editor), `ed_cam.py` (move the editor camera, capture), `pie_cap.py` (teleport the PIE pawn, capture), `tp_only.py`.
- Wait for MCP after launch: poll the initialize POST for HTTP 200, then sleep ~45 s so the level finishes loading.
- **Python runs on the game thread.** Never `time.sleep` inside a script that must let PIE tick; sleep in the shell between calls instead.
- Right after ending PIE, `get_all_level_actors()` returns nothing for a few seconds; wait until `get_game_world()` is `None` (and re-issue `editor_request_end_play` if it is not). Never edit level actors while PIE runs: you edit the PIE copy.
- Asset-registry listing (`list_assets`) can return nothing while PIE runs; search the disk (`ls`/`find` on `Content/`) or list when PIE is off.
- `save_packages(dirty, False)` after batch edits; check `get_dirty_*_packages()` is empty before `QUIT_EDITOR`. Actor swaps and tag edits do not always mark the actor dirty: call `actor.modify()` first.
- Quit gracefully: `unreal.SystemLibrary.execute_console_command(world, "QUIT_EDITOR")` only when nothing is dirty. Never kill the process (loses work, leaves a bad lock).

## Python API quirks
- **`unreal.Rotator(roll, pitch, yaw)`**: yaw is the THIRD argument. Passing `(0, yaw, 0)` tilts the actor on its side (the pump island and wash pad stood up, a shed turned upside down). Always `R(0, 0, yaw)`.
- Trace results: `HitResult.to_tuple()` → `[0]` blocking, `[4]` location, `[5]` impact point, `[8]` physical material, `[9]` actor. `get_editor_property('blocking_hit')` does not exist. Use `line_trace_multi` and filter by actor class to hit only the landscape.
- The landscape has holes (roads, pits): a trace can miss it and fall to hidden collision slabs. Check pawn teleports with a trace first or the pawn drops into the void.
- `Vector` has `.length()` not `.size()`. Enum names lose the leading E (`EAmbientKind` → `unreal.AmbientKind`, values `MARSH_RIPPLES`).
- Setting actor tags: `actor.tags = [unreal.Name("Inspect:...")]` replaces the list; rebuild it from the existing tags.
- `unreal.Color` is 0-255 ints; `LinearColor` is float. Light intensity numbers: a point light at 1800 blew a whole shed out at night; 15-45 reads as a porch lamp.

## Console, PIE and logging
- PIE start/stop: `LevelEditorSubsystem.editor_request_begin_play / end_play`. Unfocused editors throttle PIE to ~3 fps: `PerformanceService.set_background_throttling(False)` before, `(True)` after.
- Slow motion for short animations: `slomo 0.3` then capture a burst.
- **Verify one-shot audio via the log**: `log LogAudio VeryVerbose`, then grep the log for your asset names. Loops: `AmbientSound.audio_component.is_playing()`.
- Real input: `InputService.inject_key("E","hold",0.25)` works for some verbs but not all (a "tap" interaction ignored it); a project dev hook like `DevPressE` is more reliable. Mouse axes cannot be injected.
- Overlay prompts and subtitles only appear in `capture_image(source="game")`, not in `HighResShot`.

## Collision (this one bites everyone)
- **FBX import auto-generates a simple BOX collision.** A sloped beach got a flat box top; walkers and traces stood on an invisible plateau and a wash pad had a 2 m tall box over it. For anything non-box (ramps, pads, open frames, props you walk under): `StaticMeshEditorSubsystem.remove_collisions(mesh)` and `body_setup.collision_trace_flag = CTF_USE_COMPLEX_AS_SIMPLE`.
- Components built at runtime: set `NoCollision` explicitly and `SetCanEverAffectNavigation(false)`.

## Materials and meshes
- **Flat-colour material pattern**: one lit material with a `Color` vector parameter (`M_AmbientSolid`), then a Material Instance per colour, set per slot at import (`import_materials=False`, `static_mesh.set_material(i, mi)`). Fast, consistent, no textures. Same trick for additive glow (`M_AmbientGlow`) and translucent smoke.
- Materials used on `UInstancedStaticMeshComponent` need `used_with_instanced_static_meshes = True` (else "Default Material will be used in game"). Set it and recompile.
- Imported packs sometimes have **null material slots**; sweep for them (`scripts/reusable/model_sweep.py`, `qa_static.py`).
- Blender **Y flips on FBX import**: anything modelled toward +Y lands at -Y. Author asymmetric parts toward -Y, or check `Bounds.Origin.Y` in code and mirror at runtime (the crow wing and turtle flipper code does this).
- Static mesh bounds: `get_bounds()` gives origin + box extent in the mesh's own cm; use it to verify import scale and pivot (`min.z` = 0 for floor-pivot props).

## C++ build cycle (no Live Coding tool here)
1. Stop PIE; dirty check; `QUIT_EDITOR`; wait for the process to exit.
2. `Build.bat <Project>Editor Win64 Development -Project=... -WaitMutex -NoHotReloadFromIDE`; look for `Result: Succeeded`.
3. Relaunch with the map path as an argument; poll MCP; sleep; run your setup script.
- Source files are CRLF: patch with `scripts/reusable/patch_util.py` (`sub(file, old, new)`, exact match, CRLF-tolerant, asserts one match). Write long patch scripts to a file (a shell heredoc with quotes/braces can break).
- Never append `// comment` after a statement that has `}` later on the same line (comments out the brace). Avoid `if (true) return;`.
- UE5 doubles: `FVector` components are `double`; brace-initialising a struct `float` field needs `static_cast<float>`.
- Do not hold `TStrongObjectPtr` in function-static storage (outlives the object system); use `TWeakObjectPtr` or a `UPROPERTY` on an actor.
- Nested private structs returned from members need the qualified name in the .cpp (`APlayAmbientSite::FTurtle APlayAmbientSite::MakeTurtle(...)`).
- A level-placed `AActor` subclass with `EditAnywhere` properties is the best way to ship tunable content: place with Python, tune in the level, no rebuild.

## Shell, git and shared storage
- Paths with spaces: quote every variable (`"$Q/farm.png"`); an unquoted variable silently splits into extra arguments.
- Windows `/tmp` differs between bash and Python; write scratch files to a known folder.
- `git -c safe.directory=*` is needed on shared storage repo (ownership warning). The shared storage makes `git add/commit` take minutes: run in the background.
- `rm -rf` on odd paths is blocked by a safety check; leave the stray folder and tell the user.
- A recursive `find`/`grep` over `Content/` on shared storage times out: use targeted `ls` or Glob.
