# Product and Projects module

## When to load

Load when the request is about product and projects, or the Product and Projects SOP pack is being collected. Keywords: action items, customer feedback, feature requests, follow-up emails, issue tracking, meeting notes, minutes, project risks, reading comments, risk log, status, survey analysis.

## When not to load

Do not load when the request has no Product and Projects work, and no one has asked for the Product and Projects SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how work is planned and closed: the action-item format, risk scoring, how feedback is grouped, the definition of done, and who is told about changes.

Template: `sop-templates/product.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `meeting-notes-to-actions`

- Load when: Turn meeting notes or a transcript into decisions, action items with owners and dates, and follow-up drafts. Use when action items get lost after meetings.

- Do not load when: Schedule the next meeting. Summarise the whole project. Email the client.

- SOP it reads: Meeting notes and action format; Who is informed

- Approval: A person approves the follow-up message and any tasks created in a tracker.

- Contract: inputs, outputs, failure modes and checks are in `skills/meeting-notes-to-actions/SKILL.md`.

- Worked example: `skills/meeting-notes-to-actions/references/example.md`.

### `project-risk-register-updater`

- Load when: Update the project risk and issue log from recent notes and status updates. Use when the risk register is out of date by the time it is needed.

- Do not load when: Cancel the project. Rewrite the plan. Tell the client about the delay.

- SOP it reads: Risk scoring rules; Who is informed; Definition of done

- Approval: The project owner approves each change before the register is updated.

- Contract: inputs, outputs, failure modes and checks are in `skills/project-risk-register-updater/SKILL.md`.

- Worked example: `skills/project-risk-register-updater/references/example.md`.

### `feedback-themer`

- Load when: Group customer feedback into themes with counts and example quotes. Use when feedback piles up in inboxes, surveys and calls without a clear picture.

- Do not load when: Decide the roadmap. Reply to these customers. Build the feature.

- SOP it reads: Feedback taxonomy and privacy; Roadmap and request intake; Who is informed

- Approval: A product owner reviews themes before they influence decisions or are shared with customers.

- Contract: inputs, outputs, failure modes and checks are in `skills/feedback-themer/SKILL.md`.

- Worked example: `skills/feedback-themer/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written project rules so actions and risks use the house format. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the notes, and produces a draft list, which stays unsent until a person decides. 5. Human approval — The project lead approves the follow-up and any new tasks. 6. Deploy — Only approved items go out, and only through the people already agreed.

Business card: `business/product.md`. Technical card: `technical/product.md`.
