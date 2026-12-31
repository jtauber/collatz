# A fresh build of `papers-v1` from scratch

On 31 December 2026, Claude built Paper 1's artifact from a fresh clone of the tag `papers-v1` (commit `29f54418172efbfb1ba6a2ebb9d8a4df48f20c3b`). Nothing was reused from an earlier build. Mathlib's prebuilt files are the one exception, as the procedure below explains. The run ended with:

    RESULT: every theorem is proved, with only the standard axioms

`runs_ge_98`, `runs_ge_141`, `runs_ge_94` and `runs_ge_137` each depend only on `propext`, `Classical.choice` and `Quot.sound`.

## Procedure

[`cleanbuild_v1.sh`](cleanbuild_v1.sh) follows `artifact/README.md` at the tag, with three differences, none of which changes what is checked:

- Mathlib's prebuilt files were copied from a local checkout's `terras/.lake/packages` instead of fetched with `lake exe cache get`. The lake manifest matched (`logs/manifest.out`).
- Step 2 ran under Gemini's audited `replay_harness`, which only adds progress lines.
- Everything ran at nice 10, with at most 8 modules at once, on a shared Apple M5 Max (18 cores, 128 GB).

## Times

The machine was shared with other jobs throughout, so wall times are upper bounds.

| Step | Wall time | CPU time | Peak memory |
|---|---|---|---|
| 2. `lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38`, first part | 2 h 30 m 37 s, then stopped at 18,827 of 19,766 jobs when its session ended | about 19.9 h (from the harness's average of 793% of a core) | 39 GB in all |
| 2. the same command, resumed in place | 2 h 51 m 14 s | 21.8 h user, 0.5 h system | 6.4 GB for lake itself |
| 3. `python3 artifact/build.py --jobs 8 --mem-gb 96` (1,073 modules) | 2 h 42 m 16 s | 18.3 h user, 0.7 h system | 74 GB (`Window563`) |
| **Total** | **about 8 h 04 m** | **about 61 h** | |

The resumed run reused the modules the first part had finished, as `lake build` does, and built the rest.

## Files

- `logs/steps.log`: the timeline, with a progress line every ten minutes and the final result.
- `logs/part1/`: the first part of step 2, with the harness's progress lines and lake's output up to the stop.
- `logs/lake_build2.out`, `logs/lake_time2.err`: the resumed step 2 and its `/usr/bin/time -l` report.
- `logs/kit.out`, `logs/kit.time`: step 3 and its time report.
- `logs/manifest.out`, `logs/manifest2.out`: the manifest checks before each part.
