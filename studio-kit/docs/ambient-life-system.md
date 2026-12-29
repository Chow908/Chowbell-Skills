# Ambient life system

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Ambient life: keep the world feeling alive, cheaply

Source: `code-templates/PlayAmbientLife.h.txt` + `.cpp.txt` (rename to `.h/.cpp` and change the module API macro and the asset paths). Placement/materials/audio scripts: `ambient_place.py`, `ambient_mats.py`, `sound_place.py`.

## Design
- **One actor class, `APlayAmbientSite`, with an enum `Kind`.** Placed in the level by script, tunable in the details panel (Count, Extent, Speed, Size, Color, ActiveRange, Aux). Tuning never needs a rebuild.
- Each kind builds its own components in `BeginPlay` and **only ticks when the camera is within `ActiveRange`** (smoke always, so it shows from afar). Out of range: hide the whole root and return from Tick.
- Kinds: `Dust` (drifting dim motes), `Firefly` (wandering, blinking glow motes), `Mosquito` (dark specks orbiting a point: a lit lamp), `Smoke` (rising, widening column of soft puffs), `MarshRipples` (random expanding rings on water), `Crows` (perch on the tallest trees found at runtime; now and then one flies a loop and lands elsewhere), `LogTurtles` (turtles on a log dive when you come near, return later), `BeachTurtles` (adults crawl nest↔water, hatchlings stream to the sea, tracing the slope), `Creaks` (a creak every 9-26 s).
- **Motes** are one `UInstancedStaticMeshComponent` of a sphere; each tick builds a `TArray<FTransform>` and `BatchUpdateInstancesTransforms`. 70-90 instances per site costs nothing. Size is the sphere scale in cm; colour is an HDR emissive value on an additive material. Fireflies: blink by scaling `pow(sin, 5)`.
- **Creatures** are small trees of static mesh components (body + wings/flippers), root set to absolute transform so you move/rotate one point. Flap/stride from sine of time; flight path = circle around a random heading blended toward a landing perch, banking from the path tangent; wings fold by yawing 90° and open over ~0.3 s.
- Wing/flipper mirroring: check the mesh's bounds sign (Blender's Y flip) instead of trusting the authoring side.
- Ground contact: a line trace every ~0.15 s per walker, `FInterpTo` the Z. This is what exposed the box-collision bug.

## Adding a behaviour
1. Add an enum value and an `Init<Kind>` / `Tick<Kind>` pair; hook them in `BeginPlay` and `Tick`'s switch.
2. Put new meshes through `build_wildlife.py`-style Blender scripts; materials through `ambient_mats.py`.
3. Add a placement block in `ambient_place.py` (idempotent: delete `amb_*` first).
4. Add sounds (`procedural-audio-sfx`) and a `PlayAt` call.
5. Test: log a line at init (`Ambient crows <site>: N perches`), numeric probe (positions over time), a ground-level shot, then the audio-log check.

## Performance rules
Hide when out of range; instance motes; no per-frame spawns; cap rings (pool of 10); trace sparingly; do not tick sites on timers that fire every frame. Check frame time with a site cluster in view (`stat unit`).

## Placement lessons
- Find tree actors by mesh name (`Tree|Maple|Aspen|Oak|Birch|Snag...`); some forest content is foliage instances (not actors) so a crow site can find zero perches: log it and move the site.
- Choose real shorelines by tracing the landscape only; the visible "lake road" slab was invisible collision over open water. A map's water plane may sit far below land: build a sand wedge and raise it to the cliff edge.
- Props under dense reeds are invisible: raise logs or scale up, or clear foliage.
- Smoke needs size and count together (170 puffs at 170 cm) before it reads against a night sky.
