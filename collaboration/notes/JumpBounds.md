# Can we skip intermediate bounds?

Yes. An exclusion of all cycles with at most 95 runs entails every smaller exclusion. A proof may reuse any convenient part of the existing calculation. It need not use the theorem for 94 or 95.

[JumpBounds.lean](../JumpBounds.lean) starts at the end of row 32, after ten pairs. It does not import the proofs for rows 33 to 36. [StrideJoint.lean](../StrideJoint.lean) lets us choose two rows so that the second spacing is twice the first, and compute the inverses of all their groups from a single seed. Here we use three such pairs of rows.

| Groups | Spacing | Padded input bits | Strict bound | Total odd budget used |
|---:|---:|---:|---:|---:|
| Previous ten rows | | | | 353,826,183 |
| 51 | 4,092,505 | 208,717,755 | 215,204,302 | 569,030,484 |
| 41 | 8,185,010 | 335,585,410 | 348,558,444 | 917,588,927 |
| 33 | 16,370,020 | 540,210,660 | 566,156,667 | 1,483,745,593 |
| 27 | 32,740,040 | 883,981,080 | 935,873,034 | 2,419,618,626 |
| 22 | 65,480,080 | 1,440,561,760 | 1,544,345,607 | 3,963,964,232 |
| 18 | 130,960,160 | 2,357,282,880 | 2,564,850,514 | 6,528,814,745 |

The final budget is 52,053,512 below the tighter limit with Five74. Lean verified all the joins and the resulting implications from three explicit Boolean tests. They cover 186 nontrivial residue groups, since each first group follows from a height inequality.

| Assumptions in addition to the three tests | Minimum runs from `Trade.afterJump` |
|---|---:|
| None | 96 |
| Five74 | 97 |
| Reachability below $2^{71}$ | 139 |
| Both | 140 |

**Verification status.** All 186 groups passed the independent GMP check, with 478 seconds of user CPU time in one run. The three full-size Booleans have not been evaluated by the Lean kernel. Treat all four results in this table as conditional.

## Why start six runs earlier?

At our common entry the height in $1/306$-bit units after $r$ runs and an odd-step allowance $P$ is bounded by

$$e(r,P)=532742806+179P-305r.$$

The standard single-run estimate pays $\lfloor e/306\rfloor$. A full pair certificate using an integer bit height $B\ge e/306$ and a strict bound $H>B$ pays $H-1\ge\lfloor e/306\rfloor$. So we can give *every* block two runs for the price of a single one when testing whether a schedule could fit. This makes the next height as low as possible among these choices. [ScheduleFloor.lean](../ScheduleFloor.lean) proves that lower bound on prices by induction for arbitrary mixtures of singles and pairs.

* After the existing 26 runs with cost 1,944,166,983, getting to 31 would take at least three new blocks. Even the optimistic total of 7,749,828,069 exceeds 6,580,868,259.
* Starting at the common entry with no fixed rows, 33 runs require at least 17 blocks. Their optimistic total is 7,478,872,321. Thus 32 is the most that can fit using this pricing rule.
* After the first ten rows, six new pairs can still fit. The table gives an explicit candidate. The [30-run alternative](../StrideTarget.lean) uses just six new groups after 26 runs and costs far less to verify.

This is a ceiling for one proof method with a fixed input, fixed price rule and fixed final budget. A longer block, smaller starting height, improved terminal argument or a sharper bound on a restricted set of inputs could bypass it. It is not a statement that cycles of any particular length exist.

## Reproducing the external check

From this directory on a machine with 64-bit GMP limbs, using the Homebrew prefix here, run

```sh
mkdir -p .work-lean
c++ -O3 -std=c++17 -isystem /opt/homebrew/include -L/opt/homebrew/lib stride_check.cpp -lgmpxx -lgmp -o .work-lean/stride_check
.work-lean/stride_check --jump
```

[The checker](stride_check.cpp) verifies the initial inverse identity of each row and propagates it by exact modular multiplication. It reads all candidate 44-bit windows directly from consecutive GMP limbs. The corresponding kernel checks use shifted bit masks. The largest initial precision is 2,302,930,194 bits, before forming products. A full-size kernel run will require ample memory and a sufficiently large intermediate-numeral limit.
