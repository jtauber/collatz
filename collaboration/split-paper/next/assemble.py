"""Assemble the exploratory §12 in memory. --show prints the complete reading text."""
import argparse
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "v2"
ROOT = HERE.parents[2]


def digest(data):
    return hashlib.sha256(data).hexdigest()[:12]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--short-range", action="store_true",
                        help="reconstruct the earlier §12 with dyadic cuts")
    args = parser.parse_args()
    base = subprocess.check_output(
        [sys.executable, "-IB", str(V2 / "presentation.py"), "--show", "manuscript"])
    assert digest(base) == "f3136611b1a7"
    release = ROOT / "paper/submission/split-v2/manuscript.md"
    if release.exists():
        assert release.read_bytes() == base
    if args.short_range:
        note, reviewed = "shortrange.md", "c43de2ea5e8c"
        section, added, assembled = "short-range.md", "4db70ed0cb97", "a24471f628c9"
    else:
        note, reviewed = "logcut.md", "634d883c8b39"
        section, added, assembled = "logarithmic.md", "dc13962d5f90", "fb3dfe82c7e1"
    source = (HERE.parents[1] / "SplitBoundary" / note).read_bytes()
    assert digest(source.split(b"-->\n\n", 1)[1]) == reviewed
    anchor = b"## Open questions\n"
    extra = (HERE / section).read_bytes()
    assert digest(extra) == added
    assert extra.startswith(b"### 12.") and extra.endswith(b"\n")
    assert base.count(anchor) == 1 and anchor not in extra
    full = base.replace(anchor, extra+b"\n"+anchor)
    assert digest(full) == assembled
    assert full.replace(extra+b"\n", b"") == base
    text = full.decode()
    check = runpy.run_path(str(V2 / "prepare.py"))["check_inheritance"]
    check(base.decode(), text, expected_results=15)
    tags = re.findall(r"\\tag\{([^}]+)\}", text)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", text)
    assert len(set(tags)) == len(tags) == 79
    assert len(refs) == 218 and set(refs) <= set(tags)
    assert text.count("$$") % 2 == 0
    assert all(line.count("$") % 2 == 0 for line in text.splitlines())
    print(f"section {digest(extra)}, assembled {digest(full)}, "
          f"{len(tags)} tags, {len(refs)} references, exact removal", file=sys.stderr)
    if args.show:
        sys.stdout.buffer.write(full)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
