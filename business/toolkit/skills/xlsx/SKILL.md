---
name: xlsx
description: Retired in toolkit v1.0.12 and merged into budget-variance-summary. This note keeps the old address working.
---

# xlsx (retired)

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. Nothing here runs by itself.

Pattern: **retired alias**. Department: Retired names.

This skill was retired in v1.0.12 and replaced by `budget-variance-summary`: spreadsheet analysis is covered by the finance skills; this kit works on exports you paste. Open that skill instead: ../budget-variance-summary/SKILL.md .

What this skill did: Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns, computing formulas, formatting, charting, cleaning messy data); create a new spreadsheet from scratch or from other data sources; or convert between tabular file formats. Trigger especially when the user references a spreadsheet file by name or path — even casually (like \"the xlsx in my downloads\") — and wants something done to it or produced from it. Also trigger for cleaning or restructuring messy tabular data files (malformed rows, misplaced headers, junk data) into proper spreadsheets. The deliverable must be a spreadsheet file. Do NOT trigger when the primary deliverable is a Word document, HTML report, standalone Python script, database pipeline, or Google Sheets API integration, even if tabular data is involved.

## Don't
- Don't use this note as a skill; open `budget-variance-summary`.

v1.0 alias - toolkit v1.0.12, 2026-12-16.
