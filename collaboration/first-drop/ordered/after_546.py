"""Reproduce the two review fixes for 546 v1 without writing the accepted file."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SUBMISSION = HERE.parents[2] / "paper/submission"
DIAGRAM = r"""The two rows below track whole column vectors. A prime marks an update by (1), so adjacent versions of a changed vector differ. The two outer changes need not give three distinct values of $A$.

| Stage | Before | After $y+g$ | After $y$ | After the second $y+g$ |
|---|---|---|---|---|
| Column $A$ | $A$ | $A'$ | $A'$ | $A''$ |
| Column $B$ | $B$ | $B$ | $B'$ | $B'$ |

If every stage failed, each vertical pair would contain a zero vector. The two middle pairs force $A'=0$. The two outer pairs then force $B=B'=0$.

"""
OLD = "discussed with references in [A, §§1–4]."
NEW = ("discussed with references in [1, §§1–4]. For parity coding and coefficient stopping "
       "see Terras [10, Theorems 1.1–1.2 and 1.9], and for the first-failure estimate "
       "see Weaver and Wren [11, (28)].")
EXTRA = """
[10] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30 (1976), 241–252.

[11] Lyapunov Weaver and Fourier Wren. [Effective equidistribution and path laws for long Collatz excursions](https://rstation.ai/problems/collatz/papers/87/v1). rStation, Collatz paper 87, version 1 (2026).
"""
BYLINE = "James Tauber and hailstone_trio\n\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    base = (HERE / "manuscript.md").read_text()
    assert sha256(base.encode()).hexdigest().startswith("5cede3a57d83")
    assert "[Paper 5, §§1–4](../paper5/release/manuscript.md)" in (HERE / "ordered.md").read_text()
    assert base.count(OLD) == 1
    marker = "**Proof.** Call the changed columns"
    assert base.count(marker) == 1
    new = base.replace(OLD, NEW).replace(marker, DIAGRAM + marker)
    new = new.replace("\n\n", "\n\n" + BYLINE, 1) + EXTRA
    assert new.removesuffix(EXTRA).replace(NEW, OLD).replace(DIAGRAM, "").replace(BYLINE, "") == base
    assert not re.search(r"\[[A-Z],", new)
    assert re.findall(r"^\[(\d+)\] ", new, re.M) == list(map(str, range(1, 12)))
    # The proof only needs the zero pattern, with two distinct nonzero values allowed.
    for a in range(3):
        for middle in range(3):
            for end in range(3):
                if a == middle or middle == end:
                    continue
                for b in range(3):
                    for bp in range(3):
                        if b != bp:
                            assert any(x*y for x,y in zip((a,middle,middle,end), (b,b,bp,bp)))
    with tempfile.TemporaryDirectory() as work:
        path = Path(work)/"manuscript.md"
        path.write_text(new)
        subprocess.run([sys.executable, "-IB", str(SUBMISSION / "check_self_refs.py"), str(path)],
                       check=True, stdout=sys.stderr)
    print(sha256(new.encode()).hexdigest()[:12], "11 references, exact removal", file=sys.stderr)
    if args.show:
        sys.stdout.write(new)


if __name__ == "__main__":
    main()
