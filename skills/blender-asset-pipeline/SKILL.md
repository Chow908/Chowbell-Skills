---
name: blender-asset-pipeline
description: "[Any engine] Use when an AI agent makes, cleans up or fixes a game asset itself in Blender (props, rocks, trees, cards, simple set pieces, skeletal LODs): house rules, reusable scripts, the Blender MCP bridge, and the import check into Unreal."
---

# Making a game asset in Blender

Example: this method was used on Slendy's Tendies.

## Before making anything
1. Search the asset inventory for the item and close names. Reuse or upgrade before making a new mesh.
2. Agree the real-world size, the pivot, and the name with the person who will import it.

## House rules
- Real-world scale, with the unit your Unreal project uses (centimetres on a typical project).
- Pivot at the base for a prop that sits on the ground. A held prop pivots at the grip.
- Names that say what the mesh is. Keep LODs and collision with the mesh, not in a side folder nobody opens.
- One material slot per surface that needs its own texture. Do not invent a material the project does not use.

## Acceptance check
1. Scale and pivot match the agreed numbers. Measure, do not eyeball.
2. Normals, UVs and collision are present. A mesh that falls through the floor is not done.
3. Import into a test map in the person's Unreal project and look at it under the project's lighting.
4. If it fails, send it back with the failed check named. Do not hide the failure in the engine.

