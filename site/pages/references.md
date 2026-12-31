---
title: Running it, and references
nav: Running it, and references
description: How to reproduce every result on these pages, where each piece of code lives, and the papers it builds on.
section: Reference
order: 2
---

## Reproducing the results

The code, the results and the source of these pages are in the repository [`jtauber/collatz`](https://github.com/jtauber/collatz) on GitHub. Everything except the Lean proofs and the Rust prover needs only the Python 3 standard library.

```bash
python3 -m unittest discover -s tests -v
```

That runs 71 tests in about 40 seconds and checks the reproduced numbers, some at smaller sizes than the full runs. The larger runs:

```bash
python3 -m cycles.run_mcycles --x0 "2**71-1" --mmax 100
python3 -m cycles.run_mcycles --x0 "2**71-1" --mmax 92 --measure leangap
python3 -m cycles.run_variants --json results/variants.json --txt results/variants.txt
cargo build --release --manifest-path tsum-rs/Cargo.toml
tsum-rs/target/release/tsum --x0 2361183241434822606847 --c 27087/50000
```

The last one is the 29-minute proof of ${c} = 0.54174$ at $2^(71) − 1$. Its hash over accepted cases must come out as `0x43a03603285829fb`. The Lean proofs build in `terras/`:

```bash
cd terras
lake exe cache get       # Mathlib build cache
lake build               # Terras's theorem and the cycle bound
lake build Cycles.C066   # the split check at c = 0.66: 6 min on 18 cores
```

See [Terras's theorem](../terras/#the-lean-development) and [the cycle bound in Lean](../lean-cycles/#the-lean-development).

## Where things are

| path | what it does | explained on |
|---|---|---|
| `cycles/numbers.py` | interval arithmetic with certified comparisons | [certainty](../certainty/) |
| `cycles/cf.py` | continued fraction of log₂ 3, simplest fraction in a window, lattice strips | [fractions](../fractions/) |
| `cycles/all_cycles.py` | Eliahou's bound for every cycle; the staircase | [Eliahou](../eliahou/) |
| `cycles/chain.py` | exact chain equations of m-cycles | [the map](../map/) |
| `cycles/steiner.py` | Steiner's theorem, from Rhin's bound to the exhaustive search | [m-cycles](../m-cycles/) |
| `cycles/sdw.py` | Simons–de Weger: Lemma 7, K₁ (from Rhin's bound or a Lean-proved one), K₂, Lemma 10 | [m-cycles](../m-cycles/) |
| `cycles/mcycles.py` | lattice candidates, Hercher's tests, the bootstrap, the roadmap | [m-cycles](../m-cycles/) |
| `cycles/tsum.py`, `tsum-rs/` | the case-tree prover, in Python and in Rust | [the prover](../prover/) |
| `cycles/variants.py` | the census, 1-circuits and stopping times for an ± 1 | [other maps](../variants/) |
| `terras/Terras/` | Terras's theorem in Lean 4 | [Terras](../terras/) |
| `terras/Cycles/`, `terras/split/` | the checker proved sound in Lean 4, the cycle bound, and the split checks | [the cycle bound in Lean](../lean-cycles/) |
| `results/` | the output of every long run, as JSON and text | |
| `RESULTS.md` | the findings, in one document | |

## This site

These pages are built from `site/` by a short Python script that uses three libraries:

- **Ryland** turns the Markdown pages in `site/pages/` into HTML.
- **Sauvignon** compiles the diagrams in `site/diagrams/` from XML to SVG.
- **Euleri** typesets the maths, plays the derivations in `site/derivations/`, and builds the outlines in `site/outlines/`.

```bash
uv run site/build.py
```

The script expects checkouts of Euleri and Sauvignon beside this repository. Every diagram, derivation and outline is compiled during the build, so a broken one stops the build.

## References

- C. Böhm and G. Sontacchi, *On the existence of cycles of given length in integer sequences like x(n+1) = x(n)/2 if x(n) even, and x(n+1) = 3x(n) + 1 otherwise*, Atti Accad. Naz. Lincei 64 (1978).
- D. Barina, *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomputing (2025). [link.springer.com/article/10.1007/s11227-025-07337-0](https://link.springer.com/article/10.1007/s11227-025-07337-0)
- V. Angeltveit, *An improved algorithm for checking the Collatz conjecture for all ${n} < 2^({N})$*, arXiv:2602.10466 (2026).
- S. Eliahou, *The 3x+1 problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. 118 (1993).
- C. J. Everett, *Iteration of the number-theoretic function f(2n) = n, f(2n + 1) = 3n + 2*, Advances in Math. 25 (1977).
- C. Hercher, *There are no Collatz m-cycles with m ≤ 91*, J. Integer Seq. 26 (2023), Article 23.3.5, and its corrigendum. [cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html)
- G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Progr. Math. 71 (1987).
- J. Simons and B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1 problem*, Acta Arith. 117 (2005); revised version 1.44 (2010).
- R. Steiner, *A theorem on the Syracuse problem*, Proc. 7th Manitoba Conference on Numerical Mathematics (1977).
- T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022).
- R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976).

## The papers in Lean

Which of these results have been proved in Lean, as of December 2026. Besides this repository there are three Lean projects with Collatz results, all found after this work was done: [solve-collatz](https://github.com/bohemian-miser/solve-collatz), in Lean 4 core; [`lean-pool`](https://github.com/LeanPool/lean-pool), with Mathlib; and [`mmusson/collatz`](https://github.com/mmusson/collatz), with Mathlib, whose `papers-lean/` folder is organized by paper. Their entries come from reading their source files. They were not built here, except for the part of `mmusson/collatz` that [the ${m}$-cycle proof](../lean-cycles/#few-climbs-no-m-cycles-with-m-82) uses.

| paper | in Lean |
|---|---|
| Terras (1976), Everett (1977) | Yes, three times: [here](../terras/), in solve-collatz (`TerrasDensity.lean`) and in `lean-pool` (`Terras.lean`). `mmusson/collatz` has Terras's stopping-time bound and periodicity (`StoppingTime.lean`). |
| Böhm and Sontacchi (1978) | The cycle equation, in all four: here (`affine`), in solve-collatz (`CycleLengthBounds.lean`), in `lean-pool` (`Cycle.lean`) and in `mmusson/collatz` (`CycleWord.lean`). |
| Steiner (1977) | Yes, in `mmusson/collatz` (`FewRunsUncond.lean`): a cycle with at most two odd runs is trivial, with no hypothesis. That covers Simons's theorem on 2-cycles too. Baker's theory is replaced by an irrationality measure for $log₂ 3$ proved in the same project. solve-collatz and `lean-pool` prove the 1-cycle case below 10,781,274 and 1,636 odd steps. [Here](../lean-cycles/#with-no-hypothesis), also with no hypothesis, a nontrivial cycle has at least 31 odd runs, and 44 with the longest check, to $2^(38)$. |
| Eliahou (1993) | Yes, with the verified range as a hypothesis: [here](../lean-cycles/) at $2^(71)$, and from his own $2^(40)$ ([his exact bound and his form of the lengths](../lean-cycles/#from-the-authors-own-hypotheses)), in solve-collatz (`BarinaCycleBounds.lean`) at $2^(68)$, and in `mmusson/collatz` as a general Farey lemma (`FareyBridge.lean`). With no hypothesis, at ranges checked by the kernel: `mmusson/collatz` proves ${K} ≥ 47,468$ at 293,601,280 (`Crandall.lean`), and this repository the same bound at $2^(28)$, ${K} ≥ 79,335$ at $2^(31)$ and ${K} ≥ 190,537$ at $2^(33)$ and $2^(36)$. |
| Simons and de Weger (2005) | Yes, with the verified range as a hypothesis: [here](../lean-cycles/#few-climbs-no-m-cycles-with-m-82) at $2^(71)$, where their tests give no ${m}$-cycles with ${m} ≤ 82$, which includes their ${m} ≤ 68$. Their revised version proves ${m} ≤ 75$ from every ${n} < 5 · 2^(60)$; from that hypothesis Hercher's Theorem 21 gives [at least 78 climbs](../lean-cycles/#from-the-authors-own-hypotheses). `mmusson/collatz` (`MRuns.lean`) runs their method with the verified range $2^(24)$: a nontrivial cycle has at least 18 odd runs or at least 225,644,606 odd steps. `lean-pool` (`MCycle.lean`) proves a lower bound on the odd steps of a short ${m}$-cycle. |
| Hercher (2023) | In part. [Here](../lean-cycles/#more-climbs-no-m-cycles-with-m-91): ${m} ≤ 91$ at $2^(71)$, and from his own verification bound $695 · 2^(60)$ (with his ${K}$ bound), through his Theorem 21 with the corrigendum's window, but not his Theorem 14 or bootstrap, and ${m} ≤ 101$ at $2^(77)$ if that is ever verified. His Lemma 9 is in `mmusson/collatz` (`Merge.lean`, as the merge lemma) and [here](../lean-cycles/), along with the window that Theorem 27 gives at $2^(71)$. With every ${n} < 2^(28)$ checked by the kernel, his Theorem 21 in our form gives ${m} ≤ 30$ [with no hypothesis](../lean-cycles/#with-no-hypothesis) when the climbs outside the window are charged in pairs; without pairs, ${m} ≤ 34$ with every ${n} < 2^(31)$, ${m} ≤ 40$ with every ${n} < 2^(36)$; with four climbs at a time, ${m} ≤ 43$ with every ${n} < 2^(38)$. Corollary 29 is not in Lean. |
| Tao (2022) | Pieces. `lean-pool` (`TaoSyracuseValuation.lean`) proves Lemmas 2.1 and 6.2 and the count in Proposition 1.9. solve-collatz (`TaoBridge.lean`) proves the main theorem only from an assumed hypothesis. |
| Rhin (1987) | Not his bound, but a weaker one of the same kind. `mmusson/collatz` (`PadeCheb.lean`) proves $|log₂ 3 − {p}/{q}| ≥ {q}^(−59)$ for ${q} ≥ 2^(167)$, from Hata–Rhin-type Padé approximants. For the ${m}$-cycle results it works as well as Rhin's ([m-cycles](../m-cycles/#the-lower-bound-transcendence)), and the Lean proofs of ${m} ≤ 82$ and ${m} ≤ 91$ here use it. |
| Barina (2025), Angeltveit (2026) | No. Every Lean proof takes the verification as a hypothesis. The kernel itself has checked much smaller ranges: every ${n} < 293,601,280$, a little above $2^(28)$, in `mmusson/collatz` (`Sieve29.lean`); every ${n} < 2^(28)$ in solve-collatz (`Range.lean`) and in this repository (`Reach28.lean`, with a residue tree), which also checks every ${n} < 2^(36)$ outside its default build (`Reach36.lean`). |

Rhin's bound itself is not in Lean, and neither is Baker's general theory. Steiner's theorem turned out not to need them: the weaker measure is enough when a cycle has one or two odd runs. Simons and de Weger's ${m} ≤ 68$ and Hercher's ${m} ≤ 91$ use Rhin's bound (Lemma 12 of Simons and de Weger), but the Lean-proved bounds give exactly the same search there. With one of them, Simons and de Weger's method is now in Lean at $2^(71)$, giving ${m} ≤ 82$, and Hercher's Theorem 21 takes it to ${m} ≤ 91$. Hercher's Corollary 29 needs no transcendence theory, but its case tree is too big for Lean's kernel ([why](../lean-cycles/#the-step-out-of-reach)).

`lean-pool` also proves Korec's theorem (1994), and `mmusson/collatz` proves results of Crandall (1978), improved by Eliahou's method to the ${K} ≥ 47,468$ above, and of Halbeisen and Hungerbühler (1997). These pages do not use them.
