# Chowbell Games playbook script: patch_util.py
# CRLF-tolerant exact-match patching for source files.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""sub(file, old, new): exact single replacement that tolerates CRLF files. Claude 2026-11-24."""
B = "<PROJECT_DIR>/Source/SlendysTendies/"
def sub(f, a, b, cnt=1):
    s = open(B + f, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    a2, b2 = a.replace("\r\n", "\n").replace("\n", nl), b.replace("\r\n", "\n").replace("\n", nl)
    n = s.count(a2)
    assert n == cnt, (f, a[:70], n)
    open(B + f, "w", encoding="utf-8", newline="").write(s.replace(a2, b2))
