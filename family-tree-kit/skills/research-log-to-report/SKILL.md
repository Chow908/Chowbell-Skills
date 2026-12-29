---
name: research-log-to-report
description: Turn a genealogy research log (a CSV, a spreadsheet or a Markdown table) into a readable research report with footnoted citations. Use when the user has a list of searches and wants a written account of what was found, what was ruled out and what is still open.
---

# Research log to research report

## Input

A log where each row is one search: date, question, where, the words searched, the result, the citation, and notes. See `examples/log.csv`. If a column is missing, work with what is there and say what you could not fill in.

## Steps

1. Read the whole log first. Write down the main research question in one sentence.
2. Check for living people. Leave their details out, and tell the user where you did.
3. Open with a short summary: what is now known, what was ruled out, and what is still open.
4. Write one paragraph for each row, or for a few rows that belong together. Say what was searched and what was found.
5. Put each row's citation in a footnote on its paragraph. Never invent a citation. If a row has none, write "no source recorded".
6. Turn the notes into sentences without adding to them. If the log says "maybe the same man", the report says maybe.
7. Put exact words from a record in a block quote.
8. Report empty searches as findings, for example: "A search of the 1901 census index for Larkmere found no matching household."
9. Separate "searched and found nothing" from "could not be opened".
10. Vary how paragraphs begin, and link them so the report reads as one account.
11. End with an analysis: how the new findings fit what was known, every contradiction, how sure each conclusion is, and the next steps in order.

## Output

A Markdown report, or a document if the user asks for one: summary, account with footnotes, analysis, next steps. `examples/report.md` shows the shape.

## Check before you hand it over

- Every claim has a footnote, or is marked as your own reasoning.
- Every row of the log is in the report, or you say why it was left out.
- No conclusion is stronger than its source.
- No living person's details appear.
