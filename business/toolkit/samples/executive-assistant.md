# Sample run: an executive assistant

Invented example: the person, the company and every number below are made up to show the shape of a run. Nothing here is a real result.

## The person (invented)
Jordan Ellis, executive assistant to a managing partner at Riverbend Partners, a small advisory firm. Lives in two inboxes, one calendar and meeting notes.

## What they asked for
"I want a daily brief, and I want to stop walking into meetings cold. Remind me of action items too."

## Questions the AI asked
1. When should the daily brief arrive, and what must never be in it?
2. Where do the meeting notes live?
3. Which things can you handle without asking your partner, and which need a yes?

## Skills and context it picked
- `email-to-briefing` with `templates/daily-brief.md`.
- `meeting-continuity`, `meeting-notes-to-actions` with `templates/meeting-prep-report.md`.
- `calendar-and-travel-coordinator` and `inbox-triage-to-tasks`.
- `references/role-context.md` (executive assistants): priorities, calendar rules, travel preferences, delegation rules.

## What it built (drafts)
- A daily brief outline: 7:00 on weekdays, Decide today, Do, Waiting, File, plus today's meetings with links to prep reports.
- A prep report for the 10:00 meeting: agenda, open action items from last time, decisions needed, questions to ask.
- A reminder list of outstanding actions, with the offer: "Would you like me to propose time on the calendar for these?" The AI proposes slots and asks before creating any event.
- Automation candidates: the Friday summary email, travel confirmations, the weekly agenda.

## Shared context
Delegation rules go into Jordan's own folder and are read after the company and department layers. Nothing about the partner's private matters is saved.

## What it would do next
Ask Jordan to approve the brief outline, then offer the weekly agenda as the next candidate.

## What needs a yes
The brief schedule, every task, every calendar event and every outgoing message.
