# Chowbell overlay for `prospecting`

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

Verdict: Instruction-only; flagged: MCP or third-party search tools. This skill has no scripts to run. Flagged in the text: `SKILL.md` (MCP or third-party search tools); `references/data-sources.md` (MCP or third-party search tools); `references/signal-plays.md` (MCP or third-party search tools). These are mentions or examples in the reading material; the assistant does not run commands, install software, use keys or connect tools. It may use the AI tool's normal web search instead, after a yes. Left out of this copy: `evals/`.

## How it fits with the Chowbell skills

The upstream `references/data-sources.md` links to many third-party data and enrichment tools. None are connected or used; the assistant works from lists and notes the person provides. Check `references/compliance.md` before any outreach.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.
