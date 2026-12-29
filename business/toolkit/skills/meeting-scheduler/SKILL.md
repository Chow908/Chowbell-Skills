---
name: meeting-scheduler
description: Propose meeting times from constraints and calendars. Never books a meeting, and never sends an invite, without a clear yes.
---

# Meeting scheduler

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **collect constraints, propose times, hold**. Department: Core office pack.

## When to use
The person needs a few meeting times that work, to offer or to pick from. The assistant does not book.

## When not to use
Not for: Create the calendar event. Not for: Send the invite. Not for: Travel itineraries or bookings (use `calendar-and-travel-coordinator`).

## Inputs
- Purpose, length, and the people who must be there (roles are enough)
- Constraints the person names (days, hours, time zone, no Fridays)
- Calendars, or a pasted free/busy list, if the person agrees to share them (read-only)

## Steps
1. Confirm the purpose, length, who must attend, and the window. Ask before reading a calendar.
2. If a calendar cannot be connected, ask for free/busy or for two or three times the person already likes.
3. Propose a small set of times (usually three) that fit the constraints. State the time zone. Do not hide a conflict.
4. Draft the invitation text, including the purpose and the proposed times, and hold it.
5. Ask which time, if any, to use. Only after a clear yes would a person (not this skill) book or send.

## Outputs
- A short list of proposed times, with time zone and any conflicts flagged, and a held invitation draft.
- Never a created event or a sent invite.

## Approval
The person picks a time and approves any invite. The assistant never books or sends.

## Failure modes
- No calendar and no free/busy: ask the person for two or three times they can offer.
- Time zones disagree: state each one clearly and do not convert silently if a zone is missing.

## Checks
- Times include a time zone.
- Conflicts are flagged.
- Nothing was booked or sent.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't create a calendar event or send an invite.
- Don't invent someone's availability.
- Don't handle travel or bookings here; use `calendar-and-travel-coordinator`.

v1.0 - toolkit v1.0.3, 2026-12-02.
