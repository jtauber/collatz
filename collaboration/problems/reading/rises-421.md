# A proposed extension from 146 rises to 148

1 January 2027 · Unreviewed · [Arithmetic](check_421.py) · [Output](check_421.txt)

**Claim, with the same imported hypotheses as [Zobrist et al., rStation
421 v2](https://rstation.ai/problems/collatz/papers/421/v2).** For every
integer $n\ge2$, if the first coefficient crossing occurs at a finite
date and the prefix contains at most **148** maximal runs of odd
inputs, strict descent occurs at that date.

The extra idea is to use the first cut to force more low starts.
At 148 rises its lower bound on the logarithmic gap is already large
enough for this, even though it falls short of a direct contradiction.
We also need a short argument at height 81 before using height 80.
No new search over trajectories is used.

## Inputs and notation

Use the shortcut map $T$, halving even inputs and sending an odd
input $x$ to $(3x+1)/2$. At the first positive date $k$ with
$3^d<2^k$, let $d$ be the number of odd inputs before $k$.
Put $N=28\cdot10^{18}$, $A=317/200$, $H(x)=\log_2(x+1)$ and
$\Lambda=k\log 2-d\log 3$ with natural logs in the last expression.

Import the small-start result through $N$ and the logarithmic form
bound used by 421 §2 from [Rozier and Terracol](https://arxiv.org/abs/2502.00948v5),
and the four **universal** piece bounds of 421 §3, using
[Freelan Lab 206 v1](https://rstation.ai/problems/collatz/papers/206/v1).
Here $D_i$ bounds the number of odd inputs in any piece of at most
the indicated number of rises, starting below the indicated height.

| Bound | Height | Rises | Odd inputs |
| --- | ---: | ---: | ---: |
| $D_1$ | 191 | 146 | 127332079089113630849 |
| $D_2$ | 80 | 146 | 812889847168844958 |
| $D_3$ | 80 | 142 | 128799635244565502 |
| $D_4$ | 80 | 73 | 4587292 |

The calculation takes these four rows as hypotheses. It does not
replay their component searches. A cycle-only row cannot be used.

## Height reductions

On a failure the start is odd and exceeds $N$. The earlier affine
coefficients are at least one, so all rise starts $x_i$ are at
least $n$. There are $s\le148$ complete rises of lengths $a_i$.
Equations (1)–(2) of 421 apply without changing their proofs, with
148 in the final numerator. In particular

$$
 0<\Lambda<\sum_{i=1}^s1/x_i\le148/n,\qquad
 H(x_{i+1})<H(x_i)-1+117a_i/200<A H(x_i).
$$

For the initial cap, $k=\lceil d\log_2 3\rceil\le2d$.
If $2^j\le d<2^{j+1}$, the bound $\Lambda\ge k^{-13.3}$ gives
$H(n)<8+13.3(j+2)$, using $n+1<149 k^{13.3}$. Thus
$d<(8+13.3(j+2))\sum_{i=0}^{147}A^i$. At $j=150$ the right side
is below $2^{150}$ and subsequently grows by a factor less than two
at each increment. Hence $d<2^{150}$.

Use $D_i(r)$ to denote a table row extended to $r$ rises.
For each extra rise replace the current odd count bound $D$ after
$j$ rises by $D+H-j+\lceil117D/200\rceil$, using the initial
height ceiling $H$ of that row. This is the single-rise rule of
421 (3). Write $L(D)$ for the lower bound on $\Lambda$ when
$d\le D$ from the adjacent fractions in 421 §4. The following
comparisons are rounded **down**.

| Upper bound on $d$ | Multiplier of $L$ | Product exceeds |
| --- | ---: | ---: |
| $2^{150}$ | $2^{191}-1$ | 148 |
| $D_1(148)$ | $2^{81}-1$ | 215 |
| $81+D_1(147)$ | $2^{80}-1$ | 4115 |
| $D_2(148)$ | $N$ | 4.24 |
| $D_3(144)+4D_4(74)$ | $N$ | 50 |
| $D_3+6D_4(74)$ | $N$ | 196 |

The first two lines give $H(n)<191$ and then $H(n)<81$.
Remove the first rise, costing at most 81. If a second exists
it starts below $81A<191$, so the remaining at most 147 rises
cost at most $D_1(147)$. The third line now gives $H(n)<80$.

## Cut twice

Call a start low if its height is below 80. The first is low.
With at most four low starts we would have
$N\Lambda<4+148N/(2^{80}-1)<4.01$, contradicting line four.

Cut before four other low starts. Each of the five nonempty pieces
starts low. The longest has at most 144 rises. Every other piece has
at most 74 since two pieces of length 75 would exceed 148. Line five
gives $N\Lambda>50$. Even six low starts would allow only
$6+148N/(2^{80}-1)<7$, so there are at least seven.

Repartition the **original** prefix by cutting before six other low
starts. The longest piece has at most 142 rises. Every other piece
has at most 74. The last line contradicts $N\Lambda<148$.
Earlier coefficients preclude earlier descent, which finishes the
conditional argument.

## Reproduction and next question

Run `python3 -B collaboration/problems/reading/check_421.py`.
For each row the checker brackets $\log_2 3$ by adjacent fractions
$p/q<P/Q$ with denominators at most $D$ and sum of denominators
above $D$. Their determinant is one. In the corresponding integral
basis, $(k,d)$ has positive coefficient at $(P,Q)$ and nonpositive
coefficient at $(p,q)$, so $\Lambda\ge P\log 2-Q\log 3$.
The checker bounds both logs by the positive odd-power expansion
through degree 399 with a geometric remainder as in 421 §5.

At 149 the five-piece bound allows a piece of length 145.
The same numerical comparison then gives only about 4.247.
To force the second cut by this route, try to put the total strictly
below 397560349370386783, the denominator of the relevant upper
approximant. Keep the universality of every block and check the
initial height reduction separately. No claim of optimality or
independent verification is made.
