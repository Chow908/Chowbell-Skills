---
name: quality-prop-pipeline
description: "[Any engine] Use when making final-quality game prop meshes with an image-to-3D service such as Tripo, starting from approved concept sheets."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Check the asset inventory first, and only make props with no usable existing version.
2. Input: a clean, single-object image from the approved concept sheet, with multiview (front, left, back, right) when the service supports it, plus a spec for scale, parts and materials.
3. If the service is web-only (credits can't be used through an API), the user signs in once in the art workflow's browser, and the generations run there. Track the credits each generation uses.
4. Pilot 2 props first and show them side by side with their concept sheets. Make the rest only after the user OKs those.
5. Cleanup:
   - real-world scale
   - separate moving parts (caps, lids, flaps, dials)
   - LODs
   - UCX collision
   - clean materials (no crumpled-foil noise; believable metal, ceramic, paper and vinyl)
6. Preview from the re-imported FBX and make a contact sheet. A reviewer checks it before the user sees it.
7. Deliver in the engine hand-off format (manifest plus import script). Archive superseded versions and never delete them.

# Lessons
- When baking a clean low-poly from a generated high-poly, keep the low-poly silhouette slightly inside the high-poly outline; faces outside it get ray misses (black streaks in BC). High-pass the baked normal so shape differences between low and high don't show as lumps.
- Never name a helper script after a Python stdlib module (e.g. inspect.py) in a folder you run python from; it breaks numpy imports.

## Lessons
- 2026-10-28: Metallic high-polys bake BLACK with DIFFUSE/COLOR. Route Base Color (or Metallic) into Emission Color, strength 1, and bake EMIT.
- 2026-10-28: When joining several low-polys for one atlas, clear and reset to one material slot each BEFORE the join; after separating by material, identify parts by material name, not by object reference.
- 2026-10-28: Always render the Tripo GLB before planning. meatloaf.glb came back as two round patties on a rectangular tray, not the input image; check this before you spend bake time.
- 2026-10-28: Convex-hull low-polys: after bmesh.ops.convex_hull, delete every face not in h['geom'] (not just interior verts). Otherwise the mesh is non-manifold and DECIMATE won't reduce it, so the LODs come out equal.
- 2026-10-28: Blender's bundled Python has no PIL. Make procedural textures with system python3 and keep Blender scripts numpy-only.
- 2026-10-28: Shared helpers are in art-output/engine-ready/_tools/: contact.py (contact sheet under 300 KB), import_batch.py (manifest-driven UE import that refuses PILOT unless IMPORT_PILOTS) and mkmanifest.py.
