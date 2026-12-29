---
name: push-check
description: "Check everything before work goes to GitHub or another remote: leaked keys, personal data, big files, dead links and failing tests. Use for \"push this\", \"ship it\" or \"is it ready to push\"."
---

> Merges a Chowbell skill with work by Charlie Hills, MIT licence (see LICENSE.txt).

# Push check

Tell the person what you found in plain words. Run every step; nothing is pushed until the end.

## Steps
1. **What is leaving:** `git status --short`, `git log --oneline @{u}..HEAD`, `git diff --stat @{u}..HEAD`. Say which files, which remote and branch, and whether it is public. If there is no remote, ask. Never create a public repository without a yes.
2. **Project checks:** run its own tests or build and read the final result. If it has none, say so.
3. **Sweep:** `bash scripts/push-sweep.sh .` from this skill's folder against the project (exit 0 clean, 1 problems, 3 nothing scanned, which is not a pass). It checks keys, tracked `.env` files, your home folder path, files over 50 MB and dead links. It scans tracked files, not history. If `gitleaks` is installed, also run `gitleaks git . --redact --log-opts="@{u}..HEAD"`; otherwise say it was not run.
4. **Also check by eye:** email addresses and other personal data, build folders and editor caches, and art, audio or code you may not have the right to publish.
5. **Fresh copy:** clone into a new empty temporary folder and follow the README's setup and first run as a stranger would. Say what this cannot prove, such as other operating systems.
6. **Second reader (optional):** if you can start a reviewer with no memory of this work, give it only the diff, and verify each finding before acting.
7. After any fix, run the checks again.
8. Show the summary and **ask before pushing**. Afterwards confirm the remote is up to date.

## Don't
- Don't push without a yes, force-push or rewrite history.
- Don't print a secret. A key that was already pushed is leaked: have them replace it at the provider first.
- Don't hide a failing test.

v2.0
