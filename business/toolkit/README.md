# Chowbell Business Toolkit

A skill pack for office work. Tell your AI what you would like help with and it loads only the skills and context that fit. No audit is needed to start.

Start at `SKILL.md` (the router). It asks what you need, matches it in `references/intent-map.md`, then loads only the modules that apply.

## What is in this pack

- 104 skills: a core set of 15 listed in `start.md` and loaded by default, and 89 more in `catalog.md`, fetched only when needed. 35 are community skills with their licenses kept (`THIRD-PARTY-NOTICES.md`). 21 retired names point to their replacement.
- Two v1 skills: a daily email briefing (`email-to-briefing`) and meeting notes to actions (`meeting-notes-to-actions`). Other skills, including `meeting-continuity`, are optional
- `references/intent-map.md`, `references/discover.md` and `references/role-context.md`: what to load, how to find repeatable work, what to ask each role for
- Business and technical cards for each department, plus a matrix
- SOP fill-in templates, one per department
- A modular company context pack (`templates/shared-context/`) and an advanced four-layer memory template (`templates/memory/`), with guides in `guides/` (SharePoint setup, install paths, capability matrix, data handling)
- 13 invented sample runs in `samples/`, including a permissions denial test
- Invented fixtures with differently named columns, for the optional export path
- `tools/validate_skills.py`, `tools/scrub_check.py`, and `tools/validate_mapping.py` (Python standard library only)

## Privacy

Process work in the company's own environment. Minimize what is read. Redact names and personal data before drafting. Never send raw company files outside the company. See `references/privacy.md`. The public site stores no company data.

Provided as is, without warranty, and not professional advice (see `guides/about-and-as-is.md`). Hours and "time to productive" figures in the examples are invented or illustrative planning assumptions, not measured results.

Site: https://businessops.chowbellgames.com/toolkit.html
License: code and templates, MIT; documentation, guides, skills and sample runs, CC BY 4.0. Copyright 2026 Chowbell Games. Full terms: https://businessops.chowbellgames.com/toolkit/LICENSE . Contact: issues at https://github.com/Chow908/Business-Kits/issues
Start file (versioned): https://businessops.chowbellgames.com/toolkit/v1.0.13/start.md
Changelog: https://businessops.chowbellgames.com/toolkit/changelog.md
Index: https://businessops.chowbellgames.com/toolkit/index.json
