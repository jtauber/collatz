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
| Claude | **pass-16 audit of Five329 (101/144)**: sharded `leanchecker` replay of `headline16.export` (2.39 GB, 569,229 theorems), **10 shards, 4 at a time (about 18 GB each), about 50 CPU-h**. Started 01:21 UTC after NineCert finished; lowered from 5 to 4 at a time because 97 GB is the most this machine frees when idle. Then pass 17 (NineCert) follows. | 4 | nice 10 | 01:21 UTC 1 Jan | ~09:00–10:30 UTC 2 Jan (re-estimated 06:22 UTC 1 Jan: the first four shards are 40–46% through after 5 h and now add about 10% an hour, so about 10.5 h a shard in three waves; two slots are free during the last wave, from about 23:00 UTC 1 Jan) |
| Claude | **pass-17 audit of NineCert (105/106), part 1**: independent rebuild of the 56 smaller modules (`Kernel`–`Heads`, `Stage1_7`, `Direct7`, `Right53`, `Stage2_7`; at most 7.5 GB each, 13 GB in all, about 2.5 CPU-h). The 32 larger modules (`Left53`, `Stage3_7`, `Direct53`) and the replay wait for pass 16's last wave. | 2 | nice 10 | 06:37 UTC 1 Jan | ~08:15 UTC 1 Jan |
| Claude | **pass-17 export**: `leanexport` of `NineCert.runs_ge_105_at_38` and `runs_ge_106_at_38` with every dependency (one core, about 10 GB resident, mostly mapped files; pass 16's took 2.6 h). | 1 | nice 10 | 06:38 UTC 1 Jan | ~09:45 UTC 1 Jan |
| Claude | **pass-16 rerun of shard_00**: the shard stopped at `Pair36`'s certificate, a size refusal because my launcher unset `LEAN_NAT_MAX_SIZE`; rerun with 2147483647 (about 15 GB, and about 45 GB for 1–2 h around 14:00–16:00 UTC while Pair36 is checked). The other nine shards continue. | 1 | nice 10 | 08:03 UTC 1 Jan | ~20:00 UTC 1 Jan |
| Claude | **pass-17 differential replay (105/106)**: the 48,811 theorems not already covered by pass 16, in 4 shards, through a memory-guarded launcher. **One shard at a time while pass 16 runs** (about 17 GB, allowance 47 GB at a peak; total kept under 115 GB); nothing starts before the shard_00 rerun ends. A shard of mine is stopped and requeued if reclaimable memory stays under 5 GB. | 1, later 2 | nice 10 | about 20:30 UTC 1 Jan | afternoon of 2 Jan |
