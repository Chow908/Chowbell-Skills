# Finance and Accounting: business card

For: Finance lead or bookkeeper. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Get paid, pay right, close the books.

[Technical side for Finance and Accounting](../technical/finance.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/finance.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how money is recorded and chased: the chart of accounts, invoice and payment rules, approval limits, vendor setup, collections wording, and the month-end calendar.

- **Chart of accounts and coding rules** — Account list, how invoices and receipts are coded, and common exceptions.
- **Invoice numbering, payment terms and layout** — Numbering, due dates, required fields, and the official document layout.
- **Payment and posting approval limits** — Who may approve a payment or an adjusting entry, and at what amount.
- **Vendor onboarding rules** — What is required before a supplier is paid, and who signs that off.
- **Collections policy and reminder wording** — Age bands, tone per band, when to stop, and words that must never be used.
- **Month-end calendar and matching rules** — Close dates, what is matched to what, and known timing differences.
- **Document retention** — How long invoices, receipts and statements are kept, and where.
- **Tax and recognition notes** — Sales tax, VAT or recognition rules a coder must follow, in the form your accountant already uses.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written finance rules so entries and reminders stay inside policy.
   - Example in: Request: chart of accounts; invoice and payment rules; approval limits; vendor setup; collections wording; month-end calendar.
   - Example out: Received and approved: accounts, invoices, close, collections, limits. Missing: vendor onboarding rules. New-vendor invoices are flagged, not posted.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The three tasks plus SOP status.
   - Example out: invoice-receipt-intake, reconciliation-matcher and collections-reminder-drafter are ready, with new vendors held.

4. **Draft run** — The skill reads the approved SOP and the paperwork, and produces a draft. Nothing is posted.
   - Example in: Four invented invoices and the approved chart of accounts.
   - Example out: An entry-ready table of three invoices. One new vendor flagged. No payment is created.

5. **Human approval** — The bookkeeper approves every entry and every payment.
   - Example in: The table and the flagged vendor.
   - Example out: Three entries approved. The new vendor is sent for setup. The skill itself posted nothing.

6. **Deploy** — Only approved items go into the books, and only through the agreed import.
   - Example in: The approved table and the bookkeeper's sign-off.
   - Example out: The bookkeeper imports the three lines. The vendor remains unpaid until onboarding is done.

<a id="invoice-receipt-intake"></a>
## Invoice and receipt intake

- **The problem:** Paperwork is retyped by hand and mistakes slip in.
- **What it eats:** Often 6 to 12 hours a week for small teams (planning assumption).
- **The outcome:** Entry-ready tables with exceptions flagged; fewer duplicate payments.
- **What rollout looks like:** Week 1: one month of old invoices. Week 2: live in parallel with manual entry.
- **SOP this skill needs:** Chart of accounts and coding rules; Invoice numbering, payment terms and layout; Vendor onboarding rules; Payment and posting approval limits; Tax and recognition notes
- **Who stays in control:** A person approves every entry and every payment. This skill never posts or pays.
- **Technical counterpart:** [invoice-receipt-intake](../technical/finance.md#invoice-receipt-intake)

<a id="reconciliation-matcher"></a>
## Reconciliation matcher

- **The problem:** Month-end reconciling is hours of line-by-line checking.
- **What it eats:** Often 8 to 16 hours a month (planning assumption).
- **The outcome:** Differences listed with likely reasons in minutes; accountants decide.
- **What rollout looks like:** Week 1: re-run last month and compare. Week 2: use at this month-end.
- **SOP this skill needs:** Chart of accounts and coding rules; Month-end calendar and matching rules; Document retention
- **Who stays in control:** A person approves every adjusting entry. The skill produces the list; it never changes either file.
- **Technical counterpart:** [reconciliation-matcher](../technical/finance.md#reconciliation-matcher)

<a id="collections-reminder-drafter"></a>
## Collections reminder drafter

- **The problem:** Late payments are chased irregularly, hurting cash flow.
- **What it eats:** Often 2 to 5 hours a week plus delayed cash (planning assumption).
- **The outcome:** Consistent, polite reminders on a schedule; faster payment.
- **What rollout looks like:** Week 1: draft for last month's overdue list. Week 2: approve and send weekly.
- **SOP this skill needs:** Collections policy and reminder wording; Invoice numbering, payment terms and layout; Payment and posting approval limits
- **Who stays in control:** A person approves each message text and the send list. Anything about disputes, plans or legal wording goes to a person.
- **Technical counterpart:** [collections-reminder-drafter](../technical/finance.md#collections-reminder-drafter)

