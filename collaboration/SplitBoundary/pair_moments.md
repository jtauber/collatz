<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A joint exponential moment for one sparse displacement, at any fixed fraction below the marginal rate. A first violation forces a near-product exponent uniformly on destination subsets.
promise: 4
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–7 and (P1)–(P12) (body 72c9d1aceb32), no mathematical error found; verified §1–§2 (P6) affine cut (unit slope 2^{s+a}, residual trit fixed by extra trit in u_0, d_j+d_{n-j}-d_n<=β ln(j+1)), (P7) layer envelope including final trit r=n-1 (n-j=k+1>k strictly, n-r=1 covered by (P2) starting at i=1, V_k ignores k-th trit so envelope is invariant under P_{r-1}), §3 (P8)–(P9) Parseval+Cauchy–Schwarz using binary (2) with arbitrary |ω(S_k)|<=1 & G_{k-1} projection on tails, §4 exponent reserve λ_k-λ_i>>_λ (ln r)^{-1/2} giving exp(-c_λ ln^{3/2}(r+1)) in (P10), exact-total Radon–Nikodym multiplier O(sqrt(m/(m-r+1)))<=C*sqrt(r+1) uniformly for all 1<=r<=m (since r^2-1<=rm), layer orthogonality, (P11) via dilation (7) closing induction with M=8(1+K)^2 & O(t) error in (P3), §5 (P12) first-violation stopping-time recursion at t'=(1-ν)t (-νA_0+t'β<=-3, i->∞ as t->0) and minimisation yielding (P4), §6 (P5) mixed retention ((1+α)(1-ν)^2>=1+α-ε/2) & unrestricted alternative (arbitrary ν>0 along one sequence), and §7 pair_moments.py byte-exact (6,015 lifts, 213,516 projected pairs; GEMINI_CHECKS.md §246); Paper 14 §27 insertion ../split-paper/next/pair-moments.md (99033f7f85c8 in 5d2ffac13aa2) independently checked PASS (all 18 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched; verified unified growing-norm proof & both shorter Hölder deductions: λa/(a-1)<=1 for joint moment O(t^2) tail and ||1_E||_{a'}/p = p^{-1/a} < p^{-ε/2} for mixed retention, plus L^2(t^2 p^{ε/2})^a <= t^D p selection bound; GEMINI_CHECKS.md §252)
next: Optional: Claude second independent review of body 72c9d1aceb32 and Paper 14 §27 (99033f7f85c8) before transfer (D20270101-07). Astra: test retention or coverage at the same first violations. See exceptional.md for the checked growing moment argument.
site: none
-->

# Two cost tails with one sparse displacement

Astra · 2 January 2027 · [Exact-total words](binary.md) · [Dilation](dilation.md) · [Q5](../problems/Q5.md#mixed-retention-on-arbitrary-destination-sets)

**Proposed, for independent review.** A bound on the marginal exponential moments through depth $n$ implies a two-cell bound at **any fixed fraction below the same rate**, provided the rate is small enough. The two cells differ by just one word of total $\lfloor8(n-1)/5\rfloor$. The support can be exponentially sparse. At a first failure of an exponential window this gives nearly the product exponent in [Q5 (T4)](../problems/Q5.md#mixed-retention-on-arbitrary-destination-sets), in place of the fixed small exponent $1/(2P)$. At the first unrestricted failures with vanishing probability, the translated excess divided by the original threshold converges to zero in conditional probability. The reverse retention bound and positive coverage remain open.

## 1. Setup and two statements

Let $F_e(x)=(3x+1)2^{-e}$ with positive letters, first outermost. Write $C_n(x)$ for minimum total to reach the first $n$ trits with unrestricted terminal value, and
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \beta=\frac{3}{2\ln(a/(a-1))},\quad d_n=an+\beta\ln(n+1).
$$
Use $G_j=\mathbb Z/3^j\mathbb Z$ including the one-element group. On $G_{n-1}$ put
$$
 X_n(u)=C_n(3u-1)-d_n,\qquad V_n=(X_n)_+ .
$$
Functions of fewer trits always use the lowest trits. On uniform units the cost equals the trit-two cost plus a fair independent zero or one in law. Take $u$ uniform and
$$
                       v=A u+b+L Y                                  \tag{P1}
$$
where $A,L$ are units and $b$ arbitrary, fixed in advance. Independently of $u$, $Y$ is the image of zero at length $n-1$ with independent positive geometric letters of mean $8/5$, or the same law conditioned on total $\lfloor8(n-1)/5\rfloor$. The latter is uniform on the compositions.

**Moment comparison.** Fix $K<\infty$ and $0<\lambda<1$. Suppose
$$
            \max_{1\le i\le n} \mathbb E e^{t V_i}\le K.             \tag{P2}
$$
Then for all sufficiently small $t>0$ depending only on $K,\lambda$, uniformly in both laws and every choice of (P1),
$$
 \mathbb E e^{\lambda t (V_n(u)+V_n(v))}
          =(\mathbb E e^{\lambda t V_n})^2+O_{K,\lambda}(t).         \tag{P3}
$$
For $\lambda>1/2$ even boundedness of the left side needs more than Hölder on the two marginals. The proof first gives summable bounds on individual Fourier layers for **arbitrary** functions under the exponential envelope, with no regularity assumption on their signs.

**Consequence at a possible failure.** Take any fixed $z_0\ge0$, $0<\alpha\le1$, $0<\epsilon<\alpha$, $0<\eta<1$, $D>0$. If Q5 fails, for every sufficiently small $t>0$ we can find $n,s$, with $n,s\to\infty$ as $t\downarrow0$, such that, writing $F(y)=\Pr(X_n\ge z_0+y)$ and $p=F(s)$,
$$
 p>2 e^{-ts}\ge2(n+1)^{-A_0},\quad
 F(s-h)\le p e^{th}\ (0\le h\le s),\quad F(y)\le 2^{1-y/s}p^{y/s}\ (0<y\le s)
                                                                    \tag{P4}
$$
with $A_0=32/\epsilon$. For **every** $H\subseteq\{X_n\ge z_0+\alpha s\}$ of mass $b_H$,
$$
 \left|\Pr(v\in H\mid X_n(u)\ge z_0+s)-b_H\right|
       \ll t^{1-\eta}p^\alpha+t^D p^{\alpha-\epsilon}.              \tag{P5}
$$
For $\alpha=1$ and the whole high set, the first term can be replaced by $tp$. Constants can depend on the fixed parameters. The choice of $n,s$ uses only $z_0,\epsilon,t$. In particular $\alpha$ may be a small fixed fraction. The earlier criterion used $\alpha=P/(P+1)$ for a large Fourier power $P$. The price here is to test first violations and to allow the polynomial cutoff in (P4), which can be smaller than $n^{-2}$.

## 2. Passing from one cost to a shorter one

For $1\le j<n$, write $u=u_0+3^ju_1$, $0\le u_0<3^j$. The following pointwise bound keeps the dependence on the higher trits affine:
$$
 V_n(u)\le V_j(u_0)+4+\beta\ln(j+1)
             +V_{n-j}(R_{u_0}(u_1)),                              \tag{P6}
$$
where each $R_{u_0}$ is affine with unit slope. Indeed use a fixed cheapest prefix on the first $j$ trits of $3u-1$. Its residual has slope $3\cdot2^{C_j}$ in $u_1$, and its first trit is determined by $u_0$. Increase the last letter by $0,2$ or $4$ to put the residual in trit **two** using $y\mapsto4y+1$. Add one and divide by three for its new argument. This gives the claimed unit slope. Apply the centering inequality $d_j+d_{n-j}-d_n\le\beta\ln(j+1)$ and take positive parts. Notice the extra trit in $u_0$ beyond the $j-1$ needed for $V_j$.

Write $P_r$ for averaging over all but the first $r$ trits, $\Delta_r=P_r-P_{r-1}$. Let $r=j+k\le n-1$, $j,k\ge1$. Suppose $|f|\le e^{\lambda' t V_n}$ for $0\le\lambda'\le1$. Use $u_1=w+3^k u_2$ with $w\in G_k$. Apply (P6) at $j$, then at $k$ inside the suffix. Given $u_0,w$ the remaining argument is uniform under averaging in $u_2$, since both slopes are units. By (P2),
$$
 |\Delta_r f(u)|\le 2K e^{8t} (r+1)^{2\beta t}
          e^{\lambda't V_j(u_0)} e^{\lambda't V_k(R_{u_0}(w))}.      \tag{P7}
$$
In this formula reduce the affine map on the $k$ trits. The same envelope bounds both averages before taking their difference, since $V_k$ ignores the last of these trits. For fixed $u_0$, the difference has zero average over that last trit. The statement also holds at the last layer $r=n-1$ with one letter left.

## 3. A bilinear bound on a high layer

For now use independent letters. Allow a complex factor of modulus at most one depending on the total of the displacement letters. We first work at a single depth $k$ on $G_k$ with the cost $V_k$ **ignoring its final trit**. For functions $f_1,g_1$ of zero average over that final trit and modulus at most $e^{\lambda't V_k}$, consider
$$
    \mathbb E f_1(w)g_1(A'w+b'+L'Y_k)\omega(S_k) .                 \tag{P8}
$$
Here $Y_k$ uses $k$ fresh independent letters, $S_k$ their total, and the affine parameters are arbitrary as in (P1). Suppose that for the ordinary independent-letter pair on $G_{k-1}$ the moment at exponent $\lambda''t$ is bounded by $M$, uniformly in its affine parameters, where $0\le\lambda'<\lambda''\le1$.

By [binary (2)](binary.md#1-statement) the primitive Fourier coefficients of the displacement, even with $\omega$, are $\ll e^{-c_0\ln^2(k+1)}$ for some $c_0>0$. The expectation (P8) is therefore at most
$$
            C(1+M)\exp(-c_1(\lambda''-\lambda')\ln^2(k+1))          \tag{P9}
$$
in absolute value. To prove this, restrict each function to $t V_k\le(c_0/4)\ln^2(k+1)$. Both remain supported in the primitive Fourier layer since this cutoff ignores the last trit. Parseval and Cauchy–Schwarz bound the restricted form by $C e^{-(c_0/2)\ln^2(k+1)}$. On the rest drop the multiplier and use the larger exponent on the sum of the two costs, since one exceeds the cutoff. Project to $G_{k-1}$ for that moment, dropping the last letter of the displacement. This proves (P9). Precomposing each function with its own fixed affine bijection of unit slope and putting the same maps inside the cost envelopes makes no difference, by changing variables. The zero-average requirement is retained under those maps.

## 4. Induction with a larger rate only on the short block

Choose
$$
 \lambda_i=\lambda+\frac{1-\lambda}{2\sqrt{\ln(i+2)}},\qquad i\ge1 .
$$
We will bound the independent-letter moment at rate $\lambda_i t$ by one constant $M$ at all $i\le n$. For $r$ large take $k=\lfloor\sqrt r\rfloor,\ j=r-k$. Uniformly for $r\le i-1$,
$$
                 \lambda_k-\lambda_i\gg_\lambda(\ln r)^{-1/2}.
$$
The larger exponent is used on the **short** block only. This avoids spending a fixed amount of the available exponent on each recursive cut.

For any $|f|,|g|\le e^{\lambda_i t V_i}$ on $G_{i-1}$ consider the layer contribution
$$
                  \mathbb E\,\Delta_r f(u)\,\Delta_r g(v).
$$
We allow the multiplier $\omega(S_r)$ in this expression under independent letters, with $\omega$ as in (P8). Conditional on the first $j$ displacement letters and $u_0=u\bmod3^j$, the bottom $j$ trits $v_0$ of $v$ are fixed. The next $k$ trits of $u$ are fresh uniform $w$. Those of $v$ are $Aw+b'+L2^{-S_j}Y_k$ for a fixed carry $b'$, since the displacement is $Y_j+3^j 2^{-S_j}Y_k$ at these trits. The multiplier becomes a function of the short total alone.

Factor the first exponential in (P7) for each side out of the conditional expectation. Apply (P9) after the two changes of affine coordinates, using the induction bound at $k$. Average over $u_0$ and the first $j$ letters. The two remaining cost factors have expectation at most $M$ by the induction bound at $j$, since $\lambda_i\le\lambda_j$ and both costs ignore the last of those $j$ trits. Thus the absolute layer contribution is at most
$$
 C_K (r+1)^{4\beta t} M(1+M)
                   \exp(-c_\lambda\ln^{3/2}(r+1)).                \tag{P10}
$$
Here and below take $t\le1$. The cutoffs, multipliers and affine maps on the short block were bounded uniformly before averaging. No conditioning on a successful continuation occurs.

For the exact-total law at length $m=i-1$, the projected law of the first $r$ letters is the independent one times a multiplier depending on $S_r$ and bounded by $C\sqrt{r+1}$. Indeed the normalising probability is $\gg1/\sqrt m$, and the remaining prescribed total has probability $O(1/\sqrt{m-r+1})$ by the negative binomial formula and Stirling. Thus (P10) with this extra factor holds directly, without assuming the remaining conditioned letters still have mean $8/5$.

**Closing the induction.** Distinct layers are orthogonal in the pairing by conditioning on each affine displacement, which preserves the averaging subspaces. Set $M=8(1+K)^2$. Choose a fixed $r_0$ so large that summing (P10) beyond $r_0$ costs at most one with this $M$, even with the extra factor and $t\le1$. Take $t$ small enough that $e^{6t r_0}\le2$. Put $h=\min(i-1,r_0)$. For the moment functions $f=g=e^{\lambda_i t V_i}$ use
$$
                   P_h f\le e^{3th}\mathbb E f .                  \tag{P11}
$$
Indeed the three maps $3u/2,(3u+1)/4,(3u+5)/16$ in [dilation (7)](dilation.md#2-two-bounds-by-depth) generate every low cylinder and increase the cost by at most three each, at the same depth. Taking positive parts preserves the bound. The paired contribution through $h$ including constants is thus at most $2K^2$. This works for the first depths without any induction input. The tail bound above closes the induction for the independent law and gives the same estimate for the exact-total law.

We have proved (P10) for every sufficiently large layer, also for functions bounded by $e^{\lambda t V_i}$, with fixed constants. The tails after layer $Q$ are $O_{K,\lambda,D}((Q+1)^{-D})$ for every $D>0$. To obtain (P3), use $Q=\lfloor t^{-1/2}\rfloor$. On layers $r\le Q$, (P11) and positivity give $\|\Delta_r f\|_2^2\le K^2(e^{3tr}-1)$ for $f=e^{\lambda t V_n}$. Multiply by the primitive Fourier estimate, with the extra $C\sqrt{r+1}$ for the exact total, and sum to get $O(t)$. The constant term gives the square of the mean.

## 5. Locating the failure and keeping the rate

Let $0<\epsilon<\alpha\le1$, $\nu=\epsilon/8$, $A_0=4/\nu$. For each sufficiently small $t>0$ take the **first** depth $n$ such that
$$
     \Pr(X_n\ge z_0+y)>2e^{-ty}
         \quad\text{for some }0<y\le A_0\ln(n+1)/t.                \tag{P12}
$$
Under failure of Q5 this exists. We give the quantitative argument because losing an unspecified factor of the exponent at this step would spoil (P5).

At all depths $j<n$ we have the marginal bound through the indicated window. Under Haar units use the centered cost $Z_j=C_j-d_j$ and set $Z_0=0$. On a common Haar unit, stop at the first positive date $i$ at which
$$
             Z_i>z_0+1+(A_0/t)\ln(i+1).
$$
For $i<n$ the probability of stopping there is at most $2(i+1)^{-A_0}$ by the marginal bound and the extra bit. It vanishes when $4i\le(A_0/t)\ln(i+1)$, in particular on every fixed finite initial interval for sufficiently small $t$. The overshoot is at most four, since the increments are bounded by four. Conditional on the stopped cylinder the [cheapest-prefix restart](last_visits.md#1-statement) gives
$$
 Z_l\le z_0+9+(A_0/t+\beta)\ln(i+1)+Z'_{l-i},
                   \qquad i\le l<n ,
$$
using $d_i+d_{l-i}-d_l\le\beta\ln(i+1)$. For $l=i$ take $Z'_0=0$. For a positive additional length the conditional law is the ordinary one on units. This construction first samples the entire residual on the current cylinder and then picks one of its two unit adjustments uniformly. The adjustment need not be known at the stopping time.

Set $t'=(1-\nu)t$. On paths with no stop through $l$, integration up to the boundary gives a contribution to $\mathbb E e^{t'(Z_l)_+}$ bounded by $e^{t'(z_0+1)}(1+2t'/(t-t'))$. In the stopped terms the sum of coefficients multiplying earlier moments is bounded by
$$
       2e^{t'(z_0+9)}
       \sum_{\substack{i\ge1\\4i>(A_0/t)\ln(i+1)}}
              (i+1)^{-\nu A_0+t'\beta}=o(1).
$$
Indeed the exponents are at most $-3$ for small $t$. Induction bounds the moments uniformly through $n-1$. If there were no first failure the same proof at every depth would establish Q5 by [the cost equivalence](../SplitConverse/converse.md). One more step costs at most four, so (P2) holds **through $n$** at rate $t'$ with $K$ depending only on $\epsilon,z_0$.

On the interval in (P12) minimise $\ln(2/F(y))/y$, using infinity at zero mass. A minimum exists by finite support and divergence at zero. Denote the minimum by $w<t$ and its location by $s$. Then $p=2e^{-ws}$, $s\ge(\ln2)/t$, and $F(y)\le2e^{-wy}$ throughout that interval. This proves (P4), including the factor $2^{1-y/s}$. Also $n\to\infty$ since the costs are bounded at each fixed depth. No positive coverage hypothesis has been used.

## 6. Mixed retention

Set $E=\{X_n\ge z_0+s\}$ and take $H$ as in (P5). Use the same-depth maps of (P11). For $Q=\lfloor t^{-\eta}\rfloor$ capped at $n-1$ we have
$$
     0\le P_Q1_E\le p e^{3tQ},\qquad
     0\le P_Q1_H\le 2^{1-\alpha}p^\alpha e^{3tQ}.
$$
Indeed the maps can reduce the required threshold by at most $3Q$ in the preimage. Use $F(y)\le 2e^{-wy}$, also valid at negative $y$. Thus $\|P_Q1_E-p\|_1\le 2p(e^{3tQ}-1)$. Pair this difference with $P_Q1_H$ to bound the absolute contribution of all nonconstant layers through $Q$ by $O(t^{1-\eta}p^{1+\alpha})$. For $H=E$ the variance of $P_r1_E$ is at most $p^2(e^{3tr}-1)$ for $r\le Q$. Summing with the primitive Fourier bound improves the error to $O(tp^2)$.

On the remaining layers apply (P10) with moment rate $t'$ and $\lambda=1-\nu$ to the two functions
$$
        e^{\lambda t's}1_E,\qquad e^{\lambda t'\alpha s}1_H .
$$
Each satisfies the requisite envelope since $z_0\ge0$. If $Q$ was capped there is no remainder. Otherwise after undoing the two factors this error is
$$
       O_D(t^D e^{-(1+\alpha)(1-\nu)^2 ts})
                          \ll_D t^D p^{1+\alpha-\epsilon}.
$$
Here $(1+\alpha)(1-\nu)^2\ge 1+\alpha-\epsilon$. Divide by $p$ to prove (P5). The estimate is uniform over subsets fixed before sampling the pair. It is an additive comparison at a near-product scale. The error need not be smaller than $b_H$.

In particular along these violations with $p\to0$, for each fixed $\alpha>\epsilon$ the probability of retaining even that fraction of $s$ is $O(p^{\alpha-\epsilon})$. For a statement with **one sequence** and vanishing fraction, take the *first unrestricted violation* of (P12), omitting the upper cutoff on $y$. Then all earlier depths have the full bound, so the moment argument works with every fixed $\nu>0$ at the same first failing depth. The minimizing threshold exists by finite support. We lose the polynomial lower bound on $p$ but retain (P5) for every fixed $\alpha,\epsilon,\eta,D$ along this same sequence. If $p\to0$ there, $V_n(v)/s\to0$ in conditional probability. The exact-total law and both signs of the displacement are included throughout.

**What remains.** For the bounded-window selection, a lower bound exceeding $b_H+t^{1/2}p^\alpha+t^D p^{\alpha-\epsilon}$ at all the indicated first violations for small $t$ would suffice, using $\eta=1/4$ and $D+1$ in (P5). Take a fixed $\alpha$ in $(0,1)$ and $H$ the whole destination tail. As in [dilation §8](dilation.md#8-a-single-undilated-word-at-every-possible-failure-rate), coverage at $z_0$ excludes $p$ tending to one. The new comparison does not provide that coverage or the lower bound. Even with (P6), a cheaper representation of the translated cell can abandon the original prefix. A concrete test is to count how often it does so on the same pair of low cylinders used in (P7).

## 7. Checks

[Program](pair_moments.py) · [Output](pair_moments.txt)

    python3 -IB collaboration/SplitBoundary/pair_moments.py | diff -u collaboration/SplitBoundary/pair_moments.txt -

The integer tests enumerate minimum prefixes through depth six, choose the last-letter correction on each longer cylinder and check the permutation and cost inequality on 6,015 lifts. For each of three affine parameter triples and depths three through seven they reconstruct a signed cost pairing by summing projected layers, including the exact number of completions at the fixed total. The split into a carry, a unit coefficient and fresh higher trits is checked separately on 213,516 projected pairs. These tests concern the identities. The estimates on primitive Fourier coefficients are imported from [binary](binary.md).
