# Finance and Accounting module

## When to load

Load when the request is about finance and accounting, or the Finance and Accounting SOP pack is being collected. Keywords: accounts payable, accounts receivable, bank rec, chasing payments, collections, data entry, invoice entry, matching spreadsheets, month-end, overdue invoices, receipts, reconciliation.

## When not to load

Do not load when the request has no Finance and Accounting work, and no one has asked for the Finance and Accounting SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how money is recorded and chased: the chart of accounts, invoice and payment rules, approval limits, vendor setup, collections wording, and the month-end calendar.

Template: `sop-templates/finance.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `invoice-receipt-intake`

- Load when: Read invoices and receipts into a clean table ready for entry. Use when someone retypes paperwork into the accounting system.

- Do not load when: Pay these invoices. Do our taxes. Approve this expense.

- SOP it reads: Chart of accounts and coding rules; Invoice numbering, payment terms and layout; Vendor onboarding rules; Payment and posting approval limits; Tax and recognition notes

- Approval: A person approves every entry and every payment. This skill never posts or pays.

- Contract: inputs, outputs, failure modes and checks are in `skills/invoice-receipt-intake/SKILL.md`.

- Worked example: `skills/invoice-receipt-intake/references/example.md`.

### `reconciliation-matcher`

- Load when: Match two spreadsheets (bank vs ledger, orders vs payments) and list the differences. Use when month-end reconciling is manual line-by-line checking.

- Do not load when: Fix the books. Write the audit report. Move money between accounts.

- SOP it reads: Chart of accounts and coding rules; Month-end calendar and matching rules; Document retention

- Approval: A person approves every adjusting entry. The skill produces the list; it never changes either file.

- Contract: inputs, outputs, failure modes and checks are in `skills/reconciliation-matcher/SKILL.md`.

- Worked example: `skills/reconciliation-matcher/references/example.md`.

### `collections-reminder-drafter`

- Load when: Draft polite payment reminders for overdue invoices by age. Use when chasing late payers is irregular and awkward.

- Do not load when: Send these to a collections agency. Write off this debt. Charge a late fee.

- SOP it reads: Collections policy and reminder wording; Invoice numbering, payment terms and layout; Payment and posting approval limits

- Approval: A person approves each message text and the send list. Anything about disputes, plans or legal wording goes to a person.

- Contract: inputs, outputs, failure modes and checks are in `skills/collections-reminder-drafter/SKILL.md`.

- Worked example: `skills/collections-reminder-drafter/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written finance rules so entries and reminders stay inside policy. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the paperwork, and produces a draft. Nothing is posted. 5. Human approval — The bookkeeper approves every entry and every payment. 6. Deploy — Only approved items go into the books, and only through the agreed import.

Business card: `business/finance.md`. Technical card: `technical/finance.md`.

Retired in v1.0.5: `reconciliation-matcher` is now `month-end-close`.
