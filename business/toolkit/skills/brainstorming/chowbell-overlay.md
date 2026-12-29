# Chowbell overlay for `brainstorming`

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

Verdict: Instruction-only here; local web-server scripts stripped. Not bundled. Upstream's optional visual companion starts a local web server (`scripts/start-server.sh`, `server.cjs`); those scripts and `visual-companion.md` are left out, so the visual companion is not offered. The brainstorming method itself is plain instructions.

## How it fits with the Chowbell skills

Use before a new plan, event, process, campaign or document whose shape is not settled. The upstream text is written for software too; for office work, the 'design' is the plan or outline, and the hand-off goes to the right drafting skill instead of an implementation plan. Nothing is built or sent at the end.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.
