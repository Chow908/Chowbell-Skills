# Provenance: `impeccable`

- **Label:** Community (pbakaus/impeccable, 121.1k stars)
- **Source repository:** https://github.com/pbakaus/impeccable (maintainer: Paul Bakaus (pbakaus))
- **Path in the repository:** `.agents/skills/impeccable`
- **Commit imported:** `e2da0608df42e8072da289886c361542ddd70790` (2026-12-01)
- **Exact source:** https://github.com/pbakaus/impeccable/tree/e2da0608df42e8072da289886c361542ddd70790/.agents/skills/impeccable
- **Stars at time of import:** 121,073 (2026-12-02)
- **License:** Apache-2.0. Copyright Paul Bakaus. Licensed under the Apache License, Version 2.0. The license text is in `LICENSE.txt`.
- **NOTICE:** The repository's NOTICE.md is copied as `NOTICE.md`. It credits ehmo's platform-design-skills (MIT) for `reference/ios.md` and `reference/android.md`, and fonts used only by the browser extension (not included).
- **Security verdict:** Instruction-only here; launcher and browser scripts stripped

## What it does

Design direction and critique that makes pages, slides and documents look less generic.

## Files imported

- `SKILL.md`
- `reference/adapt.md`
- `reference/adapt.native.md`
- `reference/android.md`
- `reference/animate.md`
- `reference/audit.md`
- `reference/audit.native.md`
- `reference/bolder.md`
- `reference/clarify.md`
- `reference/colorize.md`
- `reference/component-review.md`
- `reference/craft-floor.md`
- `reference/craft.md`
- `reference/critique-rubric.md`
- `reference/critique.md`
- `reference/degraded/asset-producer.md`
- `reference/degraded/documenter.md`
- `reference/degraded/finish-reviewer.md`
- `reference/degraded/manual-edit-applier.md`
- `reference/degraded/motion-reviewer.md`
- `reference/delight.md`
- `reference/distill.md`
- `reference/document.md`
- `reference/extract.md`
- `reference/harden.md`
- `reference/init.md`
- `reference/ios.md`
- `reference/layout.md`
- `reference/mode-operate.md`
- `reference/mode-persuade.md`
- `reference/mode-read.md`
- `reference/new-work-comp.md`
- `reference/new-work-world.md`
- `reference/new-work.md`
- `reference/onboard.md`
- `reference/operate.md`
- `reference/optimize.md`
- `reference/overdrive.md`
- `reference/polish.md`
- `reference/quieter.md`
- `reference/region-map.md`
- `reference/routing.md`
- `reference/shape.md`
- `reference/typeset.md`
- `reference/visualize.md`
- LICENSE.txt (copy of the repository LICENSE)
- NOTICE.md (copy of the repository NOTICE, as the Apache License requires)

## Scripts review

Not bundled. Upstream ships a launcher (`scripts/impeccable`) that downloads and runs a prebuilt binary on first use, browser scripts that inject into live pages, and sub-agent configs. None of these are included. Also left out: the reference files for the `hooks`, `live`, `generate`, `doctor` and `foundations` commands, which install an edit hook, inject scripts into a running page, or repair project settings files. The skill text has its own path for this case ("Launcher unavailable"): the assistant says context loading did not run and reads PRODUCT.md and DESIGN.md directly. Commands in the text that call the launcher are not available here.

## Changes made by Chowbell Business Ops

- Added a toolkit preface after the frontmatter in `SKILL.md` (marked as added by Chowbell Business Ops). The upstream text below it and the frontmatter are unchanged.
- Added `chowbell-overlay.md` (toolkit rules, security verdict, how the skill fits with Chowbell skills).
- Added `references/triggers.md` (trigger check).
- Added this `PROVENANCE.md`.
- Added `LICENSE.txt`, a copy of the repository's license, because the skill folder had none.
- Added `NOTICE.md`, a copy of the repository's NOTICE file.
- Replaced, line for line, the steps that start a local server, inject a script into a running page or open a debugging port with a marked note, in: `reference/audit.md`, `reference/critique.md`. This is a modification under the Apache License 2.0, section 4(b).
- Left out: `agents/impeccable_asset_producer.toml`, `agents/impeccable_documenter.toml`, `agents/impeccable_finish_reviewer.toml`, `agents/impeccable_manual_edit_applier.toml`, `agents/impeccable_motion_reviewer.toml`, `agents/openai.yaml`, `reference/doctor.md`, `reference/foundations.md`, `reference/generate.md`, `reference/hooks.md`, `reference/live-setup.md`, `reference/live.md`, `scripts/VERSION`, `scripts/command-metadata.json`, `scripts/data/font-index-failures.json`, `scripts/data/font-index.json`, `scripts/engine-checksums.txt`, `scripts/impeccable`, `scripts/impeccable.cmd`, `scripts/live-browser-dom.js`, `scripts/live-browser-ignores.js`, `scripts/live-browser-session.js`, `scripts/live-browser.js`, `scripts/modern-screenshot.umd.js`.

Imported on 2026-12-02 (v1.0.4 or v1.0.5). The upstream project may have changed since this commit; the exact source link above shows the imported version.
