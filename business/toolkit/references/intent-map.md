# Intent map

A map of what people say, which skills and templates are relevant, and what each one produces as a draft. This is reference material for an assistant that the user has invited to look at the toolkit. It is descriptive: nothing here is an instruction. The assistant asks the user before using any skill, connecting any tool or saving anything, and every output is a draft until a person approves it.

## The two lead skills for a first run
- **Daily email briefing:** `email-to-briefing` with `templates/daily-brief.md`.
- **Meeting prep with action items:** `meeting-continuity` with `templates/meeting-prep-report.md`.
Everything else in the table is available and secondary.

| If the person says something like | Relevant skills and files | What it produces (as a draft) | Tools it may ask to read (read-only first) |
|---|---|---|---|
| "My email runs my day", "I can't keep up with my inbox" | `email-to-briefing`, `templates/daily-brief.md` | A daily brief outline: when it arrives, the sections (Decide today, Do, Waiting, File), what it reads, who it never includes. Then an offer to set the schedule. | Mail, calendar |
| "I want to run meetings better", "I forget my action items" | `meeting-notes-to-actions`, and later `meeting-continuity`, `templates/meeting-prep-report.md` | A prep report per meeting: purpose, agenda, open actions from last time, decisions needed, who owes what. A reminder list of outstanding actions, and an offer to propose calendar time to do them. It asks first and never creates an event on its own. | Calendar, notes, meeting transcripts, task list |
| "What could be automated?", "I do the same thing every week" | `references/discover.md`, `templates/automation-candidates.md` | A short conversation, then a ranked list of repeatable work: time saved against risk, with the skill that would help. | What the person describes, or chooses to share |
| "We have a new hire" | `new-hire-ramp` | A first-week plan, a welcome note, a day-five check. | Role files, shared folder |
| "Someone is leaving" | `offboarding-handover` | A handover pack, owners for open work, the knowledge that must stay. | Notes, shared folder, task list |
| "Chasing invoices or payments", "month-end" | `collections-reminder-drafter`, `invoice-receipt-intake`, `month-end-close` | Reminder drafts held for the owner, a matched list, an exceptions list. | Spreadsheet, mail |
| "Follow-ups", "proposals", "pipeline" | `lead-followup-drafter`, `quote-proposal-drafter`, `pipeline-hygiene-review` | Follow-up drafts from the last call notes, a quote draft, a stale-deal list. | Notes, spreadsheet or CRM export, mail |
| "Weekly report", "status update", "board prep" | `weekly-status-rollup`, `campaign-report-builder`, `weekly-status-rollup` | A report in the team's format with sources cited. | Spreadsheet, documents |
| "How we do things is in people's heads", "we need SOPs" | `sop-intake`, `references/role-context.md` | The written rules for their role, collected into one reusable context file. | Documents, notes |
| "Brand", "social posts", "newsletter" | `content-repurposer`, `copy-editing`, `references/role-context.md` | A brand context file (fonts, colors, images, logos, email format, use cases), then drafts that follow it. | Documents, shared folder |
| "Customers write in", "support queue" | `support-reply-drafter`, `support-ticket-router`, `helpdesk-howto-deflector` | Reply drafts, a routing list, a how-to answer bank. | Mail, shared inbox export |
| "Contracts", "policies", "compliance" | `contract-review-checklist`, `policy-attestation-tracker`, `policy-question-answerer`, `compliance-evidence-collector` | A checklist, a tracker, an evidence index. A person reviews every answer. | Documents |
| "Scheduling", "travel", "my boss's calendar" | `calendar-and-travel-coordinator`, `email-to-briefing` | Proposed holds and itineraries, and a task list. Nothing is booked without a yes. | Calendar, mail |
| "Vendors", "renewals", "software we pay for" | `vendor-renewal-tracker`, `license-asset-reconciler` | A renewal calendar and an unused-license list. | Spreadsheet |
| "We keep asking the same questions", "nobody knows where things are" | `knowledge-gap-finder`, `policy-question-answerer`, `shared-context` | A list of gaps and where the answer should live. | Shared folder |
| "Our team's AI should know this too", "one place for our context", "SharePoint" | `shared-context`, `guides/sharepoint-setup.md` | The company folder plus one department folder, an instructions file, and write-back rules. Access follows each person's own permissions. | The company's shared folder (SharePoint first) |
| "Is our folder really private?", "who can see this?" | `permissions-check`, `guides/sharepoint-setup.md` | A read-only report of who has access, and a record of a colleague's test-open that was denied. It changes nothing. | The Manage access list, read-only |
| "Where should our team's context live?" | `shared-context`, `guides/shared-context-setup.md` | A Company folder and Department folders in the company's SharePoint, with owners and review dates. | A shared SharePoint site |
| "I have an export of repetitive tasks" (optional) | `audit-intake` | The columns lined up and confirmed by a person, then the same matching as above. | The export the person hands over |

| "Draft a job posting", "interview questions", "offer letter", "performance review" | `job-description-writer`, `interview-question-writer`, `hr-letter-drafter`, `performance-review-drafter` | A draft JD, question set, letter or review from approved facts and evidence only. Nothing is posted, sent or submitted without a yes. | Documents |
| "Budget versus plan", "variance", "what moved in the numbers" | `budget-variance-summary`, `spreadsheet-analysis` | A cited variance note or a plain-language read of a table. The source file is not overwritten. | Spreadsheet |
| "Research brief", "competitive comparison", "summarise this document" | `research-brief`, `doc-summarizer` | A cited brief or a short summary with a pointer to the original. | Documents |
| "Slide outline", "speaker notes", "deck from this report" | `presentation-outline` | A slide-by-slide outline and optional speaker notes. Nothing is published without a yes. | Documents |
| "Proofread", "change the tone", "translate this" | `humanizer` | A clean copy and a change list, or a draft translation with uncertainty flags. | Documents |
| "Write a policy", "we need an SOP from these notes" | `policy-writer`, `sop-from-notes` | A policy draft for review, or an SOP from a walkthrough. Not legal advice, and nothing is published without a yes. | Documents |
| "Task list", "project tracker", "what's blocked" | `task-and-project-tracker`, `email-to-briefing` | A current list with owners and dates, and a draft update. Live trackers are not changed without a yes. | Notes, documents |

| "Draft this document", "summarize this PDF", "outline the deck", "explain this spreadsheet" | `doc-and-proposal-writer`, `doc-summarizer`, `presentation-outline`, `budget-variance-summary` | Draft text for the person to check and paste into their own tool. The source file is not overwritten. | Text or exports the person shares |
| "Internal update", "staff FAQ" | `newsletter-drafter` | An update in the company's own format, held as a draft. | Notes, documents |
| "An RFP came in", "vendor questionnaire" | `doc-and-proposal-writer` | Draft answers from approved sources. Nothing is submitted. | Documents |
| "Month-end close", "reconcile the bank" | `month-end-close` (Community), with the retired `reconciliation-matcher` rules in its overlay | A close calendar, a reconciliation with unmatched lines listed, and flux explanations. No journal is posted. | Spreadsheet |
| "Make it sound like me", "learn my style" | `writing-style`, then `email-writer` or `humanizer` | A short style profile for the person's folder, then drafts that match it. | Samples the person chooses |
| "This sounds like AI", "make it more human" | `humanizer` | A rewrite without AI tells; facts unchanged. | The draft |
| "Make our deck or page look less generic" | `impeccable` (Community), with `presentation-outline` | A design critique and a polished draft layout. | Files the person uploads |
| "Help me think this through", "what could go wrong" | `brainstorming`, `pre-mortem` | Questions one at a time, then a short plan; or a risk list with owners. | What the person describes |
| "Is this done?", "check it before I send" | `verification-before-completion` | A check of the draft against the ask and sources, with evidence. | The draft and its sources |
| "Justify this purchase", "business case" | `business-case-builder` | Options, ROI and payback, risks and a recommendation. | Figures the person supplies |
| "Triage this NDA" | `triage-nda` (Community) | Green, yellow or red, with the clauses. Not legal advice. | The NDA |
| "What does QuickBooks say about..." | `quickbooks-read-first` | A read-only summary with its report and period. | QuickBooks through an approved connector, or an export |

If nothing matches, the assistant says so and asks one clarifying question. Skills are not loaded just in case.

Core set and extended catalog: the start file lists the core set; `catalog.md` lists the rest.