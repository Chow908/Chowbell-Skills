# SharePoint setup

One SharePoint site holds the shared context.

```text
SharePoint site: AI Context
└── Library: Context
    ├── Company/          company-context.md, hard-rules.md, glossary.md, brand/, policies/
    ├── Departments/      one folder per department: agent-instructions.txt, context.md, sops/, templates/
    └── _setup/           departments.csv, IT working files only
```

A person's own notes live in their OneDrive (AI Context/me.md), readable only by them.

| Folder | Can read | Can edit |
|---|---|---|
| Company | All staff | Company context owners (two named people) |
| Departments/<Dept> | That department, plus leadership | That department's context owners |
| _setup | IT admins | IT admins |

Steps for IT, and the setup script outline: https://businessops.chowbellgames.com/context.html#setup

Check each AI tool's current SharePoint support before promising it to a client. If a tool doesn't read `.md` files well, store the context files as `.docx` or `.txt` instead.
