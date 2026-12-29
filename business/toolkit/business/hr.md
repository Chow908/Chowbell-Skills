# HR and People: business card

For: HR lead. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Hire, onboard and support staff.

[Technical side for HR and People](../technical/hr.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/hr.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how you hire and support people: fair hiring rules, how job criteria are written, the onboarding sequence, which policies may be quoted, and how personal data is handled.

- **Fair hiring rules** — What must be ignored in screening, and the process a summary must follow.
- **Job criteria format** — How must-haves and nice-to-haves are written, and who approves them.
- **Onboarding sequence** — The standard checklist, owners, and timing counted back from the start date.
- **Policy library** — Which policies an answer may quote, where the current text lives, and who owns each.
- **Personal data handling** — What may be stored in a draft, what is stripped from applications, and retention.
- **Offer and contract approval path** — Who writes, who signs, and what a checklist may never decide.
- **Time-off and benefits facts** — The facts HR may quote, and questions that must go to a person.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written people rules so summaries and answers stay fair and current.
   - Example in: Request: fair hiring rules; job criteria format; onboarding sequence; policy library; personal data handling; offer approval path; benefits facts.
   - Example out: Received and approved: fairness, criteria, privacy, onboard, policies. Missing: benefits facts. Benefit questions are referred to a person.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The request plus SOP status.
   - Example out: candidate-screen-summarizer, employee-onboarding-checklist and policy-question-answerer are ready, with benefits questions held. Timesheets remain a gap.

4. **Draft run** — The skill reads the approved SOP and the applications, and produces a summary. No one is rejected.
   - Example in: Three invented applications and the must-have criteria.
   - Example out: A table: A meets 3 of 3, B meets 2 of 3, C meets 1 of 3, each with a quoted line. Status: awaiting the hiring manager.

5. **Human approval** — A person decides who is interviewed or rejected.
   - Example in: The summary table.
   - Example out: Manager interviews A and B, holds C. The skill itself rejected no one.

6. **Deploy** — Only approved next steps go out, and only through the people already agreed.
   - Example in: The interview list and the manager's sign-off.
   - Example out: The manager sends the interview invitations. Benefits questions still go to HR directly.

<a id="candidate-screen-summarizer"></a>
## Candidate screen summarizer

- **The problem:** Screening a stack of applications takes days and is uneven.
- **What it eats:** Often 10 to 20 hours per open role (planning assumption).
- **The outcome:** Evidence-based summaries in a day; people spend time interviewing.
- **What rollout looks like:** Week 1: re-screen a closed role and compare. Week 2: use on one live role with review.
- **SOP this skill needs:** Fair hiring rules; Job criteria format; Personal data handling
- **Who stays in control:** A person makes every decision to reject, interview or hire. The summary never rejects anyone.
- **Technical counterpart:** [candidate-screen-summarizer](../technical/hr.md#candidate-screen-summarizer)

<a id="employee-onboarding-checklist"></a>
## Employee onboarding checklist

- **The problem:** Each new hire needs the same coordination, and things get missed.
- **What it eats:** Often 3 to 6 hours per hire across managers, HR and IT (planning assumption).
- **The outcome:** Nothing missed; new hires productive sooner.
- **What rollout looks like:** Week 1: build the template with HR. Week 2: use on the next start.
- **SOP this skill needs:** Onboarding sequence; Offer and contract approval path; Time-off and benefits facts; Personal data handling
- **Who stays in control:** A person approves access requests and the welcome message before they are sent.
- **Technical counterpart:** [employee-onboarding-checklist](../technical/hr.md#employee-onboarding-checklist)

<a id="policy-question-answerer"></a>
## Policy question answerer

- **The problem:** HR answers the same policy questions all day.
- **What it eats:** Often 4 to 8 hours a week (planning assumption).
- **The outcome:** Staff get instant, sourced answers; HR handles the cases that need judgment.
- **What rollout looks like:** Week 1: load policies, test with 20 past questions. Week 2: HR reviews every answer. Week 4: open to staff for simple topics.
- **SOP this skill needs:** Policy library; Time-off and benefits facts; Personal data handling
- **Who stays in control:** Anything about pay, discipline, medical, legal or an exception goes to a person; a person approves any reply that applies policy to a named individual.
- **Technical counterpart:** [policy-question-answerer](../technical/hr.md#policy-question-answerer)

