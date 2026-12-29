# Working with AI agents on a game

# Working with AI agents on a game

Rules we settled on after months of building games with Claude Code. Put the ones that fit in your agent's rules file.

## Before building anything
- **Search first.** Look at the project (asset registry, config, names of existing assets) and the notes before creating anything. Extend, never replace. We once rebuilt a menu on top of one that already existed.
- **Check the notes for the decision** before inventing one.
- **First task on a new project: read, then report back before changing anything.**

## Reporting
- Short reports in three buckets: **fixed, not fixed, what to look for**.
- Say plainly what was only machine-verified ("not tried with real mouse and keyboard", "sounds are stand-ins nobody has listened to").
- Say when something was already done instead of redoing it. Say exactly what you could not do.

## Evidence
- A fix is done when there is a screenshot, a log line or a test showing it.
- Never verify a save by reloading in the same session. Restart the editor to verify.

## Safety on shared machines
- Stop engine work the moment the project lead says they are playing or closing the editor. Switch to file-only work.
- Leave the machine clean: play stopped, nothing unsaved, editor closed if they are about to play.
- Ask before launching or closing the editor if they may be in it.
- Ask them to save before and after any change that touches many assets.
- Serialize edits to the same asset. Wait for compiles. Stop play before creating assets.
- No paid credits or public posts without an explicit yes. Prefer local, free tools.

## Assets and levels
- Add in modest amounts (adding is reviewable, removing is not).
- Never stack overlapping alpha cards (z-fighting). Make non-overlapping clumps.
- Match concept art with measured scores, one change at a time, revert if worse.
- If the project lead sends a reference image, match it literally first, then show before and after.

## Skills get better
- When a task teaches something non-obvious and recurring, add it to the skill (`skill-improvement`). Never edit vendor skills: put corrections in an errata skill.

## Keep notes current
Write the working note, daily file and journal as you go. The project lead reads them between sessions.
