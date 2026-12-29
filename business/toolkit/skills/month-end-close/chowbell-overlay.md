# Chowbell overlay for `month-end-close`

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

Verdict: Scripts bundled after review (read-only). Bundled after review. Each script uses only the Python standard library, reads only the input file it is given, prints its result, and makes no network calls, starts no other programs, reads no environment variables or credentials, and writes or deletes no files. Read a script before running it, and ask the user first.

## How it fits with the Chowbell skills

Primary for close and reconciliation. Chowbell's `reconciliation-matcher` is merged into this skill as its company overlay: no journal is posted, no payment is made, and every unmatched line is listed for a person.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.

## Merged from Chowbell `reconciliation-matcher`

Since v1.0.5 this skill also covers the retired `reconciliation-matcher` (reconciliation is a step of the month-end close). Its rules apply here:

- Don't edit the source files.
- Don't force a match to make totals agree.
- Don't post adjustments.
- Don't invent SOP rules that were not provided and approved.
- Don't run a draft when a required SOP section is missing, stale or only received.
