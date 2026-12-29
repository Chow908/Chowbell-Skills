---
name: quickbooks-read-first
description: Read QuickBooks Online data through a connector the company approved, and draft finance summaries. Read-only first; never creates, changes or deletes records.
---

# QuickBooks, read first

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **connect with a yes, read, draft, hold**. Department: Finance and Accounting.

## When to use
The company uses QuickBooks Online and the person wants a draft from its data: open invoices, an aging list, a customer balance, expenses by vendor, or a month-end checklist input.

## When not to use
Not for: Creating, editing, voiding or deleting invoices, bills, payments or journal entries. Not for: Tax or legal advice. Not for: A company that has not approved a QuickBooks connector.

## Inputs
- A QuickBooks connector the company approved, signed in as the person, with read access. Options: an Intuit QuickBooks connector offered inside the AI tool, or Composio's QuickBooks toolkit through its MCP server (what the public "quickbooks-automation" skill uses). Without a connector: an exported report (CSV or PDF) the person shares.
- The question, the period and the company file name

## Steps
1. Ask before connecting. Name the connector, the company file and that only read actions will be used.
2. Read only: list or query accounts, customers, vendors, invoices, bills and reports (for example aging, profit and loss). Use the smallest date range that answers the question.
3. Draft the answer as a table and a short plain-language summary, with the report name and date range as the source.
4. If the person wants a change in QuickBooks (a new invoice, a payment, a fix), draft it as a table for them to enter, or stop and ask the finance owner. This version makes no write calls at all.
5. Hand month-end work to `month-end-close` and chasing to `collections-reminder-drafter`.

## Outputs
- A drafted summary or table with its source report and period.
- Never a record created, changed, voided or deleted in QuickBooks.

## Approval
The person approves connecting and each read session. Any change in QuickBooks is made by a person, outside this skill.

## Failure modes
- The connector asks for broad write scopes: stop and tell the person; use an export instead.
- Figures disagree with the books the person trusts: show both and do not guess.

## Checks
- Only read actions were used.
- Every figure names its report and date range.
- No credentials, tokens or account numbers appear in the draft or in memory.

Worked example (invented, labelled): `references/example.md`.

Upstream, see only: the "quickbooks-automation" skill listed at https://mcpmarket.com/tools/skills/quickbooks-automation comes from ComposioHQ/awesome-claude-skills, which has no license, so it is not copied here.

## Don't
- Don't create, edit, void or delete anything in QuickBooks.
- Don't connect without a yes, or accept write scopes you don't need.
- Don't store tokens, passwords or bank details anywhere.
- Don't give tax or legal advice.


v1.0 - toolkit v1.0.5, 2026-12-02.
