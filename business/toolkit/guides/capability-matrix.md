# Capability matrix: what each AI can read, and what to do when it cannot

Platforms differ, and plans, workspace settings and administrators change what is switched on. The table below says what is typically offered, not a guarantee, and it avoids product claims that cannot be checked. Before relying on a connection, run a one-minute test: ask the AI to list the titles of three recent items from that source. If it cannot, use the fallback column. The fallback always works, in any chat AI, with no connector.

Last reviewed: 2026-12-02. See `guides/install-paths.md` for links to each vendor's documentation.

## By source

| What the skill reads | Claude | Copilot | ChatGPT | Fallback that always works |
|---|---|---|---|---|
| Mail | A connector may be available if your workspace enables it | Microsoft 365 mail the signed-in person can open, if the licence includes Copilot | A connector (app) may be available if your workspace enables it | Paste an inbox summary: sender, subject, one line each, names removed |
| Calendar | A connector may be available if your workspace enables it | Microsoft 365 calendar the person can open, if the licence includes Copilot | A connector (app) may be available if your workspace enables it | Paste this week's agenda |
| Documents and SharePoint | Microsoft 365 connector, acting as the signed-in person, if an administrator enables it | Content the person can already open; SharePoint can be a knowledge source in a Copilot Studio agent | SharePoint app, acting as the signed-in account, if an administrator enables it | Upload or paste the document |
| Spreadsheets | Upload the file or paste rows | Files the person can open in Microsoft 365, or paste rows | Upload the file or paste rows | Paste five rows at a time, names removed |
| Meeting notes and transcripts | Upload or paste | Meeting recaps and transcripts the person can open, where the organization has them on | Upload or paste | Paste the notes |
| Shared folders (Company and Departments) | Project knowledge, or the Microsoft 365 connector | Agent knowledge sources (SharePoint site or folder) | Project or GPT files, or the SharePoint app | Paste the Company files and your department context.md |

## By skill

The "Reads" column is inferred from each skill's name and description. The skill's own Inputs section is the source of truth. A person approves every draft, whichever route the input took.

| Skill | Reads | If there is no connector |
|---|---|---|
| `email-to-briefing` (lead skill; daily briefing and email triage) | Mail, Calendar, tasks | paste an inbox summary (sender, subject, one line each, names removed), including sent items if you can; paste today's agenda and open tasks |
| `meeting-notes-to-actions` (lead skill) | Meeting notes | paste the meeting notes or the transcript |
| `meeting-continuity` | Calendar, Meeting notes | paste this week's agenda; paste the meeting notes or the transcript |
| `access-request-handler` | Documents | upload or paste the document |
| `audit-intake` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `chief-of-staff` | Mail, Calendar, Shared folder | paste an inbox summary, this week's agenda, and a short list of open loops |
| `email-writer` | Mail, Documents | paste the thread and two or three short emails in the person's tone, or the brand notes |
| `follow-up-tracker` | Mail, Meeting notes | paste the week's notes and any sent follow-ups |
| `meeting-scheduler` | Calendar | paste free/busy, or two or three times the person can already offer |
| `decision-log` | Meeting notes, Documents | paste the decision or the notes it came from |
| `doc-summarizer` | Documents | upload or paste the document, or the relevant pages |
| `skill-improver` | Shared folder | paste the skill name, the version, and what went wrong in the run |
| `docx` (Community) | Documents, files | upload the .docx, or paste the approved text; the assistant returns a new file for you to check |
| `xlsx` (Community) | Spreadsheet, files | upload a copy of the workbook or paste the table |
| `pptx` (Community) | Documents, files | upload the deck or template copy, and paste the approved outline |
| `pdf` (Community) | Documents, files | upload the PDF; for a form, paste the details to fill |
| `internal-comms` (Community) | Documents, Mail | paste the notes and one past update in the company's format |
| `copy-editing` (Community) | Documents | paste the copy and any words that must stay unchanged |
| `meeting-analyzer` (Community) | Meeting notes | paste or upload your own transcript (.vtt, .srt or .txt) |
| `rfp-responder` (Community) | Documents | paste or upload the RFP and your approved answer library |
| `month-end-close` (Community) | Spreadsheet | paste or upload the close checklist, the GL export and the bank statement as CSV |
| `task-and-project-tracker` | Documents, Meeting notes | paste the notes, actions and any tracker export |
| `doc-and-proposal-writer` | Documents | paste the brief and a template or a recent approved example |
| `presentation-outline` | Documents | paste the brief or the source report |
| `spreadsheet-analysis` | Spreadsheet | paste the table, or upload a copy of the sheet |
| `research-brief` | Documents | paste or upload the approved sources |
| `newsletter-drafter` | Documents, Mail | paste the approved stories and last issue |
| `job-description-writer` | Documents | paste the must-haves, the template, and any approved pay range |
| `interview-question-writer` | Documents | paste the job description and the interview stage |
| `hr-letter-drafter` | Documents | paste the approved terms and the house template |
| `performance-review-drafter` | Documents | paste the manager's notes, examples and the review form |
| `budget-variance-summary` | Spreadsheet | paste the plan and actuals table |
| `policy-writer` | Documents | paste the intent, current practice and the policy template |
| `calendar-and-travel-coordinator` | Calendar | paste this week's agenda |
| `campaign-report-builder` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `candidate-screen-summarizer` | Documents | upload or paste the document |
| `collections-reminder-drafter` | Mail, Spreadsheet | paste an inbox summary (sender, subject, one line each, names removed); paste the rows, five at a time, names removed, or upload the file |
| `compliance-evidence-collector` | Mail, Documents | paste an inbox summary (sender, subject, one line each, names removed); upload or paste the document |
| `content-repurposer` | Mail, Documents | paste an inbox summary (sender, subject, one line each, names removed); upload or paste the document |
| `contract-review-checklist` | Documents | upload or paste the document |
| `feedback-themer` | Mail, Documents | paste an inbox summary (sender, subject, one line each, names removed); upload or paste the document |
| `helpdesk-howto-deflector` | Mail, Documents | paste an inbox summary (sender, subject, one line each, names removed); upload or paste the document |
| `invoice-receipt-intake` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `knowledge-gap-finder` | Documents | upload or paste the document |
| `lead-followup-drafter` | Mail | paste an inbox summary (sender, subject, one line each, names removed) |
| `license-asset-reconciler` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `new-hire-ramp` | Meeting notes, Documents | paste the meeting notes or the transcript; upload or paste the document |
| `offboarding-handover` | Meeting notes, Documents | paste the meeting notes or the transcript; upload or paste the document |
| `permissions-check` | Shared folder | paste the Company files and your department context.md |
| `pipeline-hygiene-review` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `policy-attestation-tracker` | Mail, Spreadsheet, Documents | paste an inbox summary (sender, subject, one line each, names removed); paste the rows, five at a time, names removed, or upload the file; upload or paste the document |
| `policy-question-answerer` | Mail, Documents | paste an inbox summary (sender, subject, one line each, names removed); upload or paste the document |
| `project-risk-register-updater` | Documents | upload or paste the document |
| `quote-proposal-drafter` | Documents | upload or paste the document |
| `shared-context` | Shared folder | paste the Company files and your department context.md |
| `sop-from-notes` | Documents | upload or paste the document |
| `sop-intake` | Documents | upload or paste the document |
| `support-reply-drafter` | Mail | paste an inbox summary (sender, subject, one line each, names removed) |
| `support-ticket-router` | Mail | paste an inbox summary (sender, subject, one line each, names removed) |
| `toolkit-router` | What the person says | Nothing to connect: just describe what you need |
| `vendor-renewal-tracker` | Spreadsheet, Documents | paste the rows, five at a time, names removed, or upload the file; upload or paste the document |
| `weekly-status-rollup` | Spreadsheet | paste the rows, five at a time, names removed, or upload the file |
| `writing-style` | Mail, Documents | paste three to five samples you choose |
| `quickbooks-read-first` | QuickBooks (through an approved connector) | export the report as CSV or PDF and upload it |
| `business-case-builder` | Spreadsheet, Documents | paste the costs, quotes and estimates |
| `humanizer` | Documents | paste the draft |
| `impeccable` | Documents, web page drafts | upload screenshots or paste the page or deck text |
| `brainstorming` | What the person describes | talk it through in the chat |
| `verification-before-completion` | The draft and its sources | paste both |
| `product-marketing` | Documents | paste notes on audience, offer and voice |
| `copywriting` | Documents | paste the brief and approved facts |
| `copy-editing` | Documents | paste the text |
| `launch` | Documents, calendar | paste the launch facts and dates |
| `customer-research` | Documents, transcripts | paste notes or survey results, names removed |
| `public-relations` | Documents | paste the approved fact sheet and quotes |
| `call-prep` | CRM, mail, calendar | paste the account notes and last emails |
| `triage-nda` | Documents | upload or paste the NDA |
| `pre-mortem` | Documents | paste the plan |
| `prioritization-frameworks` | Spreadsheet, Documents | paste the list |
| `retro` | Meeting notes | paste the notes |
| `swot-analysis` | Documents | paste the facts and sources |

The daily email briefing, with no mail connector: paste an inbox summary and today's agenda, and the AI drafts the same brief outline. Meeting prep with action items, with no calendar or notes connector: paste last time's notes and the agenda, and the AI drafts the same prep report and reminder list.

## Scheduling the filer


Approved `skill-change` notes are applied the same way: by the weekly manual filer run, or by an optional schedule, and only after a yes. Overlay paths live in the company's folder, never in the published skill.

## Community skills and files

The community skills for Word, Excel, PowerPoint and PDF files work best where the assistant can read and create files (for example Claude with file creation, or ChatGPT with file uploads). Where it cannot, it drafts the content in the chat and the person builds the file. Upstream scripts for those four skills are not bundled; the assistant asks before installing or running anything.
