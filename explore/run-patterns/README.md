# Run-pattern search (exploration, 2026-12-29)

Not in Lean. An exact search over the parity patterns of a cycle's first runs from its minimum,
used to rule out the (K, p) points that Hercher's route leaves. See `findings.md` for the results
and `argument.md` for the argument; the exchange with Codex is in `collaboration/CLAUDE_CODEX.md`.
Astra's later route in `collaboration/` goes far past this; it is kept as an independent check.

    cargo build --release --manifest-path explore/run-patterns/rs/Cargo.toml
    PYTHONPATH=. python3 explore/run-patterns/rsurv.py 92 93          # at 2^71, from the repo root
    PYTHONPATH=. python3 explore/run-patterns/rsurv2.py 28 18 32 33   # floor 2^28, 18 threads
    python3 explore/run-patterns/dfs.py 7 11 2 -1                      # finds the 3n-1 cycle at 17
    python3 explore/run-patterns/selftest.py

- `dfs.py`: the reference search in Python (`Search`), for 3n + 1 (sig = +1) and 3n - 1 (sig = -1).
- `rs/`: the same search in Rust, run on all cores; `rsrun.py` computes the bounds in Python and
  calls it; `rsurv.py` and `rsurv2.py` run it on every point Hercher's route leaves.
- `enum.py`, `pin.py`: the first version, for q43 and 92 runs only.
- `selftest.py`, `plant2.py`: tests (residue formula, pin, planted minima).
- `review/`: the independent review's scripts (independent search `indep.py`, float checks).
- `logs/`: output of the final runs, after the review's fix to the Rust comparison.
