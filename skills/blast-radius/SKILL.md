---
name: blast-radius
description: "Use before committing a change to shared code, or a small diff you don't trust: find what it breaks elsewhere and prove it."
---

# Find what a change breaks elsewhere

Adapted from pstack by Lauren Tan (MIT, see LICENSE.txt): https://github.com/cursor/plugins/tree/main/pstack

1. Read the diff, including what it now does differently that the diff does not spell out.
2. Find the **one fact** the change is safe because of.
3. Look where a text search stops: timing, saved data, log events other checks read, assets loaded by name, another language reading the same file.
4. Prove the fact as far down this list as is cheap, and say where you stopped: said it; pointed at the line; showed the bad case can't happen; ran it; reproduced it in the running program.
