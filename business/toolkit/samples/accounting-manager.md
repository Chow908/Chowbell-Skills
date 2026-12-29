# Sample run: an accounting manager

Invented example: the person, the company and every number below are made up to show the shape of a run. Nothing here is a real result.

## The person (invented)
Marcus Bell, accounting manager at Harbor & Pine Supply, a small wholesale company. Works in email, spreadsheets and documents. Month-end is the stressful week.

## What they asked for
"I spend half of every month chasing overdue invoices and rebuilding the same close checklist."

## Questions the AI asked
1. Which spreadsheet holds your open invoices, and can you paste five rows with names removed?
2. Who approves a reminder before it goes out, and is there a tone you always use?
3. Where does your close calendar live?

## Skills and context it picked
- `collections-reminder-drafter`: drafts reminders held for the owner, from the invoice rows and the approved tone.
- `reconciliation-matcher`: lines up two spreadsheets and lists what does not match.
- `sop-intake` with `references/role-context.md`: asks for the chart of accounts, the close calendar, payment rules and approval limits.
- `shared-context`: so the finance rules are saved once and reused. Finance folder only.

## What it built (drafts)
- A month-end checklist from the close calendar Marcus pasted, with owners and dates left blank where he did not say.
- Three reminder drafts, each citing the invoice row, held for Marcus.
- An automation candidates list (times are estimates Marcus gave, not measurements):

| Rank | Repeatable work | How often | Time saved per week | Risk | Skill |
|---|---|---|---|---|---|
| 1 | Chase overdue invoices | Weekly | about 3 hours (estimate) | Medium: reaches a customer | `collections-reminder-drafter` |
| 2 | Rebuild the close checklist | Monthly | about 1 hour (estimate) | Low | `sop-from-notes` |
| 3 | Match two spreadsheets | Monthly | about 2 hours (estimate) | Medium: money | `reconciliation-matcher` |

## Shared context
The finance note (chart of accounts, close calendar, payment rules) is drafted as a note for the department context owner. Only the finance group can open that folder.

## What it would do next
Ask Marcus to approve the three reminders, then offer to build next month's checklist from the same note.

## What needs a yes
Every reminder, every checklist owner, and saving the finance note. The AI sends and pays nothing.
