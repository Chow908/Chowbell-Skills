# Chowbell overlay for `competitor-profiling`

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

Verdict: Instruction-only; no commands, installs or keys found in the text. This skill has no scripts to run. A text scan found no shell commands, installs, keys or tool connections. Left out of this copy: `evals/`.

## How it fits with the Chowbell skills

Uses public pages and sources the person names, with dates. The assistant does not sign up for services, scrape behind logins or contact anyone. The upstream `references/tool-reference.md` lists third-party research tools; none are installed or connected.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.
