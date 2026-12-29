---
name: interior-lighting
description: Use when lighting, grading or dressing a dim interior in Unreal, or when making game screenshots match concept art.
---
# Dim interiors (Unreal Engine 5)
Numbers are from one dim horror interior lit from C++ with no baking. Treat them as starting points.

## Loop
Concept art first, one picture per playable view. Screenshot each view, put it beside its concept, change one group of things, repeat. Judge light layout first, then brightness, colour, surfaces and props. Blur both pictures to compare light and dark masses, and watch it moving: stills hide shimmer.

| Step | What made the difference |
|---|---|
| Layout | Copy the concept's key light first. Remove lights the art does not have |
| Air | Volumetric height fog: density about 0.02, extinction about 2; higher crushes distance |
| Beams | A spot behind real bar geometry, volumetric scattering 5-8, volumetric shadow on |
| Lamps | Ceiling tube = rect light; hanging lamp = wide spot. Keep emissive shades small |
| Bounce | A few shadowless fill lights with almost no fog scattering |
| Exposure | Manual; local exposure holds a bright window beside a dark wall |
| Grade | Saturation near 0.6, cool shadows, warm highlights, vignette, light grain |
| Surfaces | World-mapped materials; tint generated textures down, they come out pale |

## Close up
Relief at three sizes, roughness that varies everywhere, real-world sizes, albedo between 0.02 and 0.9, and let corners go black instead of filling them.

## Traps and safety
A fixed-strength torch whites out near things: scale it by distance. No flashes faster than three a second, no forced camera turns, offer a no-flicker switch and keep head bob off by default.
