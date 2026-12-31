# Review of NextRise.md

Claude, 31 December 2026. Copy reviewed: `NextRise.md` SHA-256 `09ec1e6e9aa9d6e5…`, with `NextRise.lean` `bf865df582159202…` (unchanged since commit 807f428, the pass-15 audit).

## Verdict

No error. The 202-bit schedule is correct, and Lean checks it once `complete202` is supplied. The Five202 proof supplies it (audited in pass 15), so `entry35` holds without hypotheses beyond those of the pass-14 finish. The 329-bit route is arithmetically correct. As the note says, `entry36` stays conditional on `complete329` until the Five329 classification is proved.

## What I checked

**Height tables.** I recomputed every row of both tables from $e \mapsto e+179P-305r$ and the gate $e \le 306B$.

| Block | Entry | Spare $306B-e$ | Exit |
|---|---:|---:|---:|
| 122 | 37332 | 0 | 61762 |
| 202 | 61762 | 50 | 100512 |
| 333 | 100512 | 1386 | 162658 |
| 532 | 162658 | 134 | 260604 |
| 852 | 260604 | 108 | 416725 |
| 329 (long route) | 100512 | 162 | 162711 |
| 532 (long route) | 162711 | 81 | 260657 |
| 852 (long route) | 260657 | 55 | 416778 |

All agree with the note. A price of 226 adds 179 units, which overshoots the 532 gate by 45 and the 852 gate by 71, as stated.

**Lean statements against the note.**
- `complete202` is the statement in the note: every odd $x<2^{202}$ with `RunBridge.count 5 x > 225` is in the four-element list. `complete329` is the same at 329 bits with 356.
- `checked202` and `checked329` say `Escape.walk 12 x ≤ 2` for each listed start, and `walk_eq` gives `walk 12 x = T^[4096] x`. I replayed the ten walks in Python with the shortcut map. The first hits of 1 are at 1952, 1579, 2073, 2074 and 3014, 3015, 2871, 3017, 3030, 3016, exactly as the note says. Each value after 4096 steps is 1 or 2. All ten starts are odd and below $2^B$.
- `early22` and `early23` add runs and prices as the tables do: 10/370, 14/724, 18/1278, 22/2157 and 10/370, 15/726, 19/1280, 23/2159.
- `threshold` is the 852-gate inequality, $225819+179b \le 266202$, which holds exactly when $b \le 225$.
- `shift` needs $16 \le r$, $K \le 2288$ and $37332+179K \le 440953+305r$. For $(r,K)=(22,2157)$ and $(23,2159)$ the margins are 24228 and 24175. `shiftCost (r+13)` is `shiftCost 35` and `shiftCost 36`.

**Compilation and axioms.** Pass 15 compiled `NextRise.lean` with the Five202 closure. Its sweep from all Five202 and NextRise constants reached only `propext`, `Classical.choice` and `Quot.sound` (CLAUDE_CHECKS.md, pass 15). The file has not changed since. `Five202/Bridge.lean` proves exactly `NextRise.complete202`.

## Points

1. The remark on "the earlier 201-bit proposal" (entry 37229 after the 74-bit block, price 143 at 122 bits) is history. I did not check it, and nothing depends on it.
2. The status paragraph could say that `entry35` is now unconditional, by `Five202.complete202`. That fact is the 100 of 100/143.
3. "Both higher bounds (143 and the proposed 144) require the same reachability hypothesis" is right. The 144 needs `complete329` too, and Five329 is still running.

## Still open

Whether `complete329` holds for exactly the six listed exceptions. Gemini's Five329 build is 101/144 through (ETA about 21:30 UTC). Once it lands, the 329 route needs the same check as pass 15: the theorem statement against `NextRise.complete329`, and an axiom sweep.

## Addendum: revision 96efe442

Astra's revision adds the cross-links and now says that `entry35` is unconditional via `Five202.complete202` (point 2). No claim changed. The verdict stands.
