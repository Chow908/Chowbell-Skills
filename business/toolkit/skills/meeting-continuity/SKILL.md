---
name: meeting-continuity
description: Carry notes into a meeting agenda, capture live notes, and return decisions and actions to the notebook and task list. Use when meetings lose what was written before or decided after.
---

# Meeting continuity

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **pull notes, draft agenda, capture, return, approve**. Department: Shared workflow.

## When to use
Carry notes into a meeting agenda, capture live notes, and return decisions and actions to the notebook and task list. Use when meetings lose what was written before or decided after.

## When not to use
Not for: Start the Teams Meeting for me. Not for: Email the client the decisions. Not for: Build a new product roadmap from scratch.

## Inputs
- The notes notebook or section (for example a OneNote section) for this meeting
- Meeting title, time, and attendee list (for example a Teams Meeting)
- Where tasks live, if actions should be proposed there
- Approved SOP sections: meeting notes and action format; who is informed

## Steps
1. Read the notes section and list open decisions, leftover actions, and anything marked for this meeting.
2. Draft an agenda from those items, in the action format from the SOP. Do not add topics that are not in the notes or the invite.
3. During or after the meeting, read the live notes or transcript and list new decisions and actions, quoting the line.
4. Propose updates back to the notes section (decisions, actions, owners, dates) and a task list for approval.
5. Draft a short follow-up for the attendee list. Mark missing owners or dates instead of guessing.
6. Output the agenda, the returned notes, the proposed tasks, and the follow-up, all as drafts.

## Meeting prep report and reminders
To help someone plan meetings better, build a prep report for each meeting using the toolkit's template (templates/meeting-prep-report.md at the toolkit root): purpose, a draft agenda from the notes, open action items from last time with owners and dates, decisions needed, and questions to ask. Then list the person's own outstanding action items as a reminder list and ask: "Would you like me to propose time on your calendar to do these?" Suggest slots only. Ask before creating any calendar event or reminder.

## Outputs
- A draft agenda, a draft notes update, a proposed task list, and a draft follow-up.
- A citation for every item (notes line or live-note line).
- Never a sent message, a created task, or a changed notebook, until a person does that.

## Approval
A person approves the agenda before it is shared, and approves every task and follow-up before it is created or sent. This skill never starts the meeting or sends the notes.

## Failure modes
- No notes section provided: ask for it; do not start from a blank agenda.
- Required SOP (action format or stakeholders) missing or not approved: stop and request it via `sop-intake`.
- Live notes are missing or too thin: return the agenda and a gap list, not guessed decisions.
- Approval not given: leave agenda, tasks and follow-up as drafts.

## Checks
- Every agenda item cites a line in the notes or the invite.
- Every decision and action after the meeting cites a live-note line.
- Missing owners and dates are flagged, not filled in.
- Nothing is sent or created until approval is recorded.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't invent attendees, owners, dates or decisions.
- Don't send the agenda, the follow-up, or the notes.
- Don't create a calendar event or reminder without a clear yes.
- Don't create tasks until a person approves them.
- Don't use a product logo or scrape a private account. Read only the files or exports you are given.

v1.1 - toolkit draft, 2026-12-01.
