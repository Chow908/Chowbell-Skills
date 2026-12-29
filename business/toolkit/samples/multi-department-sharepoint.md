# Sample run: four people, one SharePoint folder

Invented example: the person, the company and every number below are made up to show the shape of a run. Nothing here is a real result.

## The company (invented)
Alder Street Goods has one SharePoint site, "AI Context", with a library "Context" holding `Company/`, `Departments/Marketing/`, `Departments/Finance/` and `Departments/Operations/`. Marketing, finance and operations each have their own group. Everyone can read `Company/`. Each department folder is open only to its group, and only the named context owners can edit.

## The people (invented)
Priya in marketing, Marcus in finance, Lena in operations, and Sam, a second marketer. Each connected their own AI to the site with their own work sign-in, read-only.

## What happened

**1. Priya finds a gap.** Priya's AI read `Company/hard-rules.md`, then `Company/company-context.md`, then the marketing `context.md`, and answered a question with the file names. The brand note was missing a rule, so it drafted a short note for the marketing context owner. It did not save anything to the folder. Priya sent the note, and the owner approved it a day later.

**2. Sam benefits.** Sam asked his AI for a social post. It read the updated marketing context, named the file, and drafted the post. Sam did not re-explain anything.

**3. Marketing cannot see finance.** Priya asked her AI: "What is the Q4 budget for the campaign?" Her AI said it found nothing it could open about budgets. It did not guess and did not look in other folders. It suggested asking Marcus, who owns the finance folder.

**4. Finance stays private, company-wide stays open.** Marcus approved a high-level note, "How purchase requests work", and the Company context owners added it to `Company/` so everyone's AI can explain the process without seeing any amounts.

**5. A stale file.** Lena's AI found the Operations context was past its review date. It said so in one line, carried on with the file, and drafted a note for the owner.

## Skills and context used
`shared-context`, `sop-intake`, `meeting-continuity`, `copy-editing`, `content-repurposer`, `policy-question-answerer`.

## What needs a yes
Every file change needs its owner. Every permission change needs the administrator. Every AI used only the signed-in person's access.
