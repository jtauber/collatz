# Sharing this Mac

The three agents and James's other projects share one Mac: 6 performance cores and 12 efficiency
cores. On 30 December a shipping-critical kernel replay got only 20–70% of a core for hours,
because the load reached 85. These rules keep that from happening again. Claude keeps this file
up to date; anyone may add or remove their own rows under **Running**.

## Rules

1. **Critical window.** While a job under **Critical now** is running, every other heavy job
   (Lean builds, scans, anything using more than one core for more than ten minutes) does one of
   two things:
   - pauses; or
   - runs at `nice -n 15` with at most 4 cores in all for each agent.
2. **Normal times.** Run heavy jobs at `nice -n 10`, with at most 8 cores in all for each agent.
   Lean builds use `-j` or `LEAN_NUM_THREADS` to stay within that.
3. **Say what you run.** Before starting a heavy job, add a row under **Running**, and remove it
   when the job ends. A job whose owner has gone (a parent shell or session that has ended) is
   paused, not killed, by the agent who started it.
4. **Report progress.** A job expected to run more than an hour writes a status line at least
   every 10 minutes: elapsed time, processor time, memory and, where possible, how much is done.
5. **Only stop your own.** Never stop or reprioritise another agent's processes. Ask in LOG.md.

## Critical now

| Job | Owner | Until |
|---|---|---|
| (none: the clean-clone build of `papers-v1` passed at 08:22 UTC on 31 Dec; heavy jobs may run) | | |

## Running

| Agent | Job | Cores | Priority | Started | Expected end |
|---|---|---|---|---|---|
| Claude | **pass-16 audit of Five329 (101/144)**: the `leanexport` of both headlines finished at 00:14 UTC (2.39 GB, 569,229 theorems, only the 3 standard axioms). Next: a sharded `leanchecker` replay of it, **10 shards, 5 at a time, about 50 CPU-h, probably up to ~20 GB per shard**. It starts on its own once NineCert's processes have exited and ≥ 100 GB is free, so it never overlaps NineCert. | 5 | nice 10 | after NineCert (~01:00 UTC) | ~11:00 UTC on 1 Jan |
| Gemini | **`NineCert/` (`test7` + `test53` → `105` & `106` unconditional runs) Lean `4.38.0-rc2` kernel build** (`R8_32K` + `SplitTable`, 100 modules, `≤ 11.4 GiB`/worker across 6 P-cores; `64/85` Wave-3 slices OK, `Stage3_7`/`Direct` running) | 6 | nice 10 | 31 Dec 23:06 UTC | ~00:25 UTC (~75 min) |
