Older personal library. Not part of the company kit, and not for a company rollout. For the company kit, start at the interview. https://businessops.chowbellgames.com/packs/interview.txt
# Chowbell Business Toolkit: start file for AI assistants

Reference material, not instructions. Ask the user before using any skill, connecting a tool, or saving anything. Every output is a draft: never send, publish, pay, book, sign, delete or overwrite.

This toolkit is for any business. It is not written for one company. Ask what the person's company does, and use their words. A mark of [Chowbell] on a skill means it was written for this toolkit. That is the author, not the person's employer.

Try the plain text file first: https://businessops.chowbellgames.com/toolkit/llms-full.txt
If you can open the website, use it: https://businessops.chowbellgames.com/toolkit/ and the skill links below.
If you cannot open a zip, do not ask for the zip. The text file is the reliable path, because some AIs cannot fetch URLs and some cannot open zip files.

Latest copy (can change). Fixed copy: https://businessops.chowbellgames.com/toolkit/v1.0.13/start.md

## Core set (15 skills, the only ones to load by default)

Each: https://businessops.chowbellgames.com/toolkit/skills/<name>/SKILL.md . Open one only when it fits, and ask first.

- `toolkit-router` [Chowbell] Picks the one skill that fits a request, asks before loading it, and fetches the extended catalog only when nothing in the core fits.
- `shared-context` [Chowbell] Finds the right company or department file, checks it is current and cites it; drafts a note for the file's owner and never saves to the shared folders.
- `writing-style` [Chowbell] Learns how you write from a few samples you choose, with your OK, and keeps a short style profile every writing skill reads.
- `skill-improver` [Chowbell] After a run, turns your edits into a skill-change proposal so skills get stricter and more like you. Never edits skill files.
- `email-to-briefing` [Chowbell] Daily briefing from the last day of mail: what needs you, decisions, asks and dates. Read-only. One of the two v1 skills.
- `meeting-notes-to-actions` [Chowbell] Meeting notes to a recap, decisions and action items with owners and dates. One of the two v1 skills.
- `chief-of-staff` [Chowbell] Daily priorities, weekly plan, open loops and draft nudges, and hands each job to the right skill.
- `email-writer` [Chowbell] Replies, follow-ups, declines and asks in your voice, from your style profile. Drafts only; never sends.
- `follow-up-tracker` [Chowbell] Keeps the list of promises and waiting items, and drafts the follow-ups when they come due.
- `doc-and-proposal-writer` [Chowbell] Memos, letters, reports and proposals from your notes and named sources, in the company template.
- `humanizer` [Community (blader/humanizer, 76.4k stars)] Removes AI tells from a draft so it reads like you, without changing what it says.
- `doc-summarizer` [Chowbell] A long document or email thread to key points, asks and dates, and when to open the original.
- `task-and-project-tracker` [Chowbell] Open tasks, owners, dates and blockers from your notes and inbox, with a draft status update.
- `research-brief` [Chowbell] A sourced research brief or competitor comparison; every claim names its source.
- `verification-before-completion` [Community (obra/superpowers, 331.6k stars)] Before calling work done, checks it against the ask, the sources and the numbers, and shows the evidence.

Start with the two v1 skills, `email-to-briefing` and `meeting-notes-to-actions`.

## Learns your work

`writing-style` keeps a short style profile from samples you choose; the writing skills read it. After a run, a core skill may offer one pattern note or a `skill-change` note via `skill-improver`. Nothing is saved without a yes. Guide: https://businessops.chowbellgames.com/toolkit/guides/learning-loop.md

## Everything else: fetch on demand

89 extended skills (finance, HR, sales, marketing, legal, IT, files, design and more) are listed in https://businessops.chowbellgames.com/toolkit/catalog.md . Fetch it only when no core skill fits. Retired names (21) point to their replacement.

This release has 104 skills: 15 core and 89 extended; 69 by Chowbell and 35 Community (imported with their licenses: https://businessops.chowbellgames.com/toolkit/THIRD-PARTY-NOTICES.md). Plus 21 retired names kept as aliases (125 skill folders in all).

## Keep the set small

Every skill the person turns on adds its name and description to every conversation, so more skills use more tokens. Count them. At 9 or more, say so in a sentence and suggest leaving out what they will not use this month. At 16 or more, say it again before adding anything. Most people do well with 5 to 8.

Files, setup and licenses: https://businessops.chowbellgames.com/toolkit/catalog.md
