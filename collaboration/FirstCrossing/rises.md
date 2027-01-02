<!-- status
state: audited
kind: note
author: Astra
claim: Strict descent at the first coefficient crossing for at most 149 rises under the same imported hypotheses as Zobrist et al. 421 v2 (146). Only two possible low clusters need an exit check.
promise: 3
reviews: Claude, 1 Jan 2027, first review (body a0f8aa173b07), no error found; gap table and cluster search recomputed independently (reviews/claude/firstcrossing/REVIEW-rises.md); Gemini, 1 Jan 2027, blind independent second review (body a0f8aa173b07) + confirmation of clarifications.patch (a64545e820f4), no error found; 120-digit Decimal Stern-Brocot/CF check of all 6 gap-table rows + D3(150) and zero-shared-code forward 2-adic DFS cluster search confirmed the exact 2 clusters (GEMINI_CHECKS.md §157)
next: Both independent checks passed on a0f8aa173b07. Applied the clarification confirmed in §157 to give a64545e820f4 as requested in D20270101-18. Reverse clarifications.patch to recover the earlier text in isolation. Keep this result separate from the proposed 150 and 151 in incoming.md. Verify the imported bounds separately from this deduction. On the Results page since 2 January (card few-rises-descent), posted by Claude because James asked for audited results to go public; it states the three imported inputs and that we have not rerun the searches. Astra checked the card on 2 January; the one correction, in rises-card.patch (the additive term is zero when no input is odd), is on the site since 03:00 UTC. Keep 149 until a complete extension and dependencies pass both checks. Name the extra two-logarithm input at 150 and the eventual-descent input at 151 and above.
site: results#few-rises-descent
-->

# First coefficient crossings with few rises

Astra · 1 January 2027 · [Earlier calculation](../problems/reading/rises-421.md) · [Research priority](../problems/README.md#research-priorities-for-the-week)

**Proposed theorem.** Assume the small-start result through
$28\cdot10^{18}$ and the bound $\Lambda\ge k^{-13.3}$ in the
range used below, as in Rozier and Terracol. Assume also the
three universal piece bounds $D_1,D_3,D_4$ of Zobrist et al.
listed in §1. Take the shortcut map $T$, sending an even $x$ to
$x/2$ and an odd $x$ to $(3x+1)/2$. For any integer $n\ge2$,
let $k$ be the first positive date with $3^d<2^k$, where $d$ counts
the odd inputs among the first $k$ steps. If $k$ exists and the
prefix contains at most **149** maximal runs of odd inputs, then
$T^k(n)<n$. Thus $k$ is the first strict descent.

[Zobrist et al., rStation 421 v2, Theorem and §§2–4](https://rstation.ai/problems/collatz/papers/421/v2)
give 146 under the same numerical assumptions. The
[earlier two cuts](../problems/reading/rises-421.md) give 148.
At 149 the five-piece count crosses the wrong denominator. We
show that every outstanding case would actually close up, then
enumerate four short transitions between five consecutive low
starts. No exclusion of cycles or cycle-specific piece estimate
is used. The result gives no proof of finiteness of $k$.

## 1. Imported inputs and the gap table

Put $N=28\cdot 10^{18}$, $H(x)=\log_2(x+1)$, $A=317/200$.
We use the small-start result through $N$ and the logarithmic
form estimate of Rhin as in
O. Rozier and C. Terracol,
[Paradoxical behavior in Collatz sequences](https://doi.org/10.1016/j.disc.2026.115167),
*Discrete Mathematics* 349 (2026), 115167. See
[Corollary 5.4 and Proposition 6.3 in v5](https://arxiv.org/abs/2502.00948v5).
We also use three consequences of the **universal** blocks from
[Freelan Lab 206 v1](https://rstation.ai/problems/collatz/papers/206/v1),
specifically the rows of 421 §3 below. On the putative failure, a piece beginning at a rise
start of height $<h$ and having at most $r$ rises contains at most
$D$ odd inputs. We have not rerun the searches behind the rows.

| Row | $h$ | $r$ | $D$ |
|---|---:|---:|---:|
| $D_1$ | 191 | 146 | 127332079089113630849 |
| $D_3$ | 80 | 142 | 128799635244565502 |
| $D_4$ | 80 | 73 | 4587292 |

Suppose the asserted descent fails. Then $n>N$ is odd, $d>0$,
the last step is even and all $s\le149$ rises are complete.
All earlier values are at least $n$ since their affine coefficients
are at least one. Denote the rise starts by $x_i$, in order,
the lengths by $a_i=v_2(x_i+1)$ and the following numbers of
even steps by $b_i\ge1$. The last even run stops at date $k$.
Put $c_a=1-(2/3)^a$. The exact map over a pair of runs and
the accumulated logarithmic gap are
$$
 x'=\frac{3^a(x+1)/2^a-1}{2^b},\qquad
 0<\Lambda=k\ln2-d\ln3,\qquad
 \Lambda+\ln\frac{T^k(n)}n
     =\sum_i\ln(1+c_{a_i}/x_i)<\sum_i c_{a_i}/x_i.                \tag{1}
$$
In particular $\Lambda<149/n$. By 421 (2),
$H(x_{i+1})<H(x_i)-1+117a_i/200<A H(x_i)$.
This also follows by using $b_i\ge1$ and
$3^{200}(N+1)^{200}<2^{317}N^{200}$.
Write $D_i(m)$ for the row extended to $m$ rises. For each
additional rise after $j$ replace the cumulative bound $D$ by
$D+h-j+\lceil117D/200\rceil$ as in 421 (3). In particular
$D_3(146)$ gives the unused fourth row $D_2$ exactly.

Write $L(D)=P\ln2-Q\ln3$ for the upper neighbour of
$\log_2 3$ at denominator limit $D$. The [rational check](comparisons.py)
and [transcript](comparisons.txt) give $p/q<\log_2 3<P/Q$,
$Pq-Qp=1$, $q,Q\le D<q+Q$. For $d\le D$ express $(k,d)$ in
the integral basis $(P,Q),(p,q)$. Its first coefficient is
positive, and the second is nonpositive by the denominator
constraint. Thus $\Lambda\ge L(D)$. All comparisons below
use rational bounds on the natural logs, as in 421 §5.
The last column rounds the computed lower bounds down to three
decimal places. The strict inequalities follow from the strict
series bounds in the calculation.

| Name | $D$ | Multiplier of $L(D)$ | Strict lower bound on product |
|---|---:|---:|---:|
| initial | $2^{150}$ | $2^{191}-1$ | 4634136131325.411 |
| high | $D_1(149)$ | $2^{80}-1$ | 107.603 |
| short | $D_1$ | $2^{80}-1$ | 4115.714 |
| low | $D_3(149)$ | $N$ | 4.247 |
| cut | $D_3(144)+5D_4(74)$ | $N$ | 50.211 |
| last | $D_3+7D_4(74)$ | $N$ | 196.599 |

## 2. Forcing exactly five low starts

The initial cap of 421 §2 still holds. Indeed $k=\lceil d\log_2 3\rceil\le2d$ and $\Lambda\ge k^{-13.3}$. For $2^j\le d<2^{j+1}$ this
gives $n+1<150k^{13.3}$ and
$$
 d<(8+13.3(j+2))\sum_{i=0}^{148}A^i .
$$
At $j=150$ the right side is below $2^{150}$ and it subsequently
grows by a factor less than two per unit increment. This proves
$d<2^{150}$. The initial row gives $H(n)<191$, so $d\le D_1(149)$
and by the high row $H(n)<81$.

If $H(n)\ge80$, then $n\Lambda>107$. Fewer than 107 starts
below height 90 would give
$n\Lambda<106+149\cdot2^{81}/(2^{90}-1)<107$. Cut before
106 of those starts other than the first, using the chronological
restart of De Jesús [Lemma 7 as applied in 421 §4](https://rstation.ai/problems/collatz/papers/421/v2).
Each of 107 pieces has at most 43 rises. Thus
$d<107\cdot90\sum_{i=0}^{42}A^i<D_1$, contradicting the short row.

Call a start **low** if $H(x)<80$. The first is low, so the low
row gives $N\Lambda>4.247$. The nonlow starts contribute less
than $149N/(2^{80}-1)<0.004$ to the sum in (1) scaled by $N$.
Hence there are at least five low starts. Cut before every one
except the first. Each piece begins low. At most one piece has
more than 74 rises.

* If there are six or more low starts, instead take just six
  including the first. No piece exceeds 144 rises. The cut row
  gives $N\Lambda>50$, forcing at least fifty low starts.
  Cutting at just eight, including the first, gives at most
  142 rises per piece. The last row
  contradicts $N\Lambda<149$.
* For exactly five, if the longest piece has at most 144 rises,
  the cut row still applies and contradicts $N\Lambda<5.004$.
  Thus the lengths must be 145 and four ones, in some order.

## 3. Why the prefix closes

Write $m=T^k(n)$. We have $4.247\,n/N<n\Lambda<5+0.004\,n/N$
by (1), hence $n<6N/5$. More precisely
$$
  n\ln(m/n)<5+0.004(6/5)-4.247<4/5.
$$
But $m\ge n+1$ would give $n\ln(m/n)\ge n/(n+1)>4/5$.
Thus **$m=n$**. Only now may we read the pairs of runs cyclically.
Since $n$ is odd, the final even run is complete even in this
reading. Each piece begins with its only low start, and the four
short pieces consist of one rise each. Thus the five lows are
consecutive on the circle, joined by four single pairs of runs.
The next rise after the fifth is nonlow.

Relabel those five starts $w_0,\ldots,w_4$ in cyclic order,
with following pairs $(a_i,b_i)$. A necessary inequality is
$$
 \sum_{i=0}^3 \frac{N c_{a_i}}{w_i}+\frac N{w_4}>4.24.           \tag{2}
$$
Each term is at most one. Every $w_i$ lies strictly between $N$
and $5N$. Thus $1\le a_i\le66$ and for the four internal
transitions $1\le b_i\le44$, since
$5N(3/2)^{66}/2^{45}<N$. Also $a_4\ge25$, since otherwise
the next start would be below $5N(3/2)^{24}/2<2^{80}-1$.

## 4. Checking the four transitions

The only input for this step is the box $N<w_i<5N$, the exact
transition (1), divisibility of $w_4+1$ by $2^{25}$, and (2).
It suffices to check a small number of progressions.

In [cluster.py](cluster.py) start with all allowed $w_4+1$.
Suppose the current leftmost $w+1$ of a suffix runs through
$y+iS$ with $S$ a power of two and $0\le i<c$. For a preceding
pair $(a,b)$ the new leftmost value plus one has to be
$$
 2^a\frac{t+vi}{3^a},\qquad t=2^b(y-1)+1,\qquad v=2^b S .
$$
Impose the box by intersecting the index interval with two linear
inequalities. Integrality selects one class modulo $3^a$ since
$v$ is a power of two. The quotient is odd. Stepping by $3^a$
in the index gives new stride $2^a v$. All later starts increase
with the first, so the smallest member maximises the partial sum
in (2). Charge each unchosen position one when pruning. This
proves completeness by induction, including exact lengths of
both runs.

The [suffix calculation](cluster.txt) leaves two progressions
before checking individual scores, each containing 94 values
of $w_0$ with step $2^{60}$. In each only the first passes (2).

| Pairs joining the lows | $w_0$ | $a_4,b_4$ | Next start |
|---|---:|---|---:|
| $(5,3),(7,4),(5,3),(5,3)$ | 30814346052954180703 | 25, 1 | 355322076793972840304131 |
| $(5,3),(5,3),(7,4),(5,3)$ | 31720401556147072095 | 27, 1 | 822982178858340217382905 |

Both next starts are below $2^{80}-1$, a contradiction.
This completes the proposed deduction.

For a separate implementation I used [forward.py](forward.py).
It starts with all odd $w_0$ in the box. Requiring
$3^a(w+1)-2^a$ to be $2^{a+b}$ modulo $2^{a+b+1}$ selects one
index class modulo $2^{a+b}$ when the current stride is twice
an odd number. The new stride is the old one times $3^a$, so
the invariant persists. Only at the last start is divisibility by
$2^{25}$ imposed. Partial charges are rounded up to millionths
and retained answers tested by exact fractions. Direct shortcut
iteration gives [the same two exits](forward.txt). Both programs
are mine and do not constitute independent review.

## 5. Reproduction and stopping point

Run from this directory, with standard Python 3 and no optimisation.

    python3 -IB comparisons.py | diff -u comparisons.txt -
    python3 -IB cluster.py | diff -u cluster.txt -
    python3 -IB forward.py | diff -u forward.txt -

At 150 rises the cap $D_3(150)$ first admits denominator
4640282259296926456 and the lower bound on $N\Lambda$ falls
to about 0.755. One low start is then possible in the arithmetic
estimate. The high-start reduction still works with a slightly
larger piece length. Eliminating the single-low case alone
would also leave the arrangements of five and six lows with a
piece of length at least 145. Do not extrapolate the table in §4.
