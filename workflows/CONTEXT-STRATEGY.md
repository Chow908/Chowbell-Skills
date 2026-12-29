# Context strategy

An agent only knows what it reads. Read too little and it guesses; read everything and the important lines get lost.
So each fact has one home, and everything else points to it.

| Layer | File | Holds | Read |
|---|---|---|---|
| 1. Entry | `CLAUDE.md` | Standing rules and a table: project, where it lives, what to read first | Every chat |
| 2. Now | `<project>/Project.md` | What is true today, open next steps. Under 4,000 characters | When that project comes up |
| 3. History | `<project>/Log.md` | What happened. Newest at the bottom, never edited | The last entry, to pick work up |
| 4. Why | `<project>/Decisions.md` | Numbered decisions with reasons | Before changing something |
| 5. How | `.claude/skills/<name>/SKILL.md` | How to do one kind of work, with its lessons | Only when doing that work |

## Rules that keep it working
- **Replace in `Project.md`, append in `Log.md`.** A page that only grows stops being read.
- **Say what was checked.** "Built" and "a person tried it" are different facts.
- **Route, don't copy.** The entry file names files. It does not repeat them.
- **A lesson lives where the work is.** A lesson about deploys goes in the deploy skill, not the entry file.
- **If a lesson fails twice, make it fail loudly** with a test or a check, then shorten the note.
- **Delete nothing quietly.** Move old files to an archive folder and write down how to get them back.
- **Keep secrets and personal details out of notes.**

## Give bulk work to local models
- The main agent does judgement, code and review. Drafting many variations, pictures, sounds and long condensing go to a local model through a queue.
- A queue job is a small file: what to make, which worker, priority, status.
- A worker's output is **unreviewed** until someone checks it. Workers never edit the game or the notes.
- Read the last report before queuing more.
