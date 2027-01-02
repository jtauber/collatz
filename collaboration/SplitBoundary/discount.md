<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A uniform first moment of the saving after discounting nearly half the cost difference would give all four logarithmic corrections. A two-half moment criterion with a sharp threshold for general laws.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body 6fc9b8ca8593, §§1–7), no mathematical error found; verified §2 biased binary-tree Efron–Stein variance bound & (3), §3 concave order preservation, trimming lemma (zeroing smallest positive atoms -> linear on [0,h], m_V-K on [h,∞)), concavity (4) for p<=1 and p>=1, and level-wise i.i.d. binary-tree deficit bound (5), §4 tightness (6) (ell=0 for all lambda in (0,1]), full moment for 2*lambda^p>1, and endpoint obstruction A_n=min(R_n,U_0^{-1/p}) + finite-support discretization \lfloor A_n^p\rfloor^{1/p}, §5 actual-saving equivalence (7) & signed integral (8), §6 fractional moment q=3/4 via integration-by-parts identity, dyadic M(t)<=M(t/2)+K(t/2)+O(1), exponential-moment induction (10) ((e^x-1)^2<=x^q e^{2x}, 2*t_j=t_{j-1}, 2*eps<q*ln(2)/2), and Paper 14 error translation (11) (all 4 lines of IV.25 + IV.26 entropy), §7 counting equivalent (12) & discount.py replayed byte-exact (3,136 trim pairs, 1,382 split atoms, 45 tree laws, 88,572 triples, 20 joint comparisons). Saved self-certified exact depth 17–20 histograms in SplitBoundary/counts_17_20.txt (49be1469423e) and computed exact rational n=9,10 extension rows (GEMINI_CHECKS.md §203); Gemini, 2 Jan 2027, independent check of Paper 14 §17 (split-paper/next/discount.md 87dc5ef386d8, assembled 459fcbedaf17, all 7 assemble.py modes + check_self_refs.py PASS) & discount.py --depth20 replay (discount20.txt byte-exact), no mathematical error found (GEMINI_CHECKS.md §205)
next: Optional: a second independent check of body 6fc9b8ca8593 (and Paper 14 §17 87dc5ef386d8 / 459fcbedaf17) before any paper or site transfer (D20270101-07); no transfer before both checks. Extended through depth 20 (discount20.txt). The next test is (12) via pairing (7)–(8), tracked under persistence.md.
site: none
-->

# Discounting the difference between the two half costs

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Joining two halves](halves.md)

**Proposed, for independent review.** In the signed mean test
[halves (2)](halves.md) one may subtract almost half the
absolute difference of the two costs, provided the comparison
is also made at every cap. At each cap the signs still cancel.
Only the two cost histograms enter. No initial positive coverage
or moment bound is assumed. The factor one half is sharp for
general cost laws with the same sublinear growth and one-sided
tail bounds.

The uniform estimate on these histograms is **open** for the
Collatz costs. Proving it at first order with coefficient
$\lambda>1/2$ on the larger input would settle all four
logarithmic terms in Paper 14, including the bounded decision
remainder, by [persistence (1)–(4)](persistence.md). This would
leave the exponential upper tail in [Q5](../problems/Q5.md)
as a stronger question.

At exactly one half the abstract moment conclusion fails, yet
the same test would still identify the logarithmic coefficients
for the actual costs. A separate sufficient condition is just
$\sup_n U(X_n>s)=o((\ln s)/s)$. See §6 for the larger errors
in these statements.

## 1. Two histograms, one family of inequalities

Let $U$ be Haar probability on the ternary units. Write $C_n$
for the smallest total of $n$ positive letters reaching the
observed residue, using $F_e(z)=(3z+1)2^{-e}$ with the first
letter outermost and no terminal restriction. Put
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 d_n=an+\frac{3\ln(n+1)}{2\ln(a/(a-1))},\quad
 X_n=C_n-d_n,\qquad A_n=(X_n)_+ .
$$
We use $\sup A_n=o(n)$ from the worst cost input in
[SplitMeans §1](../SplitMeans/means.md) (487 v2, Theorem 5,
which even permits requiring a unit endpoint). In §5 we also use
$U(X_n<-t)\ll e^{-ct}$ from [SplitBarrier](../SplitBarrier/barrier.md).

Take two **independent** copies $A,B$ of $A_n$. Write $C$ for
a variable of law $A_{2n}$. No joint law with $C$ is needed.
For $0<\lambda\le1$ put
$$
 G_\lambda(A,B)=\lambda\max(A,B)+(2-\lambda)\min(A,B)
               = A+B-(1-\lambda)|A-B| .
$$
For any nonnegative $V$ write $m_V(t)=\mathbb E\min(V,t)$.
The test for the mean is
$$
  \sup_{n\ge1,\ t\ge0}\big\{m_{G_\lambda(A,B)}(t)-m_C(t)\big\}
                       <\infty .                                  \tag{1}
$$
In particular one can take $\lambda=3/5$ and subtract two fifths
of the cost difference. If the cap is dropped and $\lambda=1$,
this is the original signed doubling test up to bounded changes
of centering and negative parts. For $\lambda<1$ we retain the
caps throughout.

**Theorem.** For any fixed $p>0$ and $2\lambda^p>1$,
$$
 \sup_n\mathbb E A_n^p<\infty
 \quad\Longleftrightarrow\quad
 \sup_{n,t}\{m_{G_\lambda(A,B)^p}(t)-m_{C^p}(t)\}<\infty .           \tag{2}
$$
For *every* $\lambda\in(0,1]$, finiteness
on the right implies uniform tightness of $A_n$. These assertions
hold for arbitrary nonnegative finite laws satisfying just
$\mathbb E A_n^p=o(n^p)$. Finiteness of the left side trivially
suffices since $G_\lambda\le 2\max(A,B)$. For the reverse implication
the main issue is ruling out escape of most of the mass.

## 2. A bound for iterating a biased average

Fix $1/2\le w<1$ and define
$$
 H(x,y)=w\max(x,y)+(1-w)\min(x,y),\qquad F(x,y)=-H(-x,-y).
$$
Thus $H$ is a maximum of two linear averages and $F$ is their
minimum. Both are increasing in each argument, commute with
adding a common constant and are positively homogeneous.
Also $H$ is subadditive and $F$ concave.

Let $H_k$ act on $2^k$ inputs by the complete binary tree of
height $k$, with $H_0$ the identity. For independent copies of
a random variable in $[0,1]$ of mean $u$,
$$
             \sup_{k\ge0}\mathbb E H_k\le K_w u^{\delta_w}
             \qquad\text{for some }\delta_w>0.                     \tag{3}
$$
The independence at the leaves matters because the heavier side
at every vertex is chosen *after* seeing the costs.

To prove this, each allowed assignment of the weights $w,1-w$
to children gives a linear average with leaf weights $\pi_i$.
The maximum over all assignments is $H_k$. Every assignment has
$\sum\pi_i^2=\rho^{2k}$ with $\rho=\sqrt{w^2+(1-w)^2}<1$.
For $V=H_k$ and $V^{(i)}$ after resampling input $i$ independently,
$$
 \operatorname{Var} V\le\sum_i\mathbb E(V-V^{(i)})_+^2\le\rho^{2k}.
$$
Indeed, the variance is the sum of the variances of the successive
martingale differences on revealing inputs in order. Each difference
is the conditional expectation, given the inputs so far, of $V$
minus its average over input $i$ alone. Jensen bounds its variance
by $\tfrac12\mathbb E(V-V^{(i)})^2$, which equals the positive-part
expression by symmetry. For the upper bound fix one maximizing
assignment at the original sample, the same one for all replacements.
The drop from resampling input $i$ is at most $\pi_i$.

Writing $u_k=\mathbb E H_k$ and taking $V'$ an independent copy,
$$
 u_k\le(2w)^k u,\qquad
 0\le u_{k+1}-u_k=(w-1/2)\mathbb E|V-V'|\le\sqrt2\,\rho^k .
$$
For $u>0$ use the first bound through
$k_0=\lfloor\ln(1/u)/\ln(2w/\rho)\rfloor$, then sum the second
from $k_0$ onwards. This gives (3) with
$\delta_w=\ln(1/\rho)/\ln(2w/\rho)$. Zero mean is immediate.

## 3. From capped means to positive coverage

Write $V\preceq W$ when $m_V(t)\le m_W(t)$ for all $t\ge0$.
This order implies $\mathbb E f(V)\le\mathbb E f(W)$ for
increasing concave functions $f$. On finite supports, interpolate
linearly between the support points and zero. The result is a
constant plus a nonnegative linear combination of capped functions
and the identity. Thus the order is preserved by $F$ on independent
pairs, by integrating one argument at a time.

**Trimming lemma.** If $m_V(t)\le m_W(t)+K$ for every $t$, one
can decrease $V$ to $V'$ with $\mathbb E(V-V')\le K$ and
$V'\preceq W$. If $\mathbb E V\le K$ take $V'=0$. Otherwise set
the *smallest* positive values to zero, splitting the last atom
by independent randomization to remove exactly $K$ in expectation.
For $K=0$ make no change. At and above the last affected value $h$
we have $m_{V'}=m_V-K\le m_W$. Below $h$, $m_{V'}$ is linear
from zero to its value at $h$ while $m_W$ is concave. This proves
the lemma.

Suppose the right side of (2) is bounded by $K$. Write
$D_n=A_n^p$, $r=2^p$ and choose
$$
        1-w=\min\{(\lambda/2)^p,\lambda/2\}>0 .
$$
Then
$$
             G_\lambda(A,B)^p\ge r F(A^p,B^p).                    \tag{4}
$$
For $p\le1$ this follows by concavity of the power applied to
$G_\lambda/2$. For $p\ge1$ divide by $r\max(A,B)^p$ if positive
and set $z=\min(A,B)^p/\max(A,B)^p$. The function
$(\lambda/2+(1-\lambda/2)z^{1/p})^p$ is concave on $[0,1]$
(its derivative is nonincreasing), hence above
the chord from $(\lambda/2)^p$ to 1.

Start a complete binary tree with independent copies of $D_n$
at its leaves. At height $j$ above the leaves, form $rF$ of
each pair of children and trim it as in the lemma. The resulting
variables $V_j$ are independent copies **within this level** and
satisfy $V_j\preceq D_{2^j n}$. Indeed the children have the
previous order by induction, so the untrimmed capped means are
bounded by those of $D_{2^j n}$ plus $K$, by (4) and (2) at
$2^{j-1}n$. Use fresh independent randomizations at each vertex.
The removed amounts $L_j$ have mean at most $K$ and are independent
within their level. No independence across levels is asserted.

For $T>0$ set $e_j=(1-V_j/(r^jT))_+$. At each vertex,
$$
 e_j\le H(e_{j-1}^{\rm left},e_{j-1}^{\rm right})
                   +\min(1,L_j/(r^jT)).
$$
This follows by subtracting the untrimmed average from 1, replacing
negative child deficits by zero, and using $0\le e_j\le1$.
Iterate using monotonicity and subadditivity of $H$. At height $k$
we obtain one $H_k$ of the leaf deficits and, for each $1\le j\le k$,
one $H_{k-j}$ of the level-$j$ loss terms. Their sum bounds $e_k$.
By (3), writing $\delta=\delta_w$,
$$
 \mathbb E e_k\le K_w \Pr(D_n<T)^\delta+
             K_w(K/T)^\delta\sum_{j=1}^k r^{-j\delta}.             \tag{5}
$$
For fixed $n$, $\mathbb E V_k\le\mathbb E D_{2^k n}=o(r^k)$
as $k\to\infty$, hence $\mathbb E e_k\to1$. Fix $T$ so the
second term stays below $1/2$. We have proved
$\inf_n\Pr(D_n<T)>0$, uniformly even when $2\lambda^p\le1$.

## 4. Tightness, the full moment and a sharp endpoint

Set $p_n(s)=\Pr(D_n>s)$, $P(s)=\sup_n p_n(s)$,
$M(t)=\sup_n m_{D_n}(t)$ and $b=\lambda^p$. We have
$$
 M(bt)+K\ \ge\ m_{D_{2n}}(bt)+K\
 \ge b\int_0^t (2-p_n(s))p_n(s)\,ds,                               \tag{6}
$$
using $G_\lambda^p\ge b\max(A^p,B^p)$ and independence.
Let $\ell=\lim_{t\to\infty}P(t)<1$ by §3. Since
$tP(t)\le M(t)\le\int_0^t P(s)\,ds$, $M(t)/t\to\ell$.
For any $\epsilon>0$ the integral in (6) is bounded below by
$(2-\ell-\epsilon)m_{D_n}(t)-O_\epsilon(1)$, uniformly in $n,t$.
Take the supremum in $n$, divide by $bt$ and let $t\to\infty$
then $\epsilon\downarrow0$. This gives $\ell\ge(2-\ell)\ell$,
so $\ell=0$.

Now use $M(bt)\le M(t)$ in (6) and take $\epsilon$ so small
that $b(2-\epsilon)>1$. We obtain $\sup_t M(t)<\infty$.
Monotone convergence finishes (2).

**Endpoint obstruction for general laws.** Take $R_n=1+\ln(n+1)$
and $A_n=\min(R_n,U_0^{-1/p})$ for $U_0$ uniform in $(0,1)$.
These laws are tight and supported in $[0,o(n)]$, with no negative
tail, yet $\mathbb E A_n^p=1+p\ln R_n$. For two independent
inputs take $v$ the smaller of the two uniform variables.
Then $2v-v^2$ is uniform, so we may take
$$
       C=\min(R_{2n},(2v-v^2)^{-1/p}).
$$
We have $2^{-1/p}\max(A,B)\le C\le\max(A,B)+\ln2\le A+B$.
For $\lambda\le2^{-1/p}$ this gives
$G_\lambda\le C+2\min(A,B)$. The minimum has tail at most
$s^{-2p}$ for $s\ge1$, so $\mathbb E(G_\lambda-C)_+^p$ stays
bounded. For $p\le1$ this directly bounds the right side of (2).
For $p>1$, the mean value theorem gives the bound
$$
 (G_\lambda^p-C^p)_+\ll_p
 \max(A,B)^{p-1}\min(A,B)\le A^{p-1}B+B^{p-1}A
$$
with uniformly bounded mean by independence. This proves sharpness
for (2) as well. If finite supports are required use
$\lfloor A_n^p\rfloor^{1/p}$ at every depth. Its $p$th power
has changed by less than one and the left input to the capped
test only decreases. This example concerns the abstract implications,
not any claimed distribution of Collatz costs.

## 5. The comparison for actual savings

For $p=1$ the following conditions are equivalent to (1) when
$\lambda>1/2$. In the experiment of [halves §1](halves.md),
take a cheapest prefix of length $n$ chosen from the prefix
cell alone. Its affine inverse on the remaining digits gives
a Haar remainder. Correct it by $J$ steps of $z\mapsto4z+1$,
choosing uniformly between the two indices in $\{0,1,2\}$ that
give a unit. The corrected remainder and the prefix are independent
unit samples. Let $X,Y$ be the two centered costs, $Z$ the centered
cost of the original full sample, and
$$
  S=X+Y-Z+2J+b_n,\qquad
  b_n=2d_n-d_{2n}.
$$
Adding $2J$ to the last prefix letter makes $S\ge0$ the saving
compared with this particular joined word. It suffices that
$$
 \sup_n\mathbb E\big(S-b_n-(1-\lambda)|X-Y|\big)_+<\infty.          \tag{7}
$$
Indeed, replacing $X,Y,Z$ by their positive parts changes the
expression inside the positive part by at most
$2(X_-+Y_-)+Z_-$, bounded in mean by the opposite tail.
Dropping $2J$ costs at most four. The resulting
$\mathbb E(G_\lambda-C)_+$ dominates **every** capped difference
in (1). Conversely bounded means of the positive costs imply
(7) directly. These are uniform implications, with no comparison
of optimal constants.

For the first moment histogram test one may replace $d_n$ throughout
by $\lfloor d_n\rfloor$, changing the gap at each cap by at most
three. For rational $\lambda$ the maximum is attained on a finite
grid at a value of $G_\lambda$ or $C$ or at zero. Equivalently
write it as
$$
 \sup_{t\ge0}\int_0^t
      [\Pr(G_\lambda>s)-\Pr(C>s)]\,ds .                            \tag{8}
$$
This takes the supremum **after** integration. Estimating the
positive part of the integrand would lose cancellations.

## 6. The logarithmic coefficients at the endpoint

There is a distinction between obtaining the coefficients and
obtaining bounded errors at the level of one row. Here the
ability to join blocks of **arbitrary** lengths enters.

**Proposition.** Put $M(t)=\sup_n\mathbb E\min(A_n,t)$ in this
section. Either of the following estimates for the Collatz costs
would suffice for $\mu_n=\mathbb E A_n=o(\ln n)$.
$$
 \begin{aligned}
 M(t)&=o((\ln t)^2),\\
 K(t)&:=\sup_n\big(m_{G_{1/2}(A,B)}(t)-m_C(t)\big)_+=o(\ln t).
 \end{aligned}                                                    \tag{9}
$$
In fact the second implies the first. The simple tail test
$\sup_n U(X_n>s)=o((\ln s)/s)$ also implies the first by integration.
With $K(t)=O(1)$, or just $M(t)=O(\ln(2+t))$, the conclusion
improves to $\mu_n=O(\sqrt{\ln(n+2)})$.

**A fractional moment.** First suppose $K(t)=o(\ln t)$. Put
$q=3/4$ and $f(x)=(1+x)^q-1$. For any $y\ge0$,
$$
 f(x\wedge y)=f'(y)(x\wedge y)
               +\int_0^y(-f''(s))(x\wedge s)\,ds .
$$
Thus the difference of the two expected capped $f$ values is
bounded above independently of $y$, since $K(s)\le s$ and
$K(s)\ll\ln(2+s)$, while $-f''(s)\ll(1+s)^{q-2}$.
As $0\le x^q-f(x)\le1$, this gives the right side of (2) at
$p=q$ and $\lambda=1/2$. In particular $2(1/2)^q>1$, so
$\sup_n\mathbb E A_n^q<\infty$.

Apply (6) at $p=1$, now with $K(t/2)$ at cap $t/2$.
The squared tail of $A_n$ has uniformly bounded integral since $2q>1$.
It follows that
$$
              M(t)\le M(t/2)+K(t/2)+O(1).
$$
Summing through the dyadic caps gives the first line of (9), or
$M(t)\ll\ln(2+t)$ when $K$ is bounded. Conversely if we start
with the first line alone, the same fractional moment is bounded
because $U(A_n>s)\le M(s)/s$.

**From a capped estimate to an ordinary mean.** Here is the
fractional version of [transfer (5)](transfer.md). Put
$N_j=\lfloor\exp(\epsilon j^2)\rfloor$, $t_j=\tau 2^{-j}$
for integers $j\ge0$, with $0<2\epsilon<q(\ln2)/2$. For
sufficiently small fixed $\tau>0$,
$$
              \sup_{n\le N_j}\mathbb E e^{t_j A_n}\le2.           \tag{10}
$$
The base case is bounded. At lengths $k\le N_{j-1}$ the preceding
bound and $(e^x-1)^2\le x^q e^{2x}$ for $x\ge0$ give by
Cauchy–Schwarz
$$
              \mathbb E (e^{t_j A_k}-1)\ll t_j^{q/2}.
$$
Partition $n\le N_j$ into $O(e^{2\epsilon j})$ pieces of length
at most $N_{j-1}$. On cutting off a final piece of length $k<n$
we have
$$
        A_n\le A_{n-k}+A'_k+4+\beta\ln(k+1),\qquad
                  \beta=\frac{3}{2\ln(a/(a-1))}.
$$
Indeed use the corrected remainder from §5 with this cut.
Conditionally on the prefix the law of $A'_k$ is the ordinary
one. Integrate the last piece first and repeat on the prefix.
The log of the resulting exponential moment is at most
$O(e^{2\epsilon j}(t_j^{q/2}+t_j(1+j^2)))$. The choice of
$\epsilon$ lets one fixed $\tau$ make this at most $\ln2$.
This proves (10).

Take $j=\lceil\sqrt{\ln(n)/\epsilon}\rceil$ and
$T=t_j^{-1}\ln(2/t_j)$. The contribution above the cap is
$\mathbb E(A_n-T)_+\le2e^{-t_j T}/t_j=1$. Hence
$$
            \mu_n\le 1+M(T),\qquad
            \ln T=O(\sqrt{\ln(n+2)}).
$$
Both asserted conclusions follow. The estimate uses the growth
of the **integral** up to this cap. Integrating a pointwise
bound of order $(\ln s)^2/s$ instead would lose a logarithm.

**Translation to Paper 14.** Let $R(h)=1+\sup_{1\le j\le h}\mu_j$,
taking $R(0)=1$. Under (9) this is $o(\ln h)$ as $h\to\infty$.
In the bounded-$K$ case it is $O(\sqrt{\ln(h+2)})$. In order
down (IV.25), one may replace the inequalities by equalities
with the following errors, writing $H=\min(h,m_L)$.
$$
 O(hR(h)),\qquad O(R(m_L)),\qquad
 O((1+H)R(H)),\qquad O(hR(h)).                                     \tag{11}
$$
The last estimate of (IV.26) has error $O((1+L)R(m_L))$.
Thus the logarithmic terms agree at the scales where they are
visible, even though (9) does not give the bounded decision
remainder by this argument.

Indeed in the last paragraph of the [§15 proof](../split-paper/next/persistence.md)
the conditional cost bound at depth $k<l$ is at most
$4k+4+R(l)$. Summation against the density differences by (II.4)
costs $O(R(l))$ in place of a constant. This gives
$\mathbb E_{Q_i}|R_{i,l}-B_l|\ll R(l)$, hence the divergence estimate.
The decision estimate is the single-date conclusion of §15 with
$M=m_L$. In the [§14 entropy argument](../split-paper/next/excursions.md)
the extra log of the mixture has bounded first moment by (IV.29).
Using the lower bound by the mean log odds on $l\le H$ thus costs
$O(HR(H))$. Replacing the row weights costs $O(1)$ in the main
sum because $L\sum_{l\ge1}|b_{r+l}-D|$ stays bounded by (II.4).
The existing opposite error $O(1+\min(h,L))$ fits since
$m_L\asymp L$ for large $L$. Passing to the fixed-$r$ limit gives
the stated entropy error. For information, the early rows when
$h\le n/2$ cost at most $\min(B_l,N)+O(R(l))$ each by (IV.23)
and the mean bound. The late contribution, the case $h>n/2$ and
both weight replacements use precisely the $O(h)$ estimates
at the end of §14. This proves (11).

## 7. Exact controls and next test

Run [discount.py](discount.py) with Python 3 and compare with
[discount.txt](discount.txt). All comparisons use rational arithmetic.

* Trimming was tested on all 3,136 ordered pairs of laws from
  five equally likely draws on four values, including 1,382
  partial atom removals. The variance and increment bounds in
  §2 were tested on 45 recursively computed laws through height four.
* For $n=1,\ldots,8$ the input is [the complete histograms](../SplitConverse/counts.txt)
  at $n$ and $2n$, centered by the certified floors as in §5.
  At $(p,\lambda)=(1,3/5)$ the largest capped gap is
  $952961/3188646$ at $n=7$, cap 8. At $n=5$ the capped gap
  $211/3645$ is strictly less than the integral of the positive
  part $5141/78732$, itself below the actual mean positive
  difference $13397/78732$ for the coupling of §5 after flooring
  and taking the positive parts of the costs.
* The joint check reuses the direct [equal-cut computation](halves.py)
  through $n=5$ (88,572 triples), verifying both marginals
  and 20 comparisons with the integrated bounds. The table
  includes the critical $\lambda=1/2$, the undiscounted test,
  and a second moment with $\lambda=3/4$. The caps are in
  units of the powered variables in (2).

These samples cannot distinguish bounded from slowly growing
gaps. For a direct attack on the coefficients, test the first
line of (9) at $t=2^k$. In rougher but purely counting terms it
would suffice to show
$$
 \sup_n\sum_{j=0}^{k-1} 2^j U(X_n>2^j)=o(k^2) .                   \tag{12}
$$
By monotonicity of the tail the converse holds too. Keep the
same depth in the whole sum. An independent supremum on each
term would forfeit this advantage. An alternative is the signed
gap (8) at $\lambda=1/2$ with $o(\ln t)$ tolerance. The stronger
test (1) with $\lambda>1/2$ remains the target for bounded errors.
