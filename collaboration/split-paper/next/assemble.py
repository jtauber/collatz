"""Assemble the exploratory §§12–14 in memory. --show prints the complete reading text."""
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
    earlier = parser.add_mutually_exclusive_group()
    earlier.add_argument("--continuation", action="store_true",
                         help="reconstruct the reviewed §§12–13 before the byline")
    earlier.add_argument("--logarithmic", action="store_true",
                         help="reconstruct the reviewed logarithmic §12 alone")
    earlier.add_argument("--short-range", action="store_true",
                        help="reconstruct the earlier §12 with dyadic cuts")
    args = parser.parse_args()
    base = subprocess.check_output(
        [sys.executable, "-IB", str(V2 / "presentation.py"), "--show", "manuscript"])
    assert digest(base) == "f3136611b1a7"
    release = ROOT / "paper/submission/split-v2/manuscript.md"
    rendering = runpy.run_path(str(HERE.parents[1] / "release_text.py"))
    signed = lambda data: rendering["signed"](data.decode()).encode()
    assert digest(signed(base)) == "50482ab53b44"
    if release.exists():
        assert release.read_bytes() in (base, signed(base))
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
    expected = 15
    if not (args.short_range or args.logarithmic):
        cube = (HERE.parents[1] / "SplitBoundary/cube.md").read_bytes()
        assert digest(cube.split(b"-->\n\n", 1)[1]) == "5ddb18782498"
        addition = (HERE / "continuation.md").read_bytes()
        assert digest(addition) == "e37de0004289"
        assert addition.startswith(b"### 13.") and addition.endswith(b"\n")
        assert anchor not in addition
        prev = full
        full = prev.replace(anchor, addition+b"\n"+anchor)
        assert full.replace(addition+b"\n", b"") == prev
        assert digest(full) == "fff1ba049a92"
        extra += b"\n"+addition
        assert full.replace(extra+b"\n", b"") == base
        expected += 1
        print(f"§13 {digest(addition)}, prior assembly {digest(prev)}", file=sys.stderr)
    if not (args.short_range or args.logarithmic or args.continuation):
        source = (HERE.parents[1] / "SplitBoundary/excursions.md").read_bytes()
        assert digest(source.split(b"-->\n\n", 1)[1]) == "6ce0a8d6df91"
        final = (HERE / "excursions.md").read_bytes()
        assert digest(final) == "ff1d30ae8119"
        assert final.startswith(b"### 14.") and final.endswith(b"\n")
        assert anchor not in final
        prev = full
        full = signed(prev.replace(anchor, final+b"\n"+anchor))
        assert digest(full) == "fc6382a3a5d8"
        assert full.replace(final+b"\n", b"") == signed(prev)
        assert full.replace(extra+b"\n"+final+b"\n", b"") == signed(base)
        assert not rendering["GATE"]["byline"](full.decode())
        expected += 1
        print(f"§14 {digest(final)}, prior assembly {digest(prev)}", file=sys.stderr)
    text = full.decode()
    check = runpy.run_path(str(V2 / "prepare.py"))["check_inheritance"]
    check(base.decode(), text, expected_results=expected)
    tags = re.findall(r"\\tag\{([^}]+)\}", text)
    refs = re.findall(r"\(([IV]+\.[\dAB]+[a-z]?)\)", text)
    assert len(set(tags)) == len(tags) == 79
    assert len(refs) == (224 if expected == 17 else 218) and set(refs) <= set(tags)
    assert text.count("$$") % 2 == 0
    assert all(line.count("$") % 2 == 0 for line in text.splitlines())
    print(f"§12 {added}, assembled {digest(full)}, "
          f"{len(tags)} tags, {len(refs)} references, exact removal", file=sys.stderr)
    if args.show:
        sys.stdout.buffer.write(full)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
