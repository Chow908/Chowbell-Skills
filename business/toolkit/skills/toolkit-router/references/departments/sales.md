# Sales module

## When to load

Load when the request is about sales, or the Sales SOP pack is being collected. Keywords: CRM cleanup, CRM updates, chasing leads, cold leads, duplicate deals, estimates, follow-up, forecast prep, pipeline review, pricing sheets, proposals, writing quotes.

## When not to load

Do not load when the request has no Sales work, and no one has asked for the Sales SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how you sell: the voice and sign-off you use, when and how you follow up, what you may promise, prices and discount limits, proposal templates, and how pipeline stages are defined.

Template: `sop-templates/sales.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `lead-followup-drafter`

- Load when: Draft a timely, specific follow-up for each open lead from the CRM notes. Use when leads go quiet because follow-up is slow or uneven.

- Do not load when: Build a new sales strategy. Send this email to the lead. Forecast next quarter.

- SOP it reads: Follow-up voice and signature; Follow-up cadence and do-not-contact rules; Claims and promises that may be made

- Approval: A person approves each message text before anything is sent. Drafts are never sent from this skill.

- Contract: inputs, outputs, failure modes and checks are in `skills/lead-followup-drafter/SKILL.md`.

- Worked example: `skills/lead-followup-drafter/references/example.md`.

### `quote-proposal-drafter`

- Load when: Assemble a quote or proposal from your template, price list and the client brief. Use when proposals take hours of copy and paste.

- Do not load when: Negotiate this price for me. Email the quote to the client. Decide our pricing.

- SOP it reads: Quote and proposal templates; Price list rules and discount approval limits; Claims and promises that may be made

- Approval: A person reviews prices, scope and terms and approves before the proposal leaves the company.

- Contract: inputs, outputs, failure modes and checks are in `skills/quote-proposal-drafter/SKILL.md`.

- Worked example: `skills/quote-proposal-drafter/references/example.md`.

### `pipeline-hygiene-review`

- Load when: Find stale, duplicate or incomplete deals in a CRM export and propose fixes. Use before a forecast or pipeline review when the data is untrusted.

- Do not load when: Close all the old deals. Predict revenue. Write a sales email.

- SOP it reads: CRM stage definitions and hygiene rules

- Approval: A person approves every merge, stage change or close before the CRM is edited. The skill only produces the change list.

- Contract: inputs, outputs, failure modes and checks are in `skills/pipeline-hygiene-review/SKILL.md`.

- Worked example: `skills/pipeline-hygiene-review/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written sales rules so drafts stay inside what a rep may say and offer. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the work, and produces a labelled draft, which stays unsent until a person decides. 5. Human approval — The rep reads the draft and says yes, edit, or no. 6. Deploy — Only approved items go out, and only through the people and tools already agreed.

Business card: `business/sales.md`. Technical card: `technical/sales.md`.
