# Operations module

## When to load

Load when the request is about operations, or the Operations SOP pack is being collected. Keywords: SOPs, chasing updates, contracts expiring, documenting processes, renewals, reporting, single point of knowledge, software spend, status reports, subscriptions, training others, weekly update.

## When not to load

Do not load when the request has no Operations work, and no one has asked for the Operations SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how work runs day to day: how processes are written, vendor and renewal rules, the weekly status format, change control, and how delays are escalated.

Template: `sop-templates/ops.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `sop-from-notes`

- Load when: Turn rough notes, a recording transcript or screenshots into a clear SOP. Use when a process lives in one person's head.

- Do not load when: Redesign this process. Train the new hire. Approve the SOP.

- SOP it reads: How processes are written and owned; Change control for live processes; Safety and quality gates

- Approval: The process owner walks through the SOP and approves it before it is shared as the official version.

- Contract: inputs, outputs, failure modes and checks are in `skills/sop-from-notes/SKILL.md`.

- Worked example: `skills/sop-from-notes/references/example.md`.

### `vendor-renewal-tracker`

- Load when: Track contract and subscription renewals and prepare a review before each deadline. Use when renewals auto-renew unnoticed.

- Do not load when: Cancel this subscription. Negotiate with the vendor. Pay the invoice.

- SOP it reads: Vendor contract and renewal rules; Change control for live processes

- Approval: A person decides every renewal or cancellation; cancellations and payments are never sent by this skill.

- Contract: inputs, outputs, failure modes and checks are in `skills/vendor-renewal-tracker/SKILL.md`.

- Worked example: `skills/vendor-renewal-tracker/references/example.md`.

### `weekly-status-rollup`

- Load when: Compile the weekly status report from sources people already write. Use when someone chases updates every Friday.

- Do not load when: Chase people for updates. Rate the team's performance. Email the report to the client.

- SOP it reads: Status report format; Outage and delay escalation

- Approval: The report owner approves the report before it is shared.

- Contract: inputs, outputs, failure modes and checks are in `skills/weekly-status-rollup/SKILL.md`.

- Worked example: `skills/weekly-status-rollup/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written operations rules so reports and renewals follow the house format. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the week's notes, and produces a draft report, which stays unsent until a person decides. 5. Human approval — The operations lead approves the report and any vendor notice. 6. Deploy — Only approved items go out, and only through the people already agreed.

Business card: `business/ops.md`. Technical card: `technical/ops.md`.
