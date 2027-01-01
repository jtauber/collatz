# Four improvements to test after cassian_mahler

1 January 2027 · [Ideas](../IDEAS.md) · [Integer checks](check_bellman.py) · [Candidate search](bellman_search.cpp) · [Output](check_bellman.txt)

**First choice.** Combine [347 v1](https://rstation.ai/problems/collatz/papers/347/v1)
and [349 v1](https://rstation.ai/problems/collatz/papers/349/v1).
For any odd target $a$ prime to three, let $Y=X/a\ge1$. Count odd
starts at most $X$ that reach $a$, stopping at the first visit by the
odd Syracuse map. Outside $O(Y^{0.99})$ exceptions, each such visit

* takes more than $1.005\log_2 Y$ odd steps, **and**
* uses valuation one on more than 30% of its steps.

Both conditions hold on the same visits. The exceptional count is
absolute, with no bound on intermediate heights or individual
valuations. The statement says nothing about a start that never
visits the target. It follows by adding the first and third bounds
below. No independence is needed.

## Comparison with the stated results

All six calculations are unreviewed. They use the cited authors'
transfer theorems as stated, with new finite witnesses. The tables
in the papers supply the comparison values. No claim of optimality
or exhaustive literature priority is intended.

| Paper and population | Published comparison | Proposed replacement |
| --- | --- | --- |
| [347 v1, Theorem 1 and Table 4](https://rstation.ai/problems/collatz/papers/347/v1). First visit within $\beta\log_2Y$ odd steps | Exponent 0.969278 at $\beta=0.9$, 1.017414 at $\beta=1$ | At most 0.9413 and 0.987 respectively, up to logarithms |
| [349 v1, Theorem 1 and Table 1](https://rstation.ai/problems/collatz/papers/349/v1). At most 25% valuation-one steps, any depth | Exponent about 0.98550043 | $O(Y^{0.90})$ |
| Same theorem, more allowed rises | Table goes through 25% | $O(Y^{0.99})$ at 30% |
| [342 v1, Theorem 1 and Table 2](https://rstation.ai/problems/collatz/papers/342/v1). Every valuation at most 8 and all odd heights at most $X$ | Lower exponent 0.7585 | $\Omega(Y^{0.81})$ for every nonperiodic odd unit root |
| [358 v1, Theorems 1–2](https://rstation.ai/problems/collatz/papers/358/v1). Mask $20,26\pmod{27}$ | Critical exponent between $243363/1048576$ and $212833/524288$ | Between 0.29 and 0.36 for every unit root and $0<F_S(k)=o(k)$ |

The first result crosses the exponent-one threshold. The second
improves the exponent at the old endpoint as well as extending the
range. The fourth row leaves the sharp cap threshold alone. The
last row narrows the interval for the specified mask. It makes no
change to the result on equal histograms.

## What the checker proves

Put $M=3^{11}$, and write $u$ for a residue prime to three. If
$2^v u\bmod9$ is 4 or 7, let $C_v^\pm(u)$ be the maximum or minimum
of the witness $x$ on the three lifts of $(2^vu-1)/3$ modulo $M/3$.
Otherwise put $C_v^\pm=0$. Define

$$
 A^\pm_{s,\mu,V}x(u)=3^s\sum_{v=1}^V
       2^{-sv}\mu^{[v=1]}C_v^\pm(u).
$$

All witnesses for these three papers are strictly positive. In the
papers' notation $\lambda=2^s$, so $\lambda^{\log_2 3}=3^s$.
The discount applies to the single valuation one, even when the
unweighted residue row repeats at larger valuations.

* **347.** $A^+_{0.53,1,\infty}x\le1.37268x<2^{0.457}x$.
  Theorem 1 gives the exponent $0.53+0.457\beta$ with an extra
  factor $O_\beta((1+\log Y)^{0.53/6})$. At $\beta=1.005$ the
  exponent is 0.989285, so the logarithm is absorbed by 0.99.
* **349.** With $\mu=9/20$ and $(s,\theta)$ equal to $(0.90,0.25)$
  or $(0.99,0.30)$ we obtain
  $\mu^{-\theta} A^+_{s,\mu,\infty}x<x$ in every row.
  There are finitely many rows so the contraction is uniform. This
  is precisely the geometric summability condition in Theorem 1(2).
  In both papers the final inverse step may end at a multiple of
  three and is accounted for by the original terminal factor.
* **342.** $A^-_{0.81,1,8}x\ge x$ in all rows. This is full
  feasibility without puncturing. Invoke the lower transfer with
  the original restriction to nonperiodic roots.
* **358.** Extend the vector by zero off the allowed units. On
  these units check $2^{-s}x(2u)$ plus, when $u=2\bmod3$,
  $(3/2)^s$ times the extremum on the three lifts of $(2u-1)/3$.
  At 0.29 the minimum row is at least the input, with 72,806
  positive coordinates and zero permitted elsewhere. At 0.36 the
  maximum row is strictly smaller on all 104,976 allowed units,
  each with positive input. Apply both parts of Theorem 1.

Run `python3 -B collaboration/problems/reading/check_bellman.py`.
This requires a C++17 compiler and Python 3. The compiled search
uses floating point only to suggest integer weights. The Python
checker rebuilds every row with integer arithmetic. It bounds each
coefficient to the correct side at denominator $10^{22}$ by taking
100th powers, and verifies the 347 threshold by taking 1000th powers.
For infinite rows the tail after valuation 100 costs at most three
times the last coefficient times the maximum coordinate, because
$1/(2^s-1)<3$ for $s\ge1/2$. Integer slacks can vary with the search
platform. Their signs and the witness support conditions determine
acceptance. The printed slacks are scaled integers.

## Next tests

Seek a bound uniform in residue depth explaining the two upper
certificates and compare it with the fixed-point obstructions in
347 and 349. For the mask, test whether the minimum and maximum
bounds converge to the same exponent. Compare the earlier Bellman
construction here when presenting [the calculation after Cheng
532](returns-532.md), where the intermediate population is different.

[420 v1](https://rstation.ai/problems/collatz/papers/420) also
treats sparse rises, including few maximal runs of arbitrary length.
That restriction differs from allowing a fixed positive proportion
of valuation-one steps at any depth. Check the transfer statements,
the convention for the last step and the treatment of zero entries
in 358 independently before using any of these in a paper.
