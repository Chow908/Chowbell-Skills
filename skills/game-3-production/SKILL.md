---
name: game-3-production
description: Stage 3 of a game. Use when building real content - levels, missions, characters, assets, saving, tests, small phases.
---
# Stage 3: Production
Goal: add content in small tested phases.

For each phase:
1. Read the last log entry and newest decisions. Name the one thing being added.
2. Queue art and sound early, so it cooks while you code.
3. Back up what you will touch. Build the feature and its sandbox button.
4. Add a check to the self-test and run it. A phase is done only when tests pass **and** the thing has been seen on screen.
5. If the phase adds saved state, prove that loading rebuilds it.
6. Commit. Publish or deploy only on a yes.
7. Log one line.

Keep it lean: one owner per file, no extra agents unless asked, test windows muted and closed afterwards, nothing deleted.

**Gate to stage 4:** the planned content is in, playable start to end, and saves.
