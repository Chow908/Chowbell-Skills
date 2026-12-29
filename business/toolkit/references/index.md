# Toolkit index
Reference for an AI assistant, shared by the user: the assistant asks the user before using any of it. For a first run, two v1 skills: `email-to-briefing` (daily email briefing) and `meeting-notes-to-actions` (meeting notes to actions). Other skills, including `meeting-continuity`, are optional. Read `SKILL.md` first (the router). Ask what the person would like help with, match it in `intent-map.md`, then open only the module that applies. Everything else stays here for later.
## How to load
1. Read the router.
2. Confirm the person's role and request (use what you already know, or ask).
3. Match the request in `intent-map.md`. To find repeatable work, follow `discover.md`.
4. Load the matching skills and department or workflow modules.
5. If a skill needs the person's rules, follow `role-context.md` and `sop-intake`. If it needs a shared company folder, load `shared-context`.
6. Do not load the rest of the toolkit just in case.
## Intent map, discovery and role context
- `intent-map.md`: what they say, what to load, what it builds.
- `discover.md`: find repeatable work, no export needed.
- `role-context.md`: what to ask each role for.
## Privacy
Process work in the company's own environment. Minimize what is read. Redact names and personal data before drafting. Never send raw company files outside the company. See `references/privacy.md`.
## An optional export
If someone hands over an export of repetitive tasks (for example from a consultant), see `references/how-to-map.md`. Invented fixtures with differently named columns: `templates/fixtures/`.
## Contracts
Every skill uses the same contract: inputs, steps, outputs, approval, failure modes, checks, and a Don't list. The shared description is in `references/contracts.md`.
## Setup skills
| Skill | Load when | Do not load when |
|---|---|---|
| `toolkit-router` | Starting out, or the request is not yet matched to a skill. | A skill is already chosen and the person has agreed to use it. |
| `sop-intake` | A department's written rules are missing, stale, or not yet approved, or someone asked for the SOP. | Every required section for the skills in play is already approved. |
| `shared-context` | The company wants one shared folder (SharePoint first) that every person's AI reads, with approved write-back. | One person only needs a one-off answer. |
| `skill-improver` | A run showed that a published skill should be tighter or more specific for this company. | The task is to edit a published skill file, or to weaken a locked rule. |
| `permissions-check` | The company wants proof that a department folder is limited to its own group. | The task is to change permissions. |
| `audit-intake` (optional) | Someone hands over an export of repetitive tasks in any format. | There is no export. Start from what the person says instead. |
## Office skills (core and extended)
A popular set of everyday office skills to start with after the two v1 skills (`email-to-briefing` and `meeting-notes-to-actions`). `chief-of-staff` orchestrates the others. Existing skills reused in the pack stay in their department tables too.

| Skill | Load when | Do not load when |
|---|---|---|
| `chief-of-staff` | The person wants daily priorities, a weekly plan, open loops or draft nudges. | The task is to send nudges or book meetings. |
| `email-writer` | A reply, follow-up, decline or ask should be drafted in the person's tone. | The task is to send the email, or to write a marketing campaign. |
| `follow-up-tracker` | Promises and waiting items should be listed, with draft follow-ups. | The task is to send the follow-ups, or CRM lead follow-up (`lead-followup-drafter`). |
| `meeting-scheduler` | Meeting times should be proposed. | The task is to book the meeting or send the invite, or to plan travel (`calendar-and-travel-coordinator`). |
| `decision-log` | A decision should be written down with owner and date. | The task is to make the decision for the person, or to edit an approved log directly. |
| `design-md` | Pages made at different times no longer match, or UI work is about to go to an agent: write down the existing look from the real CSS. | The task is to invent a new brand or copy another company's look. |
| `doc-summarizer` | A long document needs a short summary and a pointer to the original. | The task is to copy the file into the shared folders, or to summarise a mail thread (`email-summary`). |
| `task-and-project-tracker` | Open tasks or a small project need a current list, owners, dates and a draft update. | The task is to write to a live tracker without a yes, or a formal risk register (`project-risk-register-updater`). |
| `doc-and-proposal-writer` | A memo, letter or general proposal needs a first draft from a brief. | The task is to send it, or to write a priced sales quote (`quote-proposal-drafter`). |
| `presentation-outline` | A slide or deck outline, or speaker notes, should be drafted from a brief. | The task is to publish or send the deck, or to invent a figure. |
| `spreadsheet-analysis` | A table needs a plain-language read, caveats and chart requests. | The task is to overwrite the source sheet, or to change a budget. |
| `research-brief` | A research brief or competitive comparison should be drafted from approved sources. | The task is to invent a fact, or to publish the brief. |
| `newsletter-drafter` | A recurring newsletter should be drafted from approved stories. | The task is to send it, or to invent a story or quote. |
| `job-description-writer` | A job description should be drafted from the role and must-haves supplied. | The task is to post the job, or to invent pay or requirements. |
| `interview-question-writer` | Job-related interview questions and a simple score guide are needed. | The task is to decide whom to hire, or to ask about protected traits. |
| `hr-letter-drafter` | An offer letter or other HR letter should be drafted from approved terms. | The task is to send it, or to invent pay or terms. |
| `performance-review-drafter` | A performance review should be drafted from evidence the manager supplies. | The task is to submit the review, or to invent praise, criticism or a rating. |
| `budget-variance-summary` | Actuals versus plan need a plain-language variance summary. | The task is to change the budget file, or to invent a cause. |
| `policy-writer` | A workplace policy should be drafted or tightened from stated intent and practice. | The task is to publish it, invent a legal requirement, or write an SOP (`sop-from-notes`). |
| `email-to-briefing` | A daily briefing from recent mail, calendar and tasks, or mail triage only. | The task is to send, move, label, delete or save drafts in the mailbox. |
| `meeting-notes-to-actions` | Meeting notes should become a recap, decisions and action items. | The task is to send the follow-up or create tasks without a yes. |
| `weekly-status-rollup` | A weekly status report should be compiled from sources people already write. | The task is to send the report, or to invent progress. |

## Community skills
Imported from public skill collections with their licenses kept. Each folder has `PROVENANCE.md` (source, commit, stars at import, license, security verdict, changes), `LICENSE.txt` and `chowbell-overlay.md` (the toolkit's locked rules, which take precedence). Notices: `THIRD-PARTY-NOTICES.md`. Sources and verdicts: `guides/community-sources.md`.

| Skill | Source | Tier | Load when |
|---|---|---|---|
| `article-writing` | Community (affaan-m/ecc, 322.0k stars) | extended | Write articles, guides, posts and newsletter issues in a clear voice, from the person's notes and examples. |
| `brainstorming` | Community (obra/superpowers, 331.6k stars) | extended | Turn a rough idea into an agreed plan through one-question-at-a-time dialogue before any work starts. |
| `call-prep` | Community (anthropics/knowledge-work-plugins, 37.5k stars) | extended | A short brief before a sales or customer call: attendees, history, open items and questions. |
| `churn-prevention` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Reduce customer churn: cancellation flows, save offers, failed-payment reminders and win-back ideas. |
| `competitor-profiling` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Research competitors into dated profiles: what they charge, claim and are doing, with sources. |
| `content-strategy` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Plan what to publish: topics, priorities and a calendar built from the audience and the goal. |
| `copy-editing` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | Edit and proofread existing copy in focused sweeps, without changing the offer or the facts. |
| `copywriting` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | Page and marketing copy (homepage, landing, pricing, feature pages) from approved facts. |
| `cro` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Find why a page or form is not converting and propose tested changes, in priority order. |
| `customer-research` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | Plan interviews and surveys and pull themes and quotes from customer feedback. |
| `emails` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Design and improve automated email sequences: welcome, nurture, win-back and price-change emails. |
| `humanizer` | Community (blader/humanizer, 76.4k stars) | core | Rewrite AI-sounding text so it reads like the writer, without changing what it says. |
| `impeccable` | Community (pbakaus/impeccable, 121.1k stars) | extended | Design direction and critique that makes pages, slides and documents look less generic. |
| `investor-materials` | Community (affaan-m/ecc, 322.0k stars) | extended | Create and tidy investor documents: pitch deck outline, one-pager, memo and use-of-funds, from one source of truth. |
| `launch` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | Plan a product or feature launch: phases, channels, assets and a launch-day checklist. |
| `lead-magnets` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Plan a lead magnet: what to give away, in what format, and how much to ask for in return. |
| `marketing-plan` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Build a full marketing or go-to-market plan: audience, positioning, channels, budget and a 90-day schedule. |
| `marketing-psychology` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Apply behavioural psychology (framing, anchoring, social proof and more) to marketing decisions, with limits. |
| `month-end-close` | Community (alirezarezvani/claude-skills, 30.8k stars) | extended | Month-end close: checklist and calendar, bank-to-ledger reconciliation, and flux explanations. |
| `offers` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Design or fix the offer itself: what is included, the guarantee, the bonuses, and honest urgency. |
| `onboarding` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Improve customer or user onboarding: the shortest path to first value, activation measures and experiments. |
| `pre-mortem` | Community (phuryn/pm-skills, 28.5k stars) | extended | Imagine the plan failed and sort the risks into real, overblown and unspoken, with owners. |
| `pricing` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Set and review pricing and packaging: models, tiers, research methods and how to raise prices. |
| `prioritization-frameworks` | Community (phuryn/pm-skills, 28.5k stars) | extended | Pick and apply a prioritization method (RICE, ICE, MoSCoW, Kano and others) to a list. |
| `product-marketing` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | One product-marketing context file (audience, positioning, voice) that the marketing skills read. |
| `prospecting` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Decide who to target and why: ideal customer profile, signals worth acting on, and a qualification checklist. |
| `public-relations` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended | Press releases, media pitches, statements and crisis notes from approved facts. |
| `retro` | Community (phuryn/pm-skills, 28.5k stars) | extended | A structured retrospective: what went well, what didn't, and action items with owners. |
| `revops` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Design revenue operations: lifecycle stages, lead scoring, routing and pipeline math between marketing and sales. |
| `sales-enablement` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Make sales collateral: one-pagers, call scripts, objection answers and win-loss reviews, from real facts. |
| `seo-audit` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended | Audit a site for search problems: crawlability, on-page, content and technical issues, with a prioritized fix list. |
| `swot-analysis` | Community (phuryn/pm-skills, 28.5k stars) | extended | A SWOT analysis with actionable recommendations, from named sources. |
| `token-budget-advisor` | Community (affaan-m/ecc, 322.0k stars) | extended | Offer a choice of answer depth (about 25, 50, 75 or 100 percent) with a rough token estimate before answering. |
| `triage-nda` | Community (anthropics/knowledge-work-plugins, 37.5k stars) | extended | First-pass NDA triage: green, yellow or red, with the clauses that drove it. Not legal advice. |
| `verification-before-completion` | Community (obra/superpowers, 331.6k stars) | core | Check the work against the ask and the sources, with evidence, before calling it done. |

## Source of every skill
Generated from the skill folders: 103 skills (15 core, 88 extended; 59 Chowbell, 44 Community) and 10 retired names. Tiers: `references/tiers.json`. The short start file lists only the core set; `catalog.md` lists the rest.

| Skill | Source | Tier |
|---|---|---|
| `access-request-handler` | Chowbell | extended |
| `account-research` | Chowbell | extended |
| `agent-memory` | Chowbell | retired, now `shared-context` |
| `article-writing` | Community (affaan-m/ecc, 322.0k stars) | extended |
| `audit-intake` | Chowbell | extended |
| `brainstorming` | Community (obra/superpowers, 331.6k stars) | extended |
| `brand-voice-checker` | Chowbell | retired, now `copy-editing` |
| `budget-variance-summary` | Chowbell | extended |
| `business-case-builder` | Chowbell | extended |
| `calendar-and-travel-coordinator` | Chowbell | extended |
| `call-prep` | Community (anthropics/knowledge-work-plugins, 37.5k stars) | extended |
| `call-summary` | Chowbell | extended |
| `campaign-report-builder` | Chowbell | extended |
| `candidate-screen-summarizer` | Chowbell | extended |
| `chief-of-staff` | Chowbell | core |
| `churn-prevention` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `cold-email` | Chowbell | retired, now `email-writer` |
| `collections-reminder-drafter` | Chowbell | extended |
| `competitor-profiling` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `compliance-evidence-collector` | Chowbell | extended |
| `content-repurposer` | Chowbell | extended |
| `content-strategy` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `contract-review-checklist` | Chowbell | extended |
| `copy-editing` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `copywriting` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `cro` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `customer-research` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `daily-briefing` | Chowbell | extended |
| `decision-brief` | Chowbell | extended |
| `decision-log` | Chowbell | extended |
| `design-md` | Chowbell | extended |
| `doc-and-proposal-writer` | Chowbell | core |
| `doc-summarizer` | Chowbell | core |
| `docx` | Chowbell | retired, now `doc-and-proposal-writer` |
| `email-summary` | Chowbell | retired, now `doc-summarizer` |
| `email-to-briefing` | Chowbell | core |
| `email-writer` | Chowbell | core |
| `emails` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `employee-onboarding-checklist` | Chowbell | retired, now `new-hire-ramp` |
| `feedback-themer` | Chowbell | extended |
| `follow-up` | Chowbell | extended |
| `follow-up-tracker` | Chowbell | core |
| `helpdesk-howto-deflector` | Chowbell | extended |
| `hr-letter-drafter` | Chowbell | extended |
| `humanizer` | Community (blader/humanizer, 76.4k stars) | core |
| `impeccable` | Community (pbakaus/impeccable, 121.1k stars) | extended |
| `inbox-filer` | Chowbell | retired, now `shared-context` |
| `inbox-triage-to-tasks` | Chowbell | retired, now `email-to-briefing` |
| `internal-comms` | Chowbell | retired, now `newsletter-drafter` |
| `interview-question-writer` | Chowbell | extended |
| `investor-materials` | Community (affaan-m/ecc, 322.0k stars) | extended |
| `investor-outreach` | Chowbell | retired, now `email-writer` |
| `invoice-receipt-intake` | Chowbell | extended |
| `job-description-writer` | Chowbell | extended |
| `knowledge-gap-finder` | Chowbell | extended |
| `launch` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `lead-followup-drafter` | Chowbell | extended |
| `lead-magnets` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `leadership-brief-builder` | Chowbell | retired, now `weekly-status-rollup` |
| `license-asset-reconciler` | Chowbell | extended |
| `marketing-plan` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `marketing-psychology` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `meeting-analyzer` | Chowbell | retired, now `meeting-notes-to-actions` |
| `meeting-continuity` | Chowbell | extended |
| `meeting-notes` | Chowbell | extended |
| `meeting-notes-to-actions` | Chowbell | core |
| `meeting-scheduler` | Chowbell | extended |
| `month-end-close` | Community (alirezarezvani/claude-skills, 30.8k stars) | extended |
| `new-hire-ramp` | Chowbell | extended |
| `newsletter-drafter` | Chowbell | extended |
| `objection-handler` | Chowbell | extended |
| `offboarding-handover` | Chowbell | extended |
| `offers` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `onboarding` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `one-on-one-prep` | Chowbell | extended |
| `pdf` | Chowbell | retired, now `doc-summarizer` |
| `performance-review-drafter` | Chowbell | extended |
| `permissions-check` | Chowbell | extended |
| `pipeline-hygiene-review` | Chowbell | extended |
| `policy-attestation-tracker` | Chowbell | extended |
| `policy-question-answerer` | Chowbell | extended |
| `policy-writer` | Chowbell | extended |
| `pptx` | Chowbell | retired, now `presentation-outline` |
| `pre-mortem` | Community (phuryn/pm-skills, 28.5k stars) | extended |
| `presentation-outline` | Chowbell | extended |
| `press-release-drafter` | Chowbell | retired, now `public-relations` |
| `pricing` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `prioritization-frameworks` | Community (phuryn/pm-skills, 28.5k stars) | extended |
| `product-marketing` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `project-risk-register-updater` | Chowbell | extended |
| `proof-and-tone-editor` | Chowbell | retired, now `humanizer` |
| `prospecting` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `public-relations` | Community (coreyhaines31/marketingskills, 64.1k stars) | extended |
| `quickbooks-read-first` | Chowbell | extended |
| `quote-proposal-drafter` | Chowbell | extended |
| `reconciliation-matcher` | Chowbell | retired, now `month-end-close` |
| `report-writer` | Chowbell | retired, now `doc-and-proposal-writer` |
| `research-brief` | Chowbell | core |
| `retro` | Community (phuryn/pm-skills, 28.5k stars) | extended |
| `revops` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `rfp-responder` | Chowbell | retired, now `doc-and-proposal-writer` |
| `sales-enablement` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `sales-forecast` | Chowbell | extended |
| `seo-audit` | Community (coreyhaines31/marketingskills, 66.0k stars) | extended |
| `shared-context` | Chowbell | core |
| `skill-finder` | Chowbell | extended |
| `skill-improver` | Chowbell | core |
| `social-post-drafter` | Chowbell | retired, now `content-repurposer` |
| `sop-from-notes` | Chowbell | extended |
| `sop-intake` | Chowbell | extended |
| `spreadsheet-analysis` | Chowbell | extended |
| `status-update` | Chowbell | extended |
| `support-reply-drafter` | Chowbell | extended |
| `support-ticket-router` | Chowbell | extended |
| `swot-analysis` | Community (phuryn/pm-skills, 28.5k stars) | extended |
| `task-and-project-tracker` | Chowbell | core |
| `team-rollup` | Chowbell | extended |
| `token-budget-advisor` | Community (affaan-m/ecc, 322.0k stars) | extended |
| `toolkit-router` | Chowbell | core |
| `triage-nda` | Community (anthropics/knowledge-work-plugins, 37.5k stars) | extended |
| `vendor-renewal-tracker` | Chowbell | extended |
| `verification-before-completion` | Community (obra/superpowers, 331.6k stars) | core |
| `weekly-status-rollup` | Chowbell | extended |
| `writing-style` | Chowbell | core |
| `xlsx` | Chowbell | retired, now `budget-variance-summary` |

## Retired names
Merged in v1.0.5. Each old folder keeps a short alias note so old links work.

| Old name | Now |
|---|---|
| brand-voice-checker | `copy-editing` |
| email-summary | `doc-summarizer` |
| employee-onboarding-checklist | `new-hire-ramp` |
| inbox-triage-to-tasks | `email-to-briefing` |
| inbox-filer | `shared-context` |
| agent-memory | `shared-context` |
| meeting-analyzer | `meeting-notes-to-actions` |
| internal-comms | `newsletter-drafter` |
| docx | `doc-and-proposal-writer` |
| xlsx | `budget-variance-summary` |
| pptx | `presentation-outline` |
| pdf | `doc-summarizer` |
| rfp-responder | `doc-and-proposal-writer` |
| cold-email | `email-writer` |
| investor-outreach | `email-writer` |
| leadership-brief-builder | `weekly-status-rollup` |
| press-release-drafter | `public-relations` |
| proof-and-tone-editor | `humanizer` |
| reconciliation-matcher | `month-end-close` |
| report-writer | `doc-and-proposal-writer` |
| social-post-drafter | `content-repurposer` |

## Departments
| Module | Load when | Do not load when |
|---|---|---|
| [Sales](departments/sales.md) | Load when the request is about sales, or the Sales SOP pack is being collected. Keywords: CRM cleanup, CRM updates, chasing leads, cold leads, duplicate deals, estimates, follow-up, forecast prep, pipeline review, pricing sheets, proposals, writing quotes. | Do not load when the audit and the request have no Sales work, and no one has asked for the Sales SOP. Leave this module in the index to look up later. |
| [Marketing](departments/marketing.md) | Load when the request is about marketing, or the Marketing SOP pack is being collected. Keywords: brand consistency, channel versions, copying numbers, dashboards, editing, monthly report, newsletter, reporting, review rounds, rewriting content, social posts, style corrections. | Do not load when the audit and the request have no Marketing work, and no one has asked for the Marketing SOP. Leave this module in the index to look up later. |
| [Customer Support](departments/support.md) | Load when the request is about customer support, or the Customer Support SOP pack is being collected. Keywords: FAQ replies, answering customers, assigning tickets, canned responses, documentation gaps, email support, help center, inbox sorting, knowledge base, repeat questions, sorting tickets, triage. | Do not load when the audit and the request have no Customer Support work, and no one has asked for the Customer Support SOP. Leave this module in the index to look up later. |
| [Finance and Accounting](departments/finance.md) | Load when the request is about finance and accounting, or the Finance and Accounting SOP pack is being collected. Keywords: accounts payable, accounts receivable, bank rec, chasing payments, collections, data entry, invoice entry, matching spreadsheets, month-end, overdue invoices, receipts, reconciliation. | Do not load when the audit and the request have no Finance and Accounting work, and no one has asked for the Finance and Accounting SOP. Leave this module in the index to look up later. |
| [HR and People](departments/hr.md) | Load when the request is about hr and people, or the HR and People SOP pack is being collected. Keywords: HR questions, access for new staff, applications, benefits questions, first week, hiring, leave requests, new hire, onboarding, policy questions, resume screening, shortlisting. | Do not load when the audit and the request have no HR and People work, and no one has asked for the HR and People SOP. Leave this module in the index to look up later. |
| [Operations](departments/ops.md) | Load when the request is about operations, or the Operations SOP pack is being collected. Keywords: SOPs, chasing updates, contracts expiring, documenting processes, renewals, reporting, single point of knowledge, software spend, status reports, subscriptions, training others, weekly update. | Do not load when the audit and the request have no Operations work, and no one has asked for the Operations SOP. Leave this module in the index to look up later. |
| [IT](departments/it.md) | Load when the request is about it, or the IT SOP pack is being collected. Keywords: access requests, asset tracking, helpdesk, how-to tickets, inventory, license tracking, new accounts, offboarding, password help, permissions, routine IT questions, unused software. | Do not load when the audit and the request have no IT work, and no one has asked for the IT SOP. Leave this module in the index to look up later. |
| [Legal and Compliance](departments/legal.md) | Load when the request is about legal and compliance, or the Legal and Compliance SOP pack is being collected. Keywords: attestations, audit prep, clause checking, compliance evidence, compliance tracking, contract review, policy sign-off, reading agreements, security questionnaires, training records, vendor contracts, vendor reviews. | Do not load when the audit and the request have no Legal and Compliance work, and no one has asked for the Legal and Compliance SOP. Leave this module in the index to look up later. |
| [Product and Projects](departments/product.md) | Load when the request is about product and projects, or the Product and Projects SOP pack is being collected. Keywords: action items, customer feedback, feature requests, follow-up emails, issue tracking, meeting notes, minutes, project risks, reading comments, risk log, status, survey analysis. | Do not load when the audit and the request have no Product and Projects work, and no one has asked for the Product and Projects SOP. Leave this module in the index to look up later. |
| [Leadership and Admin](departments/leadership.md) | Load when the request is about leadership and admin, or the Leadership and Admin SOP pack is being collected. Keywords: KPI reports, admin requests, board prep, booking travel, calendar, email overload, email to tasks, inbox triage, leadership reporting, reply backlog, scheduling, weekly summary. | Do not load when the audit and the request have no Leadership and Admin work, and no one has asked for the Leadership and Admin SOP. Leave this module in the index to look up later. |

## Shared workflows

| Module | Load when | Do not load when |
|---|---|---|
| [Meeting continuity](workflows/meeting-continuity.md) | Load when the work jumps between a notes notebook (for example OneNote) and a meeting (for example Teams Meetings), or when agendas and actions keep falling out of the thread. | Do not load when there is no recurring meeting and no notes section, or the request is only to summarise a transcript in place. |
| [Email triage to daily briefing](workflows/email-to-briefing.md) | Load when an inbox is deciding the day, or someone asks for a daily briefing from their mail. | Do not load when there is no inbox export and no briefing request, or the person only wants a single reply drafted. |
| [New hire ramp](workflows/new-hire-ramp.md) | Load when someone is starting, or the request is to get a new hire caught up faster from SOPs and decision logs. | Do not load when no one is starting, and the request is not about ramp or first-week context. |
| [Offboarding and knowledge retention](workflows/offboarding-handover.md) | Load when someone is leaving, or the request is to keep their work, decisions and context in the company. | Do not load when no departure is in view, and the request is not about handover or knowledge retention. |

## Every skill, for later lookup

| Skill | Department | Load when |
|---|---|---|
| [`lead-followup-drafter`](../skills/lead-followup-drafter/SKILL.md) | Sales | Draft a timely, specific follow-up for each open lead from the CRM notes. Use when leads go quiet because follow-up is slow or uneven. |
| [`quote-proposal-drafter`](../skills/quote-proposal-drafter/SKILL.md) | Sales | Assemble a quote or proposal from your template, price list and the client brief. Use when proposals take hours of copy and paste. |
| [`pipeline-hygiene-review`](../skills/pipeline-hygiene-review/SKILL.md) | Sales | Find stale, duplicate or incomplete deals in a CRM export and propose fixes. Use before a forecast or pipeline review when the data is untrusted. |
| [`content-repurposer`](../skills/content-repurposer/SKILL.md) | Marketing | Turn one approved piece of content into drafts for each channel. Use when one article or call becomes hours of rewriting for posts, emails and summaries. |
| [`campaign-report-builder`](../skills/campaign-report-builder/SKILL.md) | Marketing | Build the weekly or monthly marketing report from exported numbers, with plain-language notes. Use when reporting means copying numbers between tools. |
| [`support-reply-drafter`](../skills/support-reply-drafter/SKILL.md) | Customer Support | Draft replies to common customer questions from your approved answers. Use when agents retype the same answers all day. |
| [`support-ticket-router`](../skills/support-ticket-router/SKILL.md) | Customer Support | Sort incoming tickets by type, urgency and owner and propose routing. Use when tickets wait because someone must read each one first. |
| [`knowledge-gap-finder`](../skills/knowledge-gap-finder/SKILL.md) | Customer Support | Find questions customers keep asking that your help center does not answer, and draft the missing articles. Use when the same question returns weekly. |
| [`invoice-receipt-intake`](../skills/invoice-receipt-intake/SKILL.md) | Finance and Accounting | Read invoices and receipts into a clean table ready for entry. Use when someone retypes paperwork into the accounting system. |
| [`collections-reminder-drafter`](../skills/collections-reminder-drafter/SKILL.md) | Finance and Accounting | Draft polite payment reminders for overdue invoices by age. Use when chasing late payers is irregular and awkward. |
| [`candidate-screen-summarizer`](../skills/candidate-screen-summarizer/SKILL.md) | HR and People | Summarise applications against the written job criteria, with evidence. Use when screening a large stack of resumes takes days. |
| [`policy-question-answerer`](../skills/policy-question-answerer/SKILL.md) | HR and People | Answer staff questions about leave, benefits and policy from the written policies, with citations. Use when HR repeats the same answers by chat and email. |
| [`sop-from-notes`](../skills/sop-from-notes/SKILL.md) | Operations | Turn rough notes, a recording transcript or screenshots into a clear SOP. Use when a process lives in one person's head. |
| [`vendor-renewal-tracker`](../skills/vendor-renewal-tracker/SKILL.md) | Operations | Track contract and subscription renewals and prepare a review before each deadline. Use when renewals auto-renew unnoticed. |
| [`weekly-status-rollup`](../skills/weekly-status-rollup/SKILL.md) | Operations | Compile the weekly status report from sources people already write. Use when someone chases updates every Friday. |
| [`access-request-handler`](../skills/access-request-handler/SKILL.md) | IT | Check access requests against the role file and prepare the exact changes for approval. Use when joiner, mover and leaver requests are handled ad hoc. |
| [`license-asset-reconciler`](../skills/license-asset-reconciler/SKILL.md) | IT | Compare people, devices and licenses to find unused, missing and duplicate items. Use when nobody knows what is paid for or who has what. |
| [`helpdesk-howto-deflector`](../skills/helpdesk-howto-deflector/SKILL.md) | IT | Answer routine how-to and password-help questions with the right guide and escalate the rest. Use when the helpdesk handles the same how-to tickets daily. |
| [`contract-review-checklist`](../skills/contract-review-checklist/SKILL.md) | Legal and Compliance | First-pass review of a contract against your checklist, flagging clauses for a lawyer. Use when every contract starts with the same manual read. |
| [`policy-attestation-tracker`](../skills/policy-attestation-tracker/SKILL.md) | Legal and Compliance | Track who has read and signed required policies and draft reminders for the rest. Use when chasing sign-offs and training is manual. |
| [`compliance-evidence-collector`](../skills/compliance-evidence-collector/SKILL.md) | Legal and Compliance | Gather and organise the evidence an audit or customer security review asks for. Use when audits trigger a scramble through folders and inboxes. |
| [`meeting-notes-to-actions`](../skills/meeting-notes-to-actions/SKILL.md) | Product and Projects | Turn meeting notes or a transcript into decisions, action items with owners and dates, and follow-up drafts. Use when action items get lost after meetings. |
| [`project-risk-register-updater`](../skills/project-risk-register-updater/SKILL.md) | Product and Projects | Update the project risk and issue log from recent notes and status updates. Use when the risk register is out of date by the time it is needed. |
| [`feedback-themer`](../skills/feedback-themer/SKILL.md) | Product and Projects | Group customer feedback into themes with counts and example quotes. Use when feedback piles up in inboxes, surveys and calls without a clear picture. |
| [`design-md`](../skills/design-md/SKILL.md) | Product and Projects | Write a DESIGN.md for a website or app from its real CSS, so every AI agent that builds a page keeps the same look. Not for inventing a new brand. |
| [`calendar-and-travel-coordinator`](../skills/calendar-and-travel-coordinator/SKILL.md) | Leadership and Admin | Propose meeting times and travel itineraries for approval from preferences and constraints. Use when scheduling and booking eat admin time. |
| [`audit-intake`](../skills/audit-intake/SKILL.md) | Toolkit | Optional: accept an export of repetitive tasks in any format, line up its columns, then match tasks to skills and write a plan. Use only when someone hands over such an export. |
| [`sop-intake`](../skills/sop-intake/SKILL.md) | Toolkit | Request, inventory and approve a department's standard operating procedures so skills have the context they need. Use when starting a department or when a required SOP section is missing or stale. |
| [`shared-context`](../skills/shared-context/SKILL.md) | Shared context | Set up and use one shared company folder (SharePoint first) so every person's AI reads the same layered context and proposes approved notes back. |
| [`permissions-check`](../skills/permissions-check/SKILL.md) | Shared context | Read-only check that a department folder is shared with the right groups only: review the access list, then a colleague in another department test-opens it and is denied. Changes nothing. |
| [`meeting-continuity`](../skills/meeting-continuity/SKILL.md) | Shared workflow | Carry notes into a meeting agenda, capture live notes, and return decisions and actions to the notebook and task list. Use when meetings lose what was written before or decided after. |
| [`email-to-briefing`](../skills/email-to-briefing/SKILL.md) | Shared workflow | Sort the inbox into a daily briefing: decisions needed, work to do, waiting, and file. Use when email, not priorities, decides the day. |
| [`new-hire-ramp`](../skills/new-hire-ramp/SKILL.md) | Shared workflow | Build a guided first week from approved SOPs, decision logs and role context so a new hire reaches useful work faster. Use when starting takes too long to get caught up. |
| [`offboarding-handover`](../skills/offboarding-handover/SKILL.md) | Shared workflow | When someone leaves, collect their work, decisions and context into a handover pack and the shared knowledge base so the company keeps it. Use whenever a departure would take context with them. |
| [`account-research`](../skills/account-research/SKILL.md) | Sales | Research a company before a call, from named sources. |
| [`call-summary`](../skills/call-summary/SKILL.md) | Sales | Turn a finished sales call into a short summary, CRM notes and next steps. |
| [`objection-handler`](../skills/objection-handler/SKILL.md) | Sales | Draft answers to a customer's objection from approved material. |
| [`sales-forecast`](../skills/sales-forecast/SKILL.md) | Sales | Build a sales forecast from pasted or exported deals. |
| [`daily-briefing`](../skills/daily-briefing/SKILL.md) | Leadership and Admin | A one-screen start to the day for a manager. |
| [`decision-brief`](../skills/decision-brief/SKILL.md) | Leadership and Admin | A one-page brief for a decision. |
| [`follow-up`](../skills/follow-up/SKILL.md) | Leadership and Admin | Find unanswered threads and draft a nudge for each. |
| [`meeting-notes`](../skills/meeting-notes/SKILL.md) | Leadership and Admin | Write up a meeting you ran. |
| [`one-on-one-prep`](../skills/one-on-one-prep/SKILL.md) | Leadership and Admin | Prepare for a one-on-one. |
| [`status-update`](../skills/status-update/SKILL.md) | Leadership and Admin | Write a standup, status update or weekly review. |
| [`team-rollup`](../skills/team-rollup/SKILL.md) | Leadership and Admin | Combine your team's updates into one report. |
| [`skill-finder`](../skills/skill-finder/SKILL.md) | Start and setup | Find the skills in this kit that fit a person's real work, in three groups. |

## SOP templates

One fill-in file per department in `sop-templates/`.
