# Changelog

## v1.0.13 (2026-12-16)

- Separated company setup from the personal library and clarified approval, HR and NDA instructions.

## v1.0.12 (2026-12-16)

The advanced library now matches the department packs (kit 1.5.0). It is the older model: skills you pick yourself, with no shared folders written to.

- Shared context is now a Company folder and a Department folder in SharePoint, read only. The AI drafts a note for the file's owner and never saves to the shared folders. The guides `shared-context-setup`, `sharepoint-setup`, `data-handling`, `four-layer-memory` and `learning-loop` and the starter files in `templates/shared-context/` were rewritten. The inbox, the memory template and the `inbox-filer` and `agent-memory` skills are retired.
- 12 skills from the department packs were added (account-research, call-summary, objection-handler, sales-forecast, daily-briefing, decision-brief, follow-up, meeting-notes, one-on-one-prep, status-update, team-rollup, skill-finder).
- Retired to aliases: `docx`, `pdf`, `pptx`, `xlsx`, `cold-email`, `investor-outreach`, `meeting-analyzer`, `rfp-responder`, `internal-comms`. Make files in your own tools; the kit drafts the text.
- `candidate-screen-summarizer` never ranks or scores people. `performance-review-drafter` flags wording about protected traits.
- `toolkit-router` says to aim for 8 to 15 skills and no longer warns at 9.
- The security contact is the GitHub issues page, not a personal address.

## v1.0.11 (2026-12-13)

- Skill counts read 103 everywhere.
- Credit lines name Chowbell Business Ops. Copyright and licence lines are unchanged.

## v1.0.10 (2026-12-13)

20 new community skills, so there is more to choose from. Release v1.0.9 is unchanged.

- New from coreyhaines31/marketingskills (MIT): `content-strategy`, `seo-audit`, `cro`, `marketing-plan`, `emails`, `competitor-profiling`, `marketing-psychology`, `lead-magnets`, `offers` (Marketing); `cold-email`, `prospecting`, `sales-enablement`, `pricing`, `revops`, `onboarding`, `churn-prevention` (Sales and customers).
- New from affaan-m/ecc (MIT): `article-writing` (Writing and design), `investor-materials`, `investor-outreach` (Finance), `token-budget-advisor` (Start and setup).
- Each keeps its own license and has `PROVENANCE.md`, `LICENSE.txt`, `chowbell-overlay.md` and `references/triggers.md`. Upstream `evals/` and `scripts/` are left out. The toolkit rules in the overlay take precedence.
- More skills is not always better. Every installed skill adds its name and description to every conversation, and its full text loads when it is used. The skills page now shows a running estimate as you pick, and warns when the list gets long. Start with 5 to 8.
- Not imported: the MotionSites web builder (its examples and media may not be redistributed; linked from the credits page instead).
- 103 skills in total.

## v1.0.9 (2026-12-12)

One new skill. Release v1.0.8 is unchanged.

- New skill `design-md` (Product and Projects, extended): write a DESIGN.md for a website or app from its real CSS, so every AI agent that builds a page keeps the same look. Ships with a blank `template.md`.


## v1.0.8 (2026-12-08)

The copy message and the latest start file now point here. Release v1.0.7 is unchanged.

- The start file's skill count is generated from the skill folders: active skills, plus retired names kept as aliases.
- Invented hour and minute figures were removed from the department matrix. Use your own numbers.


## v1.0.7 (2026-12-07)

The copy message and the latest start file now point here. Releases v1.0.0 to v1.0.6 are unchanged.

- Fixed 8 skill descriptions that were not valid YAML.
- `brainstorming` no longer says it must be used before any creative work.
- The skill list (`index.json`) now gives each skill its version, status, replacement if retired, connectors, anything to install, and every file with its SHA-256.
- Retired names are marked and left out of the skill count.

## v1.0.6 (2026-12-02)

The copy message and the latest start file now point here. Releases v1.0.0 to v1.0.5 are unchanged.

- The toolkit README's skill count and sample-run count are generated from the real lists, not hard-coded.
- The department matrix table on the toolkit page scrolls sideways on a narrow screen, so the page no longer overflows at 390 pixels.

## v1.0.5 (2026-12-02)

- Condensed: a core set of 15 skills is the only set listed in a much shorter start.md; everything else moved to an extended catalog (`catalog.md`), fetched only when needed.
- One best skill per job: 10 overlapping Chowbell skills retired into their replacements (alias notes keep the old addresses; rules carried over). See `references/index.md`, Retired names.
- New Chowbell skills: `writing-style` (core; a short style profile from samples the person chooses, read by every writing skill), `quickbooks-read-first` (read-only, connector required), `business-case-builder`.
- Learning loop: core skills read the person's role context and style profile, and offer pattern notes and `skill-change` notes after a run; nothing is saved without a yes. Guide: `guides/learning-loop.md`.
- Community skills added with license, provenance, overlay and a security verdict: humanizer (blader/humanizer), impeccable (pbakaus/impeccable), brainstorming and verification-before-completion (obra/superpowers), product-marketing, copywriting, copy-editing, launch, customer-research and public-relations (coreyhaines31/marketingskills), call-prep and triage-nda (anthropics/knowledge-work-plugins), pre-mortem, prioritization-frameworks, retro and swot-analysis (phuryn/pm-skills). `copy-editing` now comes from the original it was derived from.
- Security: no bundled script makes network calls, uses credentials, starts programs, or writes or deletes files. Impeccable's launcher, browser scripts and hook/live/doctor/foundations references, and superpowers' local web server, were left out.
- Coverage check against 39 public skill examples: `guides/coverage-check.md`.
- v1.0.0 to v1.0.4 are unchanged.

## v1.0.4 (2026-12-02)

The copy message and the latest start file now point here. Releases v1.0.0 to v1.0.3 are unchanged.

- Community skills: 9 skills imported from public collections, with licenses kept and provenance recorded (source, commit, stars at import, license, changes): `docx`, `xlsx`, `pptx`, `pdf`, `internal-comms`, `copy-editing`, `meeting-analyzer`, `rfp-responder`, `month-end-close`. Each has the toolkit preface, a `chowbell-overlay.md` with the locked rules, and a trigger check. The upstream text is unchanged.
- Sources reviewed, with stars, last commit, license and maintainer, and what was left upstream and why: `guides/community-sources.md`. Licenses and notices: `THIRD-PARTY-NOTICES.md`. `LICENSE` now says third-party skills keep their own licenses.
- Scripts: the Office scripts behind `docx`, `xlsx`, `pptx` and `pdf` were left out (they start other programs, and one compiles and preloads a C library). The scripts in `copy-editing`, `rfp-responder` and `month-end-close` were reviewed (standard library only, read-only, no network) and bundled.
- Where a community skill is the better fit it is now primary: `month-end-close` over `reconciliation-matcher`, `copy-editing` for proofreading, `internal-comms` for internal updates. The Chowbell skills stay at their addresses and their rules are merged into the community skill's overlay.
- Every skill is labelled Community (source, stars) or Chowbell on the start file and in the skill index. The count is generated from the skill folders: 74 skills, 65 Chowbell and 9 Community.

## v1.0.3 (2026-12-02)

The copy message and the latest start file now point here. Releases v1.0.0, v1.0.1 and v1.0.2 are unchanged.

- Skills that improve over time: published releases stay fixed. A company keeps patches (overlay files) in its shared folder. Read order is published skill, then company patch, then department, then person. New note type `skill-change`. New skill `skill-improver` drafts a proposal after a run and never edits skill files. `inbox-filer` applies approved patches and writes a per-skill changelog line; rejected and stale proposals are kept; `suggest-upstream` strips company details. On upgrade, patches are reapplied and conflicts are flagged for the owner. The lightest approval is the owner setting `status: approved` or replying yes. Patches may only make a skill stricter or more specific, and cannot remove locked rules (draft only, ask before acting, never send or delete, the never-in-vault list, permission limits, and the owner and changelog requirement).
- `email-to-briefing`: a live mailbox is allowed read-only (never send, move, label, delete or save drafts in it); default window is the last 24 hours or since the last briefing, adjustable; sent mail and threads are checked so answered items are dropped; a bare forward from a manager is a likely ask, listed as a decision, without guessing the ask. The same skill is the core pack's daily briefing and email triage, and now merges calendar and tasks.
- A Core office pack of popular everyday office skills, listed on the start file by area (Inbox and calendar, Meetings, Writing, Docs and data, Sales and customers, Marketing, People/HR, Finance, Ops/policy), after the two v1 skills. New in this pack: `chief-of-staff`, `email-writer`, `email-summary`, `follow-up-tracker`, `meeting-scheduler`, `decision-log`, `doc-summarizer`, `task-and-project-tracker`, `doc-and-proposal-writer`, `report-writer`, `presentation-outline` (deck outline and speaker notes), `spreadsheet-analysis`, `research-brief`, `social-post-drafter`, `newsletter-drafter`, `press-release-drafter`, `job-description-writer`, `interview-question-writer`, `hr-letter-drafter`, `performance-review-drafter`, `budget-variance-summary`, `policy-writer`, `proof-and-tone-editor` (proofreading, tone and translation). Reused rather than duplicated: `email-to-briefing` (daily briefing and email triage), `meeting-notes-to-actions` (meeting recap), `weekly-status-rollup` (weekly status report), `calendar-and-travel-coordinator` (calendar management, travel and event planning), `lead-followup-drafter` (sales follow-up and CRM notes), `support-reply-drafter` (customer replies and support macros), `quote-proposal-drafter`, `content-repurposer`, `brand-voice-checker`, `invoice-receipt-intake` (expense and invoice processing), `sop-from-notes` (SOP writer), `contract-review-checklist` (contract summary and first-pass checklist, not legal advice). There was no `comms-drafter` to merge. Sample runs for chief-of-staff, email-writer, decision-log, presentation-outline and research-brief. Capability-matrix rows and fallbacks included. All draft only and ask before acting.
- Patterns were reviewed in public skill and prompt collections, including Anthropic's Agent Skills repository (Apache 2.0, https://github.com/anthropics/skills) and widely listed assistant use cases. The pack is original text, not a copy of those files.
- The skill count is generated from the skill list, and every skill is named on the start file and in the skill index.

## v1.0.2 (2026-12-02)

The copy message and the latest start file now point here. Releases v1.0.0 and v1.0.1 are unchanged.

- The skill count is generated from the skill list. Every skill is named on the start file (in the optional list) and in the skill index. `toolkit-router` was missing from the index and is now listed.
- `permissions-check`: the report must list sharing links (anyone, organisation-wide, or specific people) and wide groups such as "Everyone" or "Everyone except external users", not only named people. Guidance on removing oversharing is advice only; the skill still changes nothing.
- Start file: a "First 10 minutes" checklist (connect email and calendar or paste a fallback, answer the role questions with an example, optional folder, first daily brief).
- A one-week self-test template (`templates/self-test-log.md`): daily minutes before and after on email triage and meeting prep, action items caught vs missed, drafts accepted without edits, notes filed vs left in the inbox, and a week-end summary.
- `inbox-filer`: the default is a weekly manual run. A schedule is optional, using the platform's own scheduler (for example a Power Automate scheduled flow, or an AI scheduled task where the plan offers one). The capability matrix says the same.
- The as-is note states the contact in plain text (also on the start file).

## v1.0.1 (2026-12-02)

The copy message and the latest start file now point here. Release v1.0.0 is unchanged.

- Saving context is on the start file: note fields (type, department, owner, date, status, destination), a short front-matter example, the inbox rule, owner approval, and the filer.
- New skill: `inbox-filer`. A scheduled or manual step. The owner, or an AI with their approval, files approved inbox notes to their destination, flags stale ones, and logs the moves.
- License: code and templates, MIT; documentation, guides, skills and sample runs, CC BY 4.0. Copyright 2026 Chowbell Games. Full terms in `LICENSE`. Contact: the GitHub issues page
- The start file leads with exactly two v1 skills: `email-to-briefing` and `meeting-notes-to-actions`. Everything else is under "Optional skills (use later)". `meeting-continuity` stays at its old address as an optional skill.
- 41 skills in total.

## v1.0.0 (2026-12-02)

First versioned release. This address and its files do not change. Later releases get their own address.

- Start from the person: tell your AI what you would like help with, or let it use what it knows about your role. No audit or export is needed. An optional export path remains (`audit-intake`).
- Two lead skills for a first run: the daily email briefing (`email-to-briefing`) and meeting prep with action items (`meeting-continuity`). The other skills stay available.
- Shared company context: a company folder plus one folder per department, an instructions file (`_ai/AGENTS.md`), note templates with front-matter (owner, updated, status, applies-to), write-back through an inbox with one note per file, and rules for sync, large files and stale notes.
- Permissions: one site or library per department with explicit groups, and a read-only `permissions-check` skill that ends with a colleague in another department trying to open the folder and being denied.
- Guides: SharePoint setup, install paths (Claude, Copilot, ChatGPT, the zip), a capability matrix with fallbacks, data handling, and setup prompts.
- Advanced template: a four-layer agent memory (`agent-memory`, `templates/memory/`).
- Eight invented sample runs, plus a permissions denial test.
- Checksums: `SHA256SUMS.txt` and `index.json` list the SHA-256 of every file.
- 40 skills in total.
