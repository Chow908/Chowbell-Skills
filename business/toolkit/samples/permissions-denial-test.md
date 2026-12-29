# Sample run: checking that finance is really closed to marketing

Invented example: the people, the company and the messages are made up to show the shape of a run. The denial text below is the kind of message SharePoint shows, written out so you can see a real denial.

## The people (invented)
Priya Nair, marketing lead and site owner, and Sam Ortiz, a finance analyst, at Harbor & Pine Supply.

## What they asked for
"Before we connect our AI to the shared folders, is the marketing folder really limited to marketing?"

## What happened
1. Priya opened the Manage access panel for the marketing site (view only) and pasted it, including sharing links and groups. The assistant wrote a report with three lists: sharing links (no anyone or organisation-wide link; one specific-people link), groups (the marketing group, and no "Everyone" or "Everyone except external users"), and named people (two owners and one person added directly). It flagged the direct person.
2. Priya sent the marketing folder link to Sam, who is not in the marketing group.
3. Sam clicked the link and pasted what he saw:

```
You need permission to access this site.
Request access
```

4. The assistant recorded: folder, expected group (marketing), test person from another department, result **denied**. Pass.
5. The assistant then asked Sam to try the finance folder link from Priya's side too: Priya, who is not in the finance group, tried it and saw the same kind of denial. Pass.

## What the result note says
"2026-12-02. Marketing and Finance folders. Expected: only their own groups. List showed one direct person on Marketing (flagged for the owner). A person outside each group tried to open the folder and was denied. No contents were read. Nothing was changed."

## What needed a yes
Sending the note to the site owner. Any change to the direct person is the owner's decision.

## What it shows
A clean list is not proof. The proof is a person outside the group getting a real denial.
