---
name: permissions-check
description: Read-only check that a department folder is limited to its group. The report lists sharing links and wide groups, then a colleague in another department is denied. Changes nothing.
---

# Permissions check

Pattern: **read the access list, report, test with a real colleague, record**. Department: Shared context.

Reference for an AI assistant, shared by the user. The assistant asks the user before using it. It needs no administrator rights and changes nothing.

## When to use
- A company or team keeps shared context in a folder or SharePoint site and wants to know whether each department folder is really limited to its own group.
- Before connecting anyone's AI to a shared folder.
- After a team change, a restructure or a sharing mishap.

## When not to use
- The person wants permissions changed. This skill only reports; an administrator or site owner changes access.
- The person cannot open the folder's access list. They ask the site owner for a view-only copy of it.
- The task is to look at another department's content. That is outside the check.

## Inputs
- The folder or site to check, and the group that should have access.
- The access list as the person sees it, read-only: in SharePoint, the Manage access panel (or the site's permissions page if the owner can share it). Pasted text or a description of a screenshot is enough.
- One colleague in a different department, who is not in the group, willing to try opening the folder link.

## Steps
1. Confirm the folder, the group that should have access, and who the person is in the folder's own terms (owner, member or visitor).
2. The person opens the access list (view only) and pastes or describes all three parts, not only the named people: (a) sharing links, each one marked as anyone, organisation-wide, or specific people; (b) groups, including wide groups such as "Everyone" or "Everyone except external users"; (c) named people and the department's own group, with their level (view or edit) and how they got access (direct, group, or a link).
3. The assistant drafts a report that must include those three lists. If a part was not checked, the report says so and is not complete. It flags anyone links, organisation-wide links, "Everyone", "Everyone except external users", other wide groups, guests, and people added directly instead of through the department group. A list of named people alone is not enough.
4. The person sends the folder link to a colleague in another department and asks them to try to open it. The colleague pastes exactly what they see (for example "You need permission to access this site", or "Access denied") or a description of the screenshot.
5. The assistant records the result. A real denial is the pass condition. If the colleague can open the folder, it is a fail, whatever the list said.
6. The assistant writes a short result note: date, folder, expected group, the three lists, what the colleague saw, and any advice for the site owner (see below). The note contains no file contents.
7. The assistant hands the note to the person. It changes nothing and it does not request a change in the admin centre.

## Outputs
- An access report that lists sharing links (anyone, organisation-wide, specific people), wide groups, and named people or groups, with flags.
- A test record: who tried (a role, not a name if the person prefers), what they saw, pass or fail.
- A result note for the site owner, which may include advice on removing oversharing.
- Never a changed permission, a removed link, or a shared item.

## Removing oversharing (advice only)
This skill changes nothing. If the report flags oversharing, the site owner or administrator may choose to turn off anyone or organisation-wide links, remove "Everyone" or "Everyone except external users", and move leftover individual access into the department's own group, then run this check again. The assistant does not make those changes, request them in the admin centre, or remove a link. It may put the advice in the result note, clearly labelled as advice.

## Approval
The site owner or administrator decides any change. The assistant never changes, requests or grants access. The person approves the result note before it is shared.

## Failure modes
- The access list is too long to paste: check the department's group and the link settings first, and ask the owner for the rest.
- The colleague can open the folder: record a fail, stop using the folder for AI context, and tell the site owner.
- The colleague sees a different message than expected (for example a sign-in loop): record it as unclear and test again with another colleague.
- The list and the test disagree: the test wins.

## Checks
- The report lists sharing links, wide groups, and named people or groups. It does not stop at named people.
- The report names the expected group and flags everything broader.
- A person from another department really tried to open the folder, and what they saw is recorded.
- No file contents were read or copied.
- Nothing was changed.

Worked example (invented, labelled): `references/example.md`.

## Don't
- Don't change, request or grant permissions, and don't remove sharing links.
- Don't open another department's folder to "check" it.
- Don't mark a folder safe without a real denial from a person outside the group.
- Don't paste file contents, names of clients, or personal data into the report.
- Don't treat a clean list as proof. The test-open is the proof.

v1.1 - toolkit v1.0.2, 2026-12-02.
