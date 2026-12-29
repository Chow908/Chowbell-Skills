# Sample run: a sales rep

Invented example: the person, the company and every number below are made up to show the shape of a run. Nothing here is a real result.

## The person (invented)
Aisha Khan, sales rep at Brightwater Tools, a small distributor. Works in email, a spreadsheet pipeline and call notes.

## What they asked for
"Follow-ups slip. My notes sit in a notebook and my inbox decides my morning."

## Questions the AI asked
1. What are your pipeline stages and what does each mean?
2. How soon after a call should a follow-up go out?
3. Would you like a daily brief from your inbox?

## Skills and context it picked
- `lead-followup-drafter`, `pipeline-hygiene-review`, `quote-proposal-drafter`.
- `email-to-briefing` with `templates/daily-brief.md`.
- `references/role-context.md` (sales): stages, qualification, follow-up cadence, pricing rules location, standard messaging.

## What it built (drafts)
- A daily brief outline: arrives at 7:30 on weekdays, sections Decide today, Do, Waiting and File, reads the inbox and today's calendar (read-only), never includes a named personal sender. It asked before setting any schedule.
- Two follow-up drafts from call notes, held for Aisha.
- A stale-deal list: any deal untouched for a time Aisha chose.

## Shared context
The pipeline stage definitions are drafted as a note for the Sales context owner. Pricing rules stay in a finance-restricted folder and are not copied.

## What it would do next
Ask Aisha to confirm the brief outline and schedule, then offer a Friday pipeline review.

## What needs a yes
The brief schedule, each follow-up, and anything saved. No mail is sent by the AI.
