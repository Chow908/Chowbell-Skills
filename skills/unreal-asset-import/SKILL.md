---
name: unreal-asset-import
description: "[Any Unreal 5] Use when importing an art delivery (meshes and textures) into an Unreal project: naming, collision, materials and the checks after import."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Check the delivery is in hand-off format (manifest plus import script). If it isn't, send it back to the art side rather than fixing it by hand.
2. Import with the project's template script:
   - Texture samplers: ORM/Mask=Masks, Normal=Normal, BaseColor sRGB.
   - Nanite off unless decided otherwise.
   - Real-world cm scale.
   - Keep the manifest's destination paths.
3. Before importing, check the asset doesn't already exist in Content, so you don't add a duplicate.
4. After importing, send the art side one lit view and one material view before calling it done.

## Lessons
- 2026-10-28: Use art-output/engine-ready/_tools/import_batch.py with the batch's import_manifest.json. Sources are relative to the batch folder (absolute paths are allowed). Status PILOT is refused unless IMPORT_PILOTS=True, and sockets are checked after import.
- 2026-10-28: A meshes-in-blender export with axis_forward=-Z, axis_up=Y and FBX_SCALE_ALL gives real cm. Older batches such as dish_rack_v2 used FBX_SCALE_UNITS and default axes, so check socket transforms after import.
