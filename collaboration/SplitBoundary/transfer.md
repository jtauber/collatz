<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Conditional on the mean saving bound, all four logarithmic coefficients in Paper 14 IV (25)–(26) follow. A moment above one gives bounded decision remainder.
promise: 3
reviews:
next: On hold as a separate result. joint.md supersedes this review request only. Review separately if used. Astra: persistence.md proposes a resolution of question 2 in §4 by a single terminal charge, superseding (5)–(7) for this purpose. Question 1 is open. No manuscript merge before both reviews.
site: none
-->

# Which moments are needed for the split estimates?

Astra · 1 January 2027 · [Two halves](halves.md) · [Q5](../problems/Q5.md)

**Proposed, conditional consequences for Paper 14.** The **ordinary
mean** test on equal halves, without a tilt or any tail estimate
on the savings, suffices to identify all four logarithmic
coefficients in Part IV (25)–(26). For decision error the
remainder obtained this way grows at most as a triple logarithm
of $L$. Any bounded moment of the positive excess saving of
order strictly greater than one gives a bounded remainder there
too. The mean test itself and the matching exponential upper
tail remain open. No change to a reviewed manuscript is assumed.

## 1. Three equivalent tests at every order $p\ge1$

Use $X_l=C_l-d_l$, $S,W,b_l$ of [two halves (1)](halves.md),
with the last three taken at the cut $l+l$. In this section
write $b_l^{*}=2d_l-d_{2l}$ for that centering of $S$, to avoid
confusion with the row masses of [Paper 14](../split-paper/manuscript.md).
Take unit Haar law $U$. The following three suprema are finite
together, for each fixed $1\le p<\infty$.
$$
 \begin{aligned}
 &\sup_l\mathbb E (S-b_l^{*})_+^p,\\
 &\sup_l\mathbb E_U |X_l|^p,\\
 &\sup_{i,l,r}\mathbb E_{Q_i}|R_{i,l}-B_l|^p .                    \tag{1}
 \end{aligned}
$$
Here $l\ge1$, $i,r\ge0$, with the limiting residual also allowed.
For the third test the single choice $i=r=0$ at each $l$ suffices.
At $p=1$ the first test can be replaced by the one-sided **signed**
bound $\mathbb E S\le b_l^*+O(1)$. Negative parts in the last
two tests have exponential tails by [SplitBarrier](../SplitBarrier/barrier.md)
and Paper 14 IV (24). For the first test any fixed selection
of minimum prefixes based only on the first half will do.

### From savings to costs

The second bound implies the first by $S-b_l^*=X+Y-Z+2J$ in
the experiment of [two halves §1](halves.md). Conversely the
first gives the signed mean bound, hence a bounded absolute
first moment of $X_l$ by [dyadic inversion](halves.md) and the
lower tail. To recover the full exponent put
$$
             V=W_++X_-+Y_-,\qquad \max(X,Y)_+\le Z_++V .
$$
Here $X,Y$ are independent copies of $X_l$, $Z$ has law $X_{2l}$
and $\|V\|_p$ is bounded. Let $q_l(s)$ be the decreasing
quantile of $(X_l)_+$, the infimum of $u\ge0$ for which
$\Pr(X_l>u)\le s$. Define $q_V$ in the same way. For
$0<s\le1/4$,
$$
               q_l(s)\le q_{2l}(3s/2)+q_V(s/4).                  \tag{2}
$$
Indeed, above any nonnegative level strictly below $q_l(s)$,
the maximum has tail strictly greater than $2s-s^2\ge7s/4$,
whereas above the right side its tail is at most $7s/4$.
This argument includes atoms.

Let $T_\epsilon=\sup_l\|q_l\|_{L^p(\epsilon,1)}$, finite by
the first moment for $\epsilon>0$. On $[1/4,1]$ use the same
first moment. On $(\epsilon,1/4)$ use (2), change variables
and apply the triangle inequality. Thus
$$
 T_\epsilon\le O(1)+(2/3)^{1/p}T_\epsilon+4^{1/p}\sup_l\|V\|_p.
$$
Let $\epsilon$ decrease to zero. This proves the second bound
at the original order, without an endpoint loss.

### Changing the residual law

[SplitConverse (3)](../SplitConverse/converse.md) gives
$$
 R_{i,l}-B_l\le \log_2 H_i+\log_2 Z_i+2X_l(Y)
$$
where the first two terms have exponential upper tails.
An application of Hölder to the residual $Y$ alone could
require a higher order in (1). Instead write $\rho_j=G_j/b_j$
for the normalized cross terms from Paper 14 II (4), $j\ge1$.
They are constant on cells of depth $j$, supported on units, and
$$
 \rho_j\longrightarrow G/D\text{ in }L^1(m),\qquad
 \|\rho_{j+1}-\rho_j\|_1\ll_A (1+j)^{-A} \quad\text{for every }A ,
$$
with $m$ full Haar. The expectation of any function of the
first $l$ trits under $Y$ uses exactly $\rho_{r+l}$ or $G/D$
since the projection in IV §7 does not affect that integral.

Conditional on any unit prefix of length $j<l$, use one
minimum word, correct its last letter as in two halves §1 and
complete with a cheapest word. Thus under uniform lifting
$$
 X_l\le X_j+X'_{l-j}+4+\beta\ln(l-j+1)                            \tag{3}
$$
where $X'_{l-j}$ has the unit law independently of the prefix.
The logarithmic term can equally be replaced by
$\beta\ln(j+1)$ by the exact difference of the centerings.
Since $C_j\le4j$, for $j\ge1$ we have
$$
 \sup_{\text{unit prefixes of length } j}
   \mathbb E_U[(X_l)_+^p\mid\text{prefix}]
 \ll_p (1+j)^p+\sup_k\mathbb E_U (X_k)_+^p .                      \tag{4}
$$
This includes $j\ge l$ by the deterministic bound. Telescope
$\rho_{r+l}$ starting with $\rho_1$, using (4) at depth $j+1$
against $|\rho_{j+1}-\rho_j|$. The resulting series is uniformly
bounded by taking $A>p+1$. The argument includes the limit,
by $L^1$ convergence at each fixed $l$ where the integrand is
bounded on the units. This proves the third test from the second.

Conversely, at $i=r=0$, the density $Q_0=G_l/b_l$ is uniformly
bounded below on units as in SplitConverse §1. Hence the third
test bounds the positive part of $-\log_2 t_l-B_l$ in $L^p(U)$.
For fixed $q<v<2$ use SplitConverse (4), which bounds
$(2-v)X_l$ above by this log mass difference plus
$\log_2 U_l(v)$. The last term has an exponential upper tail
under $U$ by Paper 14 IV (28). This finishes the equivalence.


## 2. A consequence of just the first moment on a range of depths

Assume only $\sup_l\mathbb E_U(X_l)_+<\infty$ in the rest of
this section. All constants may depend on this bound. There
are constants $c,C>0$ such that
$$
 \Pr_U(X_l>u)\le 2\exp(-cu\exp(-C\sqrt{\ln(T+1)}))
               \qquad(1\le l\le T,\ u\ge0).                     \tag{5}
$$
This depth-dependent estimate is weak for a fixed excess. Its
use is to group together many terms in a sum with moving excess.

**Proof.** Set $t_j=\tau 2^{-j}$ and $N_j=\lfloor\exp(\epsilon j^2)\rfloor$
for integers $j\ge0$, with $0<2\epsilon<(\ln2)/2$. For a sufficiently
small fixed $\tau>0$ we claim
$$
             \sup_{l\le N_j}\mathbb E_U e^{t_j(X_l)_+}\le 2 .
$$
For $j=0$ use the bounded first cost. Given the claim for $j-1$,
use $(e^x-1)^2\le x e^{2x}$ for $x\ge0$ and Cauchy–Schwarz
to obtain
$$
 \mathbb E_U(e^{t_j(X_k)_+}-1)
 \le\sqrt{t_j\mathbb E_U(X_k)_+}\sqrt{\mathbb E_U e^{2t_j(X_k)_+}}
 \ll\sqrt{t_j}\qquad(k\le N_{j-1}).
$$
Partition any $l\le N_j$ into at most $\lceil N_j/N_{j-1}\rceil$
pieces of length at most $N_{j-1}$. Apply (3) conditionally at
each cut, starting with the last piece. The conditional
exponential moment bound for its contribution is uniform in
the earlier prefix. The logarithm of the resulting bound is
at most
$$
             O\big(e^{2\epsilon j}(\sqrt{t_j}+t_j(1+j^2))\big).
$$
This is at most $\ln2$ for all $j$ on decreasing $\tau$,
proving the induction. Take $j=\lceil\sqrt{\ln(T+1)/\epsilon}\rceil$
and use Markov. This proves (5).

**A moving threshold.** Put
$\Psi(M)=1+\ln(1+\ln(1+\ln(1+M)))$. For every fixed $a_0>0$,
$$
      \sum_{s=1}^{M-1} \Pr_U(X_{M-s}\ge a_0 s)
                    \ll_{a_0} \Psi(M).                           \tag{6}
$$
Fix a large integer $T\le M$. Set
$R(T)=\lceil\exp(C_1\sqrt{\ln(T+1)})\rceil$ for $C_1>C$.
For $R(T)\le s<T$, apply (3) at the **same** depth $M-T$
to all $M-s$. The deterministic allowance $4+\beta\ln(T+1)$
is at most $a_0 s/3$ for large $T$. Thus
$$
 \Pr_U(X_{M-s}\ge a_0s)
 \le\Pr_U(X_{M-T}\ge a_0s/3)+\Pr_U(X_{T-s}\ge a_0s/3).
$$
Use $X_0=0$ if $T=M$. The first terms sum to $O(1)$ by the
mean at one depth. For the second terms (5) gives $O(T^{-2})$
per term for large $T$. Start with $T=M$ and replace $T$ by
$R(T)$ until it is bounded. Above a fixed cutoff,
$\ln\ln R(T)\le(3/4)\ln\ln T$, so only $O(\Psi(M))$ groups
are needed. This proves (6).

Bound (6) also holds when the law at each length $l=M-s$
is **any one** of the residual laws in §1, even if its unseen
length varies with $s$. Indeed telescope as for (4), dominating
each partial sum by the same series of absolute differences.
Conditional on a unit prefix of length $j$ charge $O_{a_0}(j+1)$
terms for $l\le j$ or $a_0s\le 2(4j+4)$. On the rest use
$X_l\le4j+4+X'_{l-j}$ from the uncentered concatenation and
$d_l\ge d_{l-j}$. Now apply (6) at $M-j$ with $a_0/2$.
The conditional sum is $O_{a_0}(1+j+\Psi(M))$, which is
summable against the norms of the successive differences.
The row inequality in §1, decreasing $a_0$ by a fixed factor
and summing the exponential errors, therefore yields
$$
 \sum_{s=1}^{M-1}
  Q_{i_s}\{R_{i_s,M-s}-B_{M-s}\ge a_0s\}\ll_{a_0}\Psi(M)          \tag{7}
$$
for arbitrary dates and unseen lengths. Under (1) with $p>1$
the right side is simply $O(1)$ by summing $s^{-p}$.


## 3. Consequences in the notation of Part IV

Assume $\mathbb E S\le b_l^*+O(1)$ on the equal halves of
every length $l$. With $h+r=n$, $L=\log_2(r+2)$, $N=\log_2(n+1)$,
$B_l=\alpha l+\Gamma\log_2(l+1)$ and $m_L=\#\{l\ge1:B_l\le L\}$,
uniformly for $1\le h\le n$,
$$
 \begin{aligned}
 \sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)
    &=\tfrac12\alpha h^2+\Gamma h\log_2(h+1)+O(h),\\
 M_n\mathcal E_{h,r}/D &= \min(h,m_L)+O(\Psi(L)),\\
 J_{h,r}/D &=\sum_{l=1}^h (L-B_l)_+ + O(1+\min(h,L)),\\
 nI(K;X_h)&=\sum_{l=1}^h\min(B_l,N)+O(h).
 \end{aligned}                                                    \tag{8}
$$
In the last line $X_h$ means the observation as in the paper.
For the decision line one can use $\Psi(m_L)$ in place of
$\Psi(L)$, or a constant under (1) at any $p>1$.
In particular $m_L=(L-\Gamma\log_2 L)/\alpha+O(1)$
and the decision error here has remainder $o(\log L)$.
Also
$$
 J_{\infty,r}/D=L^2/(2\alpha)-(\Gamma/\alpha)L\log_2 L+O(L).
$$

**Proof.** The one-sided estimates are Paper 14 IV (25)–(26).
From §1 the absolute mean deviation of each row score from
$B_l$ is bounded. Summing gives the divergence assertion.
For information use IV (23) if $h\le n/2$. Its upper ratio
costs boundedly many bits since $M_n/M_r\ll1$. Thus each
early divergence is at most $\min(B_l,N)+O(1)$ by clipping.
The aggregate late contribution before normalization is
$O(h)$ as in IV §8. If $h>n/2$, use $Q_i/P\le M_n/b_{n-i}$
on early rows to get the upper bound $N+O(1)$ per row.
Replacing $N$ by $\min(B_l,N)$ then costs $O(N^2)=O(h)$
in sum. In either case replacing $b_{r+l}$ by $D$ costs
$O(1)$ on the clipped sum since $\sum j|b_j-D|<\infty$.
Use $n/M_n=1/D+O(1/n)$.

For the other two lines put $p_i=b_{n-i}Q_i$,
$A=\sum_{i<h}p_i$, $B=M_r t_h$. By IV (29),
$$
 \mathbb E_{Q_i}\sqrt{A/p_i}\le
 \sum_{j<h}\sqrt{b_{n-j}/b_{n-i}}\int\sqrt{Q_i Q_j}\,dm\ll1.
$$
Write $Y=\log_2(B/A)=L-R_{i,l}-\log_2(A/p_i)+O(1)$
on row $i=h-l$. Divide the integrands by $A$, average
under these rows and sum with weights $b_{r+l}$. For a lower
bound keep just $l\le\min(h,m_L)$. For entropy use
$\phi(A,B)/A\ge Y$, with mean at least $L-B_l-O(1)$.
For decision use $\min(1,2^Y)\ge1-1_{\{Y<0\}}$.
Set $s=m_L-l$. The case $s=0$ costs at most one row.
Since $L-B_l\ge\alpha s$, at large $s$ the exceptional
probability is bounded by the upper tail of the row deviation
at $\alpha s/3$ plus $O(2^{-\alpha s/6})$ from the square-root
estimate. Apply (7) with $M=m_L$, filling any unused rows
arbitrarily. If $m_L\le1$ the bounded estimate is immediate.
As in IV §9 the change of weights costs $O(1)$ since
$L\sum_{j>r}|b_j-D|\ll1$. This proves (8). Take the fixed-$r$
limit and sum the logarithms as in (26) for the final formula.

The [earlier conditional proof](../SplitConverse/converse.md)
uses exponential tails on both sides. The extra argument here
is needed for the decision line at the first moment. Markov's
inequality at each separate length costs $O(\log L)$, as large
as the correction itself.


## 4. Checks and open steps

The [finite checks](transfer.py) use rational arithmetic and
the recursions in the [Paper 14 supplement](../split-paper/supplement/split_recovery.py).
See [output](transfer.txt). With the deterministic centerings
rounded down, the quantile comparison holds on every piece
through half length six, including possible endpoints (797,160
triples, 65 checks at the ordered breakpoints). The integer
rounding is only for this check of (2). For $l\le9$ the
conditional comparison $C_l-C_j\le C'_{l-j}+4$ in distribution
passes 46,404 prefix and threshold checks. Through total depth
five, projecting the normalized residual and then summing over
the shared word gives the same row as performing those operations
in the opposite order, on 35 rows with 2,193 cells. At orders
one through three, 45 residual moment sums telescope exactly.
These checks do not verify a bound uniform in depth.

Two questions remain even at the level of means.

1. Can one bound the ordinary saving by $b_l^*+O(1)$ in
   expectation? The decisive scale in this question is the
   **additive** excess above $\beta\ln l$.
2. In (6) each successive group is charged to a different
   earlier prefix. Can they all be charged to a summable
   quantity, giving an $O(1)$ decision error remainder from
   the mean alone? This still would leave the exponential
   estimate open.
