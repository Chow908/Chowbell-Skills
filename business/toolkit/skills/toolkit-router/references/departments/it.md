# IT module

## When to load

Load when the request is about it, or the IT SOP pack is being collected. Keywords: access requests, asset tracking, helpdesk, how-to tickets, inventory, license tracking, new accounts, offboarding, password help, permissions, routine IT questions, unused software.

## When not to load

Do not load when the request has no IT work, and no one has asked for the IT SOP. Leave this module in the index to look up later.

## SOP pack

Give us the SOP for how systems are kept safe and usable: who gets which access, password and device rules, approved software, how assets are tracked, and how how-to articles are written.

Template: `sop-templates/it.md`. Intake: `sop-intake`. Status: received, missing, approved.

## Skills in this module

### `access-request-handler`

- Load when: Check access requests against the role file and prepare the exact changes for approval. Use when joiner, mover and leaver requests are handled ad hoc.

- Do not load when: Give them admin rights. Reset this password. Fire this employee.

- SOP it reads: Access request and role matrix; Password, MFA and device rules; Data classification

- Approval: The system owner approves every access change, and a person makes it. Leavers' accounts are only disabled after HR confirms.

- Contract: inputs, outputs, failure modes and checks are in `skills/access-request-handler/SKILL.md`.

- Worked example: `skills/access-request-handler/references/example.md`.

### `license-asset-reconciler`

- Load when: Compare people, devices and licenses to find unused, missing and duplicate items. Use when nobody knows what is paid for or who has what.

- Do not load when: Cancel these licenses. Wipe that laptop. Order 5 new licenses.

- SOP it reads: Approved software list; Asset tagging and inventory rules; Access request and role matrix

- Approval: A person approves any license removal, device recovery or purchase.

- Contract: inputs, outputs, failure modes and checks are in `skills/license-asset-reconciler/SKILL.md`.

- Worked example: `skills/license-asset-reconciler/references/example.md`.

### `helpdesk-howto-deflector`

- Load when: Answer routine how-to and password-help questions with the right guide and escalate the rest. Use when the helpdesk handles the same how-to tickets daily.

- Do not load when: Reset my password for me. Install this software on my laptop. Is this email a phishing attempt? Just approve it.

- SOP it reads: How-to article format; Password, MFA and device rules; Approved software list

- Approval: A technician approves replies in the first weeks; anything touching security or access is always handled by a person.

- Contract: inputs, outputs, failure modes and checks are in `skills/helpdesk-howto-deflector/SKILL.md`.

- Worked example: `skills/helpdesk-howto-deflector/references/example.md`.

## Path

1. Tell it what you need — Say what you would like help with, or ask the AI to find repeatable work. 2. SOP intake — Ask for the written IT rules so access and how-tos stay inside policy. 3. Skill matching — Match each task to a skill, and only run a skill once the SOP it needs is approved. 4. Draft run — The skill reads the approved SOP and the request, and produces a draft checklist. Nothing is provisioned. 5. Human approval — The IT lead approves each access request before it is raised. 6. Deploy — Only approved requests are raised, and only through the agreed tools.

Business card: `business/it.md`. Technical card: `technical/it.md`.
