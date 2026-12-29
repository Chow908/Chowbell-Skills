---
name: design-md
description: "[Any project] Write a DESIGN.md for a website or app from its real CSS, so every AI agent that builds a page keeps the same look. Use when someone wants pages to stop drifting, before a redesign, or before handing UI work to an agent. Not for inventing a new brand."
---

# Write a DESIGN.md

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

A DESIGN.md is one markdown file in the project root that says how the project should look. Agents read it before they make or change a page. It sits next to AGENTS.md, which says how to build the project. Without it, each new page is styled from whatever the agent guessed that day, and the site drifts.

Example: Chowbell Games wrote one after a relaunch, when older pages were still in the previous colours and nothing written down said which look was current.

## When to use
- Pages made at different times no longer match.
- Before asking an agent to build new pages or restyle old ones.
- Before a design review, so the review has rules to check against.

## When not to use
- To create a brand from nothing. This skill writes down a look that already exists. Choosing a new one is a design decision for a person.
- To copy another company's look. Public DESIGN.md collections are fine to read for structure, not to paste in.

## Inputs
- The stylesheet(s) the live pages use. The CSS is the truth.
- Two or three representative pages, viewed in a browser at desktop and phone width.
- Optional: an existing brand note, logo files, or a PRODUCT.md that says what the product is and who it is for.

## Steps
1. Read the CSS first. Pull out the custom properties (colours, fonts), and count the font sizes, radii, shadows, easing curves and media queries actually in use. Note values that appear once; they are often mistakes.
2. Look at the pages. Check which fonts really render. A font that is declared but blocked or never loaded is not the font people see; write down what they see.
3. Draft the file using `template.md` in this folder. Use real values only. If a section has nothing true to say, write that, don't invent rules.
4. Write the do's and don'ts from what went wrong. Each don't should name a real drift you saw (an old colour, a heavy heading, a looping effect).
5. Check the draft against the CSS a second time: every hex, size and breakpoint in the file should exist in the stylesheet. Fix the file, not the site, unless the person asks.
6. Show the draft to the person. They approve it before it goes in the project.
7. Keep it current. When the CSS changes on purpose, update the file in the same change.

## Rules
- The file describes; it does not decide. Disagreements between the file and the live site go to a person.
- Keep private things out: repo links, client names, unannounced dates. A DESIGN.md often ends up shared.
- Keep it short enough to read in five minutes. Tables beat paragraphs for tokens.

## Stop
Stop when every section is either filled from real values or marked "not decided". List the open questions for the person. Do not pick a colour, font or spacing they have not chosen.

Sources: the nine-section layout follows the DESIGN.md format popularised by Google Stitch and collected in VoltAgent/awesome-design-md (MIT). The method and wording here are Chowbell's.
