# Canonical audit fields

The intake does not require a vendor's exact column names. Accept CSV, XLSX, JSON, or a pasted table. The company's AI proposes a column-to-field mapping, scores confidence, flags missing or unclear fields, and waits for a person to confirm before hours are totalled. The confirmed mapping is saved and reused. See `references/how-to-map.md` and `templates/mapping.schema.json`.

Process the export in the company's own environment. Redact names and personal data before drafting. Never send the raw file outside the company. See `references/privacy.md`.

Required canonical fields: `department`, `task`, `frequency`, `time_per_run_min`, `tools_used`. Optional: `people_involved`, `pain_notes`, `owner`.

SOP status is tracked alongside the audit, not inside each audit row. See `templates/sop-status.schema.json`.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `department` | text | Yes | Department name as the audit tool labels it (e.g. Finance) |
| `task` | text | Yes | The repetitive task in the person's words |
| `frequency` | text | Yes | How often: daily, weekly, monthly, or a number per week |
| `time_per_run_min` | number | Yes | Minutes each time it is done |
| `people_involved` | number | No | How many people do it |
| `tools_used` | text list | Yes | Tools or systems touched, separated by semicolons |
| `pain_notes` | text | No | What makes it painful or error-prone |
| `owner` | text | No | Who owns the process |

Weekly hours for a row = occurrences per week x time_per_run_min x people_involved (default 1) / 60.

JSON form: `{"audit":{"date":"2026-12-01","rows":[{...}]},"sops":{"packs":[{...}]}}`. See `templates/sample-audit.csv` (canonical names), `templates/fixtures/` (invented exports with different names), `templates/sample-sop-status.csv` and `templates/audit-intake.schema.json`.
