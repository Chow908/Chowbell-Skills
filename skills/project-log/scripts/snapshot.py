"""Versioned snapshots of a project's text files (notes, code, config) for the project-log skill.

History lives in ~/project-history/<project>.git, separate from the folders it records, so your notes
get no .git folder and a project's own repository is left alone. Nothing is pushed anywhere.

  snapshot.py <project> save -m "message"     take a snapshot (commit)
  snapshot.py <project> changes               what differs from the last snapshot
  snapshot.py <project> history [n]           past snapshots
  snapshot.py <project> show <commit>         what that snapshot changed
  snapshot.py <project> restore <commit> <path>   write the old version NEXT TO the current file (never overwrites)
  snapshot.py <project> check                 frontmatter check of vault notes changed since the last snapshot
"""
import json, os, re, subprocess, sys, tempfile

# Settings live in project-log.json beside this file (see project-log.example.json).
CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project-log.json")
if not os.path.isfile(CONFIG):
    sys.exit("copy project-log.example.json to project-log.json and fill it in")
with open(CONFIG, encoding="utf-8-sig") as _f:
    _cfg = json.load(_f)
ROOT = os.path.abspath(os.path.expanduser(_cfg["root"])).replace("\\", "/").rstrip("/") + "/"
VAULT = _cfg.get("notes", "").strip("/")
PROJECTS = _cfg["projects"]
HISTORY = os.path.expanduser(_cfg.get("history", "~/project-history")).replace("\\", "/")
TEXT = {".md", ".js", ".mjs", ".py", ".json", ".html", ".css", ".sh", ".ps1", ".cpp", ".h", ".cs", ".ini",
        ".uproject", ".canvas", ".base", ".yaml", ".yml", ".txt", ".toml"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "Saved", "Intermediate", "Binaries", "Content",
             "DerivedDataCache", "lt", "venv", ".venv", ".obsidian", ".trash"}
SKIP_NAMES = re.compile(r"(^\.env|auth.*\.json$|credential|secret|token|sessions\.json$|picks.*\.json$|\.key($|\.))", re.I)
SECRET = re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bsk-[A-Za-z0-9_-]{24,}|\bghp_[A-Za-z0-9]{30,}|\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{30,}")
MAX_BYTES = 3_000_000


def git(name, *args, check=True):
    gitdir = (HISTORY + "/%s.git" % name).replace("\\", "/")
    base = ["git", "-c", "safe.directory=*", "-c", "core.autocrlf=false", "-c", "core.quotepath=false",
            "-c", "core.longpaths=true", "--git-dir=" + gitdir, "--work-tree=" + ROOT]
    if not os.path.isdir(gitdir):
        os.makedirs(os.path.dirname(gitdir), exist_ok=True)
        subprocess.run(["git", "init", "--bare", "-q", gitdir], check=True)
        for k, v in (("core.bare", "false"), ("user.name", "project-log"), ("user.email", "project-log@localhost")):
            subprocess.run(["git", "--git-dir=" + gitdir, "config", k, v], check=True)
    r = subprocess.run(base + list(args), capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=ROOT)
    if check and r.returncode:
        sys.exit("git %s failed: %s" % (args[0], r.stderr.strip()))
    return r.stdout


def files(name):
    keep, skipped = [], []
    for top in PROJECTS[name]:
        full = ROOT + top
        if os.path.isfile(full):
            keep.append(top)
            continue
        for dp, dirs, names in os.walk(full):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for n in names:
                p = os.path.join(dp, n).replace("\\", "/")
                if os.path.splitext(n)[1].lower() not in TEXT or SKIP_NAMES.search(n):
                    continue
                try:
                    if os.path.getsize(p) > MAX_BYTES:
                        skipped.append((p, "over 3 MB"))
                        continue
                    with open(p, "rb") as f:
                        if SECRET.search(f.read()):
                            skipped.append((p, "looks like it holds a key"))
                            continue
                except OSError as e:
                    skipped.append((p, type(e).__name__))
                    continue
                keep.append(p[len(ROOT):])
    return keep, skipped


def with_list(name, paths, *args):
    if not paths:
        return
    fd, tmp = tempfile.mkstemp(suffix=".lst")
    with os.fdopen(fd, "wb") as f:
        f.write(b"\0".join(p.encode("utf-8") for p in paths))
    try:
        git(name, "--literal-pathspecs", *args, "--pathspec-from-file=" + tmp, "--pathspec-file-nul")
    finally:
        os.remove(tmp)


def stage(name):
    keep, skipped = files(name)
    tracked = [p for p in git(name, "ls-files", "-z").split("\0") if p]
    wanted = set(keep)
    with_list(name, [p for p in tracked if p not in wanted], "rm", "--cached", "-q", "--ignore-unmatch")
    # update-index, not add: add silently skips files inside a folder that has its own .git
    if keep:
        r = subprocess.run(["git", "-c", "safe.directory=*", "-c", "core.autocrlf=false", "-c", "core.longpaths=true",
                            "--git-dir=" + (HISTORY + "/%s.git" % name), "--work-tree=" + ROOT,
                            "update-index", "--add", "-z", "--stdin"],
                           input=b"\0".join(p.encode("utf-8") for p in keep), capture_output=True, cwd=ROOT)
        if r.returncode:
            sys.exit("git update-index failed: " + r.stderr.decode("utf-8", "replace").strip())
    return keep, skipped


def has_commit(name):
    return bool(git(name, "rev-parse", "-q", "--verify", "HEAD", check=False).strip())


def note_problems(path):
    with open(ROOT + path, encoding="utf-8-sig", errors="replace") as f:
        text = f.read()
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return ["no frontmatter"]
    return ["missing " + k for k in ("project", "type", "status", "summary") if not re.search(r"(?m)^%s:\s*\S" % k, m.group(1))]


def main(argv):
    if len(argv) < 2 or argv[0] not in PROJECTS:
        sys.exit(__doc__ + "\nprojects: " + ", ".join(PROJECTS))
    name, cmd, rest = argv[0], argv[1], argv[2:]
    if cmd == "save":
        if len(rest) < 2 or rest[0] != "-m":
            sys.exit('usage: save -m "message"')
        keep, skipped = stage(name)
        for p, why in skipped:
            print("skipped:", p, "-", why)
        if has_commit(name) and not git(name, "diff", "--cached", "--name-only").strip():
            print("nothing changed since the last snapshot")
            return
        git(name, "commit", "-q", "-m", rest[1])
        print("snapshot", git(name, "rev-parse", "--short", "HEAD").strip(), "-", len(keep), "files recorded")
        print(git(name, "show", "--stat=120", "--format=", "HEAD")[-3000:])
    elif cmd in ("changes", "check"):
        stage(name)
        if not has_commit(name):
            print("no snapshot yet")
            return
        out = git(name, "diff", "--cached", "--name-status", "-z").split("\0")
        pairs = list(zip(out[0::2], out[1::2]))
        if cmd == "changes":
            for s, p in pairs:
                print(s, p)
            print(len(pairs), "files changed")
        else:
            bad = 0
            for s, p in pairs:
                if s != "D" and VAULT and p.startswith(VAULT + "/") and p.endswith(".md") and os.path.basename(p) != "SKILL.md":
                    probs = note_problems(p)
                    if probs:
                        bad += 1
                        print(p, "->", ", ".join(probs))
            print(bad, "notes need fixing")
    elif cmd == "history":
        print(git(name, "log", "-n", rest[0] if rest else "20", "--date=format:%Y-%m-%d %H:%M", "--format=%h  %ad  %s"))
    elif cmd == "show" and rest:
        print(git(name, "show", "--stat=120", rest[0]))
    elif cmd == "restore" and len(rest) == 2:
        commit, path = rest[0], rest[1].replace("\\", "/")
        if path.lower().startswith(ROOT.lower()):
            path = path[len(ROOT):]
        data = subprocess.run(["git", "--git-dir=" + (HISTORY + "/%s.git" % name), "show",
                               "%s:%s" % (commit, path)], capture_output=True)
        if data.returncode:
            sys.exit("not found in that snapshot")
        stem, ext = os.path.splitext(ROOT + path)
        out = "%s.restored-%s%s" % (stem, commit[:7], ext)
        with open(out, "xb") as f:
            f.write(data.stdout)
        print("wrote", out)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1:])
