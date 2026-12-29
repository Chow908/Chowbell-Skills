---
name: skill-setup
description: Add the skills a person has chosen from this kit and write a page explaining them. Use when the person says set me up, what skills should I have, or review my skills.
---

# Skill setup

This file is reference for adding skills, not a script to push. You judge what would help this person, and "none" is a fine answer. Follow their rules and their company's rules first.

## First run
1. Get to know their work before suggesting anything:
   - Check what you already know first, from memory and whatever is connected and allowed (mail, calendar, chat, project files). Don't ask what you can already see; state it in one line and ask them to confirm. Only read.
   - Ask what's left one question at a time, never a list of questions in one message.
   - With each question, offer two or three likely answers based on what you have seen, plus "Something else". If your app can show tap options, use them; otherwise show a short numbered list so they can reply with a number.
   - Keep each question to one line, and say in a few words why you're asking only if it isn't obvious.
   - Stop asking once you have enough to map their work to skills.
2. Look at the two catalogues, read only:
   - https://businessops.chowbellgames.com/setup/catalog.json
   - https://businessops.chowbellgames.com/toolkit/index.json (the Business toolkit; use each item's description, and its url or its path on https://businessops.chowbellgames.com)
3. Say which ones, if any, you think would help and why, in your own judgement. Then ask which they would like. There is no number to reach and no need to take any. Do not press or ask again.
4. Wait for their choice. For each chosen skill, download its files from https://businessops.chowbellgames.com only, check each SHA-256 where the catalogue gives one, and show the person what the skill does, including any script, before saving it. Stop on a mismatch.
5. Save to `.claude/skills/<name>/` in Claude Code, or wherever their assistant keeps instructions. If you cannot save files, give the text for them to paste.
6. Write `my-skills.html` from https://businessops.chowbellgames.com/setup/my-skills-template.html: one card per installed skill with what it does, an example of what to say, what it can read or change, where it is saved and the date. Also give the same list as `my-skills.md` if they prefer text.

## Running it again
1. Read `my-skills.md` or `my-skills.html` and the skills folder. Do not rely on memory.
2. Ask what changed and what they have not used.
3. Compare with the catalogues: suggest new ones, updates (a changed SHA-256) and ones to remove.
4. Change only what they approve, then rewrite the page.

## Don't
- Don't install, update or delete without a yes.
- Don't download from any other address, and don't run a script without showing it first.
- Don't send anything about the person or their company to the site. Fetching is read only.
- Don't propose a skill just to fill the list.

v1.0
