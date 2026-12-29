# IT: business card

For: IT lead or the person who fixes it. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Keep systems working and secure.

[Technical side for IT](../technical/it.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/it.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how systems are kept safe and usable: who gets which access, password and device rules, approved software, how assets are tracked, and how how-to articles are written.

- **Access request and role matrix** — Which role gets which systems, who approves, and how leavers are removed.
- **Password, MFA and device rules** — What is required, and what a how-to or an access draft must never weaken.
- **Approved software list** — What may be installed or licensed, and who signs for a new tool.
- **Asset tagging and inventory rules** — How devices and licences are named, assigned and retired.
- **Incident severity** — How issues are ranked and who is paged.
- **How-to article format** — Structure, screenshots rules, and where published articles live.
- **Data classification** — What is public, internal or restricted, and where it may be stored.
- **Change windows** — When systems may be changed, and what needs a review first.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written IT rules so access and how-tos stay inside policy.
   - Example in: Request: access and role matrix; password and device rules; approved software; asset tagging; how-to format; data classification; change windows.
   - Example out: Received and approved: access, security, software, howto, assets. Missing: change windows. Anything that would change a system stays a draft request.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The three tasks plus SOP status.
   - Example out: access-request-handler, license-asset-reconciler and helpdesk-howto-deflector are ready. No access is granted by the skill.

4. **Draft run** — The skill reads the approved SOP and the request, and produces a draft checklist. Nothing is provisioned.
   - Example in: New hire: dispatcher starting 14 Dec (invented). Approved role matrix.
   - Example out: A request list: phone system and scheduling tool, with the approver named. No account is created.

5. **Human approval** — The IT lead approves each access request before it is raised.
   - Example in: The request list.
   - Example out: Lead approves both systems. The skill itself created no accounts.

6. **Deploy** — Only approved requests are raised, and only through the agreed tools.
   - Example in: The approved list.
   - Example out: The IT lead raises the two requests in the ticket tool. The how-to for 'reset the scheduling password' is drafted for review.

<a id="access-request-handler"></a>
## Access request handler

- **The problem:** Access changes are handled ad hoc, leaving gaps and leftovers.
- **What it eats:** Often 3 to 6 hours a week plus security risk (planning assumption).
- **The outcome:** Consistent, approved access changes and clean leaver offboarding.
- **What rollout looks like:** Week 1: write role files for three roles. Week 2: run next joiner. Week 3: next leaver.
- **SOP this skill needs:** Access request and role matrix; Password, MFA and device rules; Data classification
- **Who stays in control:** The system owner approves every access change, and a person makes it. Leavers' accounts are only disabled after HR confirms.
- **Technical counterpart:** [access-request-handler](../technical/it.md#access-request-handler)

<a id="license-asset-reconciler"></a>
## License and asset reconciler

- **The problem:** Nobody knows what licenses and devices exist or who has them.
- **What it eats:** Often 10 to 20% of software spend wasted (planning assumption).
- **The outcome:** One accurate list; savings found and security gaps closed.
- **What rollout looks like:** Week 1: build the three lists. Week 2: first reconcile. Then quarterly.
- **SOP this skill needs:** Approved software list; Asset tagging and inventory rules; Access request and role matrix
- **Who stays in control:** A person approves any license removal, device recovery or purchase.
- **Technical counterpart:** [license-asset-reconciler](../technical/it.md#license-asset-reconciler)

<a id="helpdesk-howto-deflector"></a>
## Helpdesk how-to deflector

- **The problem:** The helpdesk answers the same how-to questions every day.
- **What it eats:** Often 6 to 12 hours a week (planning assumption).
- **The outcome:** Routine questions answered fast; technicians focus on real problems.
- **What rollout looks like:** Week 1: collect the top 15 how-tos. Week 2: draft-only. Week 4: auto-answer the safest topics.
- **SOP this skill needs:** How-to article format; Password, MFA and device rules; Approved software list
- **Who stays in control:** A technician approves replies in the first weeks; anything touching security or access is always handled by a person.
- **Technical counterpart:** [helpdesk-howto-deflector](../technical/it.md#helpdesk-howto-deflector)

