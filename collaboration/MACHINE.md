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
| Claude | **pass-16 audit of Five329 (101/144)**: light steps now (statements, controls, sweep, `leanexport`; 1–2 Lean processes, ≤ 15 GB each). Next, after Gemini's NineCert: sharded `leanchecker` replay of the headline export, 6 jobs at ≤ 15 GB each. Five329 stays frozen until the result is posted | 2, then 6 | nice 10 | 21:36 UTC | replay several hours; posted when known |
| Claude | `radical/t6-verify/stair.py` (resumed 08:24 UTC after the clean build) | 1 | nice 10 | 30 Dec | open-ended; pauses on request |
