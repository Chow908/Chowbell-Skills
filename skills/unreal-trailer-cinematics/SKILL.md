---
name: unreal-trailer-cinematics
description: "[Any Unreal 5] Use when planning, directing, shooting, rendering or reviewing a game trailer, teaser or in-engine cinematic in Unreal Engine 5 (Sequencer, Cine Cameras, lighting for camera, Movie Render Queue, edit and sound)."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Unreal trailer and cinematic craft

## 1. Plan before touching the engine
1. Write a one-line goal: what the viewer should feel and the one story beat they should remember.
2. Build a mood arc: calm establish, then curiosity, rising unease, a reveal or sting, and the title card. Horror rule: show less, hold longer, cut on sound.
3. Write a shot list. For each shot give the ID, length (most shots 1.5-4 s; reveals can hold 4-6 s), subject, lens (mm), camera move, focus target, lighting mood, story purpose and audio cue.
4. Check every asset in the plan exists, is textured and is approved. Flag any missing animation or mesh now; never discover it at render time. If a beat needs an animation you don't have, re-stage it (first person, off-screen action, a silhouette, cutaways to hands or props).
5. Get the owner's approval on the shot plan and on one frame grab per shot before the full render.

## 2. Camera language (Cine Camera Actor)
- Use 2.39:1 framing via the filmback or a letterbox crop, and keep it consistent across every shot.
- Lenses: 18-24 mm for establishing and claustrophobic interiors; 35 mm for natural coverage; 50-85 mm for faces, props and stalker point-of-view; 100 mm or more for compressed, voyeuristic long-lens shots.
- Aperture f/1.8-2.8 for shallow-focus detail shots, and f/4-8 for wide shots. Set the focus distance or tracking focus on the subject, and rack focus to reveal.
- Moves: slow push-ins (dread), slow lateral dolly (reveal past foreground), gentle handheld noise (Camera Shake asset, low amplitude) for first person, locked-off frames for 'something is wrong' beats. Avoid fast orbits and drone sweeps in horror.
- Use eased keys (auto or cubic tangents) and no linear starts or stops. Check for judder: keep a constant frame rate (24 fps), and avoid camera speeds that strobe with foliage or repeating patterns.
- Put foreground elements in the frame (doorframes, shelves, window muntins) for depth and voyeurism.
- Continuity: respect the 180-degree line, and match eyelines between a watcher and the watched. A reveal must be spatially linked (show the window, then who is behind it).

## 3. Sequencer workflow
1. Use one Master Level Sequence with Shot tracks (one subsequence per shot) so shots can be re-timed and reordered.
2. Use a Camera Cuts track in the master. Name the shots S01, S02, and so on to match the plan.
3. Animate characters in Sequencer with Animation tracks on skeletal meshes, or Control Rig for small fixes. Spawnables keep temp props out of the level.
4. Make render-only tweaks (hidden walls, extra lights) as spawnables or visibility tracks inside the sequence, never by editing the saved level.
5. Add event or audio tracks for timing reference, and lock the edit length before the final render.

## 4. Lighting for camera
- Light each shot for the lens: a key, a rim or backlight to separate silhouettes, and negative space. Motivate every light (neon, a window, a fluorescent tube, the moon).
- Grade consistently: pick a target exposure per scene and lock it (manual exposure in a Post Process Volume or camera settings; no auto-exposure drift). Check the cut sequence side by side for brightness jumps.
- Horror palette: crushed but not clipped blacks, one warm practical colour against cool ambient light, and sickly accents. Avoid flat, evenly lit interiors.
- Avoid clipped whites on faces (check the histogram or a false-colour view). Keep bloom subtle; emissive colour should stay saturated, not bleed white.
- Use Lumen (or path tracing for hero shots), volumetric fog with light shafts for depth, and Virtual Shadow Maps for crisp shadows.

## 5. Movie Render Queue
1. Output a 1920x1080 (or 4K) PNG or EXR sequence at 24 fps, then encode separately.
2. Anti-aliasing: Spatial Sample Count 1, Temporal Sample Count 8-16 for motion blur quality; turn on Override Anti-Aliasing and use warm-up frames (32+) so Lumen, foliage and particles settle.
3. Use console variables: r.MotionBlurQuality 4, r.DepthOfFieldQuality 4, r.ScreenPercentage 100-150, high Lumen quality, and r.Tonemapper.Sharpen 0.5 if needed.
4. Use game-overrides settings (cinematic scalability, no texture streaming pop) and turn on high-resolution texture loading.
5. Render one test shot first, then the full sequence. Don't use a viewport capture or scene capture for finals unless it's agreed as a preview.

## 6. Edit and sound
- Open on an audio hook (a single note, a breath, a room tone) over black or a card. Cards: 'All in-engine footage', then the teaser title.
- Cut on action or on sound. Accelerate the pacing toward the sting, then use 0.3-1 s of near-silence before the scare, then the hit.
- Layer the sound: room tone and ambience, a music bed, diegetic SFX synced to picture, a riser and an impact. Keep peaks around -6 to -1 dBFS and loudness around -16 to -14 LUFS for the web.
- Check every SFX solo and in the mix for static, hiss, clicks or crackle (listen, and check the high-band level and peaks).
- End on the title card matching the project's established style, held 2-3 s.

## 7. Self-review checklist (before handing off a cut)
- Every planned story beat is visible and readable without explanation.
- There are no placeholders, untextured or white meshes, floating objects, clipping or AI-looking assets.
- Exposure and grade are consistent across cuts, with no blown faces and no milky blacks.
- Camera moves are smooth, with no judder, pops or wrong-axis cuts.
- Hero props match their approved reference from the same angle.
- The audio is clean, and the scare lands.
- Framing and the title card match the spec.
- Write a confidence note listing anything you're unsure about, with timestamps.
