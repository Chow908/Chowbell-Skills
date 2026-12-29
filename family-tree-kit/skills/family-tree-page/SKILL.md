---
name: family-tree-page
description: Check a family tree for mistakes, then make one clickable family tree page that works offline, or a GEDCOM file for other family tree programs, with living people's details left out. Use for "make a family tree page", "chart my family", "check my tree for mistakes", "export a GEDCOM" or "is this safe to share".
---

# Family tree page

One small Python script, `scripts/family_tree.py`. It needs Python 3.8 or newer and nothing else. It uses no internet and never changes the tables it reads.

## The tables

Make a `people.csv` in the user's own folder, from their notes. Copy the header row from `sample/people.csv`.

| Column | What goes in it |
|---|---|
| `id` | A short code that never changes, such as `P001` |
| `name` | The name as the family uses it. Use the birth surname |
| `other_names` | Married names and other spellings |
| `living` | `yes`, `no` or `unknown`. Unknown is treated as living, unless there is a death date or the person was born at least 110 years ago |
| `birth`, `death` | `1871`, `12 Mar 1871`, `about 1871`, `before 1871` or `after 1871` |
| `birth_place`, `death_place`, `burial_place` | As the source gives them |
| `father_id`, `mother_id` | The `id` of each parent |
| `father_level`, `mother_level` | How sure that step is: `strong`, `moderate` or `speculative` |
| `partner_ids` | Codes with a semicolon between them |
| `source_ids` | Codes from `sources.csv`, with a semicolon between them |
| `notes` | Shown on the page |
| `private_notes` | Never leaves this file |

`sources.csv` sits next to it, with `id`, `title`, `where`, `url` and `says`. The script finds it by itself.

## Steps

1. **Check.** `python3 scripts/family_tree.py check people.csv`. Fix the errors with the user. Do not guess a value to make an error go away. The report also names the weak step that the most ancestors depend on, which is usually the best thing to research next.
2. **Make the page.** `python3 scripts/family_tree.py page people.csv --out family-tree.html --title "The Thimblewick family"`. Add `--root P001` to choose who the tree starts with.
3. **Look at it with the user.** Select a few people and read their facts and sources.
4. **Export**, if they want their tree in another program: `python3 scripts/family_tree.py gedcom people.csv --out family-tree.ged`.
5. **Scan before sharing.** Ask the user for words that must not appear, one to a line in a text file. Then run `python3 scripts/family_tree.py scan family-tree.html --words private-words.txt`.

On Windows, type `py` where it says `python3`.

## What the page and the GEDCOM file leave out

- Living people appear as "Living", with no dates, places, notes or sources. `--living names` shows a name and birth year. Use it only when the user asks for it and the page stays in the family.
- `private_notes` are never written.
- A source is included only if someone who has died cites it.
- If a living person's full name would still appear, for example inside a note, the script stops and says where.

The script can't judge a photo, or a fact that points to someone without naming them. The user reads the page before anyone else sees it.

## Rules

- Never publish or send the page. Give it to the user.
- Work on a copy if the user already has a tree in another program.
- `sample/` is an invented family. Never mix it into a real tree.
