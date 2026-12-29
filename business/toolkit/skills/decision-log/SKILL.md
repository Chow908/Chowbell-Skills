---
name: decision-log
description: Capture a decision, or a list of them, in a dated log with owner and status. Use when decisions get lost in threads and meetings. Drafts a note, and never silently edits the log.
---

# Decision log

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **extract, draft note, propose, hold**. Department: Core office pack.

## When to use
A decision was made, or several are buried in notes, and they should be written down in one place with an owner and a date.

## When not to use
Not for: Make the decision for the person. Not for: Edit an approved decision note directly (draft a change note for its owner).

## Inputs
- The decision, or the notes or thread it came from
- The department or company log it should join, if one exists
- The decision note template, when a note is needed

## Steps
1. State each decision in one or two lines, with the date it was made, the owner, and the line or meeting it came from.
2. Mark status (`proposed` if it is not yet confirmed by the person, `approved` only when the person says it is).
3. Search the existing log for a duplicate. If one exists, draft a change to it, not a second copy.
4. Draft a note using the decision template (write it as plain text) and, if it should be kept, hand it to the log's owner.
5. Ask before filing. Draft the entry for the log's owner to add. This skill does not edit the approved log itself.

## Outputs
- A list of decisions (date, owner, status, source) and a drafted note for the log's owner where one is needed.
- Never a silent edit to an approved log, and never a decision invented for the person.

## Approval
The person confirms each decision and approves any note before it is filed.

## Failure modes
- The source is unclear: quote it and mark the decision as unconfirmed.
- No log exists yet: propose a simple log path in the department folder and wait for a yes.

## Checks
- Each decision has a source, a date if one was given, and an owner or a missing-owner mark.
- Duplicates were proposed as changes, not as new notes.
- The approved log was not edited directly.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't invent a decision the person did not make.
- Don't edit an approved log file directly.
- Don't file a note before the person has said yes.

v1.0 - toolkit v1.0.3, 2026-12-02.
