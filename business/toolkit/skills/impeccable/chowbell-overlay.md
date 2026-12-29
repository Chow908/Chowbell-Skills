# Chowbell overlay for `impeccable`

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

Verdict: Instruction-only here; launcher and browser scripts stripped. Not bundled. Upstream ships a launcher (`scripts/impeccable`) that downloads and runs a prebuilt binary on first use, browser scripts that inject into live pages, and sub-agent configs. None of these are included. Also left out: the reference files for the `hooks`, `live`, `generate`, `doctor` and `foundations` commands, which install an edit hook, inject scripts into a running page, or repair project settings files. The skill text has its own path for this case ("Launcher unavailable"): the assistant says context loading did not run and reads PRODUCT.md and DESIGN.md directly. Commands in the text that call the launcher are not available here.

## How it fits with the Chowbell skills

Use it for the look of a company page, slide deck or document: critique, polish, typesetting, layout and color. Build Word and PowerPoint files with `docx` and `pptx`; this skill decides how they should look. Company brand files in `00-company/brand.md` win over its defaults. It never deploys or publishes a page.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.
