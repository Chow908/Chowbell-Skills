# Level review method

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Level and model review method

## 1. Bird's-eye shot of every area you touched
- `ed_cam.py x y z pitch yaw out.png` with pitch -88 (not -90: gimbal), yaw 90, height 1800-5200 cm depending on the area (farm 3300, compound 2600, playground 1800, marsh 5200). The editor viewport capture includes lighting but not the HUD.
- **Quote the output path** in the shell; an unquoted path with spaces fails with a confusing regex error from the script.
- Make a 2×2 contact sheet with PIL (`Image.new`, `paste`, `resize`) and read one image instead of four.
- Tree canopies hide ground detail from above; also shoot from a low oblique angle (pitch -20..-40) and from the player's eye height in PIE.

## 2. Ground-level shots in PIE
`pie_cap.py x y z pitch yaw out.png [wait]`: teleport, aim, wait for the prompt/subtitle, capture the game viewport (it includes UI). The helper's wait matters: prompts appear ~2 s after aiming. For animated things shoot bursts (slow motion `slomo 0.3-0.5`) and read a sheet of 8-12 frames.

## 3. Numbers over eyes where possible
- Positions over time for movers (crows: two of 23 moved in 54 s: proof of flight and landing).
- Heights for walkers (beach turtles all at z 126 → exposed the box collision).
- `is_playing()` for sound loops; component `is_visible()` (a site far from the player reports hidden: range gating, not a bug).
- A model sweep (`model_sweep.py`, `qa_static.py`): null material slots, default/WorldGrid materials, bad or zero scale, missing meshes, stacked duplicates, out-of-bounds actors. Ignore actors that are hidden in game (marker cubes, blockers).

## 4. Look for these defects
Floating pieces; objects sunk into terrain (a wash pad under the lot surface: raise it); props buried under foliage; pieces facing the wrong way (yaw in the wrong Rotator argument; Blender Y flip); blown-out lights (intensity!); colour that reads white at night (lower the albedo, not just the light); collision that blocks routes or leaves gaps; things beyond the landscape edge; missing or default materials; anything z-fighting.

## 5. Fix order
Placement/orientation → collision → material and light → scale/proportion → detail. Re-shoot the same camera after each fix; keep before/after in `QA/<date>/`.

## 6. Hand-offs
Write what was seen, what was fixed, and what is still weak (with the reason) into the vault note for the area. State what only a human can judge (taste, feel, loudness).

## Concept-match scoring (when you have concept plates)
`slendys-forest-concept-match` documents the 28-camera harness: shoot the engine from locked cameras, sheet beside the concept, score six items, change one thing at a time, revert if worse.
