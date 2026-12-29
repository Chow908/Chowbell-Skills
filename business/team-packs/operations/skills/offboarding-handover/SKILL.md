---
name: offboarding-handover
description: When someone leaves, collect their work, decisions and context into a handover pack and the shared knowledge base so the company keeps it. Use whenever a departure would take context with them.
---

> **Team pack rules (read first; they win over anything below).**
> 1. Read `company-context.md` and `APPROVED.md` from the pack folder, or ask for them. If this skill is not marked Approved, say so and stop.
> 2. The company's rules are in `company-context.md` and the documents in `sops/` (see `DOCUMENTS.md`). Where this skill asks for an SOP or `sop-intake`, use those. If a rule you need is missing, say which and ask. Don't invent it.
> 3. If a file or another skill named below is not in this pack, don't fetch it. Ask the person for what you need.
> 4. Connections are optional and read only; pasted text works. Don't send, book, delete or change anything.

# Offboarding and knowledge retention

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **inventory, collect, pack, transfer, approve**. Department: Shared workflow.

## When to use
When someone leaves, collect their work, decisions and context into a handover pack and the shared knowledge base so the company keeps it. Use whenever a departure would take context with them.

## When not to use
Not for: Revoke their accounts now. Not for: Delete their mailbox. Not for: Announce their departure to the company.

## Inputs
- The person's role, team, last day, and manager
- A list or export of work they own (projects, notebooks, inboxes they handle, recurring meetings, vendor relationships)
- The decision log, SOP packs, and any notes or files they point you at
- Approved SOP sections: personal data handling; confidential vs shareable; access and role matrix (for the checklist only)
- Who will own each area after they leave

## Steps
1. Inventory what they own: work in progress, decisions they made, recurring meetings, notebooks, and relationships. Quote the source of each item.
2. Split the inventory into shareable context, confidential items for the manager only, and personal items that must not enter the pack.
3. Draft a handover pack: current work, open decisions, where the files live, who to ask, and the SOP sections they relied on.
4. Propose updates to the shared knowledge base and the decision log, as a change list, not as an overwrite.
5. Draft an access-change and transfer checklist for a person to carry out on the last day (accounts, owners, meeting organisers).
6. Output the pack, the knowledge-base change list, the confidential manager annex, and the checklist. Nothing is moved, deleted or revoked yet.

## Outputs
- A handover pack, a knowledge-base change list, a confidential manager annex, and an access-change checklist.
- A map of work to a named incoming owner, or a flag where no owner was named.
- Never a revoked account, a deleted file, a sent announcement, or a silent overwrite of the knowledge base.

## Approval
The manager approves the handover pack and every knowledge-base change. A person (usually IT and the manager) carries out access changes. This skill never revokes access, deletes files, or sends a goodbye.

## Failure modes
- No inventory of what they own: ask the manager and the person (if still available); do not scan personal devices.
- Required privacy or confidential SOP missing or not approved: stop and request it. Do not guess what is shareable.
- No incoming owner for an item: flag it; do not assign one.
- Approval not given: leave the pack as a draft and change nothing live.

## Checks
- Every owned item is in the pack, the confidential annex, or the personal-exclude list.
- Shared pack items are shareable under the SOP.
- Proposed knowledge-base edits are a change list, not an overwrite.
- Access changes are a checklist, not a completed action.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't revoke access, delete files, or transfer ownership yourself.
- Don't put personal or confidential items into the shared pack.
- Don't invent owners for work you cannot attribute.
- Don't send a farewell or an announcement.

v1.1 - toolkit draft, 2026-12-01.
