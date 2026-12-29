---
name: project-log
description: "Log the session to project notes, snapshot changes and give a paste-back summary. Use for 'log this', 'handoff', 'what changed', 'revert'."
---

# Project log

Notes follow the `project-notes` layout (`Project.md`, `Log.md`, `Decisions.md`). Snapshot tool: `scripts/snapshot.py`, set up by `scripts/project-log.json`. Snapshots are optional: skip step 4 if there is no config.

## Steps
1. **Read first.** `Project.md`, the last entry in `Log.md`, and `snapshot.py <project> changes` to see what really changed on disk. Report unexplained changes as unexplained.
2. **Add a log entry** with short, factual parts: standing rules, done (where, how checked, how to undo), in progress or staged, how it works (only the non-obvious), open questions.
3. **Bring the running pages up to date.** Replace stale lines in `Project.md`. Add new decisions to `Decisions.md`.
4. **Snapshot:** `snapshot.py <project> save -m "<date>: <one line>"`.
5. **Reply** in under 250 words, then the sentence to paste into the next chat: "Read <project>/Project.md and the last log entry, and continue." Say it is safe to clear only if nothing is still running.

## Lessons
Before replying, ask what went wrong and what had to be repeated. Add each new lesson here in one line: what to do, then the case that taught it.

- Passing checks don't show how it looks: open the screenshots before calling anything done.
- Take counts and results from the log or file, never from memory.
- Check what already exists before proposing to make it.
- A scripted test aims perfectly; check target sizes and what a miss does before a person tries it.

## Rules
- Only facts from the session or files you checked.
- Never write passwords, keys or personal details into a note.
- Snapshots are local only. They hold text files under 3 MB, not art, audio or builds.
- `restore <commit> <path>` writes the old version beside the current file. Replace it only on a yes.
