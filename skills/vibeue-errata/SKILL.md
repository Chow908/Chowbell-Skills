---
name: vibeue-errata
description: "[Any Unreal 5] Read after an editor skill when a vendor note disagrees with what the editor actually did. Re-check foliage, play sessions, landscape, materials, FBX import, data tables and ini on the editor you have open. Where it differs from a vendor skill, this one wins until you re-check it."
---

# Corrections to vendor editor skills

Example: these calls were checked on Unreal 5.8 while making Slendy's Tendies.

Where this note disagrees with a vendor skill, this note wins, until you re-check it on your editor and write a new line.

## How to use it
1. Read the editor skill, then read the correction for that call before you run it.
2. Re-check anything marked as a version trap on the editor you have open. Do not copy a correction onto a different engine version without that check.
3. If your check disagrees, replace the line and say which editor you used.

## Traps to re-check
- Play-world actors and editor-world actors are different lists.
- Foliage queries on a World Partition map can return empty from the actor that looks like it owns the instances. Use the foliage query the editor skill names, then confirm with a count.
- A material that fails to compile can render as the default material with no dialog. Read the log for a compile failure.
- A data table import that is missing a column can open a modal and block the call. Include every column.
- An unquoted double slash in an ini value starts a comment. Quote URLs.

