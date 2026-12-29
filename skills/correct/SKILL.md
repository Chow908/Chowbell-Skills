---
name: correct
description: "Use when the person corrects you, or the same mistake happens a second time: make it fail loudly with a check instead of adding another note."
---

# Turn a repeated mistake into a check

Adapted from pstack by Lauren Tan (MIT, see LICENSE.txt): https://github.com/cursor/plugins/tree/main/pstack

A class of mistake counts once it has happened twice. Fix it at the highest level that works:

1. **Make it impossible:** one owner for each piece of state, one way to do each task, delete the old way someone would copy.
2. **Fail early:** a type, a build check or a script whose error names the fix.
3. **Test the behaviour:** a test or self-test line.
4. **Write a note last,** only for judgement calls, in the skill that does that work.

Prove a new check fails on the real past mistake. Then shorten the old note to point at the check.
