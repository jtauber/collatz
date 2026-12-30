"""Rewrite an emitted bundle so that it compiles with Lean 4.33.1 and Mathlib 0df444a.

Usage: python3 compat.py BUNDLE_DIR

Every rule replaces a name that the newer Lean (4.38) has and the older one lacks by an older
name with the same type. Rules touch proofs only, never a statement, and the run prints every
file and line it changes, so the diff can be reviewed. Our repository's sources are never edited:
the rules apply only to the copy under .work-lean.
"""

import pathlib
import re
import sys

# (pattern, replacement, why)
RULES = [
    (r"\bite_eq_left\b(?!_)", "if_pos",
     "core 4.38 `ite_eq_left (hc : c) : ite c t e = t` is `if_pos` in 4.33"),
    (r"\bite_eq_right\b(?!_)", "if_neg",
     "core 4.38 `ite_eq_right (hnc : ¬c) : ite c t e = e` is `if_neg` in 4.33"),
    (r"\bdite_eq_left\b(?!_)", "dif_pos",
     "core 4.38 `dite_eq_left (hc : c) : dite c t e = t hc` is `dif_pos` in 4.33"),
    (r"\bdite_eq_right\b(?!_)", "dif_neg",
     "core 4.38 `dite_eq_right (hnc : ¬c) : dite c t e = e hnc` is `dif_neg` in 4.33"),
]

# (pattern, replacement, why) applied to whole files, for rules that span lines.
TEXT_RULES = [
    (r"(using Nat\.strong_induction_on[^\n]*with\n\s*\| )ind\b", r"\1h",
     "Mathlib 0df444a names the case of Nat.strong_induction_on `h`, not `ind`"),
]

# (file, exact old text, new text, why): one-off proof edits, each of which must match exactly once.
PATCHES = [
    ("Musson/IrrMeasure.lean",
     "    _ ≤ 2^c' * k^μ * (2^L - 3^k) := by\n      gcongr\n",
     "    _ ≤ 2^c' * k^μ * (2^L - 3^k) := by\n      gcongr <;> norm_num\n",
     "Mathlib 0df444a's gcongr leaves the side goal 1 ≤ 2 open"),
    # Only in the --through141 bundle. Lean 4.33.1's simp leaves hx as
    # decide (a = true ∨ b = true) = true where 4.38 keeps decide ((a || b) = true) = true.
    ("QuadRectSound.lean",
     "                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2c hx\n",
     "                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2c (by simpa only [Bool.or_eq_true] using hx)\n",
     "Lean 4.33.1's simp splits (a || b) = true inside decide"),
    ("QuadRectSound.lean",
     "                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2d' hx\n",
     "                  exact exact_reject hz0 hzT hTp hv.1 hv.2 h2d' (by simpa only [Bool.or_eq_true] using hx)\n",
     "Lean 4.33.1's simp splits (a || b) = true inside decide"),
]


def main() -> None:
    root = pathlib.Path(sys.argv[1])
    changed = 0
    for rel, old, new, _ in PATCHES:
        f = root / rel
        if not f.exists():
            continue  # this bundle does not include the module
        text = f.read_text()
        if new in text and old not in text:
            continue  # already applied
        assert text.count(old) == 1, f"patch for {rel} does not match exactly once"
        f.write_text(text.replace(old, new))
        changed += 1
        print(f"{rel}: patched ({old.strip().splitlines()[-1]}  ->  {new.strip().splitlines()[-1]})")
    for f in sorted(root.rglob("*.lean")):
        text = f.read_text()
        for pat, rep, _ in TEXT_RULES:
            text2, n = re.subn(pat, rep, text)
            if n:
                changed += n
                print(f"{f.relative_to(root)}: {n} x {pat!r}")
                f.write_text(text2)
                text = text2
        new_lines = []
        for n, line in enumerate(text.split("\n"), 1):
            orig = line
            for pat, rep, _ in RULES:
                line = re.sub(pat, rep, line)
            if line != orig:
                changed += 1
                print(f"{f.relative_to(root)}:{n}: {orig.strip()}  ->  {line.strip()}")
            new_lines.append(line)
        new = "\n".join(new_lines)
        if new != text:
            f.write_text(new)
    print(f"compat: {changed} changes from {len(RULES) + len(TEXT_RULES)} rules and {len(PATCHES)} patches")


if __name__ == "__main__":
    main()
