# Past the m = 92 wall: run patterns (exploration, 2026-12-29)

Not in Lean. The search here is checked in Python and Rust only. Scripts: `dfs.py` (reference
search), `rs/` (the same search in Rust, parallel), `rsrun.py` / `rsurv.py` / `rsurv2.py`
(drivers), `selftest.py` and `plant2.py` (tests), `argument.md` (the argument and its caveats),
`review/` (the independent review's scripts).

**Context.** Codex's notes in `collaboration/CLAUDE_CODEX.md` give a different and stronger route:
two-run 2-adic tables, a suffix-average argument and determinant-one comparisons. They propose
at least 47 runs from 2^28, 58 from 2^38 and 106 from 2^71, and are going into Lean. Codex also
cites outside projects that report bounds past 101 (unaudited). The search below is best read
as an independent cross-check on the points it covers, not as a record.

## Idea

Hercher's route shows that cycles have many runs using inequalities alone:
- Lemma 8: a run of k odd steps starts at s >= 2^k - 1;
- growth: s_{j+1} < s_j^delta;
- the floor from verification.

At a convergent like q43, Lam = p ln 2 - K ln 3 is so small (2^-73.25) that these inequalities
cannot finish the job. Three more facts do:

1. **Lam pins the minimum.** Lam = sum_j ln(1 + (1 - u_j)/s_j) over the runs, so the minimum s_1
   lies between about 1/(3 Lam) and m/Lam. At q43 that is 2^71.67 to 2^79.8, before any other
   argument.
2. **The budget makes the later runs huge.** K = sum k_j, k_j <= log2(s_j + 1), and heights grow
   at most by delta = log2 3 per run. So the runs from the minimum must climb nearly as fast as
   possible. At q43 with 92 runs, every run start after the second is above 2^121, which pins
   the minimum to 2^71.67..2^73.34.
3. **Integrality.** The pattern of the first runs (k_1, l_1, k_2, ...) fixes s_1 modulo 2^n,
   where n is the number of steps fixed (Terras). Long runs fix many bits. Once 2^n exceeds the
   width of the pinned interval, at most one number is left, and it is followed until it drops
   below itself.

## Results at 2^71 (every point Hercher's route with quads leaves)

Hypothesis: every n < 2^71 reaches 1 (Barina). Hercher's route needs Unreachable(N - 1), which
is more than "every member >= 2^71". Each m is searched on its own: these are cycles with
exactly m runs. The kills by Hercher's route at n = 92..95 are checked in Python only.

| m  | points | outcome | hardest search (q43) |
|----|--------|---------|----------------------|
| 92 | 1 | all ruled out | 1,084 nodes, 10 numbers checked, 0.1 s |
| 93 | 3 | all ruled out (one by the budget alone) | 384 thousand nodes, 0.1 s on 18 cores |
| 94 | 6 | all (two have Lam < 0) | 50 million nodes, 6 s on 18 cores |
| 95 | 16 | all (8 have Lam < 0, 4 fail the budget alone) | 3.6 billion nodes, 190 million numbers checked, 13 min |

- "Lam < 0": the strip keeps these points because its 45-digit logs cannot settle the sign of
  Lam at K ~ 4e22 (q44 + q45 and its neighbours). No cycle has Lam <= 0.
- "Budget alone": K is more than m runs can climb from a minimum below m/Lam.

The node counts grow about 350, 130 and 72 times per extra run, so m = 96 would take roughly
5 to 10 hours on 18 cores.

## The same at the kernel-checked floors

Lean proves 31 runs with no hypothesis from the check to 2^28, and 44 from the check to 2^38.
- At 2^28, all 68 points left for n = 32..38 are ruled out (`logs/floor28.log`).
- At 2^38, all 8 points left for n = 45..48 are ruled out (`logs/floor38.log`). The hardest,
  K = 6,586,818,670 at n = 48, took 3.4e9 nodes in 14 minutes on 18 cores.
- Codex's route proves more in Lean: 49 runs from 2^28 and 62 from 2^38. So these searches are a
  cross-check, not new bounds.

## Checks

- The search finds the real cycles of the 3n - 1 map (minima 5 and 17), and Collatz's 1.
- The residue formula agrees on 20,000 random numbers. For planted minima at 2^71..2^74, the pin
  is within 2^-47 of the predicted value (allowed: 2^-40).
- q43 with m = 92 is done twice: by an analytic enumeration (`enum.py`: 44,175 patterns,
  0 numbers) and by the search.
- The Python and Rust searches give identical node and depth counts.
- **Independent review.**
  - It re-derived every step and found the mathematics and the Python search sound.
  - Its own search (`review/indep.py`, exact arithmetic, written from `argument.md`) finds no
    candidate the main search misses.
  - It found one real bug, in the Rust port: big integers compared from the least significant
    word, so the "drops below itself" test could stop early above 2^64. The comparison is fixed,
    the binary now tests itself at start-up, and every run in `logs/` is from the fixed binary.
    The outcomes did not change.
  - Smaller items, all fixed: a floating-point margin on the bootstrap bound, and the claim's
    wording.
