# Operations: business card

For: Operations lead. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Keep the work flowing.

[Technical side for Operations](../technical/ops.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/ops.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how work runs day to day: how processes are written, vendor and renewal rules, the weekly status format, change control, and how delays are escalated.

- **How processes are written and owned** — The template, required sections, and who approves a new or changed SOP.
- **Vendor contract and renewal rules** — Notice periods, auto-renew flags, who is told, and who may cancel or renew.
- **Status report format** — Sections, due day, who contributes, and what 'blocked' means.
- **Change control for live processes** — What needs a review before a process or vendor change goes live.
- **Approved tools** — Systems the company already uses, and what must not be signed up for.
- **Safety and quality gates** — Checks that must pass before work is marked done.
- **Outage and delay escalation** — When a delay is raised, to whom, and in what form.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written operations rules so reports and renewals follow the house format.
   - Example in: Request: how processes are written; vendor and renewal rules; status report format; change control; approved tools; quality gates; delay escalation.
   - Example out: Received and approved: process, status, vendors, escalate. Missing: change-control. Process changes are listed, not marked live.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The three tasks plus SOP status.
   - Example out: weekly-status-rollup, vendor-renewal-tracker and sop-from-notes are ready, with live process changes held.

4. **Draft run** — The skill reads the approved SOP and the week's notes, and produces a draft report, which stays unsent until a person decides.
   - Example in: Three team notes and the approved status format.
   - Example out: A Friday draft: done, next, blocked. One delay flagged for escalation. Not sent.

5. **Human approval** — The operations lead approves the report and any vendor notice.
   - Example in: The draft report.
   - Example out: Lead approves, adds one line on a late part. The skill itself sent nothing.

6. **Deploy** — Only approved items go out, and only through the people already agreed.
   - Example in: The approved report and the usual Friday list.
   - Example out: The lead sends the report. A vendor renewal 30 days out is listed for a decision, not cancelled.

<a id="sop-from-notes"></a>
## SOP from notes

- **The problem:** Key processes live in one person's head.
- **What it eats:** Often 2 to 4 hours of retraining each time someone is away (planning assumption).
- **The outcome:** Written, owned procedures anyone can follow.
- **What rollout looks like:** Week 1: document the three most repeated tasks. Week 2: owners review. Week 3: new hire tests them.
- **SOP this skill needs:** How processes are written and owned; Change control for live processes; Safety and quality gates
- **Who stays in control:** The process owner walks through the SOP and approves it before it is shared as the official version.
- **Technical counterpart:** [sop-from-notes](../technical/ops.md#sop-from-notes)

<a id="vendor-renewal-tracker"></a>
## Vendor renewal tracker

- **The problem:** Contracts and subscriptions renew automatically and nobody notices.
- **What it eats:** Often 5 to 15% of software spend wasted (planning assumption).
- **The outcome:** No surprise renewals; spend matches use.
- **What rollout looks like:** Week 1: build the list. Week 2: review the next 90 days. Then monthly.
- **SOP this skill needs:** Vendor contract and renewal rules; Change control for live processes
- **Who stays in control:** A person decides every renewal or cancellation; cancellations and payments are never sent by this skill.
- **Technical counterpart:** [vendor-renewal-tracker](../technical/ops.md#vendor-renewal-tracker)

<a id="weekly-status-rollup"></a>
## Weekly status rollup

- **The problem:** Someone chases updates every week to write one report.
- **What it eats:** Often 2 to 4 hours a week for the person who writes it (planning assumption).
- **The outcome:** Report drafted from what people already wrote; blockers visible.
- **What rollout looks like:** Week 1: draft in parallel with the manual report. Week 2: switch.
- **SOP this skill needs:** Status report format; Outage and delay escalation
- **Who stays in control:** The report owner approves the report before it is shared.
- **Technical counterpart:** [weekly-status-rollup](../technical/ops.md#weekly-status-rollup)

