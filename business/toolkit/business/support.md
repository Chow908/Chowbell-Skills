# Customer Support: business card

For: Support lead. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Answer and keep customers happy.

[Technical side for Customer Support](../technical/support.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/support.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how you talk to customers: tone, what you may promise, refunds and credits, how tickets are prioritised, when to escalate, and how personal data is handled.

- **Customer tone of voice** — How agents sound, words to use and avoid, and two example replies you consider good.
- **Escalation rules** — When a ticket leaves the front line, who it goes to, and what the customer is told.
- **Refund, credit and make-good policy** — What agents may offer, limits, and what needs a manager.
- **Priority and response targets** — How tickets are ranked and the target first-reply and resolve times.
- **Approved macros and signatures** — Saved replies you already trust, and the signature every agent uses.
- **Personal data in tickets** — What may be stored, what must be redacted, and what must never be pasted into a draft.
- **Known issues and prohibited commitments** — Current incidents, workarounds, and promises agents must not make.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written support rules so replies stay inside policy.
   - Example in: Request: customer tone; escalation; refund and credit limits; priority and response targets; approved macros and signatures; personal data rules; known issues.
   - Example out: Received and approved: tone, macros, privacy, issues, sla, escalate. Missing: refund limits. Replies that offer money stay on hold.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The three tasks plus SOP status.
   - Example out: support-reply-drafter, support-ticket-router and knowledge-gap-finder are ready for non-refund work. Refund wording is flagged until that SOP arrives.

4. **Draft run** — The skill reads the approved SOP and the ticket, and produces a labelled draft, which stays unsent until a person decides.
   - Example in: Ticket: 'Why was I charged twice?' Approved tone, macros and privacy SOP. No refund asked.
   - Example out: A short reply that explains the duplicate and points to the existing macro. Personal account numbers redacted. Draft, not sent.

5. **Human approval** — An agent reads the draft and says yes, edit, or no.
   - Example in: The draft and the SOP lines it used.
   - Example out: Agent approves as-is. The skill itself sent nothing.

6. **Deploy** — Only approved items go out, and only through the people and tools already agreed.
   - Example in: The approved reply and the ticket number.
   - Example out: The agent posts it on the ticket. A how-to for 'charged twice' is added to the knowledge draft list.

<a id="support-reply-drafter"></a>
## Support reply drafter

- **The problem:** Agents retype the same answers; replies vary in quality.
- **What it eats:** Often 8 to 15 hours a week across a small team (planning assumption).
- **The outcome:** Faster first replies and consistent answers; agents handle the hard cases.
- **What rollout looks like:** Week 1: build the top 20 answers. Week 2: drafts for one agent. Week 3: the team.
- **SOP this skill needs:** Customer tone of voice; Refund, credit and make-good policy; Approved macros and signatures; Personal data in tickets; Known issues and prohibited commitments
- **Who stays in control:** An agent reads and approves each reply before it is sent. Refunds and exceptions always go to a person.
- **Technical counterpart:** [support-reply-drafter](../technical/support.md#support-reply-drafter)

<a id="support-ticket-router"></a>
## Support ticket router

- **The problem:** Tickets wait while someone reads and sorts them first.
- **What it eats:** Often 5 to 10 hours a week for the person sorting (planning assumption).
- **The outcome:** Tickets reach the right person within minutes with urgency set.
- **What rollout looks like:** Week 1: shadow mode, compare with human routing. Week 2: propose live.
- **SOP this skill needs:** Escalation rules; Priority and response targets; Known issues and prohibited commitments
- **Who stays in control:** A lead approves routing changes and any merge or close; urgent tickets also notify a person immediately.
- **Technical counterpart:** [support-ticket-router](../technical/support.md#support-ticket-router)

<a id="knowledge-gap-finder"></a>
## Knowledge gap finder

- **The problem:** The same questions return every week because the answer is not written down.
- **What it eats:** Often 5 to 10 hours a week of repeat answers (planning assumption).
- **The outcome:** Fewer repeat tickets and a help center that grows from real questions.
- **What rollout looks like:** Week 1: analyse one month. Week 2: publish three reviewed articles. Week 4: measure repeat tickets.
- **SOP this skill needs:** Approved macros and signatures; Known issues and prohibited commitments; Customer tone of voice
- **Who stays in control:** A subject expert confirms and approves each article before it is published.
- **Technical counterpart:** [knowledge-gap-finder](../technical/support.md#knowledge-gap-finder)

