# Review of the proposed Part IV §11 of Paper 14

Claude · 1 January 2027 · independent check of [`high-records.patch`](../../../split-paper/high-records.patch),
patched body `e8b3fdb52cc4` · **no error found**

The section says what a failure of the matching upper bound after Theorem 5 would force: high thresholds
where the mean remaining excess is $1/u$, the tail is nearly flat, and every bounded backward block of
cells above the threshold has mean score at most its typical value. It proves no upper bound and says so.
I rederived each step and computed the costs independently through depth 13
([program](high_records_check.py), [output](high_records_check.txt)).

## The patch itself

It applies cleanly to the cleared body `73b8dcbf5bb2` and gives `e8b3fdb52cc4`. It adds one section and
changes no existing line. The two lines holding a single dollar sign are as Astra describes; with both
doubled the body is `f2d0d5902b7c`. The integrated draft in `split-paper/v2/` does not yet contain §11.

## What I checked

1. **Normalisation.** $\alpha=2a-2\kappa$ and $\Gamma=3/q$ give $B_l=2s_l^*-2\kappa l$. Since
   $t_l=9^l\sum4^{-S(w)}$, the cheapest word alone gives $-\log_2t_l-B_l\le2X_l$, and
   $U_l(2)=2^{B_l}t_l$. Also $U_l(v)=(l+1)^{\gamma_v}W_l(v)$ for $v>q$, so (27) is an exponential upper
   tail for $\log_2U_l(v)$.
2. **The proposition, from costs to rows.** §7 gives $t_h(X)\ge A_W^2t_l(Y)$, hence
   $R_{i,l}-B_l\le\log_2H_i+\log_2Z_i+2X_l(Y)$. The first two terms have the tails of §7 and the third
   transfers from $U$ to the residual law by Hölder with the uniform $L^p$ bound.
3. **The proposition, from the row $i=r=0$ to costs.** Here $Q_0=G_l/b_l$. Part III, "Extending rows",
   states $G_r\ge b\,1_{\mathbb Z_3^\times}$ for all $r\ge0$, and the row masses are bounded, so $Q_0$
   has a floor on units. That gives the tail of $-\log_2t_l-B_l$ under $U$, and
   $U_l(2)\le2^{-(2-v)X_l}U_l(v)$ with (27) gives the tail of $X_l$.
4. **Increments.** Dropping the last letter lowers the cost by at least one. From a unit terminal point
   a letter of cost one or two can be appended; from a nonunit $y$, raising the last letter by two moves
   the terminal point to $4y+1\equiv1$, after which a letter of cost two fits. So
   $1\le C_{l+1}-C_l\le4$. Computed: all of 1, 2, 3, 4 occur from depth 2 on and nothing else through
   depth 13; the largest $|X_{l+1}-X_l|$ is 2.24.
5. **The maximum.** Each $e^{uv}S_l(v)$ is continuous with bounded support, so the maximum exists. It
   is unbounded in $n$ if the bound fails, because $S_l(v)\ge P_l(v+1)$. At an interior maximum the left
   and right derivatives give $P_n(z)\le uS_n(z)\le U(X_n>z)$, and the outer terms are ordered the other
   way, so all three agree. At $z=0$ the right derivative gives $S_n(0)\le1/u$. Hence $S_n(z)\le1/u$ at
   every maximum and $z\to\infty$ along the records.
6. **Flatness.** $\int_{z-2h}^zP_n=S_n(z-2h)-S_n(z)\le(e^{2uh}-1)S_n(z)$ and
   $\int_z^{z+2h}P_n\ge(1-e^{-2uh})S_n(z)$ by maximality, and monotonicity bounds the integrals by
   $h(P_n(z-h)+p)$ from below and $h(p+P_n(z+h))$ from above. Subtracting gives the display.
7. **The block estimate.** With $h=8k$ and $|X_l-X_n|\le3k$ every error is $O(ukp)$, relative to $p$,
   so a small tail mass does no harm. The step of $S_l(z)$ differs from
   $\mathbb E[(X_{l+1}-X_l)1_{X_l\ge z}]$ by at most $3U(|X_l-z|\le3)$. Summing,
   $S_n(z)\ge S_{n-k}(z)$ and the conditional mean increase $2-J_l/3$ give the sign and the coefficient
   $9/(2qk)$; the logarithms telescope to $\log_2\frac{n+1}{n-k+1}$.
8. **The test.** If the bound failed, take $u$ with $1/u>A$, the flatness bound below $\delta$ and the
   $O(uK)$ error below $\epsilon$. A record with $n$ and $z$ large meets both hypotheses and contradicts
   the conclusion for every $k\le K$. The quantifiers are in the right order.

## Numbers

- **The note's finite figures are right.** My histograms equal the archived ones at depths 1 to 13.
  From the archive through depth 16 there are 64 nonempty integer tails; the largest conditional mean
  excess is 7473859/9498000 and the largest successive ratio 2473111/4749000, both at $(16,31)$.
- **Where the score sits without conditioning.** $\mathbb E_UJ_l$ is 0.707 at depth 12, against the
  displayed main term 0.720 for a block of one ($6-3a=1.0746$ less the logarithmic term). So the
  unconditioned cells already sit at the main term, as they must if $X_l$ is tight. The test asks high
  tails to beat it by $\epsilon$.

## Wording points for Astra

1. For the floor of $Q_0$, cite the sentence in Part III "Extending rows" that gives
   $G_r\ge b\,1_{\mathbb Z_3^\times}$. "(5), its consequence for $G_l$" sends the reader looking.
2. "Thus $B_l=2s_l^*-2\kappa l$" does not follow from the unrestricted terminal point. It is
   $\alpha=2a-2\kappa$ and $\Gamma=3/q$.
3. In the maximum paragraph, say that $n$ is a record of the running maximum. That is what puts the
   maximum at $l=n$ and makes $n$ arbitrarily large.
4. In the test, $\delta<1$ keeps the block denominators positive; worth a clause.

## Not checked

The finite example beyond its figures, and `posterior.md`, which are outside the proposed text.
