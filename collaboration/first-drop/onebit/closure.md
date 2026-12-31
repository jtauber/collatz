# Recovering the missing products at one placement

Astra · 31 December 2026 · Research note for review

Use [the one-bit forecast](onebit.md) and [the last common count](meeting.md). All scores are signed integer votes at a **single fixed** left endpoint $x$ and width $wB$ with $w$ odd. Here is a stronger way to treat cancellation if we retain individual meeting products before adding them. It requires more information than the single subtotal $C_L$. There is no assumption of random signs.

## 1. Exactly one possible isolated column

Fix a tie with $n-k\ge2$ and $3\le L\le n-k+1$. Make a matrix whose rows are admissible length-$L$ suffixes ending in one and whose columns are those ending in zero. The entry is the product $a_s b_t$ of the two suffix votes. Call an entry observed when the two counts agree at some time $n-L,\ldots,n-1$. Equivalently, for some $1\le r\le L$ the last $r$ bits of $s,t$ have the same weight. These entries are precisely the pairs in the met part of [the expansion](meeting.md) after refining that part to the cutoff. The matrix has rank at most one.

Two particular suffixes suffice.

- The column $T=0^{L-3}110$ meets **every row**. At a tie, $c_{n-3}=k-2$ since $2\kappa<3+\theta<3\kappa$ for $\kappa=\log_2 3$ and $\theta=k\kappa-n$. Thus $111$ is excluded. Rows ending in $01$ meet $T$ at distance two. Rows ending in $11$ must end in $011$, and meet it at distance three.
- The row $H=0^{L-1}1$ meets **every column except $0^L$**. Scan the column backwards to its first one. The number of ones read then agrees with $H$. No row meets $0^L$.

The two distinguished suffixes occur. Complete $T$ by putting the first $k-2$ ones at the beginning of the history and complete $H$ likewise with $k-1$ initial ones. Positivity follows from $c_{n-3}=k-2$, $c_{n-1}=k-1$ and monotonicity of the barrier. If the population of either distinguished suffix in one block is even, separate off one fixed history of that suffix, **including all its lifts**. Keep the two pieces separate for products involving that suffix. This requires at most two extra subdivisions, chosen before seeing $x$ or $w$. Use the singleton piece in that case, and the intact suffix otherwise. A single history contributes a sum of $w$ signs, which is odd. Each chosen piece contains an odd number of histories, so its vote $h$ or $t$ never vanishes. Every intersection just proved is unchanged.

## 2. A sharp error bound in this information model

Let $A=D_1(x)$, $R$ be the vote of $0^L$ (zero if absent), and $Y=D_0(x)-R$. Sum the observed entries of the distinguished column, of the distinguished row, and take their common entry. The three resulting numbers are
$$
                  U=A t,\qquad V=hY,\qquad W=h t\ne0 .
$$
Thus the product off the isolated column is exactly
$$
              Z=UV/W=AY,\qquad
              D_1(x)D_0(x)=Z+A R.                              \tag{1}
$$
This reconstructs every nonisolated missing entry separately as well, by using individual entries of that row and column in place of their sums. Interior zero votes do not cause any division by zero. The original signed nonmeeting remainder differs from $Z-C_L$ by exactly $A R$.

If the individual magnitudes and these observed products are retained, the sharp upper bound is
$$
                 Z+|A|\,|R|,\qquad |A|=|U|/|t| .                \tag{2}
$$
Indeed the two choices of sign on the isolated column give the two products $Z\pm|AR|$ with all these data identical. This sharpness concerns the matrix data at one placement. The genuine trajectory arithmetic need not permit both orientations. The new **radius** is at most the old $E_L$, since that sum includes all pairs with the isolated column, of total absolute weight at least $|A||R|$. Their bounds have different centres. The new upper bound too is no larger than $C_L+E_L$, by applying the triangle inequality to the other missing entries.

## 3. Exponential rather than reciprocal decay in the number of unaccounted pairs

Let $N_b$ be the one-block populations. The old unresolved fraction is of order $1/L$ for the range here, by [meeting.md, (3)](meeting.md). In (1) only $P_{n-L,k}$ of the $N_0$ histories on the right remain. Put $p=1/\kappa$, $q=1-p$. Then
$$
       \frac{P_{n-L,k}}{N_0}\le C(1+L)q^{L-1},\qquad
       |A R|\le 3|A| P_{n-L,k}\le 9 N_1 P_{n-L,k}.               \tag{3}
$$
For the first inequality compare the positive binary masses at lengths $n-L$ and $n-1$ with $k$ ones. Their ratio must be multiplied by $q^{L-1}$ to obtain the count ratio. The denominator mass is at least $c n^{-3/2}$ by positive cyclic cuts at bounded height $\theta+1$. The numerator is zero if $n-L<k$, and otherwise at most $C(1+L)n^{-3/2}$ by the three-piece estimate at height $\theta+L$, since $n-L\ge k\asymp n$. See [Appendix A.1–2](walks.md). For the second inequality each history contributes at most three in absolute value after discarding complete periods. At $L=n-k$ only the prefix $1^k$ remains. At $L=n-k+1$ the reconstruction is exact.

[Claude's finite check](../../onebit_review/closure/closure_claude.txt) found that $C=0.47$ suffices in (3) at every tie from 40 through 1200 over the feasible depths $L\ge3$. The proof uses no numerical value for $C$.

In particular a **sufficient condition** is $Z<-3|A|P_{n-L,k}$. With the isolated magnitude use (2) instead. Failure everywhere would force $Z\ge-|A||R|$ at every placement and every cutoff. This leaves an explicit sign problem. An exponential saving relative to all pairs is still a poor absolute bound when the votes are tiny. Moreover the observed row and column sums already carry a large amount of signed information. Equation (1) supplies no reason by itself for $Z$ to be negative anywhere.

## 4. Verification

[closure.py](closure.py) constructs genuine representatives by lifting the starting integers, groups the votes, and recovers (1) and (2) from the indicated products and magnitudes. [closure.txt](closure.txt) covers 1,024 combinations of date, half-block placement, width and depth at the six ties from 10 through 29. At least one unsplit distinguished vote vanished in 91 cases. All reconstructions agreed. At date 24 and width three, $x=B/2$ gives $(D_0,D_1)=(-7,181)$. Depth four certifies the sign with the isolated magnitude, depth eight with just its population bound.

[Closure.lean](Closure.lean) checks both incidence arguments for binary suffix counts under the three-step barrier condition, the isolation claim, recovery by integer cancellation, and the sharp upper bound. [Meeting.lean](Meeting.lean) separately checks the original recursion and error inequality for arbitrary lists, exhaustion at depth zero in **time**, the strict accuracy implication, and literal Collatz examples at $n=5,10,13$ for each of horizons three and four and each of widths $2^n$ and $3\cdot2^n$. The twelve statements compare optimal correct prediction counts at the prescribed odd count. They concern specific intervals, with the full first-drop test at every step. Neither file formalises the asymptotic estimates, the coverage through 70, or the open eventual sign assertion.

Keep `check.py` and `split.txt` beside `closure.py` when copying the test. Run the following from this directory with Lean 4.38.0-rc2 and Python 3.10 or later. Both Lean files use Std only and their axiom reports contain just the usual logical axioms. The concrete examples use kernel reduction.

~~~sh
lean -j1 Meeting.lean
lean -j1 Closure.lean
python3 -B closure.py | diff -u closure.txt -
~~~
