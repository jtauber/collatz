"""Generate the Lean files of the kernel's check that every n < 2^e reaches 1.

`Cycles/Reach.lean` proves a residue tree sound (`treeK`) and splits it into the 2^s subtrees
at depth s (`subK`, `treeK_of_subK`). This script splits the subtrees k < 2^s into ranges of
about equal work, writes one part file per range, `allSubK fuel d s lo c = true` with
d + s = e - 2, so that `lake build` checks them in parallel, and a file that joins them
(`allSubK_add`):

    python3 -m cycles.lean_sieve --e 28
    python3 -m cycles.lean_sieve --e 31 --s 13 --files 36 --chunk 40

write `terras/Cycles/Sieve28/Part00.lean` ... and `terras/Cycles/Reach28.lean` (in the
default build), and the same for 2^31 (not in it).

The parts are balanced by a cheap estimate of each subtree's work: the number of its classes
that survive to depth `est`. The estimate takes a second; the work itself is about 5 minutes
of kernel time at 2^28 and 28 at 2^31. The kernel keeps what it computes until the end of a
declaration, so with `--chunk c` each part is proved as several theorems of about c units of
the estimate each, then joined: at 2^31 one theorem per part would need about 8.5 GB.
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CYCLES = ROOT / "terras" / "Cycles"


def kid(r: int, pw: int, v: int, P: int) -> tuple[int, int, int, int]:
    """One step further: the node for the class r mod 2 pw (Lean's `kidK`)."""
    if v % 2 == 0:
        return r, 2 * pw, v // 2, P
    return r, 2 * pw, (3 * v + 1) // 2, 3 * P


def drops(node: tuple[int, int, int, int]) -> bool:
    r, pw, v, P = node
    return v < r and P <= pw


def sub_root(s: int, k: int):
    """Follow the s low bits of k from the root (3, 4, 8, 9), bit 0 first (Lean's `subK`).
    None if a class on the way drops."""
    node = (3, 4, 8, 9)
    for _ in range(s):
        if drops(node):
            return None
        r, pw, v, P = node
        node = kid(r, pw, v, P) if k % 2 == 0 else kid(r + pw, pw, v + P, P)
        k //= 2
    return node


def survivors(node, levels: int) -> int:
    """How many classes below the node survive `levels` more levels."""
    level = [node]
    for _ in range(levels):
        nxt = []
        for r, pw, v, P in level:
            if drops((r, pw, v, P)):
                continue
            nxt.append(kid(r, pw, v, P))
            nxt.append(kid(r + pw, pw, v + P, P))
        level = nxt
    return sum(1 for n in level if not drops(n))


def plan(e: int, s: int, files: int, est: int):
    """The subtrees k < 2^s, their estimated work, and `files` contiguous ranges (lo, c) of
    them, cut where the running total of work passes each multiple of total/files."""
    work = [0] * 2 ** s
    for k in range(2 ** s):
        node = sub_root(s, k)
        work[k] = 0 if node is None else survivors(node, max(0, min(est, e) - 2 - s))
    total, acc, cuts = sum(work), 0, [0]
    for k in range(2 ** s):
        acc += work[k]
        if len(cuts) < files and acc * files >= total * len(cuts) and k + 1 < 2 ** s:
            cuts.append(k + 1)
    cuts.append(2 ** s)
    ranges = [(lo, hi - lo) for lo, hi in zip(cuts, cuts[1:])]
    loads = [sum(work[lo:lo + c]) for lo, c in ranges]
    return work, ranges, loads


def chunks(work: list[int], lo: int, c: int, budget: int) -> list[tuple[int, int]]:
    """Split the subtrees lo <= k < lo + c into contiguous runs of about `budget` units of
    work (all of them in one run if budget is 0)."""
    if not budget:
        return [(lo, c)]
    out, start, acc = [], lo, 0
    for k in range(lo, lo + c):
        acc += work[k]
        if acc >= budget and k + 1 < lo + c:
            out.append((start, k + 1 - start))
            start, acc = k + 1, 0
    out.append((start, lo + c - start))
    return out


def command(e: int, s: int, files: int, fuel: int, chunk: int, est: int) -> str:
    cmd = f"python3 -m cycles.lean_sieve --e {e}"
    if s != 8:
        cmd += f" --s {s}"
    if files != 16:
        cmd += f" --files {files}"
    if fuel != 200:
        cmd += f" --fuel {fuel}"
    if est != 20:
        cmd += f" --est {est}"
    if chunk:
        cmd += f" --chunk {chunk}"
    return cmd


def fit(lines: list[str], width: int = 100) -> list[str]:
    """The lines as they are if each fits in `width`, else their words refilled to it (a code
    span may then break across lines, which Markdown allows)."""
    if all(len(line) <= width for line in lines):
        return lines
    out, cur = [], ""
    for word in " ".join(lines).split(" "):
        if cur and len(cur) + 1 + len(word) > width:
            out.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}" if cur else word
    return out + [cur]


def name(e: int, i: int) -> str:
    return f"sieve{e}_part{i:02d}"


def part_file(e: int, s: int, fuel: int, i: int, files: int, lo: int, c: int,
              runs: list[tuple[int, int]], chunk: int, est: int) -> str:
    d = e - 2 - s
    out = ["import Cycles.Reach", "",
           "/-!",
           f"# Part {i + 1} of {files} of the kernel's check that every n < 2^{e} reaches 1",
           "",
           *fit([f"Generated by `{command(e, s, files, fuel, chunk, est)}`; joined in",
                 f"`Cycles/Reach{e}.lean`. The subtrees `k` with {lo} ≤ k < {lo + c} of the",
                 "residue tree (`Cycles.subK`, `Cycles/Reach.lean`)"
                 + (f", in {len(runs)} theorems." if len(runs) > 1 else ".")]),
           "-/", "", "namespace Cycles", ""]
    if len(runs) == 1:
        out += ["set_option maxHeartbeats 0 in",
                "-- a long kernel computation",
                f"theorem {name(e, i)} : allSubK {fuel} {d} {s} {lo} {c} = true := by "
                "decide +kernel", "", "end Cycles", ""]
        return "\n".join(out)
    for j, (a, b) in enumerate(runs):
        out += ["set_option maxHeartbeats 0 in",
                "-- a long kernel computation",
                f"theorem {name(e, i)}_{j} : allSubK {fuel} {d} {s} {a} {b} = true := by "
                "decide +kernel", ""]
    out += [f"theorem {name(e, i)} : allSubK {fuel} {d} {s} {lo} {c} = true := by",
            f"  have h0 := {name(e, i)}_0"]
    out += [f"  have h{j} := allSubK_add h{j - 1} _ {name(e, i)}_{j}" for j in range(1, len(runs))]
    out += [f"  exact h{len(runs) - 1}", "", "end Cycles", ""]
    return "\n".join(out)


def reach_file(e: int, s: int, fuel: int, files: int, chunk: int, est: int) -> str:
    d = e - 2 - s
    out = [f"import Cycles.Sieve{e}.Part{i:02d}" for i in range(files)]
    out += ["", "/-!",
            f"# Every n < 2^{e} reaches 1, checked by the kernel",
            "",
            *fit([f"Generated by `{command(e, s, files, fuel, chunk, est)}`. The residue tree of",
                  f"`Cycles/Reach.lean` from the root `(3, 4, 8, 9)` has depth {e - 2}; its",
                  f"{2 ** s} subtrees at depth {s} are checked in {files} parallel files in",
                  f"`Cycles/Sieve{e}/` and joined here."]),
            "-/", "", "namespace Cycles", "", "open Terras", "",
            f"/-- All {2 ** s} subtrees, the parts joined. -/",
            f"theorem allSubK_{e} : allSubK {fuel} {d} {s} 0 {2 ** s} = true := by"]
    out += [f"  have h0 := {name(e, 0)}"]
    out += [f"  have h{i} := allSubK_add h{i - 1} _ {name(e, i)}" for i in range(1, files)]
    out += [f"  exact h{files - 1}", "",
            f"/-- The whole tree: every `n = 4k + 3 < 2^{e}` drops below itself. -/",
            f"theorem treeK_{e} : treeK {fuel} {e - 2} 3 4 8 9 = true :=",
            f"  treeK_of_subK (d := {d}) {s} 3 4 8 9 fun k hk => by",
            f"    have := allSubK_sound {2 ** s} allSubK_{e} k (by norm_num at hk ⊢; omega)",
            "    rwa [Nat.zero_add] at this",
            "",
            f"/-- **Every `n < 2^{e}` reaches 1**, with no hypothesis. -/",
            f"theorem reach_{e} : ∀ n, 1 ≤ n → n ≤ 2 ^ {e} - 1 → ∃ i, T^[i] n = 1 :=",
            f"  fun n h1 h2 => reaches_of_treeK treeK_{e} n h1 (by norm_num at h2 ⊢; omega)",
            "", "end Cycles", ""]
    return "\n".join(out)


def generate(e: int, s: int, files: int, fuel: int, est: int,
             chunk: int = 0) -> dict[str, str]:
    """Paths relative to terras/Cycles, and their contents."""
    work, ranges, _ = plan(e, s, files, est)
    if len(ranges) != files:
        raise ValueError(f"the work splits into only {len(ranges)} parts: "
                         "ask for fewer files or split deeper (--s)")
    out = {f"Sieve{e}/Part{i:02d}.lean":
           part_file(e, s, fuel, i, files, lo, c, chunks(work, lo, c, chunk), chunk, est)
           for i, (lo, c) in enumerate(ranges)}
    out[f"Reach{e}.lean"] = reach_file(e, s, fuel, files, chunk, est)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--e", type=int, default=28, help="check every n < 2^e")
    ap.add_argument("--s", type=int, default=8, help="split the tree at this depth")
    ap.add_argument("--files", type=int, default=16, help="number of part files")
    ap.add_argument("--fuel", type=int, default=200, help="jumps of 8 steps allowed at a leaf")
    ap.add_argument("--est", type=int, default=20, help="estimate work by survivors at 2^est")
    ap.add_argument("--chunk", type=int, default=0,
                    help="prove each part as theorems of about this much estimated work")
    ap.add_argument("--plan", action="store_true", help="print the plan; write nothing")
    a = ap.parse_args()
    if a.plan:
        work, ranges, loads = plan(a.e, a.s, a.files, a.est)
        print(f"{sum(1 for w in work if w)} of {2 ** a.s} subtrees do work")
        for i, ((lo, c), ld) in enumerate(zip(ranges, loads)):
            print(f"Part{i:02d}: subtrees {lo}..{lo + c - 1}, estimate {ld}")
        return
    for rel, text in generate(a.e, a.s, a.files, a.fuel, a.est, a.chunk).items():
        p = CYCLES / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()
