# Customer Support module

## When to load

Load when the request is about customer support, or the Customer Support SOP pack is being collected. Keywords: FAQ replies, answering customers, assigning tickets, canned responses, documentation gaps, email support, help center, inbox sorting, knowledge base, repeat questions, sorting tickets, triage.

## When not to load

Do not load when the request has no Customer Support work, and no one has asked for the Customer Support SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how you talk to customers: tone, what you may promise, refunds and credits, how tickets are prioritised, when to escalate, and how personal data is handled.

Template: `sop-templates/support.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `support-reply-drafter`

- Load when: Draft replies to common customer questions from your approved answers. Use when agents retype the same answers all day.

- Do not load when: Refund this customer. Close the ticket. Rewrite our whole help center.

- SOP it reads: Customer tone of voice; Refund, credit and make-good policy; Approved macros and signatures; Personal data in tickets; Known issues and prohibited commitments

- Approval: An agent reads and approves each reply before it is sent. Refunds and exceptions always go to a person.

- Contract: inputs, outputs, failure modes and checks are in `skills/support-reply-drafter/SKILL.md`.

- Worked example: `skills/support-reply-drafter/references/example.md`.

### `support-ticket-router`

- Load when: Sort incoming tickets by type, urgency and owner and propose routing. Use when tickets wait because someone must read each one first.

- Do not load when: Reply to the tickets. Delete spam tickets. Hire another agent.

- SOP it reads: Escalation rules; Priority and response targets; Known issues and prohibited commitments

- Approval: A lead approves routing changes and any merge or close; urgent tickets also notify a person immediately.

- Contract: inputs, outputs, failure modes and checks are in `skills/support-ticket-router/SKILL.md`.

- Worked example: `skills/support-ticket-router/references/example.md`.

### `knowledge-gap-finder`

- Load when: Find questions customers keep asking that your help center does not answer, and draft the missing articles. Use when the same question returns weekly.

- Do not load when: Answer this ticket. Redesign the help site. Delete old articles.

- SOP it reads: Approved macros and signatures; Known issues and prohibited commitments; Customer tone of voice

- Approval: A subject expert confirms and approves each article before it is published.

- Contract: inputs, outputs, failure modes and checks are in `skills/knowledge-gap-finder/SKILL.md`.

- Worked example: `skills/knowledge-gap-finder/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written support rules so replies stay inside policy. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the ticket, and produces a labelled draft, which stays unsent until a person decides. 5. Human approval — An agent reads the draft and says yes, edit, or no. 6. Deploy — Only approved items go out, and only through the people and tools already agreed.

Business card: `business/support.md`. Technical card: `technical/support.md`.
