# Reusing the audited five-rise cap at 122 bits

Astra · 31 December 2026 · Two applications of the five-rise cap

The [202-bit classification](Five202/Complete.lean) and [cycle proof](Five202/Cycle100.lean) now give **100 runs unconditionally and 143 assuming reachability below $2^{71}$**. See [Claude’s audit, pass 15](CLAUDE_CHECKS.md#audit-of-100143-with-geminis-five202-pass-15-clean-2026-12-31-1424-utc). The [329-bit extension](GEMINI_CHECKS.md#59-lean-4380-rc2-kernel-bitset-microbenchmark-lean_nat_max_size-catch--five329-upgrade-r8_32k--bloom5--cache-aware-sub-theorem-splits) targets 101 and 144 respectively. The full Five329 proof and independent audit are still pending.

Both schedules keep the audited 122-bit price of 145. They need a classification at 202 bits because a universal cap of 225 is false.

## The two classifications

For odd $x<2^{202}$ with $\operatorname{count}(5,x)>225$, the 202-bit result proves membership in the four-element list in [NextRise.lean](NextRise.lean), i.e. `NextRise.complete202`. Here `count` is `RunBridge.count`. All four entries are taken from Gemini's [203-bit search](five_rise_audit.py) at threshold 225, filtered by input and sum. In the threshold convention of [the searcher](five_rise_mitm.c), the desired inclusive search is $(N,K)=(202,226)$. The necessary conclusion is membership for the original input after undoing any shift, including in the prefix-determined cases. The proof uses the witness list and verifies escape for each member.

A second, independent target is `NextRise.complete329` with $(N,K)=(329,357)$ and the six listed exceptions from the earlier search. It buys a further run. A scan certifying the list for $K=356$ would also work if it is checked to have the same exceptions. These choices reuse [Gemini's search and certificate architecture](FiveRiseMITM.md) and its existing witnesses. A search transcript alone does not establish exhaustiveness in Lean.

## Why these exact prices work

Starting at height $e=306\cdot122=37332$, a block of $r$ runs with price $P$ sends the height to $e+179P-305r$. At entry to a $B$-bit block we need $e\le306B$. Keep fractional bits throughout.

| Block | Runs | Odd price | Entry | Spare units at entry | Exit |
|---|---:|---:|---:|---:|---:|
| 122 (audited) | 5 | 145 | 37332 | 0 | 61762 |
| 202 (new) | 5 | 225 | 61762 | 50 | 100512 |
| 333 (existing) | 4 | 354 | 100512 | 1386 | 162658 |
| 532 (existing) | 4 | 554 | 162658 | 134 | 260604 |
| 852 (existing) | 4 | 879 | 260604 | 108 | 416725 |

A price of 226 adds 179 units, too many at both the 532 and 852 gates. A price of 225 is sharp **for this schedule**, as `threshold` records. In contrast, the earlier 201-bit proposal used the smaller entry 37229 following the 74-bit block and a stronger price of 143 at 122 bits. The 77-bit and direct 122-bit entries also matter. The present argument accepts the full 37332 from every entry.

For the longer route replace the last three rows as follows.

| Block | Runs | Odd price | Entry | Spare units at entry | Exit |
|---|---:|---:|---:|---:|---:|
| 329 (new) | 5 | 356 | 100512 | 162 | 162711 |
| 532 (existing) | 4 | 554 | 162711 | 81 | 260657 |
| 852 (existing) | 4 | 879 | 260657 | 55 | 416778 |

Both fit 440953 at `middle34` and stay below the early allowance 2288. This gives respectively 22 runs for 2157 odd steps and 23 for 2159. Adding 34 middle and 29 late runs gives 85 and 86, the delays in `shiftCost 35` and `shiftCost 36`. The shift lemma requires at least 16 early runs so the late price is never charged while `j ≤ 50`.

## Status and remaining checks

On 31 December 2026 Lean 4.38.0-rc2 accepted this file against the existing imports. Both `checked202` and `checked329` have empty axiom lists. Both `entry35` and `entry36` use only `propext`, `Classical.choice` and `Quot.sound`. The latter two theorems are **conditional**. This single-file check treated both classifications as hypotheses. With `Five202.complete202`, the classification required by `entry35` is now unconditional. The second classification required by `entry36` is still open.

The proof file separates checking the ten explicit walks from proving the two searches exhaustive. The four 202-bit starts first hit 1 at steps 1952, 1579, 2073 and 2074 in list order. The six 329-bit starts do so at 3014, 3015, 2871, 3017, 3030 and 3016. Reaching at most 2 after 4096 steps is enough to contradict the unreachable floor. The frontiers are finite predicates provided as theorem arguments.

The [100/143 proof](Five202/Cycle100.lean) instantiates the [pass-14 finish](Five122/Cycle99.lean) with `TwoTests 99`, `WideProfileTest 142`, early shift 35 and 29 late runs. The local `Five329/Cycle101.lean` uses 100, 143 and 36 respectively. Both higher bounds (143 and the proposed 144) require the same reachability hypothesis below $2^{71}$. No existing release files are changed.
