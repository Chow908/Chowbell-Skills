---
name: animated-numbers
description: "Make numbers count up on screen at the moment they are mentioned. Use in recap or devlog videos."
---

# Animated numbers

1. List each number, its time and source.
2. Add each: `drawtext=fontfile=FONT.ttf:text='%{eif\:min(N\,(t-START)*RATE)\:d}':enable='between(t,START,END)'` replacing N, START, END and RATE.
3. Check a still at each.

## Don't
- Don't show a number you cannot source.

v1.0
