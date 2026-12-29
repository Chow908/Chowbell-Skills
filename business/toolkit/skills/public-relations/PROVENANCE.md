# Provenance: `public-relations`

- **Label:** Community (coreyhaines31/marketingskills, 64.1k stars)
- **Source repository:** https://github.com/coreyhaines31/marketingskills (maintainer: Corey Haines (coreyhaines31))
- **Path in the repository:** `skills/public-relations`
- **Commit imported:** `68882ca594fc09dccb6385118df4b06ded66a26e` (2026-12-01)
- **Exact source:** https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/public-relations
- **Stars at time of import:** 64,059 (2026-12-02)
- **License:** MIT. Copyright (c) 2025 Corey Haines. Licensed under the MIT License. The license text is in `LICENSE.txt`.
- **NOTICE:** The repository has no NOTICE file.
- **Security verdict:** Instruction-only; flagged: reference shows public news-feed shell commands

## What it does

Press releases, media pitches, statements and crisis notes from approved facts.

## Files imported

- `SKILL.md`
- `references/crisis-communications.md`
- `references/journalist-pitching.md`
- `references/media-outlets.md`
- `references/newsjacking.md`
- `references/podcast-guest-prep.md`
- `references/press-platforms.md`
- `references/press-releases.md`
- `references/statement-templates.md`
- `references/story-angles.md`
- LICENSE.txt (copy of the repository LICENSE)

## Scripts review

This skill has no scripts. Flagged: `references/newsjacking.md` shows example shell commands (`curl`) that fetch public news feeds (Google News RSS, Hacker News search, Reddit). They use no credentials and change nothing, but they are network calls: the assistant does not run them. It may use the AI tool's normal web search instead, after a yes.

## Changes made by Chowbell Business Ops

- Added a toolkit preface after the frontmatter in `SKILL.md` (marked as added by Chowbell Business Ops). The upstream text below it and the frontmatter are unchanged.
- Added `chowbell-overlay.md` (toolkit rules, security verdict, how the skill fits with Chowbell skills).
- Added `references/triggers.md` (trigger check).
- Added this `PROVENANCE.md`.
- Added `LICENSE.txt`, a copy of the repository's license, because the skill folder had none.
- Left out: `evals/evals.json`.

Imported on 2026-12-02 (v1.0.4 or v1.0.5). The upstream project may have changed since this commit; the exact source link above shows the imported version.
