# Meeting continuity

## When to load

Load when the work jumps between a notes notebook (for example OneNote) and a meeting (for example Teams Meetings), or when agendas and actions keep falling out of the thread.

## When not to load

Do not load when there is no recurring meeting and no notes section, or the request is only to summarise a transcript in place.

## Skill

`skills/meeting-continuity/SKILL.md`. Worked example: `skills/meeting-continuity/references/example.md`.

## Contract

- Inputs:
  - The notes notebook or section (for example a OneNote section) for this meeting
  - Meeting title, time, and attendee list (for example a Teams Meeting)
  - Where tasks live, if actions should be proposed there
  - Approved SOP sections: meeting notes and action format; who is informed

- Outputs:
  - A draft agenda, a draft notes update, a proposed task list, and a draft follow-up.
  - A citation for every item (notes line or live-note line).
  - Never a sent message, a created task, or a changed notebook, until a person does that.

- Approval: A person approves the agenda before it is shared, and approves every task and follow-up before it is created or sent. This skill never starts the meeting or sends the notes.

- Failure modes:
  - No notes section provided: ask for it; do not start from a blank agenda.
  - Required SOP (action format or stakeholders) missing or not approved: stop and request it via `sop-intake`.
  - Live notes are missing or too thin: return the agenda and a gap list, not guessed decisions.
  - Approval not given: leave agenda, tasks and follow-up as drafts.

- Checks:
  - Every agenda item cites a line in the notes or the invite.
  - Every decision and action after the meeting cites a live-note line.
  - Missing owners and dates are flagged, not filled in.
  - Nothing is sent or created until approval is recorded.

## Steps

1. Read the notes section and list open decisions, leftover actions, and anything marked for this meeting.
2. Draft an agenda from those items, in the action format from the SOP. Do not add topics that are not in the notes or the invite.
3. During or after the meeting, read the live notes or transcript and list new decisions and actions, quoting the line.
4. Propose updates back to the notes section (decisions, actions, owners, dates) and a task list for approval.
5. Draft a short follow-up for the attendee list. Mark missing owners or dates instead of guessing.
6. Output the agenda, the returned notes, the proposed tasks, and the follow-up, all as drafts.

## Worked example (invented, labelled)

Merchandising meeting at North Pine Outfitters (invented)

In:
- OneNote section 'Merch weekly' (invented): leftover action 'Priya to confirm the floor wax vendor by Friday'; note 'Need to decide winter window display'.
- Teams Meeting: 'Merch weekly', Thursday 10:00, attendees Priya, Sam, Alex (invented).
- Approved action-format SOP: action, owner, date, source line.

Out:
- Draft agenda: 1. Vendor confirmation (Priya). 2. Decide winter window display.
- After the meeting, live notes say 'Wax vendor confirmed: Oak & Co. Display: go with the cabin scene.'
- Notes update and two tasks proposed. Follow-up drafted. Status: waiting for Priya to approve. Nothing sent.

Business card: `business/shared-workflows.md#meeting-continuity`. Technical card: `technical/shared-workflows.md#meeting-continuity`.
