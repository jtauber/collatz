"""Replay both Paper 14 deltas in isolation. Print either file for the v2 bundle."""
import argparse
import hashlib
from pathlib import Path
import re
import runpy
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "prepare.py"))
digest = BASE["digest"]
FIGURE = "supplement/transition.png"
SUMMARY = ("We derive the exact rank law and compare one interval of guesses with two "
           "in the revealed-word experiment, and show that the matching logarithmic "
           "upper bound for split evidence is equivalent to an exponential upper tail "
           "for minimum cost.")


def read_checked(program, *args):
    return subprocess.check_output([sys.executable, "-IB", str(HERE / program), "--show", *args],
                                   stderr=subprocess.PIPE, text=True)


def revise(body, abstract):
    assert digest(body) == "b4a6ada5a7d4" and digest(abstract) == "87e1f960b2b9"
    start = body.index("![Asymptotic information")
    stop = body.index(r"For $h,r\to\infty$", start)
    figure = body[start:stop]
    assert figure.count("\n\n") == 2 and "**Figure 1.**" in figure
    assert figure.count("](v2/transition.svg)") == 1
    text = body[:start] + body[stop:]
    pos = text.index("### 7. Evidence at a moving date")
    text = text[:pos] + figure.replace("v2/transition.svg", FIGURE) + text[pos:]
    old = "zenodo.25128829)*, version 1.0"
    assert text.count(old) == 1
    text = text.replace(old, "zenodo.25128829)*. Version 1.0")
    assert text.index(r"\tag{IV.18}") < text.index("![Asymptotic") < text.index("### 7. Evidence")
    assert re.findall(r"^!\[.*?\]\((.+?)\)", text, re.M) == [FIGURE]
    assert len(re.findall(r"^\[\d+\] ", text, re.M)) == 11
    labels = re.findall(r"\\tag\{([^}]+)\}", text)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", text)
    assert len(labels) == len(set(labels)) == 79 and len(refs) == 216 and set(refs) <= set(labels)
    last = "These results concern random histories"
    assert abstract.count(last) == 1
    metadata = abstract.replace(last, SUMMARY + "\n\n" + last)
    assert len(metadata.split()) <= 300
    return text, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--show", choices=("manuscript", "abstract"))
    modes.add_argument("--write", action="store_true", help="regenerate presentation.patch only")
    args = parser.parse_args()
    image = (HERE / FIGURE).read_bytes()
    assert hashlib.sha256(image).hexdigest() == "13e1ee064c50b725334a8f5d8d550cf04b6729db3d74ef7c41f876d015851db4"
    assert struct.unpack(">II", image[16:24]) == (1760, 1020)
    body = read_checked("check_records.py")
    abstract = read_checked("prepare.py", "abstract")
    final, metadata = revise(body, abstract)
    source = (HERE.parent / "manuscript.md").read_text()
    original = source.split("-->\n\n", 1)[1]
    BASE["check_inheritance"](original, final, expected_results=14)
    header = source[:-len(original)]
    delta = (BASE["patch"]("manuscript.md", header + body, header + final)
             + BASE["patch"]("abstract.md", abstract, metadata))
    if args.write:
        (HERE / "presentation.patch").write_text(delta)
    assert (HERE / "presentation.patch").read_bytes() == delta.encode()
    with tempfile.TemporaryDirectory() as work:
        paper = Path(work) / BASE["PREFIX"]
        paper.mkdir(parents=True)
        for name in ("manuscript.md", "abstract.md"):
            (paper / name).write_bytes((HERE.parent / name).read_bytes())
        for patch, target, summary in (("draft.patch", body, abstract),
                                       ("presentation.patch", final, metadata)):
            subprocess.run(["git", "apply", "--whitespace=error-all", str(HERE / patch)],
                           cwd=work, check=True)
            assert (paper / "manuscript.md").read_bytes() == (header + target).encode()
            assert (paper / "abstract.md").read_bytes() == summary.encode()
    print(f"body {digest(final)}, abstract {digest(metadata)} ({len(metadata.split())} words), "
          f"delta {digest(delta)}, 79 tags, 216 equation references, 11 sources, PNG 1760 x 1020",
          file=sys.stderr)
    if args.show:
        sys.stdout.write(final if args.show == "manuscript" else metadata)


if __name__ == "__main__":
    main()
