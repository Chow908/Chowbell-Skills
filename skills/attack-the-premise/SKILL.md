---
name: attack-the-premise
description: "Use when two or more fixes that share one assumption have failed, or it still feels wrong after a fix."
---

# Question the assumption behind failed fixes

Adapted from pstack by Lauren Tan (MIT, see LICENSE.txt): https://github.com/cursor/plugins/tree/main/pstack

1. Write the one sentence every failed fix assumed.
2. Before another fix, find something that would look different if that sentence were false, and check it. Look at where the failures cluster, not only how bad they are.
3. If it is false, change what causes the problem instead of adding something that cleans up after it.

Example: louder sounds and new timing did not help a scare that "felt random". The assumption was that the events were fine and only weak. The fix was that each event had to answer something the player did.
