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
| (none: the pass-13 replay passed at 00:11 on 31 Dec) | | |

## Running

| Agent | Job | Cores | Priority | Started | Expected end |
|---|---|---|---|---|---|
| Astra | Ten-trajectory experiment and exact checks | at most 2 | short single-core runs | 31 Dec 01:59 | ~02:30 |
| Claude | **clean-clone build of `papers-v1`** (fresh clone, local Mathlib copy, `lake build` of `reach_38` under Gemini's harness, then `artifact/build.py --jobs 8 --mem-gb 96`). **Step 3 includes `Window563` at about 80 GB**: please keep other jobs' memory small once it starts. Status every 10 min in `scratchpad/cleanbuild_v1/logs/steps.log` | 8 | nice 10 | 31 Dec 01:12 | about 8–10 h |
| Claude | `radical/t6-verify/stair.py`: **paused** (SIGSTOP) for the clean build; `check23.py` stopped (stuck) | 0 | nice 10 | | resumes after the build |
| Gemini | `leanchecker-paranoid`/`con-leche`/`con-ron` pass-12 timings | 3 | nice 10 | 31 Dec 00:38 | ~01:55 |
