# Family Tree Kit

Skills that help an AI assistant build a family tree you can check. You bring the names and the stories. It plans the search, writes down where each fact came from, says how sure it is, and makes a tree page you can click through.

Everything here is plain text, plus one small Python script. Read any of it before you use it.

## What is inside

| Skill | Use it to |
|---|---|
| `genealogy-autoresearch` | Build a tree step by step from what you know, with a source and a confidence level on every fact |
| `family-history-planning` | Plan a search, write proper citations, and settle records that disagree |
| `research-log-to-report` | Turn a long list of searches into a report people can read |
| `family-tree-page` | Check a tree for mistakes, then make a clickable page, or a GEDCOM file for other family tree programs |

There are also blank note templates, and a sample tree of an invented family, the Thimblewicks. Nobody in the sample ever lived.

## Start

**Any AI, nothing to install.** Copy the text in `PROMPT.txt` into your AI, and attach `family-tree-kit-full.txt` or give it the web address.

**Claude Code.** Copy the four folders in `skills/` into `.claude/skills/` in the folder where you want to keep your family notes. Then type: "Help me start my family tree."

**The Claude app.** Each skill is also a zip of its own. Open Plugins in the sidebar, choose Add, then Upload plugin, and pick the skill's zip. If your sidebar says Customize, open it, choose Skills, then the + button. Skills need code execution and file creation turned on in Settings.

**See the sample first.** With Python 3.8 or newer:

```
cd skills/family-tree-page
python3 scripts/family_tree.py check sample/people.csv
python3 scripts/family_tree.py page sample/people.csv --out sample-tree.html
```

Open `sample-tree.html` in a browser. On Windows, type `py` where it says `python3`.

## Before you start

- **Keep your family folder private.** Do not put your notes in a public repository or on a website.
- **Your AI's provider receives what your AI reads.** Leave out anything about living people that you would not send them.
- **An AI can be wrong.** It can misread a record or join two people with one name. Open the source before you believe a new ancestor.

`PRIVACY.md` has the full rules for living people. The skills follow the same rules.

## Reuse

You may copy, change and share this kit. See `PERMISSION.md` and `LICENSE`. Parts of two skills are adapted from other people's work, so keep `THIRD-PARTY-NOTICES.md` with any copy.
