# Leadership and Admin module

## When to load

Load when the request is about leadership and admin, or the Leadership and Admin SOP pack is being collected. Keywords: KPI reports, admin requests, board prep, booking travel, calendar, email overload, email to tasks, inbox triage, leadership reporting, reply backlog, scheduling, weekly summary.

## When not to load

Do not load when the request has no Leadership and Admin work, and no one has asked for the Leadership and Admin SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how the office is run: how the inbox is triaged, what the weekly brief must contain, calendar and travel rules, spending authority, and what is confidential.

Template: `sop-templates/leadership.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `inbox-triage-to-tasks`

- Load when: Sort an inbox export into needs-reply, needs-task, waiting and ignore, with drafts for the top items. Use when email decides your day.

- Do not load when: Delete the junk. Reply to everyone. Unsubscribe me from everything.

- SOP it reads: Inbox tags and response times; Confidential vs shareable; Decision log format

- Approval: A person reads and sends every reply; tasks are only created in a tracker after approval.

- Contract: inputs, outputs, failure modes and checks are in `skills/inbox-triage-to-tasks/SKILL.md`.

- Worked example: `skills/inbox-triage-to-tasks/references/example.md`.

### `leadership-brief-builder`

- Load when: Build a one-page weekly brief of numbers, decisions needed and risks from the sources you name. Use when leaders ask for the same summary each week.

- Do not load when: Decide for me. Email the board. Change our targets.

- SOP it reads: Weekly brief template; Confidential vs shareable; Decision log format

- Approval: The brief owner approves it before it goes to anyone else.

- Contract: inputs, outputs, failure modes and checks are in `skills/leadership-brief-builder/SKILL.md`.

- Worked example: `skills/leadership-brief-builder/references/example.md`.

### `calendar-and-travel-coordinator`

- Load when: Propose meeting times and travel itineraries for approval from preferences and constraints. Use when scheduling and booking eat admin time.

- Do not load when: Book the flight. Cancel all my meetings. Pay for the hotel.

- SOP it reads: Calendar and travel policy; Spending authority; Signature and letterhead

- Approval: A person approves every invitation sent and every booking or payment. This skill never books or pays.

- Contract: inputs, outputs, failure modes and checks are in `skills/calendar-and-travel-coordinator/SKILL.md`.

- Worked example: `skills/calendar-and-travel-coordinator/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written office rules so briefs and bookings stay inside policy. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the inbox, and produces a sorted list, which stays unsent until a person decides. 5. Human approval — The owner approves the task list and any booking or brief. 6. Deploy — Only approved items go out, and only through the people already agreed.

Business card: `business/leadership.md`. Technical card: `technical/leadership.md`.

Retired in v1.0.5: `inbox-triage-to-tasks` is now `email-to-briefing`; `leadership-brief-builder` is now `weekly-status-rollup`.
