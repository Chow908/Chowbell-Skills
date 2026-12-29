#!/usr/bin/env python3
"""Look for things that must not travel with a pack. Usage: python tools/scrub_check.py <folder> [terms.txt]
Always checks: email addresses, IPv4 addresses, drive letters and network share paths, internal-looking hostnames,
secret-looking assignments. terms.txt (optional): one word or phrase per line, for names, products and places
from the project the pack came from. Case-insensitive. Python 3, standard library only."""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
terms = []
if len(sys.argv) > 2:
    terms = [t.strip() for t in open(sys.argv[2], encoding="utf8") if t.strip() and not t.startswith("#")]
PAT = [
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("IPv4 address", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("drive or share path", re.compile(r"(?:\b[A-Za-z]:\\|\\\\[A-Za-z0-9_.-]+\\)")),
    ("internal hostname", re.compile(r"\b[a-z0-9-]+\.(?:local|internal|corp|lan|intra)\b", re.I)),
    ("secret-looking value", re.compile(r"(?:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*\S+", re.I)),
]
hits = 0
for d, _, files in os.walk(root):
    if any(x in d for x in (".git", "__pycache__")):
        continue
    for f in files:
        if not f.lower().endswith((".md", ".txt", ".json", ".yml", ".yaml", ".py", ".html", ".csv")):
            continue
        p = os.path.join(d, f)
        for i, line in enumerate(open(p, encoding="utf8", errors="ignore"), 1):
            for label, rx in PAT:
                if rx.search(line) and not (label == "email address" and "example" in line.lower()):
                    print("%s:%d: %s: %s" % (os.path.relpath(p, root), i, label, line.strip()[:100])); hits += 1
            for t in terms:
                if t.lower() in line.lower():
                    print("%s:%d: term %r: %s" % (os.path.relpath(p, root), i, t, line.strip()[:100])); hits += 1
print("%d finding(s)" % hits)
sys.exit(1 if hits else 0)
