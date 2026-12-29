---
name: spreadsheet-analysis
description: Read a table or spreadsheet and draft findings, charts to request, and caveats. Use when numbers need a plain-language read. Does not overwrite the source data.
---

# Spreadsheet analysis

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **read, check, explain, caveats**. Department: Core office pack.

## When to use
The person wants a plain-language read of a table or spreadsheet: what moved, what looks off, which charts would help, and what the numbers cannot say.

## When not to use
Not for: Overwrite or silently change the source sheet. Not for: Invent a figure. Not for: Book a payment or change a budget (use `budget-variance-summary` for a plan-versus-actual write-up).

## Inputs
- The file or a pasted table, and the question to answer
- The period, units and any definitions the person uses
- Whether a written note, a new summary tab, or chart list is wanted

## Steps
1. Confirm the question, the period, and that the source sheet will not be overwritten. Ask to read a copy, or a pasted range, with the person's yes.
2. Check obvious issues: mixed units, blank cells, totals that do not add, dates out of range. List them before any finding.
3. Draft findings that a non-specialist can use. Each finding cites the cells or columns it came from. Do not invent a driver when the sheet does not show one.
4. Suggest at most a few charts or a small summary table, as a request, not as a silent change to the file.
5. Hold the write-up. If a summary tab or a new file is useful, draft it separately and ask before anything is saved.

## Outputs
- A short findings note with caveats and cited ranges.
- Optional: a draft summary table or chart list, in a new draft, not written over the source.
- Never a change to the source sheet unless the person has said yes.

## Approval
The person approves any write, including a new tab or a replacement file. The assistant does not overwrite source data.

## Failure modes
- The sheet is messy or units are unclear: say so and do not force a finding.
- A total does not add: flag it, do not 'correct' the source.
- The question needs data that is not in the sheet: say what is missing.

## Checks
- Every finding is cited.
- Caveats are listed.
- The source sheet was not overwritten.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't overwrite or silently edit the source data.
- Don't invent a figure or a cause.
- Don't hide a data-quality problem to make a clean story.
- Don't make a payment or budget change.

v1.0 - toolkit v1.0.3, 2026-12-02.
