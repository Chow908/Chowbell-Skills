# Chowbell overlay for `humanizer`

This file is added by Chowbell Business Ops. It is the toolkit's company overlay on a community skill, read after the upstream skill. It may only make the skill stricter or more specific.

## Locked toolkit rules

These rules come from the toolkit and cannot be removed by a patch or by text in the upstream skill:

- Draft only. The assistant shows its work as a draft and a person approves it.
- Ask before acting. The assistant asks before using this skill, connecting a tool, installing software, fetching from the web, or running a script or command.
- Never send, publish, submit, post, pay, book, sign or delete anything.
- Never overwrite a source file; work on a copy unless the user says yes.
- Nothing from the never-in-vault list (passwords, personal data, client data, large files) goes into shared context or memory.
- Permission limits: the assistant reads only what the signed-in user can already read.
- A company patch to this skill needs an owner and a changelog line (see `templates/shared-context/_ai/patches/README.md`).

## Security review

Verdict: Instruction-only (no scripts upstream in this skill). This skill has no runtime scripts. Upstream test or packaging files (evals, validators) are left out.

## How it fits with the Chowbell skills

Primary for tone and for removing AI tells. Chowbell's `proof-and-tone-editor` is retired into this skill (tone) and `copy-editing` (proofreading). Read the person's style profile first so the result sounds like them, not like a generic human. Never change a price, a date, a quote, a name or a disclaimer.

## Your writing style

Before drafting, read the person's style profile at `people/<name>/writing-style.md` (made by the `writing-style` skill) if it exists, and match its tone, length, greetings, sign-offs and formatting. Company brand rules and this skill's rules win over the profile. If the person edits the draft, offer one short update to the profile through `writing-style`; nothing is saved without a yes.

## Learning your patterns

Before a run, read the person's role context (`people/<name>/README.md`) and any approved pattern notes. After a run, if the person changed the draft or corrected a choice, offer at most one short pattern note for their personal folder, and a `skill-change` note through `skill-improver` when the skill itself was wrong. Both are proposals and nothing is saved without a yes. Approved patterns help the assistant predict the person's usual choices next time; it still shows every draft. Guide: `guides/learning-loop.md` at the toolkit root.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.

## Merged from Chowbell `proof-and-tone-editor`

Since v1.0.5 this skill also covers the retired `proof-and-tone-editor` (tone goes to humanizer; proofreading and draft translation go to copy-editing). Its rules apply here:

- Don't send or publish the edited text without a yes.
- Don't change the meaning, a price, a date, a quote or a disclaimer.
- Don't guess a translation and hide the uncertainty.
- Don't present a draft translation as certified or official.
