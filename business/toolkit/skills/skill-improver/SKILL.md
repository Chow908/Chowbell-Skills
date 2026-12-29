---
name: skill-improver
description: After a run, draft a skill-change note so the company can patch a published skill. Never edits skill files. Patches may only make a skill stricter or more specific.
---

# Skill improver

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **notice, draft proposal, hold**. Department: Shared context.

## When to use
A run showed that a published skill should be tighter or more specific for this company, and the change should be proposed as a patch, not written into the published file.

It is also the update path for the person's patterns: when they edit a draft, the writing skills offer a style-profile change through `writing-style`, and other skills a pattern note (template `templates/shared-context/note-templates/pattern-note.md`).

## When not to use
Not for: Edit a published skill file. Not for: Weaken a locked rule. Not for: Apply the patch (the owner applies it after approving).

## Inputs
- The skill that was used, and the published version it was based on
- What went wrong or was missing in the run
- The `skill-change` note template

## Steps
1. Name the published skill and the version (`based_on_version`). Describe the problem and the run that showed it, in enough detail for the owner, without extra personal data.
2. Draft proposed wording that is only stricter or more specific than the published skill. If the change would remove or weaken a locked rule (draft only; ask before acting; never send or delete; the never-in-vault list; permission limits; owner and changelog), stop and tell the person. Do not propose it.
3. Draft a `skill-change` note in the inbox, with the standard fields plus `skill`, `problem`, `proposed wording`, `run`, and `based_on_version`. Status starts as `proposed`. Destination is the overlay path (company, department, or person patch), never the published skill.
4. The lightest approval is the owner setting `status: approved` or replying yes to that proposal. This skill does not set approved on its own, and it never edits skill files.
5. If the owner wants to offer the change back, draft a second copy with status `suggest-upstream` and with company names, people and private paths stripped.
6. Return the drafted note. The owner applies it after approving.

## Outputs
- A drafted `skill-change` note, and optionally a stripped `suggest-upstream` copy.
- Never an edit to a published skill, and never an applied patch.

## Approval
The owner approves by setting `status: approved` or by a clear yes on that proposal. The assistant never edits skill files.

## Failure modes
- The change would loosen the skill or touch a locked rule: refuse and explain.
- The run cannot be described without client data: strip it or stop and ask.

## Checks
- The proposal is stricter or more specific, not looser.
- Locked rules are untouched.
- The destination is an overlay path, not the published skill.
- No skill file was edited.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't edit published skill files, or any skill file.
- Don't propose a patch that weakens a locked rule or makes a skill looser.
- Don't set `status: approved` yourself.
- Don't include passwords, personal data or client data in a `suggest-upstream` copy.

v1.0 - toolkit v1.0.3, 2026-12-02.
