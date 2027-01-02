"""Reproduce the Paper 14 revision or print a preview without editing 533 v1."""
import argparse
from collections import Counter
import runpy
import difflib
from hashlib import sha256
from pathlib import Path
import math
import subprocess
import sys
import tempfile
import re
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
PREFIX = "collaboration/split-paper/"


def digest(s):
    return sha256(s.encode()).hexdigest()[:12]


def qualify(i, line):
    # Line numbers in the pinned input, including its 13-line status header.
    part = ("IV" if i < 29 or i >= 810 else "I" if i < 228 else
            "II" if i < 430 else "III")
    line = re.sub(r"\\tag\{(.*?)\}", lambda m: r"\tag{" + part + "." + m[1] + "}", line)
    if (i < 1222 or i == 1237) and i not in (35, 503, 566, 1025, 1128):
        line = re.sub(r"\b(Theorem|Proposition) (\d+)", rf"\1 {part}.\2", line)
    if i < 1222 and i not in (78, 98, 221, 266):
        def qualify_eq(m):
            num = m[1]
            if num.isdigit() and int(num) >= 30:
                return m[0]  # External sources.
            target = {778:"II", 796:"II", 857:"II", 886:"III", 924:"II",
                      1039:"II"}.get(i, part)
            if (i, num) in ((935,"6"), (935,"8"), (935,"15"), (983,"4"), (1193,"4")):
                target = "II"
            if (i, num) in ((1045,"12"), (1189,"12"), (1218,"19")):
                target = "III"
            return f"({target}.{num})"
        line = re.sub(r"(?<![^ –])\((\d+[a-z]?|[AB])\)", qualify_eq, line)
    line = re.sub(r"Part (I+|IV) \((\1\.)", r"(\2", line)
    return line.replace("(II.4) of Part II", "(II.4)").replace("Part IV Theorem IV.", "Theorem IV.")


BACKGROUND = r"""For a single history with independent letters of probabilities $(1-q)q^{e-1}$, Ibrahimi [11, Theorem 2.1 and §2.6] proves exponential decay of the first-letter error for $0<q<1-1/\log_2 3$ and deduces an entropy expansion for the coded residue. This includes $q=1/4$, the law obtained by squaring and normalising our letter probabilities. Here the unknown is a date. Even given its value, the shared letters are followed by a residual law conditioned on disagreement unless the histories coincide throughout. We need the effect of deleting a letter on all the competing dates at once."""
CITE = "* [11] Arber Ibrahimi. *[Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics](https://doi.org/10.5281/zenodo.25128829)*, version 1.0 (12 December 2026), Theorem 2.1 and §2.6."
FIG = r"""![Asymptotic information as a function of relative observation depth. The quadratic branch meets the linear branch with slope one at about 8.80.](v2/transition.svg)

**Figure 1.** Limiting value of $nI(K;X_h)/N^2$ as a function of $x=\lim h/N$. At $x=1/\alpha$ the marginal gain reaches one. The curve shows the asymptotic formula, with no finite-depth data."""


def revised(original):
    lines = [""]*14 + original.splitlines()
    def passage(lo, hi):
        return "\n".join(qualify(i, lines[i]) for i in range(lo, hi+1))
    assert lines[1216] == "## Open questions" and lines[1002] == "$$"
    appendix = [
        "## Appendix. Finite checks",
        "### A. Single guesses and entropy (Part I)", passage(204,217),
        "### B. Lists and certified rounding (Part II)", passage(407,428),
        "### C. Collision and uniform-noise errors (Part III)",
        passage(804,806).replace("in §4", "in Part III §4"),
        "### D. Partial observations (Part IV)",
        passage(1214,1214).replace("in §1", "in Part IV §1")
    ]
    blocks = [
        passage(14,202).replace("Sections, theorem numbers and displayed equation numbers are local to each part.",
              "Sections are numbered within each part. Roman numerals identify the part in theorem and equation labels."),
        "Appendix A gives the transfer recurrence, error bounds and a table of finite scores.",
        passage(219,234), BACKGROUND, passage(236,405),
        "Appendix B checks the projected branches and the cancellation for lists. It includes the depth-eleven scores and their rounding proof.",
        passage(430,802),
        "The decimal separation in Part III §4 uses rational enclosures. Appendix C describes these checks and the finite comparisons in both experiments.",
        passage(808,1002), FIG, passage(1003,1212).strip(),
        "Appendix D checks the decision rule and mutual information at all cuts through depth five.",
        passage(1216,1220), *appendix, passage(1222,1235)+"\n"+CITE, passage(1237,len(lines)-1),
    ]
    out = "\n\n".join(blocks).rstrip()+"\n"
    tags = re.findall(r"\\tag\{([^}]+)\}", out)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", out)
    assert len(set(tags)) == len(tags) == original.count(r"\tag{")
    assert set(refs) <= set(tags), set(refs)-set(tags)
    labels = re.findall(r"\*\*((?:Theorem|Proposition) [IV]+\.\d+)", out)
    cites = re.findall(r"(?:Theorem|Proposition) [IV]+\.\d+", out)
    assert len(labels) == len(set(labels)) == 12 and set(cites) == set(labels)
    assert sorted(re.findall(r"\]\(([^)]+)\)", original)) == sorted(
        p for p in re.findall(r"\]\(([^)]+)\)", out) if p not in ("v2/transition.svg","https://doi.org/10.5281/zenodo.25128829"))
    print(f"{len(tags)} tags, {len(refs)} equation references, {len(labels)} results", file=sys.stderr)
    return out


def patch(name, source, target):
    path = PREFIX+name
    return "".join("\n" if line==" \n" else line for line in difflib.unified_diff(
        source.splitlines(True), target.splitlines(True), "a/"+path, "b/"+path))



def plot():
    lo, hi = 1.5, 2.
    for _ in range(60):
        a = (lo+hi)/2
        if a*math.log(a)-(a-1)*math.log(a-1) < math.log(3):
            lo = a
        else:
            hi = a
    alpha = 2*(a-math.log2(3))
    assert 0.11366324 < alpha < 0.11366325
    join = 1/alpha
    # Plot coordinates are 36 pixels per x unit and 21 per y unit.
    x = lambda t: 92+36*t
    y = lambda t: 416-21*t
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="510" viewBox="0 0 880 510" role="img" aria-labelledby="title desc">',
           '<title id="title">Asymptotic information transition</title>',
           '<desc id="desc">The function alpha times x squared over two up to x equals one over alpha, followed by its tangent of slope one. Alpha is approximately 0.11366324.</desc>',
           '<rect width="880" height="510" fill="#ffffff"/>',
           '<g font-family="Helvetica, Arial, sans-serif" font-size="17" fill="#193142">',
           '<text x="92" y="35" font-size="22" font-weight="bold">Asymptotic information transition</text>',
           '<text x="92" y="65">Limit of n I(K; Xₕ) / N²</text>']
    for v in range(4,17,4):
        svg.append(f'<path d="M92 {y(v)} H812" stroke="#d8e1e6"/>')
    for v in range(0,17,4):
        svg.append(f'<text x="76" y="{y(v)+6}" text-anchor="end">{v}</text>')
    for v in range(0,21,4):
        svg.append(f'<path d="M{x(v)} 416 v7" stroke="#193142"/>')
        svg.append(f'<text x="{x(v)}" y="446" text-anchor="middle">{v}</text>')
    svg += ['<path d="M92 80 V416 H812" stroke="#193142" stroke-width="1.5" fill="none"/>',
            f'<path d="M{x(join):.4f} 156 V416" stroke="#718494" stroke-dasharray="6 6" stroke-width="1.5"/>',
            f'<text x="{x(join):.4f}" y="143" text-anchor="middle">1/α ≈ {join:.2f}</text>',
            '<g fill="none" stroke-width="4">',
            f'<path d="M92 416 Q{x(join/2):.4f} 416 {x(join):.4f} {y(join/2):.4f}" stroke="#175592"/>',
            f'<path d="M{x(join):.4f} {y(join/2):.4f} L812 {y(20-join/2):.4f}" stroke="#a53c16"/>',
            '</g>',
            f'<circle cx="{x(join):.4f}" cy="{y(join/2):.4f}" r="5" fill="#193142"/>',
            '<text x="217" y="344" fill="#175592" font-size="20">αx²/2</text>',
            '<text x="602" y="274" fill="#a53c16" font-size="20">x − 1/(2α)</text>',
            '<text x="452" y="486" text-anchor="middle">Relative observation depth x = lim h/N,   N = log₂(n + 1)</text>',
            '</g></svg>']
    image = "\n".join(svg)+"\n"
    ET.fromstring(image)
    return image


CALC = r"""For the example following (III.8b), set $U_0=1$ and compute $kU_k=\sum_{i=1}^k c_i U_{k-i}$ for $1\le k\le400$ by logarithmic differentiation. Use $s_k$ equal to the binary length of $3^k$ minus one. The two binomial tails give rational inputs. Since $c_k\le(19/20)^k$, comparison of the exponential series gives $U_j\le(19/20)^j$. Thus $U(1)$ lies between the partial sum and that sum plus $20(19/20)^{401}$. Substituting these endpoints into $1-\sum_{j<d}U_j/U(1)$ gives $(0.01003848,0.01003849)$ for $d=53$ and $(0.00934601,0.00934602)$ for $d=54$. These are limiting errors for the revealed word."""


def integrated(base):
    section = (HERE/"comparison.md").read_text().strip()
    out = base
    for anchor, block in (("### 4. A rising prefix", section),
                          ("### D. Partial observations", CALC)):
        assert out.count(anchor) == 1
        out = out.replace(anchor, block+"\n\n"+anchor)
    labels = re.findall(r"\\tag\{([^}]+)\}", out)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", out)
    assert len(set(labels)) == len(labels) == 79 and set(refs) <= set(labels)
    assert out.count("$$") % 2 == 0 and all(l.count("$") % 2 == 0 for l in out.splitlines())
    print(f"with comparison {digest(out)}, {len(labels)} tags, {len(refs)} equation references", file=sys.stderr)
    return out


def check_inheritance(original, full, expected_results=13):
    """Check the final text, including the two new equations, after renumbering."""
    def formulas(text):
        parts = re.findall(r"\$\$.*?\$\$|(?<!\\)\$.*?(?<!\\)\$", text, re.S)
        return Counter(re.sub(r"\\tag\{[IV]+\.", r"\\tag{", v) for v in parts)
    missing = formulas(original) - formulas(full)
    assert not missing, list(missing)[:3]
    links = lambda text: Counter(re.findall(r"\]\(([^)]+)\)", text))
    assert not links(original) - links(full)
    result = r"(?:Theorem|Proposition) [IV]+\.\d+[a-z]?"
    labels = re.findall(r"\*\*(" + result + ")", full)
    assert len(labels) == len(set(labels)) == expected_results and "Proposition III.2a" in labels
    assert set(re.findall(result, full)) == set(labels)
    assert not re.search(r"^\s*\$\s*$", full, re.M)
    check = runpy.run_path(str(PAPER.parents[1]/"paper/submission/check_self_refs.py"))
    # Historical digests predate D20270102-06. Run today's complete gate
    # on the bylined rendering without changing the historical patches.
    rendered = full
    if check["byline"](full):
        title, rest = full.split("\n\n", 1)
        rendered = title + "\n\n" + check["BYLINE"] + "\n\n" + rest
    issues = check["findings"](rendered, check["accepted"]())
    assert not issues, issues
    print(f"all inherited formulas and links retained, {len(labels)} results, self-citations clear", file=sys.stderr)


def with_records(base):
    """Apply the exact section confirmed in Gemini §155 to the pinned base."""
    assert digest(base) == "4715207cf6fb"
    diff = (HERE/"high-records.patch").read_text().splitlines(True)
    assert not any(line.startswith("-") and not line.startswith("--- ") for line in diff)
    addition = "".join(line[1:] for line in diff if line.startswith("+") and not line.startswith("+++ "))
    assert digest(addition) == "e7568ba6d2f2"
    anchor = "## Open questions\n"
    assert base.count(anchor) == 1
    full = base.replace(anchor, addition+anchor)
    assert digest(full) == "b4a6ada5a7d4" and full.replace(addition, "") == base
    labels = re.findall(r"\\tag\{([^}]+)\}", full)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", full)
    assert len(set(labels)) == len(labels) == 79 and len(refs) == 216 and set(refs) <= set(labels)
    assert full.count("$$") % 2 == 0 and all(l.count("$") % 2 == 0 for l in full.splitlines())
    print(f"with IV §11 {digest(full)}, {len(labels)} tags, {len(refs)} equation references", file=sys.stderr)
    return full


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--show", choices=("manuscript", "abstract", "before-records"),
                       help="send only this exact text to standard output after verification")
    modes.add_argument("--write", action="store_true", help="replace only the v2 patch and plot")
    args = parser.parse_args()
    source = (PAPER/"manuscript.md").read_text()
    abstract = (PAPER/"abstract.md").read_text()
    original = source.split("-->\n\n",1)[1]
    assert digest(original) == "73b8dcbf5bb2" and digest(abstract) == "2181eb2bb7fa"
    with tempfile.TemporaryDirectory() as work:
        pre, post = Path(work)/"before.md", Path(work)/"after.md"
        pre.write_text(revised(original))
        subprocess.run([sys.executable, "-IB", str(PAPER.parents[1]/"paper/submission/fix_ref_list.py"),
                        str(pre), str(post)], stdout=subprocess.DEVNULL, check=True)
        subprocess.run([sys.executable, "-IB", str(PAPER.parent/"reviews/claude/ref-format/verify_ref_fix.py"),
                        str(pre), str(post)], stdout=subprocess.DEVNULL, check=True)
        new = post.read_text()
    metadata = (r"Each history has independent positive integer letters with geometric law $\Pr(e=j)=2^{-j}$ for $j\ge1$. "
                +abstract.strip()+"\n\nThese results concern random histories and give no convergence conclusion for individual Collatz orbits.\n")
    assert len(metadata.split()) <= 300
    baseline = integrated(new)
    check_inheritance(original, baseline)
    old_patch = patch("manuscript.md",source,source[:-len(original)]+baseline) + patch("abstract.md",abstract,metadata)
    assert digest(old_patch) == "e86dd3b6a1dc"
    full = with_records(baseline)
    check_inheritance(original, full, expected_results=14)
    changes = patch("manuscript.md",source,source[:-len(original)]+full) + patch("abstract.md",abstract,metadata)
    for name, content in [("draft.patch", changes), ("transition.svg",plot())]:
        if args.write:
            (HERE/name).write_text(content)
        assert (HERE/name).read_text() == content
    print(f"before comparison {digest(new)}, abstract {digest(metadata)} ({len(metadata.split())} words), patch {digest(changes)}", file=sys.stderr)
    if args.show:
        sys.stdout.write({"manuscript": full, "abstract": metadata, "before-records": baseline}[args.show])


if __name__ == "__main__":
    main()
