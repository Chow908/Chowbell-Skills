# Role context capture

Reference for an AI assistant, shared by the user. It describes what each role could be asked for, in small groups. The assistant asks the user before using it, and nothing is saved without a yes.

A skill works well when it knows the person's real rules. This page says what to ask each role for, in plain words. It builds on `sop-intake` and the checklists in `sop-templates/`. The result is one reusable context note per role (use `templates/shared-context/note-templates/role.md`) that the AI reads first next time and that teammates can reuse.

## How to run it
- Ask for five things at a time, not twenty. Say what each is for.
- Accept any form: pasted text, a link, a screenshot description, or "I'll bring it later". Mark what is received, missing or approved.
- Never invent a rule. If something is missing, write "missing" and ask again later.
- Write the result as a note with Owner, Last reviewed, Review every and Applies to at the top, and hand it to the file's owner. Never save to the Company or Department folders.

## Ask each role for
**Marketing:** brand fonts and where each is used; brand colors with hex values and usage; logos, variants and clear space; images and photo style, and where the approved library lives; voice and tone, words to use and avoid; email formatting (header, footer, signature, button wording); channels and use cases. Checklist: `sop-templates/marketing.md`.

**Accounting and finance:** chart of accounts; the close calendar and who does what; invoice and payment rules; approval limits; where the customer and vendor lists live (the location, not the data); the month-end checklist. Checklist: `sop-templates/finance.md`.

**HR:** leave, benefits and conduct policies; the onboarding checklist; role descriptions; who approves what; which topics are confidential. Checklist: `sop-templates/hr.md`.

**Sales:** pipeline stages and what each means; how a lead qualifies; follow-up cadence; pricing and discount rules (where they live); standard messaging; the CRM fields that must be filled. Checklist: `sop-templates/sales.md`.

**Operations and office management:** recurring schedules; vendors and subscriptions; scheduling and shift rules; routine procedures; key contacts. Checklist: `sop-templates/ops.md`.

**Executive assistants:** the executive's priorities; calendar rules and meeting types; travel preferences; people who always get through; what may be handled without asking and what needs a yes. Checklist: `sop-templates/leadership.md`.

**Customer support:** tone; reply macros; escalation paths; response-time targets; ticket categories. Checklist: `sop-templates/support.md`.

**Legal and compliance, product and projects, IT, leadership:** use the matching file in `sop-templates/`.

## Where it goes
If the company keeps shared context (see `skills/shared-context/SKILL.md`), the finished note goes to the owner's department folder as a proposed note. A person approves it. Until then it is a draft.
