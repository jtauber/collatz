"""Check how a manuscript cites the project's own papers. Run before every submission and on paper drafts.

Rule (from the rStation review of 528 v1, 1 January 2027): a paper of ours that rStation has accepted must be
cited as a numbered reference with authors, version and its immutable rStation link, as Papers 3 and 4 did, e.g.
  [8] James Tauber's Collatz collaboration (hailstone_trio). *Title*. rStation, Collatz paper 518, version 1
      (31 December 2026), Theorem 4. https://rstation.ai/problems/collatz/papers/518/v1
A link to the project's papers page (collatz.jtauber.com/papers/#paper-N) is a failure when Paper N is accepted,
and a warning otherwise (cite the preprint at a commit-pinned URL instead). A commit-pinned GitHub link to the
source of a paper that is now accepted also fails (the paper's source is its papers.json file or a collaboration
manuscript whose header has "number: N"). Any rStation paper link without a version (/vN) fails, ours or others':
the 528 review asked for "conventional numbered bibliographic entries with authors, versions and immutable
manuscript links".

Usage: python3 -I check_self_refs.py FILE... ; exit status 1 if any failure.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def accepted():
    """Site paper number -> rStation URL, for papers the site marks accepted."""
    out = {}
    for p in json.loads((ROOT / "site/data/papers.json").read_text(encoding="utf-8"))["papers"]:
        if p.get("badge") == "accepted":
            m = re.search(r"https://rstation\.ai/problems/collatz/papers/\d+/v\d+", p.get("status", ""))
            out[str(p["number"])] = m.group(0) if m else "?"
    return out


def sources():
    """Repository path -> site paper number, for each paper's source files."""
    out = {}
    for p in json.loads((ROOT / "site/data/papers.json").read_text(encoding="utf-8"))["papers"]:
        if p.get("file"):
            out[p["file"]] = str(p["number"])
    for f in sorted((ROOT / "collaboration").glob("**/manuscript*.md")):
        head = f.read_text(encoding="utf-8")[:3000]
        m = re.search(r"^number:\s*(\d+)\s*$", head, re.M)
        if m:
            out[str(f.relative_to(ROOT))] = m.group(1)
    return out


SOURCES = None


def findings(text, acc):
    """(level, line number, message) for each self-citation problem in a manuscript's text."""
    global SOURCES
    if SOURCES is None:
        SOURCES = sources()
    out = []
    ours = " ".join(acc.values())
    for ln, line in enumerate(text.splitlines(), 1):
        for n in re.findall(r"collatz\.jtauber\.com/papers/#paper-(\d+)", line):
            if n in acc:
                out.append(("FAIL", ln, f"site link to Paper {n}, which is accepted as {acc[n]}; cite it by rStation number"))
            else:
                out.append(("warn", ln, f"site link to Paper {n} (not accepted); prefer a commit-pinned preprint URL"))
        for n in re.findall(r"rstation\.ai/problems/collatz/papers/(\d+)(?!/v\d|\d)", line):
            if f"/papers/{n}/v" in ours:
                out.append(("FAIL", ln, f"link to our rStation paper {n} without a version (/vN)"))
            else:
                out.append(("FAIL", ln, f"link to rStation paper {n} without a version (/vN); use /papers/{n}/vN"))
        for src in re.findall(r"github\.com/jtauber/collatz/blob/[0-9A-Za-z._-]+/([^\s)#>\]]+)", line):
            n = SOURCES.get(src)
            if n and n in acc:
                out.append(("FAIL", ln, f"GitHub link to the source of Paper {n}, which is accepted as {acc[n]}; cite it by rStation number"))
    return out


def main(files):
    acc = accepted()
    bad = 0
    for f in files:
        for level, ln, msg in findings(pathlib.Path(f).read_text(encoding="utf-8"), acc):
            bad += level == "FAIL"
            print(f"{level} {f}:{ln}: {msg}")
        print(f"checked {f}")
    print("FAIL" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
