# collatz

Computational reproduction of the known lower bounds on nontrivial Collatz cycles
(Eliahou; Steiner; Simons–de Weger; Hercher), with rigorous interval arithmetic.
Standard-library Python 3 only, plus one optional dependency-free Rust program
for the large case-tree proof. See [RESULTS.md](RESULTS.md) for findings.

**Documentation:** [jtauber.github.io/collatz](https://jtauber.github.io/collatz/) explains
the theory behind every result, with diagrams and step-by-step derivations.

```
cycles/numbers.py      interval arithmetic on Decimal (certified comparisons), delta = log2 3
cycles/cf.py           continued fraction of delta, smallest-denominator search, lattice strip enumeration
cycles/all_cycles.py   Eliahou-type bounds for every cycle; threshold staircase
cycles/chain.py        exact chain equation for m-cycles; 1-cycle solver
cycles/steiner.py      Steiner's theorem end to end (Rhin bound + exhaustive search)
cycles/sdw.py          Simons–de Weger: c_m, Lemma 7, K1 (from Rhin's bound or a Lean-proved one), J2, K2, Lemma 10
cycles/mcycles.py      candidate search + Hercher Thm 21/17/27 tests; bootstrap; verification roadmap
cycles/run_mcycles.py  CLI: python3 -m cycles.run_mcycles --x0 "2**71-1" --mmax 100
                       (--measure lean59 or leangap: a Lean-proved bound in place of Rhin's);
                       --thresholds 19-102: the verification each m needs by the full search
cycles/lean_mcycle_sizes.py, cycles/lean_mcert.py, cycles/lean_hercher_sizes.py, cycles/lean_hcert.py
                       sizes, and the generators of the Lean certificates for m ≤ 82 (terras/Cycles/MCert82.lean)
                       and m ≤ 91 (terras/Cycles/HCert91.lean); --e 77 --digits 55: m ≤ 101 at 2^77;
                       --thresholds 92-102 (--from 20 for small m): the verification each m
                       needs by the Lean route; --pairs, --quads: the runs outside the window
                       charged two or four at a time
cycles/lean_sieve.py   the parallel files of the kernel's own check that every n < 2^28 reaches 1
                       (terras/Cycles/Sieve28/, Reach28.lean; also 2^31, 2^33, 2^36, 2^38, not in the default build)
cycles/tsum.py         automated case-tree proof of  sum T(n_i) <= c K / X0  (Hercher Thm 27 / Cor 29 style);
                       the readable reference implementation
tsum-rs/               the same prover in Rust (bit-for-bit identical decisions), multithreaded:
                         cargo build --release --manifest-path tsum-rs/Cargo.toml
                         tsum-rs/target/release/tsum --x0 2361183241434822606847 --c 27087/50000
                       and tsum-rs/target/release/tree 36: the size of the kernel's residue tree below 2^36
                       (and the share of its leaves that are 2 mod 3)
cycles/variants.py     the same methods for n/2, (a n + d)/2: 3n-1, 5n+1, 5n-1 (maps with real cycles)
cycles/run_variants.py CLI: python3 -m cycles.run_variants --json results/variants.json --txt results/variants.txt
terras/                Lean 4 + Mathlib: Terras's density theorem, the cycle prover verified, K ≥ 72,057,431,991,
                       and no m-cycles with m ≤ 91, using mmusson/collatz's measure; with no hypothesis at all,
                       from the kernel's own check below 2^28, no m-cycles with m ≤ 30, and with a longer check
                       below 2^38, m ≤ 43 and K ≥ 190,537 (see terras/README.md)
tests/                 python3 -m unittest discover -s tests -v
results/               JSON/text output of the m-cycle runs
site/                  documentation website: the theory behind every result (see below)
```

## Documentation site

`site/` explains the mathematics behind each result, from the product formula to the
Lean proof, with diagrams and step-by-step derivations. It is built with
[Ryland](https://github.com/jtauber/ryland) (pages), Sauvignon (diagrams, from XML) and
Euleri (maths typesetting, animated derivations and outline pages). Euleri and
Sauvignon are read from checkouts beside this repository (`../euleri`, `../sauvignon`).

The published copy is at [jtauber.github.io/collatz](https://jtauber.github.io/collatz/).

```
uv run site/build.py                                     # writes site/output/
python3 -m http.server 8765 --directory site/output      # then open http://localhost:8765/
site/deploy.sh                                           # build for /collatz/ and push to gh-pages
```

GitHub Pages serves the `gh-pages` branch. `deploy.sh` builds locally, because the
build needs the Euleri and Sauvignon checkouts, and commits the output to that
branch without touching the working tree.
