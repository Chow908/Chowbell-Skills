# Legal and Compliance module

## When to load

Load when the request is about legal and compliance, or the Legal and Compliance SOP pack is being collected. Keywords: attestations, audit prep, clause checking, compliance evidence, compliance tracking, contract review, policy sign-off, reading agreements, security questionnaires, training records, vendor contracts, vendor reviews.

## When not to load

Do not load when the request has no Legal and Compliance work, and no one has asked for the Legal and Compliance SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how you stay within the rules: the contract playbook, who may sign, how policies are attested, what counts as evidence, and when to involve counsel.

Template: `sop-templates/legal.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `contract-review-checklist`

- Load when: First-pass review of a contract against your checklist, flagging clauses for a lawyer. Use when every contract starts with the same manual read.

- Do not load when: Is it safe to sign this? Negotiate the terms. Sign the contract.

- SOP it reads: Contract playbook; Who may sign, and at what value; Approved legal language; When to involve counsel

- Approval: A qualified person (lawyer or authorised signer) reviews and decides. This is a checklist aid, not legal advice, and nothing is signed or sent by this skill.

- Contract: inputs, outputs, failure modes and checks are in `skills/contract-review-checklist/SKILL.md`.

- Worked example: `skills/contract-review-checklist/references/example.md`.

### `policy-attestation-tracker`

- Load when: Track who has read and signed required policies and draft reminders for the rest. Use when chasing sign-offs and training is manual.

- Do not load when: Discipline people who didn't sign. Write the data policy. Mark everyone as complete.

- SOP it reads: Policy attestation cadence; Approved legal language

- Approval: A person approves reminder wording and any escalation to managers or HR.

- Contract: inputs, outputs, failure modes and checks are in `skills/policy-attestation-tracker/SKILL.md`.

- Worked example: `skills/policy-attestation-tracker/references/example.md`.

### `compliance-evidence-collector`

- Load when: Gather and organise the evidence an audit or customer security review asks for. Use when audits trigger a scramble through folders and inboxes.

- Do not load when: Certify us as compliant. Send the answers to the customer. Create evidence that doesn't exist.

- SOP it reads: Evidence standards; Retention and privilege rules; Policy attestation cadence

- Approval: A person reviews every answer and evidence item before it goes to an auditor or customer.

- Contract: inputs, outputs, failure modes and checks are in `skills/compliance-evidence-collector/SKILL.md`.

- Worked example: `skills/compliance-evidence-collector/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written legal rules so checklists stay inside the playbook. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved playbook and the contract, and produces a checklist. Nothing is signed. 5. Human approval — Counsel or the compliance owner reviews every flag and every reminder. 6. Deploy — Only approved next steps go out, and only through the people already agreed.

Business card: `business/legal.md`. Technical card: `technical/legal.md`.
