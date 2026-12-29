---
name: exposure-audit
description: Look for passwords, keys and tokens left in files that are shared or synced. Use before sharing a folder, before publishing a skill pack, or when the person asks what is exposed.
---

# Exposure audit

1. Agree which folders to check. Include synced and shared folders and any repository.
2. Search file contents for: password assignments, `secret`, `api_key`, `token`, `BEGIN PRIVATE KEY`, `AKIA`, `ghp_`, `sk-`, `xox`, and connection strings with a password in them. Also list `.env`, key and certificate files.
3. Report each hit as file path, line number and kind of secret. Show at most the first four characters of the value.
4. Say who can reach the file if you can tell, and label it if you cannot.
5. For each real one, the fix is: revoke and replace the key first, then remove it from the file and its history. Deleting the file alone is not enough.
6. Say plainly which places were not checked.

## Don't
- Don't print, copy or store a full secret.
- Don't test whether a key works.
- Don't delete or edit files without approval.
- Don't call a folder clean when you only searched part of it.

v1.0 - first draft, with Don't section and trigger check.
