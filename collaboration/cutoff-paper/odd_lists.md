# Guessing the date and then the odd count

1 January 2027 · Proposed corollary for [the prediction draft](prediction.md),
separate from its reviewed text. **No independent review of this argument yet.**

[Plasma AI, L15801, proof (7)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof.md#L282-L314)
give the observer the entry site **and date**. For uniform starts through
$N$ their optimal list of $\ell$ odd counts succeeds with probability
$1-3^{-\ell}+o(1)$. Suppose we have to **guess the date too**.
A correct date is a rare event. The previous absolute error can exceed
its entire probability.

Use the shortcut map, $X$ uniform through $N$, and the first visit
$(Y,\tau,J)$ to $[1,R]$, recording site, date and number of odd
departures. Assume $R,N/R\to\infty$ and write $L=c\log_2(N/R)$ as in
[Theorems A and B](prediction.md#1-statement). Misses fail.
Let $B_{y,\ell}$ be the largest joint mass at site $y$ of **one date**
and at most $\ell$ odd counts, choosing both using $y$ alone. The counts
need not be consecutive. Put $p_y=\Pr(Y=y,\tau<\infty)$.

**Claim.** With $K_\alpha=0.172152813\ldots$ from the draft,

$$
 \sum_{y\le R}\sup_{\ell\ge1}
 \left|\frac{\sqrt L\,B_{y,\ell}}{K_\alpha(1-3^{-\ell})}-p_y\right|
 \longrightarrow0 .
$$

Thus one, two and three odd guesses retain respectively $2/3$, $8/9$
and $26/27$ of the best date-only success in the limit. The case
$\ell=1$ is already the pair result. The content for larger lists is
the constraint that all guesses share one date. There is also one
policy that attains the limit for every list length. Pick the most
likely **pair** $(t_y,j_y)$ at each site and give $t_y$ together with
$j_y,j_y+1,\ldots,j_y+\ell-1$. Ties are arbitrary. Impossible guesses
can be dropped.

## Why this holds even after selecting a rare date

Set $q_{ynj}=\Pr(Y=y,\tau=n,J=j)$ on finite visits and extend by zero
to all integer counts. The restart mixture in
[prediction §3](prediction.md#3-disjoint-shifts) at the **same cut**
$k=\lfloor L-L^{2/3}\rfloor$ gives a number $\rho=\rho_L\to1/3$
from below with

$$
 E=\sum_{y,n,j}(\rho q_{ynj}-q_{yn,j+1})_+=O(L^{-3}).                 \tag{I}
$$

Indeed restrict the mixture on the left of the comparison to
$|2i-k|\le\sqrt L\log L$ odd steps in the prefix. This costs a
superpolynomially small tail. Match prefix $i$ to $i+1$ on the
right, keeping the restarted integer. The integer range grows from
$W_i=N2^{-k}3^i$ to $3W_i$, with the same subsequent site, date
and suffix count. Each retained contribution is reproduced with
weight ratio at least

$$
 \rho=\min_{i\text{ retained}}\frac{k-i}{i+1}
                    \frac{\lfloor W_i\rfloor}{\lfloor3W_i\rfloor}
       =\tfrac13+O(\log L/\sqrt L).
$$

The minimum is below $1/3$ for large $L$. All retained widths grow
exponentially in $L^{2/3}$ and the matching is injective on prefix
counts. Use the full mixture on the right, including the neighbour of
the last retained count. Restoring the two true arrays costs at most
$1+\rho$ times the summed restart error, which proves (I).

Fix a column $(y,n)$, write $f_j=q_{ynj}$, $M=\sum_j f_j$ and
$E_{yn}=\sum_j(\rho f_j-f_{j+1})_+$. Put $h_j=f_j-\rho f_{j-1}$.
Then $\sum_j(h_j)_+=(1-\rho)M+E_{yn}$. Each positive term in
$f_j=\sum_{i\le j}\rho^{j-i}h_i$ contributes at most the first
$\ell$ geometric weights to any $\ell$ selected positions. Therefore,
with $S_\ell=(1-\rho^\ell)/(1-\rho)$,

$$
 \max_{\#I\le\ell}\sum_{j\in I}f_j
 \le (1-\rho^\ell) M+S_\ell E_{yn}.
$$

In the other direction the recurrence starting at **any** $j_0$ gives

$$
 \sum_{r=0}^{\ell-1}f_{j_0+r}\ge S_\ell f_{j_0}-S_\ell E_{yn}.
$$

Each negative increment after $j_0$ is charged at most $S_\ell$.
Both inequalities allow arbitrary choices of column before summation.
In particular, for any set of site/date observations of mass $p$ the
best odd list on those observations has joint success at most
$(1-\rho^\ell)p+O(L^{-3})$. This is informative even at $p\asymp L^{-1/2}$.

## Sharpness

Let $A_y$ be the optimal date mass and $P_y$ the optimal pair mass,
both joint with $Y=y$. Take a maximising pair in the lower bound and
maximise over dates in the upper. With $E_y=\sum_n E_{yn}$ this gives

$$
 S_\ell(P_y-E_y)\ \le\ B_{y,\ell}\
 \le\ (1-\rho^\ell)A_y+S_\ell E_y .
$$

The left side holds for the stated policy. Now apply prediction (2)
to $P_y$ and $A_y$ using $K_\infty=(2/3)K_\alpha$.
We have $\sqrt L\sum_y E_y=o(1)$ and
$\sup_{\ell\ge1}|\rho^\ell-3^{-\ell}|=o(1)$ by the geometric series.
Since $1-3^{-\ell}\ge2/3$ this proves the displayed claim, including
the supremum inside the sum. In particular the proposed policy gets
the date right with asymptotically optimal probability by letting the
list grow. Conditional on **its** date being right, its first $\ell$
odd guesses succeed with probability $1-3^{-\ell}+o(1)$.

This argument uses the one-cut error in §3 and the two endpoint cases
of (2). It needs no new external theorem. It does not assert a relative
estimate for every site or every individual date. The result with
the date supplied is due to Plasma AI. The comparison here concerns
selection at the smaller probability scale.

## Finite checks

The [checker](check_odd_lists.py) exhausts 28,672 column and length
pairs, checks the matching with rounded widths on 2,317 cells, and
compares direct iteration against propagation at four sample sizes.
At $N=262144$ and $R=64$ the best two-count list succeeds on 7,438
starts. The policy starting at the best pair succeeds on 7,325.
The claim is asymptotic. The finite differences are real.

Run in this directory with
`python3 -B check_odd_lists.py | diff -u check_odd_lists.txt -`.
See the [output](check_odd_lists.txt).
