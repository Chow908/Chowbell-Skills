# Art pipeline: Blender to Unreal

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Blender → Unreal art pipeline (script-built kits)

## Why scripts, not hand modelling
A script-built kit is reproducible, reviewable (a contact sheet per run), easy to tweak ("make the slide longer") and cheap to ship in one afternoon. Style: chunky, readable silhouettes, flat-colour material slots; that matches a low-light horror look and survives distance. Use real textures only for hero props.

## Conventions (Blender 4.0, headless)
- Author in **metres**, Z up, +X forward, pivot at floor centre (or the real hinge). Export x100 so Unreal gets cm (`blender_lib.export_fbx`).
- Name slots `M_<Thing>_<Part>`; the import script maps each slot to a Material Instance by index.
- **Y flips on import** (Blender +Y becomes Unreal -Y). Model sided parts toward -Y or mirror at runtime from `Bounds.Origin.Y`.
- Build with bmesh primitives from a small `Part` class: `box`, `beam(a, b, w, h)` (oriented box), `cone/pipe` (cylinder between two points), `ell` (ellipsoid), `slab` (quad extruded), `poly`. Call `bmesh.ops.recalc_face_normals` once at the end; keep shells closed (an open surface can flip). Chutes/ramps: build from beams, not open quads.
- Run: `blender.exe --background --factory-startup -noaudio --python-exit-code 1 --python build_x.py -- "<absolute out dir>"`. **Pass absolute output paths** (a relative path landed in `C:\out`).
- Preview: `preview_fbx.py` imports each FBX into a clean scene and renders two Workbench views; stitch a sheet with PIL. Always look before importing.

## Import + wiring (Python in the editor, idempotent)
- `AssetImportTask` with `import_materials=False`, `combine_meshes=True`, `replace_existing=True`; then `mesh.set_material(i, MI)` and `save_loaded_asset`.
- **Fix collision right after import** (FBX gives a box): `remove_collisions` + `CTF_USE_COMPLEX_AS_SIMPLE` for anything you walk on, under or through (see [[Game-Dev-Playbook/lessons/unreal-editor-and-mcp-gotchas]]).
- Place actors by script with ground snapped by a landscape-only trace; label with a prefix (`farm_`, `warden_`, `amb_`) so a re-run can delete and rebuild them; put them in an outliner folder.
- Gameplay hooks with no code: tags. This project's `Inspect:<line>` tag gives an Inspect verb with an authored line; `InspectSfx:<asset path>` adds a sound.

## Checklist per kit
1. Inventory first (`asset-inventory-check`): reuse, upgrade, then make.
2. Build, preview sheet, fix proportions.
3. Import, materials, collision, place, **bird's-eye + ground-level shots**, fix.
4. Sweep for null/default materials; confirm bounds and `min.z`.
5. Sound (see `procedural-audio-sfx`), then log the kit in the project vault with the script names.

## Kits built (scripts in scripts/reusable/)
`build_park_props.py` playground slide/swing/see-saw, duck blind, A-frame tent · `build_wildlife.py` crow (body + mirrored wing), turtle (body + flippers), marsh log, sand wedge · `build_farm.py` corn/tomato/cabbage rows, pumpkin patch, raised bed, scarecrow, trellis · `build_warden.py` shed with locked door, fuel cage, jon boat on trailer, gas pump, workbench, boat-wash pad · `build_fish.py` spinning-reel rod + crank + perch (the hand-grip target came from a reference photo).
