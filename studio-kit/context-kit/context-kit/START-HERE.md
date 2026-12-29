# Context and project log kit

For anyone who works with an AI agent over many chats and is tired of explaining the project again each time.
Written by Chowbell Games. Set up takes about five minutes.

## What you get
| Skill | Say | What happens |
|---|---|---|
| `project-notes` | "start a project", "where were we on X" | Three short files per project: what is true now, what happened, what was decided |
| `project-log` | "log this", "what changed", "revert that" | A session note, a local snapshot of your files, and one sentence to paste into the next chat |
| `playtest-feedback-loop` | paste your playtest notes | Notes written down first, causes found before fixes, an honest report |
| `skill-improvement` | "remember that lesson" | Lessons go into the skill that needs them, and dead ones are removed |

Also inside:

| Skill | For |
|---|---|
| `game-1-concept` to `game-4-polish` | Taking a game from idea to a stable build |
| `game-vfx` | Timing, layering and review for visual effects |
| `interior-lighting` | Dim interiors in Unreal Engine |
| `game-sound-effects` | Local sound effects with MMAudio |

`ART-PIPELINE.md` and `tools/comfy_batch.py` cover ComfyUI batches.

## Install
1. Unzip.
2. Copy the folders inside `skills/` to where your agent reads skills.
   - Claude Code, one project: `<your project>/.claude/skills/`
   - Claude Code, every project: `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`)
3. Copy `CLAUDE-template.md` to your project root as `CLAUDE.md` and fill in the blanks. If you already have one, add the parts you want.
4. Start a new chat and say: **start a project called My Project**.

`project-notes` alone is enough to begin. Add the others when you want them.

## Snapshots (optional, used by project-log)
Needs Python 3 and Git.
1. Copy `skills/project-log/scripts/project-log.example.json` to `project-log.json` beside it.
2. Set `root` to the folder that holds your projects, and list each project's folders.
3. Run `python snapshot.py <project> save -m "first snapshot"`.

History is stored in `~/project-history/`, outside your folders. Nothing is pushed anywhere.

## Read next
- `CONTEXT-STRATEGY.md`: what goes where, and why it stays small
- `WORKFLOWS.md`: a normal day, start to finish
