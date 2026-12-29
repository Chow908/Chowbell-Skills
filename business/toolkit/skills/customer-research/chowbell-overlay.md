# Chowbell overlay for `customer-research`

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

Use the company's own feedback, transcripts and surveys, shared by the user. Remove personal data before any quote is saved. `feedback-themer` stays for a quick theme count from a support export.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.
