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
manuscript links". Last, a line that names an accepted paper of ours by its title must carry that paper's
versioned rStation link, wherever its own link points (this catches a preprint cited from a path the source
table does not know, as Paper 14 cited Paper 8 on 1 January 2027); a heading line is exempt, so a paper may
carry its own title.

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


def key(s):
    """Letters and digits only, lower case: a title compares equal however its markup and spacing are written."""
    return re.sub(r"[^0-9a-z]", "", re.sub(r"<[^>]+>", "", s).lower())


def titles(acc):
    """Site paper number -> title key, for accepted papers."""
    out = {}
    for p in json.loads((ROOT / "site/data/papers.json").read_text(encoding="utf-8"))["papers"]:
        if str(p["number"]) in acc and len(key(p.get("title", ""))) >= 20:
            out[str(p["number"])] = key(p["title"])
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


def ref_format(text):
    """The form of the reference list (James, 1 January 2027, after 533 v1 went out with bare linked numbers).
    rStation's guide: "Use numbered citations [1], [2], and matching references with ordinary paper URLs."
    Entries sit under a '## References' heading, each its own paragraph starting '[n] ', numbered 1..N.
    A bullet, or a number used as link text ('[3](url)', which renders as a bare 3), fails; so does a list
    keyed by rStation paper numbers, and a citation of a number that has no entry.
    paper/submission/fix_ref_list.py makes the change mechanically."""
    lines = text.splitlines()
    heads = [i for i, l in enumerate(lines) if re.match(r"## References\b", l)]
    if not heads:
        return [("FAIL", len(lines), "no '## References' section; rStation asks for numbered citations [1], [2] and matching references")]
    h = heads[-1]
    out, nums, prev = [], [], None
    for i in range(h + 1, len(lines)):
        line = lines[i]
        if re.match(r"\s*[*+-] \[\d+\]", line) or re.match(r"\[\d+\]\(", line):
            out.append(("FAIL", i + 1, "reference entry is a bullet or uses its number as a link, so it renders without square brackets; "
                                       "write '[n] Author. *[Title](url)*. …' (fix_ref_list.py)"))
            return out[:1]
        m = re.match(r"\[(\d+)\] ", line)
        if m:
            if prev == i - 1:
                out.append(("FAIL", i + 1, "reference entries need a blank line between them, or they run together when rendered"))
                return out
            nums.append(int(m.group(1)))
            prev = i
    if not nums:
        return [("FAIL", h + 1, "no entries of the form '[n] …' under the References heading")]
    if nums != list(range(1, len(nums) + 1)):
        return [("FAIL", h + 1, f"reference entries are not numbered 1..{len(nums)} in order (fix_ref_list.py renumbers by first citation)")]
    body_lines = "\n".join(lines[:h])
    body = re.sub(r"<!--.*?-->|```.*?```|\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`",
                  lambda m: "\n" * m.group(0).count("\n"), body_lines, flags=re.S)
    body_no_links = re.sub(r"!?\[[^\]\n]*\]\([^)\n]*\)", "", body)
    valid_num = re.compile(r"^\d+(?:\s*[,–-]\s*\d+)*(?:[,;:\s].*)?$")
    for ln, line in enumerate(body_no_links.splitlines(), 1):
        for m in re.finditer(r"\[([^\]\[\n]+)\]", line):
            inner = m.group(1).strip()
            if not valid_num.match(inner):
                out.append(("FAIL", ln,
                            f"non-numeric bracketed text '[{inner}]' outside math/code/links "
                            f"(unresolved citation? use a numbered reference [n])"))
    cited = {int(x) for x in re.findall(r"\[(\d+)(?:,[^\]\[]*)?\](?!\()", body_no_links)}
    grouped: set[int] = set()  # the later numbers of [8, 9, 10] and the ranges of [12–15]: cited, but not checked above
    for g in re.findall(r"\[(\d+(?:\s*[,–-]\s*\d+)+)(?:,[^\]\[]*)?\](?!\()", body_no_links):
        for part in re.split(r"\s*,\s*", g):
            lo, _, hi = re.sub(r"\s*[–-]\s*", "-", part).partition("-")
            if int(hi or lo) - int(lo) <= 50:
                grouped.update(range(int(lo), int(hi or lo) + 1))
    if (cited | grouped) - set(nums):
        out.append(("FAIL", h + 1, f"the text cites {sorted((cited | grouped) - set(nums))[:6]}, which the reference list does not have"))
    if set(nums) - cited - grouped:
        out.append(("warn", h + 1, f"never cited in the text: {sorted(set(nums) - cited - grouped)}"))
    return out


BYLINE = "James Tauber and hailstone_trio"


def byline(text):
    """The author line under the title (James, 2 January 2027): the first paragraph after the '# Title' line is
    exactly BYLINE, so that a reader who cites the paper has a name beside the account's handle. A warning, not a
    failure, while bundles cleared before the rule are still in the queue."""
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        return []
    after = next((l.strip() for l in lines[1:] if l.strip()), "")
    return [] if after == BYLINE else [("warn", 2, f"no author line '{BYLINE}' under the title")]


def findings(text, acc):
    """(level, line number, message) for each self-citation or reference-list problem in a manuscript's text."""
    global SOURCES
    if SOURCES is None:
        SOURCES = sources()
    out = []
    ours = " ".join(acc.values())
    named = titles(acc)
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.lstrip().startswith("#"):
            k = key(line)
            for n, tk in named.items():
                m = re.search(r"/papers/(\d+)/v\d+", acc[n])
                if tk in k and not (m and f"/papers/{m.group(1)}/v" in line):
                    out.append(("FAIL", ln, f"names Paper {n} by its title without its rStation entry {acc[n]}"))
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
    return out + ref_format(text) + byline(text)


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
