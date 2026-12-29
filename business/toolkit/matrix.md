# Department to skills matrix

Business columns are for stakeholders. Technical columns are for whoever sets this up. Do not publish a time you have not measured. SOP columns show what we ask the department for, and what each skill is allowed to read once it is approved.

Load modules through `SKILL.md` (the router) so an agent reads only the departments and workflows that apply.

## Sales

Goal: Win and keep customers. Stakeholder: Sales lead. Also in the current kit: `comms-drafter`.

SOP we ask for: Give us the SOP for how you sell: the voice and sign-off you use, when and how you follow up, what you may promise, prices and discount limits, proposal templates, and how pipeline stages are defined.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Leads go quiet because follow-up depends on who remembers.](business/sales.md#lead-followup-drafter) | Use your own numbers. | Every open lead gets a specific, timely follow-up draft each week; reps spend time on calls. | [`lead-followup-drafter`](technical/sales.md#lead-followup-drafter) | Follow-up voice and signature; Follow-up cadence and do-not-contact rules; Claims and promises that may be made | CRM export (read-only) or a weekly CSV; mail drafts folder (create draft only) | follow-up, chasing leads, CRM updates, cold leads | A person approves each message text before anything is sent. |
| [Quotes take hours and vary from person to person.](business/sales.md#quote-proposal-drafter) | Use your own numbers. | A first draft with consistent wording, fewer pricing mistakes. | [`quote-proposal-drafter`](technical/sales.md#quote-proposal-drafter) | Quote and proposal templates; Price list rules and discount approval limits; Claims and promises that may be made | Template file, price list sheet (read-only), optional document export | writing quotes, proposals, pricing sheets, estimates | A person reviews prices, scope and terms and approves before the proposal leaves the company. |
| [Nobody trusts the pipeline numbers, so forecasts are guesses.](business/sales.md#pipeline-hygiene-review) | Use your own numbers. | A short, honest change list each week; reviews start from clean data. | [`pipeline-hygiene-review`](technical/sales.md#pipeline-hygiene-review) | CRM stage definitions and hygiene rules | CRM export (read-only) | CRM cleanup, pipeline review, forecast prep, duplicate deals | A person approves every merge, stage change or close before the CRM is edited. |

## Marketing

Goal: Create demand and reach. Stakeholder: Marketing lead. Also in the current kit: `comms-drafter`.

SOP we ask for: Give us the SOP of all your marketing text, colors, fonts, logos, the use cases where each is used, and email formatting.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [One piece of content takes days to spread across channels.](business/marketing.md#content-repurposer) | Use your own numbers. | Channel drafts the same afternoon; the editor reviews instead of rewriting. | [`content-repurposer`](technical/marketing.md#content-repurposer) | Brand voice and marketing copy rules; Color palette; Fonts; Logos; Use cases and channels; Email formatting | Source files or a shared folder; drafts saved as documents | social posts, newsletter, rewriting content, channel versions | A person approves every draft before publishing or scheduling. |
| [Reporting eats the time meant for improving campaigns.](business/marketing.md#campaign-report-builder) | Use your own numbers. | A report draft ready for review. The meeting is for decisions. | [`campaign-report-builder`](technical/marketing.md#campaign-report-builder) | Use cases and channels; Color palette; Fonts; Brand voice and marketing copy rules | CSV exports from ad, email and web tools (read-only) | reporting, monthly report, copying numbers, dashboards | A person checks the numbers and notes before the report is shared outside the team. |
| [Review rounds fix the same style problems again and again.](business/marketing.md#brand-voice-checker) | Use your own numbers. | Fewer review rounds and one consistent voice. | [`brand-voice-checker`](technical/marketing.md#brand-voice-checker) | Brand voice and marketing copy rules; Use cases and channels; Email formatting | Style guide file; drafts as text | review rounds, style corrections, brand consistency, editing | The writer accepts or rejects each change; nothing is replaced automatically. |

## Customer Support

Goal: Answer and keep customers happy. Stakeholder: Support lead. Also in the current kit: `triage`, `triage-feedback`.

SOP we ask for: Give us the SOP for how you talk to customers: tone, what you may promise, refunds and credits, how tickets are prioritised, when to escalate, and how personal data is handled.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Agents retype the same answers; replies vary in quality.](business/support.md#support-reply-drafter) | Use your own numbers. | Faster first replies and consistent answers; agents handle the hard cases. | [`support-reply-drafter`](technical/support.md#support-reply-drafter) | Customer tone of voice; Refund, credit and make-good policy; Approved macros and signatures; Personal data in tickets; Known issues and prohibited commitments | Helpdesk read access; drafts as internal notes | answering customers, FAQ replies, canned responses, email support | An agent reads and approves each reply before it is sent. |
| [Tickets wait while someone reads and sorts them first.](business/support.md#support-ticket-router) | Use your own numbers. | Tickets reach the right person with urgency set. | [`support-ticket-router`](technical/support.md#support-ticket-router) | Escalation rules; Priority and response targets; Known issues and prohibited commitments | Helpdesk read access; optional write of a suggested label | sorting tickets, triage, assigning tickets, inbox sorting | A lead approves routing changes and any merge or close; urgent tickets also notify a person immediately. |
| [The same questions return every week because the answer is not written down.](business/support.md#knowledge-gap-finder) | Use your own numbers. | Fewer repeat tickets and a help center that grows from real questions. | [`knowledge-gap-finder`](technical/support.md#knowledge-gap-finder) | Approved macros and signatures; Known issues and prohibited commitments; Customer tone of voice | Helpdesk export (anonymised); help center files | repeat questions, help center, documentation gaps, knowledge base | A subject expert confirms and approves each article before it is published. |

## Finance and Accounting

Goal: Get paid, pay right, close the books. Stakeholder: Finance lead or bookkeeper.

SOP we ask for: Give us the SOP for how money is recorded and chased: the chart of accounts, invoice and payment rules, approval limits, vendor setup, collections wording, and the month-end calendar.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Paperwork is retyped by hand and mistakes slip in.](business/finance.md#invoice-receipt-intake) | Use your own numbers. | Entry-ready tables with exceptions flagged; fewer duplicate payments. | [`invoice-receipt-intake`](technical/finance.md#invoice-receipt-intake) | Chart of accounts and coding rules; Invoice numbering, payment terms and layout; Vendor onboarding rules; Payment and posting approval limits; Tax and recognition notes | Shared inbox or folder of PDFs (read-only); accounting import file (no posting) | invoice entry, receipts, data entry, accounts payable | A person approves every entry and every payment. |
| [Month-end reconciling is hours of line-by-line checking.](business/finance.md#reconciliation-matcher) | Use your own numbers. | Differences listed with likely reasons in minutes; accountants decide. | [`reconciliation-matcher`](technical/finance.md#reconciliation-matcher) | Chart of accounts and coding rules; Month-end calendar and matching rules; Document retention | Two CSV exports (read-only) | reconciliation, month-end, matching spreadsheets, bank rec | A person approves every adjusting entry. |
| [Late payments are chased irregularly, hurting cash flow.](business/finance.md#collections-reminder-drafter) | Use your own numbers. | Consistent, polite reminders on a schedule; faster payment. | [`collections-reminder-drafter`](technical/finance.md#collections-reminder-drafter) | Collections policy and reminder wording; Invoice numbering, payment terms and layout; Payment and posting approval limits | Aged receivables export (read-only); mail drafts | chasing payments, overdue invoices, accounts receivable, collections | A person approves each message text and the send list. |

## HR and People

Goal: Hire, onboard and support staff. Stakeholder: HR lead. Also in the current kit: `onboard-role`.

SOP we ask for: Give us the SOP for how you hire and support people: fair hiring rules, how job criteria are written, the onboarding sequence, which policies may be quoted, and how personal data is handled.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Screening a stack of applications takes days and is uneven.](business/hr.md#candidate-screen-summarizer) | Use your own numbers. | Evidence-based summaries in a day; people spend time interviewing. | [`candidate-screen-summarizer`](technical/hr.md#candidate-screen-summarizer) | Fair hiring rules; Job criteria format; Personal data handling | Applicant exports (read-only); no write access to the applicant system | resume screening, shortlisting, applications, hiring | A person makes every decision to reject, interview or hire. |
| [Each new hire needs the same coordination, and things get missed.](business/hr.md#employee-onboarding-checklist) | Use your own numbers. | Nothing missed; new hires productive sooner. | [`employee-onboarding-checklist`](technical/hr.md#employee-onboarding-checklist) | Onboarding sequence; Offer and contract approval path; Time-off and benefits facts; Personal data handling | Role files; calendar and task tool (create tasks only after approval) | new hire, onboarding, first week, access for new staff | A person approves access requests and the welcome message before they are sent. |
| [HR answers the same policy questions all day.](business/hr.md#policy-question-answerer) | Use your own numbers. | Staff get instant, sourced answers; HR handles the cases that need judgment. | [`policy-question-answerer`](technical/hr.md#policy-question-answerer) | Policy library; Time-off and benefits facts; Personal data handling | Policy documents (read-only); chat or email intake | HR questions, policy questions, leave requests, benefits questions | Anything about pay, discipline, medical, legal or an exception goes to a person; a person approves any reply that applies policy to a named individual. |

## Operations

Goal: Keep the work flowing. Stakeholder: Operations lead. Also in the current kit: `daily-capture`, `runbook-writer`.

SOP we ask for: Give us the SOP for how work runs day to day: how processes are written, vendor and renewal rules, the weekly status format, change control, and how delays are escalated.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Key processes live in one person's head.](business/ops.md#sop-from-notes) | Use your own numbers. | Written, owned procedures anyone can follow. | [`sop-from-notes`](technical/ops.md#sop-from-notes) | How processes are written and owned; Change control for live processes; Safety and quality gates | Notes folder; transcripts; document store | documenting processes, training others, single point of knowledge, SOPs | The process owner walks through the SOP and approves it before it is shared as the official version. |
| [Contracts and subscriptions renew automatically and nobody notices.](business/ops.md#vendor-renewal-tracker) | Use your own numbers. | No surprise renewals; spend matches use. | [`vendor-renewal-tracker`](technical/ops.md#vendor-renewal-tracker) | Vendor contract and renewal rules; Change control for live processes | Vendor list sheet; optional accounting export for spend (read-only) | renewals, subscriptions, contracts expiring, software spend | A person decides every renewal or cancellation; cancellations and payments are never sent by this skill. |
| [Someone chases updates every week to write one report.](business/ops.md#weekly-status-rollup) | Use your own numbers. | Report drafted from what people already wrote; blockers visible. | [`weekly-status-rollup`](technical/ops.md#weekly-status-rollup) | Status report format; Outage and delay escalation | Shared notes or task tool (read-only) | status reports, weekly update, chasing updates, reporting | The report owner approves the report before it is shared. |

## IT

Goal: Keep systems working and secure. Stakeholder: IT lead or the person who fixes it. Also in the current kit: `alert-to-ticket`, `runbook-builder`, `runbook-writer`.

SOP we ask for: Give us the SOP for how systems are kept safe and usable: who gets which access, password and device rules, approved software, how assets are tracked, and how how-to articles are written.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Access changes are handled ad hoc, leaving gaps and leftovers.](business/it.md#access-request-handler) | Use your own numbers. | Consistent, approved access changes and clean leaver offboarding. | [`access-request-handler`](technical/it.md#access-request-handler) | Access request and role matrix; Password, MFA and device rules; Data classification | Role files; directory export (read-only); ticket tool | new accounts, offboarding, access requests, permissions | The system owner approves every access change, and a person makes it. |
| [Nobody knows what licenses and devices exist or who has them.](business/it.md#license-asset-reconciler) | Use your own numbers. | One accurate list; savings found and security gaps closed. | [`license-asset-reconciler`](technical/it.md#license-asset-reconciler) | Approved software list; Asset tagging and inventory rules; Access request and role matrix | Directory, device and license exports (read-only) | license tracking, asset tracking, unused software, inventory | A person approves any license removal, device recovery or purchase. |
| [The helpdesk answers the same how-to questions every day.](business/it.md#helpdesk-howto-deflector) | Use your own numbers. | Routine questions answered fast; technicians focus on real problems. | [`helpdesk-howto-deflector`](technical/it.md#helpdesk-howto-deflector) | How-to article format; Password, MFA and device rules; Approved software list | Guides folder; helpdesk read access | how-to tickets, password help, routine IT questions, helpdesk | A technician approves replies in the first weeks; anything touching security or access is always handled by a person. |

## Legal and Compliance

Goal: Stay within the rules. Stakeholder: Compliance owner or counsel. Also in the current kit: `record-decision`.

SOP we ask for: Give us the SOP for how you stay within the rules: the contract playbook, who may sign, how policies are attested, what counts as evidence, and when to involve counsel.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Every contract starts with the same slow manual read.](business/legal.md#contract-review-checklist) | Use your own numbers. | Lawyers start from a flagged checklist and spend time on judgment. | [`contract-review-checklist`](technical/legal.md#contract-review-checklist) | Contract playbook; Who may sign, and at what value; Approved legal language; When to involve counsel | Contract files (read-only); checklist document | contract review, reading agreements, clause checking, vendor contracts | A qualified person (lawyer or authorised signer) reviews and decides. |
| [Chasing policy sign-offs and training completion is manual.](business/legal.md#policy-attestation-tracker) | Use your own numbers. | Clear completion status and consistent reminders. | [`policy-attestation-tracker`](technical/legal.md#policy-attestation-tracker) | Policy attestation cadence; Approved legal language | Roster and sign-off records (read-only) | policy sign-off, training records, compliance tracking, attestations | A person approves reminder wording and any escalation to managers or HR. |
| [Audits and customer reviews cause a scramble for evidence.](business/legal.md#compliance-evidence-collector) | Use your own numbers. | Evidence index ready year-round; reviews take days, not weeks. | [`compliance-evidence-collector`](technical/legal.md#compliance-evidence-collector) | Evidence standards; Retention and privilege rules; Policy attestation cadence | Evidence folders (read-only); questionnaire files | audit prep, security questionnaires, compliance evidence, vendor reviews | A person reviews every answer and evidence item before it goes to an auditor or customer. |

## Product and Projects

Goal: Deliver what was promised. Stakeholder: Product or project lead. Also in the current kit: `project-steward`, `record-decision`, `verify-before-done`.

SOP we ask for: Give us the SOP for how work is planned and closed: the action-item format, risk scoring, how feedback is grouped, the definition of done, and who is told about changes.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Action items from meetings get lost, so work stalls.](business/product.md#meeting-notes-to-actions) | Use your own numbers. | Clear owners and dates after a meeting. | [`meeting-notes-to-actions`](technical/product.md#meeting-notes-to-actions) | Meeting notes and action format; Who is informed | Notes or transcript files; task tool (create tasks only after approval) | meeting notes, action items, follow-up emails, minutes | A person approves the follow-up message and any tasks created in a tracker. |
| [The risk log is stale, so surprises arrive late.](business/product.md#project-risk-register-updater) | Use your own numbers. | A current, owned risk list reviewed weekly. | [`project-risk-register-updater`](technical/product.md#project-risk-register-updater) | Risk scoring rules; Who is informed; Definition of done | Register file or sheet; notes folder | risk log, project risks, issue tracking, status | The project owner approves each change before the register is updated. |
| [Feedback is scattered, so decisions rely on the loudest voice.](business/product.md#feedback-themer) | Use your own numbers. | A clear, evidence-backed view of what customers need. | [`feedback-themer`](technical/product.md#feedback-themer) | Feedback taxonomy and privacy; Roadmap and request intake; Who is informed | Survey and ticket exports (anonymised, read-only) | customer feedback, survey analysis, feature requests, reading comments | A product owner reviews themes before they influence decisions or are shared with customers. |

## Leadership and Admin

Goal: Decide with good information. Stakeholder: Owner or executive. Also in the current kit: `morning-brief`, `record-decision`.

SOP we ask for: Give us the SOP for how the office is run: how the inbox is triaged, what the weekly brief must contain, calendar and travel rules, spending authority, and what is confidential.

| Business: problem | Business: cost | Business: outcome | Skill | SOP sections the skill reads | Technical: integrations | Technical: keywords | Approval point |
|---|---|---|---|---|---|---|---|
| [Email decides the day instead of priorities.](business/leadership.md#inbox-triage-to-tasks) | Use your own numbers. | A short, ranked plan each morning; drafts ready. | [`inbox-triage-to-tasks`](technical/leadership.md#inbox-triage-to-tasks) | Inbox tags and response times; Confidential vs shareable; Decision log format | Inbox export (read-only) or a read-only mailbox connector; drafts folder | email overload, inbox triage, email to tasks, reply backlog | A person reads and sends every reply; tasks are only created in a tracker after approval. |
| [Leaders ask for the same summary every week and it takes hours.](business/leadership.md#leadership-brief-builder) | Use your own numbers. | A consistent one-page brief with decisions surfaced. | [`leadership-brief-builder`](technical/leadership.md#leadership-brief-builder) | Weekly brief template; Confidential vs shareable; Decision log format | KPI exports; status reports; risk register (read-only) | weekly summary, leadership reporting, KPI reports, board prep | The brief owner approves it before it goes to anyone else. |
| [Scheduling and travel arrangements eat admin time.](business/leadership.md#calendar-and-travel-coordinator) | Use your own numbers. | Ready options; a persons approve and book. | [`calendar-and-travel-coordinator`](technical/leadership.md#calendar-and-travel-coordinator) | Calendar and travel policy; Spending authority; Signature and letterhead | Calendar free/busy (read-only); policy document | scheduling, booking travel, calendar, admin requests | A person approves every invitation sent and every booking or payment. |

## Shared workflows

Load these only when the work actually looks like them. They sit in `references/workflows/` and as skills, and they reuse department SOP packs rather than inventing new rules.

| Business: problem | Business: cost | Business: outcome | Skill | Technical: integrations | Approval point |
|---|---|---|---|---|---|
| [What was written before a meeting, and what was decided in it, live in different places and get lost.](business/shared-workflows.md#meeting-continuity) | Use your own numbers. | The same thread runs from notes, into the meeting, and back into notes and tasks, with a person approving each hop. | [`meeting-continuity`](technical/shared-workflows.md#meeting-continuity) | Notes export or section file (read-only); meeting invite or attendee list (read-only); task tool (propose tasks only after approval); mail drafts for the follow-up | A person approves the agenda before it is shared, and approves every task and follow-up before it is created or sent. |
| [The inbox decides the day, so priorities wait and confidential notes sit next to newsletters.](business/shared-workflows.md#email-to-briefing) | Use your own numbers. | A briefing the person can approve: decisions, work, waiting, and a private list. Email becomes an input, not the plan. | [`email-to-briefing`](technical/shared-workflows.md#email-to-briefing) | Mailbox export or saved .eml/.mbox subset (read-only); brief template; task tool (propose only after approval). No live mailbox connection. | The person approves the briefing and any tasks before they are created, and reads every confidential item themselves. |
| [A new hire spends weeks asking where things live, while the people who know are busy.](business/shared-workflows.md#new-hire-ramp) | Use your own numbers. | Day one starts with the approved SOP pack and the decision log. The first week is a guided path, and the first piece of real work is scheduled, not hoped for. | [`new-hire-ramp`](technical/shared-workflows.md#new-hire-ramp) | Approved SOP packs (read-only); decision log or handover folder (read-only); HR start-date file (read-only); access requests drafted for a person. No write to the directory. | The manager approves the week plan and the welcome message. |
| [When someone leaves, their work, decisions and unwritten context leave with them.](business/shared-workflows.md#offboarding-handover) | Use your own numbers. | A handover pack and an updated shared knowledge base. The company keeps the work and the context. Access changes wait for a person. | [`offboarding-handover`](technical/shared-workflows.md#offboarding-handover) | Notes, decision log and work lists (read-only); knowledge base (propose a change list only); directory and vendor portals (checklist only, no live changes) | The manager approves the handover pack and every knowledge-base change. |

## Starting point

Open `SKILL.md` (the router). It asks what you need help with, then loads only the modules that apply. `audit-intake` is optional and maps an export of repetitive tasks if you have one. `sop-intake` requests, inventories and gets approval for each department pack.
