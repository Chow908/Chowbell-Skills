---
name: chief-of-staff
description: "Orchestrate a day and a week: daily priorities, a weekly plan, open loops, and draft nudges. Routes work to the other core office skills. Drafts only, and asks before acting."
---

# Chief of staff

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **prioritise, plan, loop, nudge, route**. Department: Core office pack.

## When to use
The person wants a view of the day or the week: what matters now, what is still open, and what should be nudged, without the assistant taking over the calendar or the inbox.

## When not to use
Not for: Send the nudges. Not for: Book the meetings. Not for: Decide a priority the person has not agreed.

## Inputs
- What the person says about this week, plus any daily brief, calendar, task list or notes they have agreed to share (read-only, or a paste)
- Brand and role context, if it exists, for tone of any draft nudge
- The other core office skills, used only when they apply

## Steps
1. Confirm the window (today, this week, or a range the person names) and what may be read. If mail or calendar cannot be connected, ask for a paste. Do not connect without a yes.
2. Build a short picture: today's top priorities (at most five), today's meetings, open loops (promises made or waiting, with a date if one exists), and risks or decisions that need the person.
3. Draft a weekly plan: the outcomes for the week, the open loops to close, and where the person is over-committed. Mark anything guessed.
4. For work that another skill does better, name it and stop: a daily briefing (`email-to-briefing`), a meeting's actions (`meeting-notes-to-actions`), a follow-up list (`follow-up-tracker`), proposed meeting times (`meeting-scheduler`), a decision to file (`decision-log`), or a weekly status draft (`weekly-status-rollup`). Do not redo that skill here.
5. Draft nudges (a short reminder or follow-up) for open loops that are due or overdue. Hold them as drafts. Ask before any would be sent or scheduled.
6. Return the daily priorities, the weekly plan, the open-loop list, and the draft nudges. Nothing is sent, booked or closed.

When a task fits a Core office pack skill (for example `email-writer`, `meeting-scheduler`, `presentation-outline`, `research-brief`, or a reused skill such as `support-reply-drafter`), name that skill and offer to use it, after asking. Do not start every skill at once.

## Outputs
- A daily priority list (at most five), a weekly plan, an open-loop list, and draft nudges.
- A short routing note: which other skills were recommended, and which were left on the shelf.
- Never a sent message, a booked meeting, or a closed task.

## Approval
The person approves the priorities and any nudge or schedule before it goes out. The assistant never sends, books or closes anything.

## Failure modes
- Nothing to read and no paste: ask for a brief brain dump of the week, then work from that.
- A requested send or booking: draft it and wait for a yes.
- Priorities conflict: list both and ask; do not pick a winner.

## Checks
- Priorities are few and dated or timed where the person gave a time.
- Open loops name a person or a source, or are marked unclear.
- Other skills were routed, not duplicated.
- No message was sent and no meeting was booked.

Worked example (invented, labelled): `references/example.md`.

## Learning your patterns
- Before a run, read the person's role context (from their own notes, me.md) and any approved pattern notes.
- After a run, if the person changed the draft or corrected a choice, offer at most one short pattern note for their personal folder, and a `skill-change` note through `skill-improver` when the skill itself was wrong. Nothing is saved without a yes.
- Approved patterns help the assistant predict the person's usual choices; it still shows every draft. Guide: `guides/learning-loop.md` at the toolkit root.

## Don't
- Don't send nudges or book meetings.
- Don't invent a priority or an open loop the person did not mention or that the sources do not show.
- Don't hide an over-commitment to keep the plan tidy.
- Don't use another core skill's job as an excuse to skip asking first.

v1.0 - toolkit v1.0.3, 2026-12-02.
