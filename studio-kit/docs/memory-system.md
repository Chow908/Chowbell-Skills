# The four-layer memory system for AI agents

# The four-layer memory system

AI agents forget between sessions. We give them four layers of memory, each smaller and more persistent than the next, and a few rules for when to read and write.

| Layer | What | Size | Loaded |
|---|---|---|---|
| 1. Built-in memory | Short facts and pointers (where things live, one current warning) | 2,000 characters or less | Every prompt |
| 2. Rules file (`AGENTS.md`, `CLAUDE.md`) | Hard rules, logging duties, tone | Keep lean | Every prompt |
| 3. Notes vault | Everything else: canon, plans, journals, context packs | Unbounded | On demand |
| 4. Session search | Past conversations | Unbounded | On demand, last resort |

**Cross-layer rule:** store each fact in the smallest layer that fits it, and point to it from the bigger layers. Never copy long content into layers 1 and 2. If a fact changes, fix it where it lives, then fix any pointer.

## What lives in the vault
- **Per-agent private folder**: `working-context.md` (overwritten, under 60 lines: Now, Next, Blocked, Open files), `mistakes.md` (one bullet each: date, what went wrong, the rule), and `daily/YYYY-MM-DD.md` (start, checkpoint, done, correction lines).
- **Shared project journal**: one file per day, one tagged line per event (`- HH:MM [tag] (who) what happened -> where`). Tags match the context packs. This is the project's day-by-day truth.
- **Context packs**: one note per area holding current state and pointers. An agent loads only the pack for its task.
- **Decisions log**: one dated line for every decision the project lead makes.

## When to read
1. Session start: user profile, project state, your working context, your mistakes, today's daily file, the last lines of the decisions log.
2. After a context reset: reread your working context and today's daily file before acting.
3. When you need detail: follow the pointer to the note that owns the fact.

## When to write (mandatory)
- Task start: choose the context pack, write a start line.
- Anything happens to the game: one journal line.
- An area's state changes: overwrite that pack's Current state.
- Every 3 to 5 tool calls: a checkpoint line.
- Task completion: a done line saying how it was verified.
- The project lead makes a decision: one line in the decisions log.
- The project lead corrects you: a bullet in `mistakes.md`; if it is a lasting preference, also in the user profile.

Writing memory never needs permission. It is not a commit and not a publish.

## Why it works
Resuming from two small files beats re-reading a transcript. Mistakes become rules. The project lead can read the journal between sessions without asking.
