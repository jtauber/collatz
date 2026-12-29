"""Copy mmusson/collatz's proof of the measure gap_all59 into terras/Musson (run from terras/).

    python3 Musson/vendor.py /path/to/mmusson-collatz      # a checkout at commit f4f7e3d

Upstream: https://github.com/mmusson/collatz (Apache License 2.0, Copyright (c) 2026 Michael
Musson). Each file keeps its copyright header and gets a notice of the changes made here:

* modules are renamed `X` -> `Musson.X`, and imports with them;
* declarations about Collatz cycles are removed, with the imports of cycle modules
  (`RunsBridge`, `RunsWindow`, `Collatz.StateOfArt`, `FewRunsUncond`, ...) and `open
  CollatzProof`; only the measure and what it needs are kept;
* `LinForm.lean` keeps only the definition `LinFormHyp`, and `Gap59.lean` only `gap_all59` (from
  `CycleLenPoly59.lean`);
* the edits in PORT below, for Mathlib v4.38.0-rc2 (upstream uses v4.34.0-rc2).

Nothing else is changed. The Lean kernel checks all of it.
"""

import re
import subprocess
import sys
from pathlib import Path

UPSTREAM = "f4f7e3d"
E = "papers-lean/eliahou-1993"
I = "papers-lean/irrationality-measure-log2-3"
L = "papers-lean/laurent-mignotte-nesterenko-1995"

# module: (source file, cut marker or None, extra notes)
FILES = {
    "Farey": (f"{E}/Farey.lean", "/-- `2^{h+1} ≤ 3^h` for `h ≥ 2`. -/",
              "kept: `farey_bound`, `farey_gap`, `GapBelow`, `gapBelow_of_farey`"),
    "FareyBigCore": (f"{E}/FareyBigCore.lean", None, ""),
    "FareyBigChain": (f"{E}/FareyBigChain.lean", None, ""),
    "FareyBig": (f"{E}/FareyBig.lean", "/-- `2^(p+p'−1) < 3^K1big`, from the bracket of the mediant. -/",
                 "kept: `two_pow_lt_of_br_half`, `K1big`, `gapBelow_K1big`"),
    "IrrMeasure": (f"{I}/IrrMeasure.lean", "/-! ### Cycles with at most two odd runs -/",
                   "kept: `IrrMeasHyp`, `linFormHyp_of_irrMeas`, `linFormHyp_mono_c`, "
                   "`linFormHyp_mono_K`"),
    "TypeIITransfer": (f"{I}/TypeIITransfer.lean", "/-! ### Cycles with at most two odd runs -/",
                       "removed: `few_runs_cycle_trivial_of_simApprox`"),
    "SignSplit": (f"{I}/SignSplit.lean", "/-! ### Cycles with at most two odd runs -/",
                  "removed: `few_runs_cycle_trivial_of_signApprox`"),
    "SignSplitR": (f"{I}/SignSplitR.lean", None, ""),
    "PadeArith": (f"{I}/PadeArith.lean", None, ""),
    "PadeBounds": (f"{I}/PadeBounds.lean", None, ""),
    "PadeArithQ": (f"{I}/PadeArithQ.lean", None, ""),
    "PadeSign": (f"{I}/PadeSign.lean", None, ""),
    "LcmBound": (f"{I}/LcmBound.lean", None, ""),
    "LcmCheb": (f"{I}/LcmCheb.lean", None, ""),
    "PadeAssembly": (f"{I}/PadeAssembly.lean", None, ""),
    "PadeBox": (f"{I}/PadeBox.lean", None, ""),
    "PadeSup": (f"{I}/PadeSup.lean", None, ""),
    "PadeLower": (f"{I}/PadeLower.lean", None, ""),
    "PadeCheb": (f"{I}/PadeCheb.lean", None,
                 "imports `PadeLower` and `PadeSup` directly, in place of `FewRunsUncond`"),
}

# import rewrites: upstream module -> replacement list (empty: drop); per-module overrides
IMPORTS = {
    "RunsBridge": [], "RunsWindow": [], "FareyStretch": ["Farey"],
    "FareyBigCond": ["IrrMeasure"], "FewRunsUncond": ["PadeLower", "PadeSup"],
}
IMPORTS_IN = {
    "IrrMeasure": {"FareyStretch": [], "Collatz.StateOfArt": ["LinForm"]},
}

# file -> [(old, new)]: edits for Mathlib v4.38
PORT: dict[str, list[tuple[str, str]]] = {
    # gcongr now closes the side goal `1 ≤ 2` itself
    "IrrMeasure": [("      gcongr; norm_num\n", "      gcongr\n")],
    # unifying the quotient with `f / g` times out at `whnf`: name `f` and `g`
    "PadeAssembly": [(
        "  refine ContinuousOn.div (Polynomial.continuous _).continuousOn\n"
        "    (continuous_pow _).continuousOn ?_\n",
        "  refine ContinuousOn.div (f := fun u : ℝ => ((Vq n).map (Int.castRingHom ℝ)).eval u)\n"
        "    (g := fun u : ℝ => u^(5*n+1)) (Polynomial.continuous _).continuousOn\n"
        "    (continuous_pow _).continuousOn ?_\n")],
}

HEADER_END = "-/\n"


def notice(extra: str) -> str:
    lines = ["/-", "Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit "
             f"{UPSTREAM}:", "module names prefixed with `Musson.`; results about Collatz cycles and "
             "their imports removed"]
    if extra:
        lines.append(f"({extra}).")
    else:
        lines[-1] += "."
    lines.append("See terras/Musson/README.md.")
    lines.append("-/")
    return "\n".join(lines) + "\n"


def rewrite_imports(text: str, mod: str) -> str:
    imports = {**IMPORTS, **IMPORTS_IN.get(mod, {})}
    out = []
    for line in text.split("\n"):
        m = re.match(r"^import (\S+)\s*$", line)
        if m and not m.group(1).startswith("Mathlib"):
            name = m.group(1)
            for new in imports.get(name, [name]):
                imp = f"import Musson.{new}"
                if imp not in out:
                    out.append(imp)
            continue
        out.append(line)
    return "\n".join(out)


def vendor(src: Path, mod: str, path: str, cut: str | None, extra: str) -> str:
    text = (src / path).read_text()
    if cut is not None:
        i = text.index(cut)
        text = text[:i].rstrip() + "\n\nend Collatz\n"
    text = rewrite_imports(text, mod)
    text = text.replace("\nopen CollatzProof\n", "\n")
    for old, new in PORT.get(mod, []):
        assert text.count(old) == 1, (mod, old)
        text = text.replace(old, new)
    i = text.index(HEADER_END) + len(HEADER_END)
    return text[:i] + notice(extra) + text[i:]


def linform(src: Path) -> str:
    text = (src / f"{L}/LinForm.lean").read_text()
    head = text[:text.index(HEADER_END) + len(HEADER_END)]
    i = text.index("/-- A polynomial irrationality measure of `log 3 / log 2` in integer form")
    j = text.index("\n\n", text.index("def LinFormHyp", i))
    return (head + notice("kept: the definition `LinFormHyp`") + "import Mathlib.Tactic\n\n"
            "/-!\n# The linear-form hypothesis\n\n`LinFormHyp K0 c μ`, from upstream "
            "`LinForm.lean`.\n-/\n\nnamespace Collatz\n\n" + text[i:j] + "\n\nend Collatz\n")


def gap59(src: Path) -> str:
    text = (src / f"{I}/CycleLenPoly59.lean").read_text()
    head = text[:text.index(HEADER_END) + len(HEADER_END)]
    i = text.index("/-- Effective gap for all `k`")
    j = text.index("/-- The minimum of a `T`-cycle is polynomial")
    return (head + notice("kept: `gap_all59`") + "import Musson.FareyBig\nimport Musson.PadeCheb\n\n"
            "/-!\n# The gap `2^L - 3^k` for every `k`\n\n`gap_all59`: if `0 < k` and "
            "`3^k < 2^L`, then `2^L ≤ 2^172 k^58 (2^L - 3^k)`: `gapBelow_K1big`\nfor "
            "`k < 2^167` and `linFormHyp_58` from there on.\n-/\n\nnamespace Collatz\n\n"
            + text[i:j].rstrip() + "\n\nend Collatz\n")


def main():
    src = Path(sys.argv[1])
    try:
        rev = subprocess.run(["git", "-C", str(src), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True).stdout.strip()
        if rev and not rev.startswith(UPSTREAM):
            print(f"warning: {src} is at {rev}, not {UPSTREAM}")
    except OSError:
        pass
    out = Path(__file__).parent
    for mod, (path, cut, extra) in FILES.items():
        (out / f"{mod}.lean").write_text(vendor(src, mod, path, cut, extra))
    (out / "LinForm.lean").write_text(linform(src))
    (out / "Gap59.lean").write_text(gap59(src))
    (out / "LICENSE").write_text((src / "LICENSE").read_text())
    print(f"wrote {len(FILES) + 2} modules to {out}")


if __name__ == "__main__":
    main()
