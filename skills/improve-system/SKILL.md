---
name: improve-system
description: Mine your Claude Code prompt history for repeated corrections, retyped jobs and re-pasted text, then propose fixes. Use when asked what keeps going wrong or how to improve the setup.
---

# Improve the system

1. Run `python scripts/improve-system.py --days 14` from this skill's folder (`python3` on Mac and Linux). Add `--topic 'word|word'` to look at one kind of work. It only reads history and writes a report under `~/.claude/logs/improve-system/`.
2. Read the report and its `.json`. The detector works from phrases, so drop quotes that are not really corrections.
3. Group what is left by meaning. For each: is there no rule, a rule that is not working, or a rule that is wrong?
4. Propose each fix in the smallest place that works: one short line in a project file, a step in a skill, a note, or a new skill.
5. Show every change before making it, and keep a dated copy of the file.

## Don't
- Don't change a file without approval.
- Don't share the report. It quotes your own prompts.
- Don't delete an existing rule without asking.

v1.0 - first draft, with Don't section and trigger check.
