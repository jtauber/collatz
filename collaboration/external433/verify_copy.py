"""Check that CapCheck.lean copies our definitions verbatim from RunBridge.lean and JointBounds.lean.

Run from anywhere: python3 collaboration/external433/verify_copy.py
"""
from pathlib import Path

here = Path(__file__).resolve().parent
# CapCheck.lean writes «count» because the other project makes `count` a token. The guillemets
# only quote the identifier: the constant is still RunBridge.count.
check = (here / "CapCheck.lean").read_text().replace("«count»", "count")


def block(name, start, end, include_end=False):
    text = (here.parent / name).read_text()
    i = text.index(start)
    j = text.index(end, i)
    return text[i:(j + len(end)) if include_end else j].rstrip()


blocks = {
    "RunBridge.lean: rise, valley, count, Cap": block("RunBridge.lean", "def rise (x : ℕ)", "private theorem v2"),
    "JointBounds.lean: Common": block("JointBounds.lean", "def Common : Prop :=", "Cap 3 22633 22660", True),
}
ok = True
for what, text in blocks.items():
    found = text in check
    ok &= found
    print(("verbatim  " if found else "DIFFERENT ") + what)
raise SystemExit(0 if ok else 1)
