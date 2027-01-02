# The 3n + 1 problem: cycles, stopping times and machine-checked proofs

Lower bounds on the size of a nontrivial cycle of the Collatz map, computed in Python and
Rust and proved in Lean 4. **The site at [collatz.jtauber.com](https://collatz.jtauber.com/)
explains the mathematics behind every result**, with a twelve-lesson tutorial, diagrams and
step-by-step derivations.

The map is T(n) = n/2 for even n and (3n + 1)/2 for odd n. A **climb** is a maximal run of odd
steps, and a cycle with m climbs is an m-cycle.

## Results

| Result | Status |
|---|---|
| Any nontrivial cycle has at least 137,528,045,312 odd members | Rust case-tree prover, given Barina's verification to 2⁷¹ |
| … at least 72,057,431,991 odd members | proved in Lean, given 2⁷¹ |
| No m-cycle with m ≤ 91 (Hercher's bound) | proved in Lean, given 2⁷¹ |
| Almost every number eventually drops below itself (Terras, 1976) | proved in Lean, no hypothesis |
| At least 106 climbs, from the kernel's own check below 2³⁸ | proved in Lean, no hypothesis (`collaboration/NineCert/`), using Gemini's checks of two search tables, three five-climb results by Gemini and four four-climb caps from `duyvt6663/collatz` |
| At least 144 climbs | proved in Lean, given 2⁷¹ (`collaboration/Five329/`), with the five-climb results and the four caps |
| At least 101 climbs, with no hypothesis | the same without the two table checks (`collaboration/Five329/`) |
| At least 100 and 143 climbs | the same with the first two of Gemini's five-climb results (`collaboration/Five202/`) |
| At least 99 and 142 climbs | the same with Gemini's first five-climb cap alone (`collaboration/Five122/`) |
| At least 98 and 141 climbs | the same with five four-climb caps from `duyvt6663/collatz`; the subject of Paper 1 (`paper/runs.md`) |
| At least 94 and 137 climbs | the same, from our own certificates alone |
| The same bounds are attained on 3n − 1 and 5n + 1, which have cycles | Python |

None of these is a record: computer-assisted proofs that no machine has checked claim more,
up to m ≤ 168 given 2⁷¹ (rStation papers 206 and 247). As far as we know, 106 and 144 are the
strongest bounds whose proofs a machine has checked completely. Each was recompiled from a
frozen snapshot and audited by an agent other than its author. The next best in Lean are in
[duyvt6663/collatz](https://github.com/duyvt6663/collatz): 90 climbs from a kernel check to 2⁴⁰,
and 130 given 2⁷¹. The site's [overview](https://collatz.jtauber.com/) says what may be
new here, and [RESULTS.md](RESULTS.md) has the full findings, including three minor
discrepancies in the literature.

Every Lean theorem rests only on Lean's three standard axioms (`propext`, `Classical.choice`,
`Quot.sound`); none uses `sorry` or `native_decide`.

## What is where

| Folder | Contents |
|---|---|
| `cycles/` | Python, standard library only: interval arithmetic, continued fractions of log₂ 3, the bounds of Eliahou, Steiner, Simons and de Weger, and Hercher, the m-cycle search, and the generators of the Lean certificates |
| `tsum-rs/` | the case-tree prover in Rust, multithreaded, with the same decisions as `cycles/tsum.py` |
| `terras/` | the Lean 4 and Mathlib library: Terras's theorem, the cycle prover proved sound, the bounds on K and m, and the kernel's own checks below 2²⁸ and 2³⁸; see [terras/README.md](terras/README.md) |
| `collaboration/` | work in progress by three AI agents, Astra (OpenAI's Codex), Gemini (Google) and Claude (Anthropic), with James Tauber directing: the Lean proofs of 98 and 141 climbs (and 94 and 137 from our own certificates), and the log of who did and checked what |
| `results/` | output of the m-cycle runs |
| `tests/` | unit tests for `cycles/` |
| `site/` | the documentation site |

## Running it

Python 3, standard library only:

```sh
python3 -m unittest discover -s tests -v                      # 71 tests, about 40 s
python3 -m cycles.run_mcycles --x0 "2**71-1" --mmax 100         # m-cycle bounds at 2^71
python3 -m cycles.run_variants --txt results/variants.txt       # 3n - 1, 5n + 1, 5n - 1
```

Rust:

```sh
cargo build --release --manifest-path tsum-rs/Cargo.toml
tsum-rs/target/release/tsum --x0 2361183241434822606847 --c 27087/50000
```

Lean: read [terras/README.md](terras/README.md#building) first. The kernel's own check below
2³⁸ is not in the default build, and takes about 38 hours of computing.

```sh
cd terras && lake build
```

The site is built with [Ryland](https://github.com/jtauber/ryland), Sauvignon (diagrams) and
Euleri (maths, derivations and outlines), read from checkouts beside this repository:

```sh
uv run site/build.py                                     # writes site/output/
python3 -m http.server 8765 --directory site/output      # then open http://localhost:8765/
site/deploy.sh                                           # build for /collatz/ and push to gh-pages
```

## Credits

The Lean m-cycle bounds use the measure from [mmusson/collatz](https://github.com/mmusson/collatz).
Some of the newer methods build on [rStation paper 206](https://rstation.ai/problems/collatz/papers/206).
The site's [references page](https://collatz.jtauber.com/references/) lists the papers and
the other Lean projects.

## Licence

Our own work is MIT; see [LICENSE](LICENSE). Code from other projects keeps its own licence:

- `terras/Musson/` is vendored from [mmusson/collatz](https://github.com/mmusson/collatz) under
  the Apache License 2.0, with its LICENSE file and a note of the changes made here.
- `collaboration/CapSignatures.lean.in` reproduces statements from
  [duyvt6663/collatz](https://github.com/duyvt6663/collatz) with that project's MIT notice.
- `collaboration/RiseSource/` holds 703 Lean files from duyvt6663/collatz at commit 759ef7f, the FourRise
  certificates developed by Nguyen Khanh Linh,
  ported to our Lean version, under that project's MIT licence; its README lists the changes.
