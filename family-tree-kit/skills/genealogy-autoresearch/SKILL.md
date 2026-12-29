---
name: genealogy-autoresearch
description: Build and extend a sourced family tree from what the user knows, using free archives, privacy rules for living people, and a confidence level on every fact. Use for "help me start my family tree", "find my great-grandparents", "who were the parents of" or "keep digging on this line". Not for looking up living people.
---

# Genealogy autoresearch

Adapted from mattprusak/autoresearch-genealogy (MIT License): structured notes, a check after every step, and protection of living people.

## Set up

1. Ask the user where their family notes should live. Make a folder there and copy in the files from `templates/`. Never write family data into this skill's folder.
2. Start from what the user knows: parents, then all four grandparents, with maiden names, home towns and rough years.
3. Ask what they have at home. A family Bible, letters, funeral cards and the backs of photos often answer more than a search does. Read those first.

| File | Holds |
|---|---|
| `Family_Tree.md` | The tree so far, one generation at a time |
| `person.md` | Copy once for each ancestor |
| `Research_Log.md` | Every search, including the ones that found nothing |
| `Open_Questions.md` | What is still unknown, and the next step for each |

## Living people

Treat someone as living unless you have a death record or they were born at least 110 years ago.

- Mark them Living. Record a name and a birth year at most, even if the user or a record gives you more.
- Never search the web for a living person. Follow their line through relatives who have died.
- Do not copy the list of survivors from an obituary into anything the user may share.
- Crop living people out of images, for example a shared gravestone.

## Research loop

Work in short rounds. Take one question, search, check, write it down, then choose the next.

1. Start with the most recent ancestor on a line who has died, and work back.
2. Try obituaries early. They often name parents, siblings, spouses and maiden names. Look at funeral home sites and local newspapers.
3. Then try cemetery sites, census records, state or provincial records, church and court records, and free archives such as FamilySearch.
4. Search spelling variants. Clerks wrote what they heard, so one family can appear as Thimblewick, Thimblewicke and Thimbelwick. Search a range of years around what the family remembers.
5. Look for a second source that does not copy the first. A sibling's obituary or death record is a good one, because it should name the same parents.
6. Compare place, age, spouse, children and neighbours before you accept a match. A matching name alone is not a match.
7. Write the search in `Research_Log.md`, with the exact words and years, even when it found nothing.
8. Show the user the evidence before you add or change a parent, a child or a marriage, and wait for their yes.

## How sure are we?

Give every fact a level, and give every step from a child to a parent its own level. One weak step makes everyone behind it uncertain.

| Level | Meaning |
|---|---|
| strong | A record made close to the event says so, or two or more independent sources agree |
| moderate | One solid source, or several that fit without saying it outright |
| speculative | A family story, an unsourced online tree, or a guess that fits |

If the user's memory and a record disagree, keep both and say so. Never raise a level to make the tree look better.

## Common traps

- Two people with one name, above all father and son. Titles such as "Sr." could move to the next man when one died.
- Families in small towns who married into each other more than once.
- Online trees that copy one another. Ten copies are one source.
- An index that misread the handwriting. Open the image before you quote it.
- Children recorded under a stepmother. Check the wedding date against the births.
- A page that would not load. That is "not searched", never "not found".

## Asking the user

- Ask one short question at a time, and only when the answer would open up a line.
- Paid archives, sign-ins, account terms and human checks are the user's. Name the exact record that would help, and let them fetch it.
- If a site turns you away, do not look for a way around it. Ask the user to open it and send you what they see.
- If you find something painful or private, tell the user plainly and kindly. Keep it out of anything meant to be shared until they decide.

## When a round ends

Tell the user the best thing you found, how sure it is, and what comes next. For a clickable tree, use the `family-tree-page` skill. For a written report, use `research-log-to-report`.
