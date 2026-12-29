# Coverage check: public skill examples

Checked on 2026-12-02 against "39 Claude Skills Examples" (AI Blew My Mind, Daria Cupareanu and 22 creators, 2026-01-25): https://aiblewmymind.substack.com/p/claude-skills-36-examples . The post and the linked skills (Notion pages, Google Docs, Drive files, Substack posts) state no redistribution license, so none were copied. The one GitHub link (frontend-design in anthropics/claude-code) is under Anthropic's proprietary terms, so it was not copied either; `impeccable` covers that job. The table says which toolkit skill does each job, in our own words, or why it is a gap.

| Example | Covered by | Result |
|---|---|---|
| Voice DNA | `writing-style` (core) | Covered |
| Content Extraction | `content-repurposer` | Covered |
| Newsletter Ideation | `brainstorming`, `newsletter-drafter` | Covered |
| Substack Notes | `content-repurposer` | Partly: no Substack-specific patterns |
| Substack TOC Generator | none | Gap by design: one platform's link format |
| SEO Optimizer | `copy-editing` (on-page wording) | Gap by design: fetches pages and searches Google; SEO skills left upstream |
| Creative QA Check | `copy-editing`, `verification-before-completion` | Covered |
| Publication Proofreader | `copy-editing` | Covered |
| LinkedIn Teaser Generator | `content-repurposer` | Covered |
| Voice Skills | `writing-style`, `humanizer` | Covered |
| Hero Image Prompt Generator | none | Gap by design: image generation |
| The Self-Interview | `brainstorming` | Covered |
| YouTube Toolkit | none | Left out for security: downloads media and runs tools |
| Brand Design System | `impeccable`, `presentation-outline`, the Company brand file | Covered |
| Slides Presentation Builder | `presentation-outline`, `pptx`, `impeccable` | Covered |
| Pre-Sale Article / Lead Magnet | `copywriting`, `doc-and-proposal-writer` | Covered |
| Post Live Class Email | `email-writer`, `lead-followup-drafter` | Covered |
| Email Conversion Tester | `copywriting`, `copy-editing` | Partly: no send-time testing |
| Social Media Amplification | `content-repurposer`, `launch` | Covered |
| Business Profile | `product-marketing`, the Company folder | Covered |
| Ideal Customer Profiles | `product-marketing`, `customer-research` | Covered |
| Analytics Tracking | none | Gap by design: needs site and tag-manager access |
| Frontend Design | `impeccable` | Covered |
| Automated UI Test | none | Left out: developer tool that reads test credentials |
| MCP Execution Debugger | none | Left out: developer tool |
| Verify-Work | `verification-before-completion` (core) | Covered |
| Engineering Standards | `shared-context` (company rules) | Partly: developer scope |
| Project-Specific Context | `shared-context` | Covered |
| Business Case Builder | `business-case-builder` (new, extended) | Covered in our own words |
| Presentation Builder | `presentation-outline`, `pptx` | Covered |
| Inventory Analyst | `spreadsheet-analysis` | Partly: no marketplace data pull |
| Word Document Styling | `docx` with the company template | Covered |
| Live Class System | `task-and-project-tracker`, `sop-from-notes` | Covered |
| Brand/Contractor Onboarding | `product-marketing`, `shared-context` | Covered |
| Blue Fish (learning moments to Notion) | `decision-log`, `shared-context` | Partly: no writes to Notion |
| Meeting Analyzer | `meeting-notes-to-actions`, `meeting-analyzer` | Covered |
| Job Description Analyzer | `job-description-writer` (hiring side) | Gap by scope: personal job hunting |
| Micro-Experiments | `brainstorming` | Partly: career coaching is out of scope |
| The Skill Builder | `skill-improver` (patches) | Partly: new skills follow the toolkit's skill template |
