#!/usr/bin/env python3
"""Check every skill in a pack. Usage: python tools/validate_skills.py [skills_dir]
Checks: frontmatter name and description, name matches folder, description at most 200 characters,
referenced files exist, a "Don't" section, a version line, and a trigger check with 3 yes and 3 no prompts.
Community skills (with PROVENANCE.md) keep their upstream text; for them it checks the license, preface, overlay, provenance and scripts review.
Python 3, standard library only."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills")
problems, count = [], 0


def front(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    d = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    return d


_tiers_path = os.path.join(os.path.dirname(root), "references", "tiers.json")
TIERS = json.load(open(_tiers_path, encoding="utf8"))["skills"] if os.path.exists(_tiers_path) else {}
for name in sorted(os.listdir(root)):
    folder = os.path.join(root, name)
    skill = os.path.join(folder, "SKILL.md")
    if TIERS and os.path.exists(skill) and name not in TIERS:
        problems.append("%s: not listed in references/tiers.json" % name)
    if TIERS.get(name, {}).get("tier") == "alias" and TIERS.get(TIERS[name]["to"], {}).get("tier") not in ("core", "extended"):
        problems.append("%s: alias points to a missing or retired skill" % name)
    if not os.path.isdir(folder) or not os.path.exists(skill):
        continue
    count += 1
    text = open(skill, encoding="utf8").read()
    fm = front(text)
    if fm is None:
        problems.append("%s: no frontmatter" % name)
        continue
    if os.path.exists(os.path.join(folder, "PROVENANCE.md")):
        # Community skill: upstream text is kept as is; check the toolkit additions instead.
        if fm.get("name", "").strip('"').strip("'") != name:
            problems.append("%s: name does not match the folder" % name)
        desc = fm.get("description", "").strip('"')
        if not desc or len(desc) > 1024:
            problems.append("%s: description missing or over 1024 characters" % name)
        for need in ("LICENSE.txt", "chowbell-overlay.md", os.path.join("references", "triggers.md")):
            if not os.path.exists(os.path.join(folder, need)):
                problems.append("%s: missing %s" % (name, need))
        if "Toolkit preface (added by Chowbell Business Ops" not in text:
            problems.append("%s: missing the toolkit preface" % name)
        prov = open(os.path.join(folder, "PROVENANCE.md"), encoding="utf8").read()
        for need in ("**Source repository:**", "**Commit imported:**", "**Stars at time of import:**", "**License:**", "## Scripts review", "## Changes made by Chowbell Business Ops"):
            if need not in prov:
                problems.append("%s: PROVENANCE.md lacks %s" % (name, need))
        if os.path.isdir(os.path.join(folder, "scripts")) and "Bundled after review" not in prov:
            problems.append("%s: scripts bundled without a review note" % name)
        for ref in re.findall(r"`(references/[^`]+)`", text):
            if not os.path.exists(os.path.join(folder, ref)):
                problems.append("%s: missing %s" % (name, ref))
        continue
    if fm.get("name") != name:
        problems.append("%s: name %r does not match the folder" % (name, fm.get("name")))
    desc = fm.get("description", "")
    if not desc:
        problems.append("%s: no description" % name)
    elif len(desc) > 200:
        problems.append("%s: description is %d characters (max 200)" % (name, len(desc)))
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not os.path.exists(os.path.join(folder, ref)):
            problems.append("%s: missing %s" % (name, ref))
    if "## Don't" not in text:
        problems.append("%s: no Don't section" % name)
    if not re.search(r"^v\d", text.strip().splitlines()[-1]):
        problems.append("%s: last line should be a version, like v1.0" % name)
    trig = os.path.join(folder, "references", "triggers.md")
    if not os.path.exists(trig):
        problems.append("%s: missing references/triggers.md" % name)
    else:
        t = open(trig, encoding="utf8").read()
        yes = t.split("## Should not trigger")[0].split("## Should trigger")[-1]
        no = t.split("## Should not trigger")[-1] if "## Should not trigger" in t else ""
        if len(re.findall(r"^- ", yes, re.M)) < 3 or len(re.findall(r"^- ", no, re.M)) < 3:
            problems.append("%s: triggers.md needs 3 prompts that should trigger and 3 that should not" % name)

print("%d skills checked" % count)
for p in problems:
    print("PROBLEM:", p)
print("OK" if not problems else "%d problem(s)" % len(problems))
sys.exit(1 if problems else 0)
