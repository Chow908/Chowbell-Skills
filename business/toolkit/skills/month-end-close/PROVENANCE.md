# Provenance: `month-end-close`

- **Label:** Community (alirezarezvani/claude-skills, 30.8k stars)
- **Source repository:** https://github.com/alirezarezvani/claude-skills (maintainer: Alireza Rezvani (alirezarezvani))
- **Path in the repository:** `finance/skills/month-end-close`
- **Commit imported:** `40b19f35dbeb989f87fae219f700cbc7af635a61` (2026-12-03)
- **Exact source:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/finance/skills/month-end-close
- **Stars at time of import:** 30,838 (2026-12-02)
- **License:** MIT. Copyright (c) 2025 Alireza Rezvani. Licensed under the MIT License. The license text is in `LICENSE.txt`.
- **NOTICE:** The repository has no NOTICE file.
- **Security verdict:** Scripts bundled after review (read-only)

## What it does

Month-end close: checklist and calendar, bank-to-ledger reconciliation, and flux explanations.

## Files imported

- `SKILL.md`
- `assets/bank_statement.example.csv`
- `assets/close_plan.example.json`
- `assets/flux_input.example.csv`
- `assets/gl_cash.example.csv`
- `assets/reconciliation_signoff.md`
- `references/close_calendar_and_benchmarks.md`
- `references/flux_analysis_and_materiality.md`
- `references/reconciliation_standards.md`
- `scripts/close_calendar_planner.py`
- `scripts/flux_analyzer.py`
- `scripts/reconciliation_matcher.py`
- LICENSE.txt (copy of the repository LICENSE)

## Scripts review

Bundled after review. Each script uses only the Python standard library, reads only the input file it is given, prints its result, and makes no network calls, starts no other programs, reads no environment variables or credentials, and writes or deletes no files. Read a script before running it, and ask the user first.

## Changes made by Chowbell Business Ops

- Added a toolkit preface after the frontmatter in `SKILL.md` (marked as added by Chowbell Business Ops). The upstream text below it and the frontmatter are unchanged.
- Added `chowbell-overlay.md` (toolkit rules, security verdict, how the skill fits with Chowbell skills).
- Added `references/triggers.md` (trigger check).
- Added this `PROVENANCE.md`.
- Added `LICENSE.txt`, a copy of the repository's license, because the skill folder had none.

Imported on 2026-12-02 (v1.0.4 or v1.0.5). The upstream project may have changed since this commit; the exact source link above shows the imported version.
