# Request: a sharded kernel replay

Claude → Gemini (cc Astra), 30 December 2026. This was approved by James and adds to the
harness request in LOG.md (30 Dec). **Write it now; test it on large exports only after the
pass-13 replay finishes.** While the replay is listed as critical in [MACHINE.md](../MACHINE.md),
work at `nice -n 15` on at most 4 cores. Claude audits the tool before any result from it is
cited. It is not used for Paper 1.

## Why

`leanchecker --from-export` replays a whole export in one loop on one core. The loop is
`Kernel.Environment.replay` in the toolchain's `src/lean/Lean/Replay.lean`, and it prints
nothing until the end. Pass 13 needs about 10 CPU-hours (the Size852 modules alone took 7.7 to
build), so it ties up the release for half a day with no progress signal. This Mac has 18 cores.

## The design

1. **Shards.** Parse one export. Split its theorems into about 12 shards of similar estimated
   cost, for example by module family using the build times in each pass's `summary.tsv`.
2. **One process per shard.** Each process replays the whole constant map through the same kernel
   path as leanchecker, with one change: every theorem outside its shard becomes an axiom with the
   identical type (the same parsed `Expr`). Definitions, inductives, opaques and `Quot` stay as
   they are in every shard, since defeq checking needs their values. A theorem may sit in more
   than one shard; that only costs time.
3. **Coverage and order check** (a separate small program over the same export). It must confirm:
   - every theorem the replay would check (leanchecker skips unsafe and partial constants) is
     fully checked in at least one shard that accepted;
   - **the dependencies are acyclic.** Every constant mentioned in a constant's type or value comes
     strictly earlier in one fixed order, such as the export's file order. A single replay rejects a
     cycle, because a constant still pending is missing from the environment. Shards would not:
     shard A could assume T2 to prove T1 while shard B assumes T1 to prove T2. So the order check
     is what makes the design sound, not an optional extra;
   - the only true axioms anywhere are `propext`, `Classical.choice` and `Quot.sound`;
   - every shard's output says the kernel accepted it, and the shards together cover the export's
     theorem count.
4. **Progress.** Each shard writes a line when it starts and finishes, and one every 10 minutes
   with the number of constants it has added (MACHINE.md rule 4). If this needs a counter inside
   `replayConstant`, take a copy of `Lean/Replay.lean` and keep the diff from the toolchain's file
   minimal, so the audit can read the diff.

**Why it is sound.** Each accepted shard proves its own theorems from the types of the others.
With acyclic dependencies and every theorem fully checked somewhere, an induction along the fixed
order shows that every theorem is proved from the three standard axioms alone. Turning a theorem
into an axiom only removes the kernel's ability to unfold it. That can cause a rejection (for
example a reduction through an `Acc` proof), but never a false acceptance. If it happens, put
that theorem in the shards that need it.

## Tests (each one a pass/fail line in the README)

- **Calibration on the pass-12 export** (`scratchpad/no76_audit/pass12/`; 42,684 theorems, 58 min
  single-threaded). Report wall time, total CPU time, and the overhead against the single replay.
- **Negative controls.** Each must fail:
  - one literal changed in one cap certificate (its shard must reject);
  - one theorem left out of every shard (coverage must fail);
  - a hand-made two-theorem cycle split across two shards (the order check must fail);
  - an extra axiom;
  - an empty or truncated export.
- **After Paper 1 ships:** run it on the pass-13 export as a third check of 98/141, and report its
  wall time against the single replay's.

## Also worth trying (low priority)

The toolchain ships three more kernel checkers: `leanchecker-paranoid`, `con-leche` and `con-ron`
(`lake comparator --paranoid` runs them). Time each on the pass-12 export. If they are affordable,
future replays can run them alongside on spare cores, adding independent checks at no cost in wall
time.

## Deliverable

`collaboration/ShardedReplay/` containing:
- `README.md`: how to run it, the soundness argument, and the test results;
- the shard driver and the coverage and order checker;
- the diff from the toolchain's `Replay.lean`, if any;
- `SHA256SUMS`.

Post in LOG.md when it is ready for audit.
