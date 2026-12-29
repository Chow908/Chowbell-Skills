#!/usr/bin/env python3
"""Install Chowbell Games playbook skills into a project. Python 3.8+, standard library only.
Usage: python3 install.py <project_dir> [skill-name ...]        (no names = every skill)
       python3 install.py --list                                (show the skills by category)
Writes <project_dir>/.claude/skills/<name>/ with SKILL.md and any scripts or references the skill ships with.
Never overwrites an existing skill unless you add --force. Only downloads from https://chowbellgames.com."""
import json, os, sys, urllib.request
SITE = "https://chowbellgames.com"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "chowbell-playbook-installer/2.0 (+https://chowbellgames.com/for-ai.html)"})
    return urllib.request.urlopen(req, timeout=30).read()


idx = json.loads(get(SITE + "/playbook/index.json"))
skills = [it for it in idx["items"] if it["type"] == "skill"]
if "--list" in sys.argv:
    cat = None
    for it in sorted(skills, key=lambda i: (i.get("category_order", 99), i["id"])):
        if it.get("category") != cat:
            cat = it.get("category"); print("\n" + str(cat))
        print("  %-34s %s" % (it["id"], it["description"][:90]))
    sys.exit(0)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit(__doc__)
proj, want, force = args[0], set(args[1:]), "--force" in sys.argv
unknown = want - {it["id"] for it in skills}
if unknown:
    sys.exit("Unknown skill(s): %s. Run: python3 install.py --list" % ", ".join(sorted(unknown)))
n = 0
for it in skills:
    if want and it["id"] not in want:
        continue
    root = os.path.join(proj, ".claude", "skills", it["id"])
    if os.path.exists(os.path.join(root, "SKILL.md")) and not force:
        print("skip (exists):", it["id"]); continue
    base = it["path"].rsplit("/", 1)[0]
    for rel in ["SKILL.md"] + [f for f in it.get("files", []) if f != "SKILL.md"]:
        if rel.startswith("/") or ".." in rel.split("/"):
            continue
        dst = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(get("%s/%s/%s" % (SITE, base, rel)))
    print("installed", it["id"], "(%d files)" % (1 + len([f for f in it.get("files", []) if f != "SKILL.md"]))); n += 1
print("installed", n, "skills into", os.path.join(proj, ".claude", "skills"))
