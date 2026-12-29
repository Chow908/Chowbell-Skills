---
name: asset-inventory-check
description: "[Any engine] Use before any art, mesh, texture, sound or concept is made or remade for a game project, to avoid duplicating assets that already exist."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Keep one asset inventory (a CSV plus a Page) covering every place assets live: the artist's machine, the workstation's engine Content folder, staging and shared storage drives, and any GPU machine. Use one recursive listing per root, saved to a file and processed offline, so it only takes a few remote calls.
2. Columns: asset, category, versions, locations, whether it's in the engine, and the canonical version (labeled as a guess).
3. Before making anything, search the inventory for the item and close synonyms (plate or dish, rag or towel, bell or service bell).
4. Decide reuse, upgrade or new, in that order:
   - Reuse what's already in the engine first.
   - Upgrade a staged version if the engine has none.
   - Make new only when nothing exists.
5. Never delete duplicates. Move them to _archive after the owner approves.
6. Re-run the inventory after each big batch, and flag duplicate clusters (5+ versions of one asset) to the project coordinator.
7. If a copy is refused because a drive is outside the allowed folder, ask the user to copy the files into an allowed folder such as Downloads. Never route around the limit.

## Lessons
- 2026-10-28: For reuse items, write a manifest with reuse:true and existing_content_path instead of rebuilding; import_batch.py only checks they exist. Inventory content paths marked "(guess)" have to be verified in UE.
