"""Reproduce the bylined release sources whose reviewed bases are frozen.
With --show, stdout is the named manuscript alone. Writes no bundle.
"""
import argparse
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
GATE = runpy.run_path(str(HERE.parent / "paper/submission/check_self_refs.py"))
LINE = GATE["BYLINE"]
PANG = ("Pang [25, Theorems 1–2] treats the parity bijection and affine shift "
        "in Lean 4 for odd additive constants. The labelled-image estimate there counts "
        "the inputs surviving the block barriers. Our Theorems 3 and 4 also "
        "account for the images of inputs that leave the barrier.")
REF = ("[25] Ignatius Pang (collatz_lean_audit). Lean 4 Formalisation of Uniform-in-Translate "
       "Odd-c Interval Labelled-Image Compression, Separated Base-4 Carry Decoupling, "
       "and Non-Aligned Remainder Sharpness with a 4x Threshold Reduction. "
       "rStation, Collatz paper 537, version 1 (2027). "
       "https://rstation.ai/problems/collatz/papers/537/v1")


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def signed(s):
    title, rest = s.split("\n\n", 1)
    assert title.startswith("# ") and "\n" not in title and LINE not in s.splitlines()
    out = title + "\n\n" + LINE + "\n\n" + rest
    assert out.replace(LINE + "\n\n", "", 1) == s
    return out


def window():
    src = (HERE / "window-finite/window-finite.md").read_text()
    assert digest(src) == "57d3cfc3a214" and src.endswith("\n")
    anchor = "The statements concern ensembles of starts"
    assert src.count(anchor) == 1
    text = src.replace(anchor, PANG + "\n\n" + anchor) + "\n" + REF + "\n"
    assert text.removesuffix("\n"+REF+"\n").replace(PANG+"\n\n", "") == src
    assert re.findall(r"^\[(\d+)\] ", text, re.M) == [str(i) for i in range(1,26)]
    return signed(text)


def split():
    src = subprocess.check_output([sys.executable, "-IB", str(HERE / "split-paper/v2/presentation.py"),
                                   "--show", "manuscript"]).decode()
    assert digest(src) == "f3136611b1a7"
    return signed(src)


def cutoff(appendix=False):
    base = HERE / "cutoff-paper"
    with tempfile.TemporaryDirectory() as work:
        dst = Path(work) / "collaboration/cutoff-paper"
        dst.mkdir(parents=True)
        for f in ("manuscript.md", "shifts.md"):
            (dst / f).write_bytes((base / f).read_bytes())
        for patch in ("links.patch", "accepted-534.patch"):
            subprocess.run(["git", "apply", str(base / patch)], cwd=work, check=True)
        main = (dst / "manuscript.md").read_text().split("-->\n\n", 1)[1]
        shifts = (dst / "shifts.md").read_text()
    assert (digest(main), digest(shifts)) == ("2d8379d6518b", "1644d3268a4f")
    return signed(shifts if appendix else main)


def main():
    sources = {"window-v3": window, "split-v2": split, "cutoff": cutoff,
               "shifts": lambda: cutoff(True)}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", choices=sources)
    args = parser.parse_args()
    for name in ([args.show] if args.show else sources):
        text = sources[name]()
        assert not GATE["findings"](text, GATE["accepted"]()), name
        print(name, digest(text), len(text.encode()), "bytes", file=sys.stderr)
        if args.show:
            sys.stdout.buffer.write(text.encode())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
