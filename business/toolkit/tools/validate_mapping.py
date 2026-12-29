#!/usr/bin/env python3
"""Check a mapping file against templates/mapping.schema.json and the canonical fields.
Usage: python tools/validate_mapping.py <mapping.json> [more files or a folder]
Exit 0 if every file is OK. Python 3, standard library only."""
import json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCHEMA_PATH = os.path.join(ROOT, "templates", "mapping.schema.json")
AUDIT_REQUIRED = ["department", "task", "frequency", "time_per_run_min", "tools_used"]
AUDIT_OPTIONAL = ["people_involved", "pain_notes", "owner"]
AUDIT_FIELDS = AUDIT_REQUIRED + AUDIT_OPTIONAL
STATUS = {"proposed", "confirmed", "missing", "unclear"}
KINDS = {"audit-export", "sop-pack"}
FORMATS = {"csv", "xlsx", "json", "pasted-table", "document"}


def problems(data, name):
    out = []
    if not isinstance(data, dict):
        return ["%s: not a JSON object" % name]
    if data.get("kind") not in KINDS:
        out.append("%s: kind must be audit-export or sop-pack" % name)
    if not isinstance(data.get("version"), int) or data.get("version") < 1:
        out.append("%s: version must be an integer >= 1" % name)
    fmt = data.get("source_format")
    if fmt is not None and fmt not in FORMATS:
        out.append("%s: source_format %r is not supported" % (name, fmt))
    fields = data.get("fields")
    if not isinstance(fields, dict) or not fields:
        out.append("%s: fields must be a non-empty object" % name)
        return out
    if data.get("kind") == "audit-export":
        for key in AUDIT_FIELDS:
            if key not in fields:
                out.append("%s: missing canonical field %s" % (name, key))
        extra = [k for k in fields if k not in AUDIT_FIELDS]
        if extra:
            out.append("%s: unknown audit fields: %s" % (name, ", ".join(extra)))
    for key, row in fields.items():
        if not isinstance(row, dict):
            out.append("%s: fields.%s must be an object" % (name, key))
            continue
        conf = row.get("confidence")
        if not isinstance(conf, (int, float)) or conf < 0 or conf > 1:
            out.append("%s: fields.%s.confidence must be a number from 0 to 1" % (name, key))
        st = row.get("status")
        if st not in STATUS:
            out.append("%s: fields.%s.status must be one of %s" % (name, key, ", ".join(sorted(STATUS))))
        src = row.get("source", None)
        if st in ("proposed", "confirmed") and not src:
            out.append("%s: fields.%s is %s but has no source column or heading" % (name, key, st))
        if st in ("missing",) and src:
            out.append("%s: fields.%s is missing but names a source" % (name, key))
        if st == "missing" and conf not in (0, 0.0):
            out.append("%s: fields.%s is missing, so confidence should be 0" % (name, key))
    if data.get("confirmed") is True:
        if data.get("kind") == "audit-export":
            for key in AUDIT_REQUIRED:
                row = fields.get(key) or {}
                if row.get("status") != "confirmed":
                    out.append("%s: confirmed mapping still has required field %s as %s" % (name, key, row.get("status")))
        pending = [k for k, row in fields.items() if row.get("status") == "proposed"]
        if pending:
            out.append("%s: confirmed is true, but these fields are still proposed: %s" % (name, ", ".join(pending)))
        if data.get("privacy", {}).get("raw_export_leaves_company") is True:
            out.append("%s: a confirmed mapping must not set raw_export_leaves_company to true" % name)
    return out


def load(path):
    try:
        return json.load(open(path, encoding="utf8")), None
    except Exception as err:
        return None, "%s: %s" % (path, err)


def collect(args):
    files = []
    for a in args:
        if os.path.isdir(a):
            for root, _, names in os.walk(a):
                for n in names:
                    if n.endswith(".mapping.json") or (n.endswith(".json") and "mapping" in n):
                        files.append(os.path.join(root, n))
        else:
            files.append(a)
    return files


def main(argv):
    args = argv[1:] or [os.path.join(ROOT, "templates", "fixtures", "expected")]
    files = collect(args)
    if not files:
        print("no mapping files found")
        return 1
    hits = 0
    for path in files:
        data, err = load(path)
        rel = os.path.relpath(path, os.getcwd())
        if err:
            print("PROBLEM:", err)
            hits += 1
            continue
        for p in problems(data, rel):
            print("PROBLEM:", p)
            hits += 1
        if not problems(data, rel):
            print("OK", rel)
    print("%d file(s), %d problem(s)" % (len(files), hits))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
