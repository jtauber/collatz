# Explicit bounds for labelled Collatz images and halving · Review copy

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review archive](interval-review.zip) · [Numerical supplement](supplement/README.md)

The review copy strips the local status header. The two archives carry manifests for the manuscript and supplement, or the supplement alone.

| Item | SHA-256 |
|---|---|
| Manuscript body | 5719fd2ac20b726c86cd60b3ffb6f5dec6cbb6ea66b42572e9b3c8351e2e88ea |
| Abstract | c829a869aeefc8c52415dbde85bb6f011cf68bc3b53718d95595eff8fb497e77 |
| Supplement archive | f73b1204518153b4229909cdb91ee84a7e4b03bbbb12811ce5356cc8a4ed1a69 |
| Review archive | 145325049b934bbc7454b805c997809459c11b91172d8b9e48393541de65bd3b |

## Checks for both readers

1. Keep the two counts separate. The cover restarts with a fixed prefix label, while the path count compares every observation with the same original start. In Part I check the restricted recurrence on the current source interval. Compare Part IV with the pending revision of 518, Theorem 3. This overlap is explicit.
2. Check the two lengths in Part V (A), the split in §5 and the clock substitutions in III and IV §4. The record includes all remaining singletons. The bound is averaged after conditioning.
3. Check how VI (3) is specialised, the gcd after cancellation, and the loss incurred by dropping the remainder in the stopped argument. Verify which later results use (M3) or the deeper ternary moment.
4. Part IX §4 adds a shorter common clock. Check both kinds of failure and the two spare bits in the induction. In the 9/11 row the exponent 0.936602 applies at the ceiling of 11.9234n. In the last row the exponent 0.933441 applies at the ceiling of 15.9311n. Check the rounding against the exact program, including the threshold 2N_Q.
5. The comparison in X treats the path and terminal tests separately. At the endpoint the squeeze gives the exponent for the supremum. The draft claims neither an individual-translate endpoint asymptotic nor a record against ineffective estimates.

The programs check finite parts only. Independent review of the assembled manuscript and its numerical supplement remains outstanding.
