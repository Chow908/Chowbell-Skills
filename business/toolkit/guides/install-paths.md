# Install paths: ways to give your AI the toolkit

Every path below is optional. The simplest one is to send your AI a message with the link to the start file, then decide together what to use. The other paths put the same files inside the AI's own workspace, so they are there every time. Product features and limits depend on the plan and the workspace settings, so confirm each step in the vendor's current documentation. The links below were checked on 2026-12-02.

| Path | What you do | When it fits |
|---|---|---|
| Send a link | Paste the copy message from the toolkit page into a chat AI that can open links | Fastest. Nothing is installed. |
| Claude Project | Create a project, paste instructions, add knowledge files | A team that wants the same context in every chat |
| Claude skills | Upload skills as zips | Reusable, loaded when a task matches |
| Copilot agent | Create an agent with instructions and knowledge sources | Microsoft 365 organizations |
| ChatGPT custom GPT or project | Add instructions and files | Teams that use ChatGPT |
| The zip | Download once, unpack, upload or save into your own folder | Organizations that block links |
| Paste only | Paste one skill's text into the chat | No upload, no links |

## Send a link
Paste the copy message from https://businessops.chowbellgames.com/toolkit.html into a chat AI that can open links. It describes the toolkit and which skills could fit your role, and asks before using any. For an AI that cannot open links, use `llms-full.txt` (everything in one text file), or copy one skill from its page.

## Claude Project (instructions plus knowledge)
Anthropic describes Projects as workspaces with their own knowledge base and custom instructions that apply to every chat in the project, available on paid plans, with shared projects on Team and Enterprise.
1. Create a project and add the instructions from `guides/ai-setup-prompts.md` (the Claude version).
2. Add knowledge: `start.md`, the two lead skills (`skills/email-to-briefing/SKILL.md`, `skills/meeting-continuity/SKILL.md`), `templates/daily-brief.md`, `templates/meeting-prep-report.md`.
3. Optional: connect the company's SharePoint through your workspace's Microsoft 365 connector, if your administrator has enabled it (`guides/sharepoint-setup.md`).
Docs: https://claude.com/resources/articles/skills-explained

## Claude skills (upload as zips)
Each toolkit skill is a folder with a `SKILL.md`. Anthropic's help center describes uploading a custom skill as a zip whose top level is the skill folder (for example `email-to-briefing/SKILL.md`), then turning it on under Customize, Skills. It requires code execution to be enabled. Organization owners can provision a skill for everyone under organization settings, Plugins and skills. Anthropic's help center lists a 200-character limit on the description; every skill in this toolkit stays within it.
- Ready-made zips, one per skill: https://businessops.chowbellgames.com/toolkit/v1.0.0/skill-zips/email-to-briefing.zip (swap the name for any other skill).
- Some skills point at templates in the toolkit. Add those as project knowledge, or paste them when asked.
Docs: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills and https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization

## Copilot agent (instructions plus knowledge)
Microsoft documents that a Copilot Studio agent has an Instructions section (Overview, then Edit) and Add knowledge, where a SharePoint site or folder can be added by URL. With SharePoint as a knowledge source, the agent surfaces only content the signed-in user has permission to open (at minimum Read), and it searches only the sites or folders you register, plus their subfolders.
1. Create an agent and paste the instructions from `guides/ai-setup-prompts.md` (the Copilot version).
2. Add the company folder and the person's department folder as two separate SharePoint knowledge sources, each with a name and a plain description. In the instructions, refer to them by name.
3. Test as a person from another department: the agent should find nothing in a folder they cannot open. Use `skills/permissions-check/SKILL.md`.
Docs: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-instructions and https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint

## ChatGPT custom GPT or project
OpenAI documents that a custom GPT has instructions and knowledge files (up to 20 files, each up to 512 MB), and that a project keeps related chats, files and instructions together, with the file limit depending on the plan and project instructions applying only inside that project. Custom instructions also have a plan-dependent length limit.
1. Create a project (or a custom GPT) and paste the instructions from `guides/ai-setup-prompts.md` (the ChatGPT version), trimmed to fit.
2. Upload the same few files as above: `start.md`, the two lead skills, the two templates, `AGENTS.md`.
3. Optional: use your workspace's SharePoint app if your administrator has enabled it.
Docs: https://help.openai.com/en/articles/8554397-creating-and-editing-gpts and https://help.openai.com/en/articles/10169521-projects-in-chatgpt

## The zip (for organizations that block links)
Download https://businessops.chowbellgames.com/downloads/chowbell-business-toolkit-v1.0.0.zip, check its SHA-256 against `v1.0.0/SHA256SUMS.txt`, and unpack it. Then either upload the few files you want into the AI's knowledge area, or save the folder into your own SharePoint or synced folder. The smaller context pack (templates and the two shared-context skills only) is https://businessops.chowbellgames.com/downloads/chowbell-context-pack-v1.0.0.zip

## Paste only
Open any skill's page, choose Copy this skill, and paste it into the chat. It is one plain-text file.

## Whichever path you choose
Start small: the company folder, one department folder, the instructions file, and the two lead skills (daily email briefing, and meeting prep with action items). Check what each tool can read with `guides/capability-matrix.md`, and read `guides/data-handling.md` before connecting anything.
