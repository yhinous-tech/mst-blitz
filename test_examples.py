"""Run the entry against the kit's public examples and the practice test."""

import os
import subprocess
import sys
import tempfile

KIT = os.path.expanduser(
    "~/makefun-work/mst-kit")
ENTRY = os.path.expanduser("~/makefun-work/entry-mst/main.py")


def check(inf, reff):
    exp = open(reff).read().strip()
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "o.out")
        r = subprocess.run([sys.executable, ENTRY, inf, out],
                           capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            return False, "crashed: " + (r.stderr or "")[-400:]
        got = open(out).read().strip()
    return got == exp, f"got {got!r} expected {exp!r}"


def main():
    ok = True
    names = sorted(os.listdir(os.path.join(KIT, "examples/input")))
    for name in names:
        inf = os.path.join(KIT, "examples/input", name)
        reff = os.path.join(KIT, "examples/reference", name[:-3] + ".out")
        good, msg = check(inf, reff)
        print(("PASS " if good else "FAIL ") + name + ("" if good else "  " + msg))
        ok = ok and good
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


sys.exit(main())
