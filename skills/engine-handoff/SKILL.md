---
name: engine-handoff
description: "[Any engine] Use when a small game team has one engine owner who is the bottleneck, to set up how the other roles prepare work for them."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Only one person or agent works inside the engine. Every other role delivers engine-ready inputs.
2. The art side sends import-ready batches:
   - FBX at real-world scale in cm, Z-up, pivot at the base.
   - SM_/T_/M_ naming, with LODs and UCX collision.
   - An import_manifest.json (source, destination Content path, material slots, collision, Nanite) and a one-shot import_batch.py.
   - All in an engine-ready/<batch>/ folder.
3. Design sends tuning as DataTable CSVs (task timings, codes, costs, AI timing, the sound-to-item map), each with a README giving the row struct fields. It agrees the struct names with the engine owner in one message.
4. Narrative sends all in-game text as DataTable CSVs keyed by ID (Name, Text, Speaker, Context, Day, Status, SourceNote). No key glyphs like [E] in the text, because the UI adds them. Unapproved lines are flagged DRAFT.
5. QA provides a one-command evidence script (run_evidence.py <MECH_ID>) with a per-mechanic config, so the engine owner never builds QA bundles by hand.
6. The project coordinator sends the engine owner one numbered work list per session and gets one report back, not a message per task.
7. Mechanics read their values and text from DataTables, so tuning and wording changes never need the engine owner.

# Lessons
- Held or hand-attached props (paddles, tools, flashlights) take their pivot at the main grip, not the base, so they rotate around the hand. Note this exception in the manifest and README.
- CSVs may have CRLF line endings, so line-anchored sed edits fail silently. Edit with a script-language string replace and re-parse to verify.
- The DataTable README gives every field's type, keeps codes as String (leading digits survive), states what sentinel values like Min/Max 0 mean, and is updated when the engine owner switches struct kind (e.g. C++ to Blueprint structs).
- Background helpers may lack agent-messaging tools; keep the notify step with the coordinating agent.
