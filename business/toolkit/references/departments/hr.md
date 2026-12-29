# HR and People module

## When to load

Load when the request is about hr and people, or the HR and People SOP pack is being collected. Keywords: HR questions, access for new staff, applications, benefits questions, first week, hiring, leave requests, new hire, onboarding, policy questions, resume screening, shortlisting.

## When not to load

Do not load when the request has no HR and People work, and no one has asked for the HR and People SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how you hire and support people: fair hiring rules, how job criteria are written, the onboarding sequence, which policies may be quoted, and how personal data is handled.

Template: `sop-templates/hr.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `candidate-screen-summarizer`

- Load when: Summarise applications against the written job criteria, with evidence. Use when screening a large stack of resumes takes days.

- Do not load when: Reject the weak candidates. Write the job ad. Guess which candidate will stay longest.

- SOP it reads: Fair hiring rules; Job criteria format; Personal data handling

- Approval: A person makes every decision to reject, interview or hire. The summary never rejects anyone.

- Contract: inputs, outputs, failure modes and checks are in `skills/candidate-screen-summarizer/SKILL.md`.

- Worked example: `skills/candidate-screen-summarizer/references/example.md`.

### `employee-onboarding-checklist`

- Load when: Build a tailored onboarding checklist and the welcome messages for a new hire. Use when each start date needs the same coordination by hand.

- Do not load when: Create the new hire's accounts. Write their contract. Decide their salary.

- SOP it reads: Onboarding sequence; Offer and contract approval path; Time-off and benefits facts; Personal data handling

- Approval: A person approves access requests and the welcome message before they are sent.

- Contract: inputs, outputs, failure modes and checks are in `skills/employee-onboarding-checklist/SKILL.md`.

- Worked example: `skills/employee-onboarding-checklist/references/example.md`.

### `policy-question-answerer`

- Load when: Answer staff questions about leave, benefits and policy from the written policies, with citations. Use when HR repeats the same answers by chat and email.

- Do not load when: Decide whether to approve this leave. Write a new policy. Handle this complaint.

- SOP it reads: Policy library; Time-off and benefits facts; Personal data handling

- Approval: Anything about pay, discipline, medical, legal or an exception goes to a person; a person approves any reply that applies policy to a named individual.

- Contract: inputs, outputs, failure modes and checks are in `skills/policy-question-answerer/SKILL.md`.

- Worked example: `skills/policy-question-answerer/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written people rules so summaries and answers stay fair and current. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the applications, and produces a summary. No one is rejected. 5. Human approval — A person decides who is interviewed or rejected. 6. Deploy — Only approved next steps go out, and only through the people already agreed.

Business card: `business/hr.md`. Technical card: `technical/hr.md`.

Retired in v1.0.5: `employee-onboarding-checklist` is now `new-hire-ramp`.
