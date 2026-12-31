"""Sentence-level diff of window-finite.md v3 Section 6.2 against TightBarrier.md
Sections 1-3, after the renamings the manuscript announces (D->A in (1),
B_i->B_i^*, P->x in the induction, tags (1)-(5) -> (6.2a)-(6.2e)).
Run from collaboration/: python3 -B reviews/claude/window-v3/citation_diff.py
"""
import difflib
import re
import sys

base = sys.argv[1] if len(sys.argv) > 1 else "."
ms = open(f"{base}/window-finite/window-finite.md").read().splitlines()
tb = open(f"{base}/TightBarrier.md").read().splitlines()
ms_text = "\n".join(ms[591:693])   # lines 592-693: Section 6.2 body
tb_text = "\n".join(tb[22:115])    # lines 23-115: Sections 1-3 body


def norm(t, renames):
    for a, b in renames:
        t = t.replace(a, b)
    t = re.sub(r"\s+", " ", t)
    return [s.strip() for s in re.split(r"(?<=[.$])\s+(?=[A-Z*])", t) if s.strip()]


tb_s = norm(tb_text, [(r"\frac{D}", r"\frac{A}"), (r"D=4.5", r"A=4.5"), (r"\frac D", r"\frac A"),
                      ("D/\\sqrt", "A/\\sqrt"), ("\\log D", "\\log A"),
                      ("B_i", "B_i^*"), ("\\tag{1}", "\\tag{6.2a}"), ("\\tag{2}", "\\tag{6.2b}"),
                      ("\\tag{3}", "\\tag{6.2c}"), ("\\tag{4}", "\\tag{6.2d}"),
                      ("\\tag{5}", "\\tag{6.2e}"), ("(1)", "(6.2a)"), ("(3)", "(6.2c)"),
                      ("(4)", "(6.2d)"), ("(5)", "(6.2e)"), ("Z(P)", "Z(x)"), ("P=P_j(n)", "x=P_j(n)"),
                      ("2.045P", "2.045x"), ("33P/17", "33x/17"), ("P\\le1/2", "x\\le1/2"),
                      ("Unmarked logs are natural. ", "")])
ms_s = norm(ms_text, [])
same = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, tb_s, ms_s, autojunk=False).get_opcodes():
    if tag == "equal":
        same += i2 - i1
        continue
    print(f"--- {tag}")
    for s in tb_s[i1:i2]:
        print("  TB:", s)
    for s in ms_s[j1:j2]:
        print("  MS:", s)
print(f"\n{same} sentences identical after renaming; TB {len(tb_s)}, MS {len(ms_s)}")
