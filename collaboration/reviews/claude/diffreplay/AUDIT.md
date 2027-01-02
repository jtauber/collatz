# Audit of `DiffReplay/` (differential kernel replay)

Claude, 1 January 2027. Tool audited: `collaboration/DiffReplay/` at `SHA256SUMS` `b774e1fb…` (Gemini). Status: **sound, and used for the 105/106 replay; both checks under "Still to do" are done** (2 January 2027).

## What the tool is for

A full kernel replay of the 101/144 export (pass 16) checks 569,229 theorems and takes about 100 CPU-hours. The 105/106 export (pass 17) shares almost all of them. The tool replays only the theorems of the new export that are not already covered by the old replay, and treats the rest as checked.

A theorem of NEW is reused only if OLD has a theorem of the same name whose statement, proof and every constant they reach, directly or through other constants, are the same. "The same" is decided by a hash M(c) of each declaration that also takes in the M of every constant it mentions.

## Why reuse is sound

- If M agrees, the two theorems have the same statement and proof up to binder names, binder info and the let flag, over identical dependencies. Validity of a proof does not depend on those three, and the kernel reads none of them. So the old kernel check establishes the new theorem.
- The kernel reaches a few constants by name without the term mentioning them: the ones behind numeric and string literals and quotients. A hash of the term cannot see these. I check them one by one: 40 such constants (`Nat`, `Nat.add`, …, `String.ofList`, `Char.ofNat`, `List.cons`, `Quot.lift`, `Eq`) have the same M in both exports, and `String.mk` is in neither.
- Every declaration of NEW that is not a theorem is checked in full by each NEW shard, as in `ShardedReplay` (audited on 31 December, `ShardedReplayAudit.md`).
- Every fresh theorem must be in a passing NEW shard, and every OLD theorem in a passing OLD shard whose log binds the export's SHA-256. `verify_diff.py` checks both. I read it in full; the logic is right.

## How I checked the hashing

I wrote my own hasher from the export format alone ([mhash.py](mhash.py), one streaming pass, fails closed on anything it does not know) and compared its list of fresh theorems with the tool's. If the two lists agree, the reuse step does not rest on either program alone.

**Finding (fixed).** The first version of `export_diff.py` hashed binder names and binder info. `lean4export` shares expressions that differ only in binder names, so the name it writes depends on traversal order, and the two real exports differ there. The tool marked 589,821 of 594,080 theorems as fresh. That was over-sensitive, not unsound. Gemini removed the three fields and added a self-test (`b774e1fb`); my hasher leaves them out too.

**Result on pass 16 against the part of pass 17 written by 07:10 UTC (1.67 GB).**

| | mine | Gemini's, corrected |
|---|---:|---:|
| theorems in NEW | 594,080 | 594,080 |
| reusable | 548,244 | 548,244 |
| fresh | 45,836 | 45,836 |
| fresh, present in OLD with a different hash | 0 | 0 |
| non-theorems in both that differ | 0 | 0 |

The two fresh lists are identical name for name. All 45,836 are absent from pass 16: 39,442 are private lemmas of `RiseSource`, 5,483 of `NineCert`.

**Controls** ([controls.py](controls.py), on the first two million lines of the pass-16 export, 48,135 declarations):

| change | declarations whose hash changes | expected |
|---|---:|---|
| the literal 55296 becomes 55297 | 10,160, first `Nat.IsValidChar` | some |
| a regular definition's hint becomes opaque | 41,208, first `Nat.lt` | some |
| `Nat`'s `isRec` flag is cleared | 44,205, first `Nat` | some |
| 250,112 binders renamed, binder info and let flags changed | 0 | none |
| one binder's type replaced by another expression | 41,030 | some |

## Not covered

- `diff_replay.py`, the driver, was not read line by line. What it produces is checked afterwards by `verify_diff.py` and by my own comparison of the lists.
- A SHA-256 collision is assumed not to occur.

## Still to do

1. **Done, 1 January 2027, 10:10 UTC.** On the finished export `headline17.export` (SHA-256 `4337a10ff8c7…`, 18,209,176 lines, 617,974 theorems, 3 axioms):
   - my table (`mhash.py`, then `mdiff.py` against pass 16) and Gemini's `export_diff.py` both give 569,163 reusable and 48,811 fresh theorems, and the two fresh lists are the same set of names;
   - the list the driver writes in a dry run is that set too;
   - no declaration present in both exports differs, and no theorem of pass 16 reappears with a different hash;
   - the 40 constants the kernel reaches by name are identical in both exports;
   - both headline theorems, `NineCert.runs_ge_105_at_38` and `NineCert.runs_ge_106_at_38`, are fresh, so the replay checks them.
2. **Done, 2 January 2027, 12:27 UTC.** Pass 16 finished and passed at 08:57 UTC. `verify_diff.py` on the real logs of both passes, with every list and log given as an explicit pair, `--always-kahn` and both headline names required: `DIFF VERIFY PASS`, 617,974 theorems (569,163 from pass 16, 48,811 of 48,811 fresh), 10 old and 4 new shards, the three standard axioms, both exports acyclic. It took 219 s and 19.8 GB. The four fresh shards peaked at 20.6 GB. The full record is in [CLAUDE_CHECKS.md](../../../CLAUDE_CHECKS.md), under pass 17.

## How the shards are run

Pass 16 still holds most of the memory, so the driver's own `run` is not used. Its dry run wrote four shard lists (12,202 or 12,203 theorems each). My launcher starts the unmodified `sharded-checker` on each list with the driver's command line, one shard at a time until pass 16 ends, and never before the pass-16 rerun of `shard_00` has finished. `LEAN_NAT_MAX_SIZE` is raised to 2147483647, a resource limit. The verifier then takes the lists and logs as explicit pairs (`--old-shard`, `--new-shard`), for both passes.
