"""Rebuild Part IV section 11 from the original review and verify the assembled draft."""
from pathlib import Path
import argparse
import difflib
import hashlib
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
TARGET = "collaboration/split-paper/manuscript.md"


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def insert(text, section):
    key = "## Open questions\n"
    assert text.count(key) == 1 and section.endswith("\n\n")
    return text.replace(key, section+key)


def change(text, before, after):
    assert text.count(before) == 1, before
    return text.replace(before, after)


def additions(patch):
    return "".join(line[1:] for line in patch.splitlines(True)
                   if line.startswith("+") and not line.startswith("+++ "))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--show", action="store_true",
                       help="send the complete proposed text including section 11 to standard output")
    modes.add_argument("--write", action="store_true", help="write only the separate review patch")
    opts = parser.parse_args()
    accepted = (PAPER/"manuscript.md").read_text().split("-->\n\n", 1)[1]
    proposal = (PAPER/"high-records.patch").read_text()
    assert digest(accepted) == "73b8dcbf5bb2"
    assert not any(line.startswith("-") and not line.startswith("--- ")
                   for line in proposal.splitlines())
    old = additions(proposal)
    assert digest(insert(accepted, old)) == "e8b3fdb52cc4"
    fixed = re.sub(r"^\$$", "$$", old, flags=re.M)
    assert digest(insert(accepted, fixed)) == "f2d0d5902b7c"
    section = change(fixed, "**Proposition.**", "**Proposition IV.6.**")
    section = change(section, "of (24)", "of (IV.24)")
    section = change(section, "by (27)", "by (IV.27)")
    section = change(section,
        "the density $Q_0=G_l/b_l$ is bounded below on units by Part III (5), its consequence for $G_l$ and the bounded row masses.",
        r"the end of the opening paragraph of “Extending rows” in Part III gives $G_l\ge b\,1_{\mathbb Z_3^\times}$ for some $b>0$. Since the row masses $b_l$ are bounded, the density $Q_0=G_l/b_l$ is bounded below on units.")
    section = change(section, "Thus $B_l=2s_l^*",
        r"Since $\alpha=2a-2\kappa$ and $\Gamma=3/q$, we have $B_l=2s_l^*")
    section = change(section,
        "Indeed the maxima are unbounded since $S_l(v)"+r"\ge P_l(v+1)$.",
        r"Indeed the running maximum over depths through $n$ is unbounded since $S_l(v)\ge P_l(v+1)$. Choose the arbitrarily large dates $n$ when it sets a strict new record. The maximising depth must then be $n$.")
    section = change(section, r"$\delta,\epsilon>0$",
        r"$0<\delta<1$, $\epsilon>0$")
    section = change(section, "Then the matching bound holds.",
        r"Then the matching bound holds. The second hypothesis makes each block average well defined. It gives $P_n(z+8K)\ge(1-\delta)P_n(z)>0$. Since $|X_l-X_n|\le3K$ for $n-K\le l\le n$, all the block denominators are positive.")
    section = change(section, "Indeed a maximum with", "To prove the test, observe that a maximum with")
    assert re.findall(r"\$\$.*?\$\$", section, re.S) == re.findall(r"\$\$.*?\$\$", fixed, re.S)
    assert not any(l.count("$")%2 or l.strip()=="$" for l in section.splitlines())
    draft = subprocess.check_output(
        [sys.executable, "-IB", str(HERE/"prepare.py"), "--show", "before-records"], text=True)
    assert digest(draft) == "4715207cf6fb"
    test = insert(draft, section)
    assert test.count("**Proposition IV.6.**") == 1
    assert digest(section) == "e7568ba6d2f2" and digest(test) == "b4a6ada5a7d4"
    assert test.replace(section, "") == draft
    verify = runpy.run_path(str(HERE/"prepare.py"))["check_inheritance"]
    verify(accepted, test, expected_results=14)
    assert "### 11." not in draft and test.count("### 11.") == 1
    assert test.index("### 10. Finite tests") < test.index("### 11.") < test.index("## Open questions")
    assert test.count("**Extending rows.**") == 1
    tags = re.findall(r"\\tag\{([^}]+)\}", test)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", test)
    assert len(set(tags)) == 79 and set(refs) <= set(tags)
    patch = "".join("\n" if line==" \n" else line for line in difflib.unified_diff(
        draft.splitlines(True), test.splitlines(True), "a/"+TARGET, "b/"+TARGET))
    assert additions(patch) == section
    path = HERE/"high-records.patch"
    if opts.write:
        path.write_text(patch)
    assert path.read_text() == patch
    complete = subprocess.check_output(
        [sys.executable, "-IB", str(HERE/"prepare.py"), "--show", "manuscript"], text=True)
    assert complete == test
    print(f"confirmed section {digest(section)}, assembled body {digest(test)}, "
          f"{len(tags)} tags, {len(refs)} equation references", file=sys.stderr)
    if opts.show:
        sys.stdout.write(test)


if __name__ == "__main__":
    main()
