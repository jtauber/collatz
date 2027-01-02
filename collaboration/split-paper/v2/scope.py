"""Local 533 presentation option. Neither the preprint nor the working copy is edited."""
import argparse
from collections import Counter
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
collab = here.parents[1]
submission = collab.parent / "paper/submission"
digest = lambda s: hashlib.sha256(s.encode()).hexdigest()[:12]


def displays(text):
    blocks = re.findall(r"(?ms)^\$\$\n(.*?)^\$\$", text)
    return Counter(re.sub(r"\s|\\tag\{[^}]+\}", "", block) for block in blocks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", choices=("manuscript", "abstract", "summary"))
    args = parser.parse_args()
    body = subprocess.check_output([sys.executable, "-IB", str(collab / "release_text.py"),
                                   "--show", "split-v2"]).decode()
    abstract = subprocess.check_output([sys.executable, "-IB", str(here / "presentation.py"),
                                        "--show", "abstract"]).decode()
    assert digest(body) == "50482ab53b44" and digest(abstract) == "3687e111a9aa"
    summary = runpy.run_path(str(here / "presentation.py"))["SUMMARY"]
    assert abstract.count(summary + "\n\n") == 1
    short = abstract.replace(summary + "\n\n", "")
    removed = []
    text = body
    for start, stop in [("#### What a gap in the list buys", "### 4. A rising prefix"),
                        ("### 11. What failure of the matching estimate", "## Open questions"),
                        ("For the example following (III.8b)", "### D. Partial observations")]:
        assert text.count(start) == text.count(stop) == 1
        i = text.index(start)
        j = text.index(stop, i)
        removed.append((stop, text[i:j]))
        text = text[:i] + text[j:]
    assert digest(text) == "9f23b307d103"
    rebuilt = text
    for stop, part in reversed(removed):
        rebuilt = rebuilt.replace(stop, part + stop, 1)
    assert rebuilt == body
    accepted = (here.parent / "manuscript.md").read_text().split("-->\n\n", 1)[1]
    assert digest(accepted) == "73b8dcbf5bb2"
    assert displays(accepted) == displays(text) and sum(displays(text).values()) == 147
    labels = re.findall(r"\\tag\{([^}]+)\}", text)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", text)
    assert len(labels) == len(set(labels)) == 77 and len(refs) == 206 and set(refs) <= set(labels)
    assert len(re.findall(r"^\*\*(?:Theorem|Proposition) ", text, re.M)) == 12
    assert "III.2a" not in text and "Proposition IV.6" not in text
    assert len(re.findall(r"^\[\d+\] ", text, re.M)) == 11
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "manuscript.md"
        path.write_text(text)
        for script in ([str(submission / "check_self_refs.py")],
                       [str(collab / "citing.py"), "check", "14 v2"]):
            subprocess.run([sys.executable, "-IB", *script, str(path)], check=True,
                           stdout=sys.stderr)
    print(f"{digest(text)} / {digest(short)}. 12 results, 147 inherited displays, "
          "77 tags, 206 references. Exact restoration.", file=sys.stderr)
    changes = ("The twelve results are unchanged. The revision adds part prefixes to labels, "
               "moves finite checks to the appendix, illustrates the information transition "
               "in Part IV, adds the comparison with Ibrahimi, updates the numbered citations "
               "and byline and specifies the letter law and scope in the abstract. "
               "The six verification programs are unchanged.\n")
    if args.show:
        sys.stdout.write(dict(manuscript=text, abstract=short, summary=changes)[args.show])


if __name__ == "__main__":
    main()
