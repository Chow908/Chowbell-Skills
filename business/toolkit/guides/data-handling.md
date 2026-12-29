# Data handling: what goes in the shared folders, and what does not

The toolkit is a set of plain-text files. It does not collect, store or send your data, and this site stores none of it. The Company and Department folders live in your own SharePoint. This page says what belongs in it, what never does, and what to check with your own AI provider. It is general guidance and makes no claim about any provider's handling of data.

## What never goes in the shared folders
- Passwords, keys, tokens and recovery codes
- Personal data about employees, customers or anyone else (home addresses, ID numbers, health, payroll, performance reviews)
- Client or customer data and confidential contract terms
- Anything under legal hold or covered by a confidentiality duty you have not cleared
- Financial account numbers and card details
- Large files and binaries (link them and add a short Markdown summary instead)
- Anything the owner has not agreed to share
If unsure, leave it out and ask the folder's owner.

## What does belong
Plain Markdown notes about how the company works: about, mission, values, what we do, org overview, policies and SOPs (the rules, not the records), systems and tools (names and owners, not credentials), glossary, brand and decisions. Keep personal notes in your own OneDrive at AI Context/me.md, outside shared folders. Each shared file has an owner, a Last reviewed date, a Review every period and an Applies to line.

## What to check with your own AI before you connect it
Prompts, and any files or mail the AI reads, are processed by your AI vendor under your company's agreement with them. Use only AI tools your company has approved.

Different tools and plans handle conversation data differently, and the settings change. Before anyone connects an AI to the shared folders, the person responsible can check, in the provider's current documentation and the workspace's admin settings:
1. Retention: how long conversations, uploaded files and any memory are kept, and how to delete them.
2. Training: whether conversations, files or custom instructions may be used to improve models, and whether your plan or workspace turns that off.
3. Who can see it: whether a workspace administrator can read conversations, and whether shared projects are visible to other members.
4. Connector scope: that the connector acts as the signed-in person, which accounts it can reach, and whether it is read-only.
5. Location and compliance: whether your industry or region has rules about where data may be processed.
Write down the answers for your plan in a company note (`how-we-use-ai.md`) so everyone sees the same rules.

## A simple habit
Before pasting or saving anything, ask: "Would I be comfortable if everyone who can open this folder read it?" If not, it does not go in.

## Redaction
When you use an AI on real work, remove names and personal data before it drafts, and keep raw files inside the company. `tools/scrub_check.py` can scan text for private-looking patterns; read it before you run it.
