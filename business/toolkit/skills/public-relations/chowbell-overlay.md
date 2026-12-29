# Chowbell overlay for `public-relations`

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

Verdict: Instruction-only; flagged: reference shows public news-feed shell commands. This skill has no scripts. Flagged: `references/newsjacking.md` shows example shell commands (`curl`) that fetch public news feeds (Google News RSS, Hacker News search, Reddit). They use no credentials and change nothing, but they are network calls: the assistant does not run them. It may use the AI tool's normal web search instead, after a yes.

## How it fits with the Chowbell skills

Chowbell's `press-release-drafter` is retired into this skill: approved facts and approved quotes only, no invented figures, and nothing goes to a reporter or wire without a yes. The shell commands in `references/newsjacking.md` are not run.

## Your writing style

Before drafting, read the person's style profile at `people/<name>/writing-style.md` (made by the `writing-style` skill) if it exists, and match its tone, length, greetings, sign-offs and formatting. Company brand rules and this skill's rules win over the profile. If the person edits the draft, offer one short update to the profile through `writing-style`; nothing is saved without a yes.

## Read order

The upstream skill, then this overlay, then any company, department or person patch in the shared folder.

## Merged from Chowbell `press-release-drafter`

Since v1.0.5 this skill also covers the retired `press-release-drafter` (press releases are one of the PR formats). Its rules apply here:

- Don't publish, wire, post or send the release without a yes.
- Don't invent or rewrite a quote, fact, partner, title or result.
- Don't give legal or financial disclosure advice.
- Don't ignore an embargo or a required reviewer the person named.
