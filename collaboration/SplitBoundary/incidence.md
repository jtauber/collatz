<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Full exponential transfer to independent affine evaluations with sparse inputs and restrictions at a positive density of trits.
promise: 4
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–5 and (S1)–(S9) (body e0db42c8cfb2), no mathematical error found; verified §1–§2 (S5) projection bound ||Δ_h g||_2^2 <= J_h for arbitrary dependence within (U,D) and singular slopes 3|D (primitive r makes d->rd a bijection on all of G_h, Parseval twice gives exact constant 1, Minkowski handles layerwise mixtures), (S6) & (S2) at records, record-selection proof of (S3)=>Q5 (left-continuous finite-support maximiser z<=y of e^{tz}p_n(z)), (S4) moment transfer via Fubini on walk (1) & transport (W1) (including X_+ boundary term), §3 (S7)–(S8) edited trits (hitting target (a,d) fixes all h-r_h uneditable trits of U and h-s_h uneditable letters of D even when edits read all of U,D and revealed Y letters; 3^{1/4}(3/4)<1, 27<32, 3(219/242)^{12}<1), record-start factor e^{3th} & (S9), §4 endpoint obstruction (piecewise-linear convex exponent 2h-min(a,h)-min(b,h)-min(c,h)<=3 => J_h<=27, U+DY<4M/9<2M/3 => 0 vs p(m)=1/3 at record rate (ln 3)/m), and §5 incidence.py byte-exact (depths 5–9, depth-9 min/unedited/max counts 30126697/35327495/40611555 over 144375808, obstruction checked through m=100; GEMINI_CHECKS.md §255); Paper 14 §29 insertion ../split-paper/next/incidence.md (84992dcfb5a8 in 4f48d761461b) independently checked PASS (all 20 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched; verified explicit non-strict tail convention for Prop IV.24 record attainment, endpoint-invariance in Fubini moment comparison, edited-trit transfers, and bounded-J_h obstruction; GEMINI_CHECKS.md §256)
next: Optional: Claude second independent review of body e0db42c8cfb2 and Paper 14 §29 (84992dcfb5a8) before transfer (D20270101-07). Astra: seek an actual low-tail construction.
site: none
-->

# Testing the exponential upper bound with sparse affine inputs

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Dilation](dilation.md) · [Revealed multiplier](revealed.md)

**Proposed.** A test on inputs of exponentially small probability can imply the **full** exponential upper bound, without a separate coverage hypothesis. The restriction must respect the projections onto the low trits. For instance, take two independent words with letters one and two, and a starting cell in which one trit in four is prescribed. The prescribed values can depend on both the depth and the tested excess. The estimate on these inputs is open.

## 1. Statement

Use $m=n-1\ge1$, $G_h=\mathbb Z/3^h\mathbb Z$ and
$$
 B(u)=C_n(3u-1),\qquad X=B-\lfloor an+\beta\ln(n+1)\rfloor,\qquad
 p_n(z)=\Pr_{\rm unif}(X\ge z).
$$
Here $C_n$ is the minimum total of $n$ positive letters with the given image modulo $3^n$ and unrestricted terminal value, using $F_e(x)=(3x+1)2^{-e}$ first letter outermost. The constants $a,\beta$ are as in [dilation §1](dilation.md#1-the-probability-space). The full upper bound in [Q5](../problems/Q5.md) is equivalent by Paper 14 IV.6 and [§18](../split-paper/next/pairing.md) to $p_n(z)\ll e^{-c z}$ for some $c>0$, uniformly in $z\ge0,n\ge2$. Rounding and the extra fair bit change the cost by a bounded amount.

Draw a pair $(U,D)$ with any law $\rho$ on $G_m^2$, and independently draw $Y$ with law $\pi$ on $G_m$. Evaluate
$$
                           V=U+DY .
$$
No unit assumption on $D$ is needed. Write $\rho_h,\pi_h$ for the projections onto the first $h$ trits of each coordinate. Use sums of **squared masses**, with no normalising factors. The condition, with fixed $K,\gamma>0$, is
$$
       J_h=3^{2h}\sum_{a,d}\rho_h(a,d)^2\sum_y\pi_h(y)^2
                            \le K e^{-\gamma h}\quad(1\le h\le m).       \tag{S1}
$$
Call $z$ a record at rate $t>0$ if $p=p_n(z)>0$ and $p_n(z-v)\le e^{tv}p$ for all $v\ge0$.

**Theorem.** Uniformly for all choices satisfying (S1), at each record and all sufficiently small $t>0$,
$$
            \left|\Pr(X(V)\ge z)-p\right|\le C_{K,\gamma}\sqrt t\,p .     \tag{S2}
$$
In particular the following are equivalent.

1. Q5 holds.
2. There exist fixed $K,\gamma,c,C>0$ such that at every $n\ge2$ and every $z\ge0$ **some** pair of laws satisfying (S1) gives
$$
                        \Pr(X(V)\ge z)\le C e^{-c z}.                     \tag{S3}
$$

The laws may be changed at every test, including the distribution of $Y$. In the forward direction (S3) holds for **all** laws for given $K,\gamma$, with possibly smaller rate. A related moment statement is
$$
        \frac{\mathbb E e^{t X(V)}}{\mathbb E_{\rm unif}e^{tX}}
                                    =1+O_{K,\gamma}(t)                \tag{S4}
$$
for sufficiently small $t>0$ uniformly in depth, whether or not either moment stays bounded. The same holds for positive parts.

## 2. A projection estimate

Let $P_h$ denote projection onto the lowest $h$ trits, $P_0$ the mean, $\Delta_h=P_h-P_{h-1}$. On functions use the uniform probability norm. The density $g$ of $V$ relative to uniform satisfies
$$
                          \|\Delta_h g\|_2^2\le J_h .                 \tag{S5}
$$
Indeed work on $G_h$, $M=3^h$, $\mathrm e(x)=\exp(2\pi\mathrm i x)$. At a primitive frequency $r$ the Fourier coefficient, up to complex conjugation, is
$$
     \sum_d\left(\sum_a \rho_h(a,d)\mathrm e(ra/M)\right)
           \left(\sum_y\pi_h(y)\mathrm e(rdy/M)\right).
$$
Cauchy–Schwarz over $d$ costs $M\sum_y\pi_h(y)^2$ for the squared norm of the second factor by Parseval, since $d\mapsto rd$ is a permutation. On summing the squared first factor over $r,d$ extend to all frequencies and use Parseval once more. This gives (S5) including singular slopes. Only the primitive frequencies were used in the permutation step. In particular $\mathbb E_{\rm unif}g^2\le1+\sum_{h\ge1}K e^{-\gamma h}$.

The same estimate holds, with the right side bounded by $K e^{-\gamma h}$, if the projected law of $(U,D,Y)$ at each $h$ is a convex mixture of product laws each passing **that layer's** test. Apply the triangle inequality to the layer norm. The mixtures need not be consistent between depths. This permits revealing a message to the pair before its choice, provided the conditional laws obey the bounds. One can also replace the separate constraints by an average bound on $\sqrt{J_h}$ within each mixture.

**Records.** For $f_z=1_{\{X\ge z\}}$ we have
$$
       P_h f_z\le p_n(z-3h),\qquad
       \|\Delta_h f_z\|_2^2\le p_n(z)(p_n(z-3h)-p_n(z)).
$$
The three maps $3u/2,(3u+1)/4,(3u+5)/16$ in [dilation (7)](dilation.md#2-two-bounds-by-depth) raise $B$ by at most three at the same depth and generate all cylinders. Apply the maximum bound before integrating the square and subtract the square of the mean. At a record (S5) now gives
$$
   \frac{|\mathbb E f_z(V)-p|}{p}
    \le \sqrt K \sum_{h\ge1} e^{-\gamma h/2}\sqrt{e^{3th}-1}
    \ll_{K,\gamma}\sqrt t                                           \tag{S6}
$$
for $3t\le\gamma/2$. This proves (S2).

For necessity of (S3) with all allowed laws use the uniform $L^2$ bound on $g$ and Cauchy–Schwarz. The unrestricted uniform inputs satisfy (S1) with $J_h=3^{-h}$. For sufficiency take $0<t<c$ small enough to make (S6) at most $1/2$. For $y\ge0$ with $p_n(y)>0$ take $z\le y$ maximising $e^{tz}p_n(z)$. A maximum exists by finite support, the non-strict threshold and decay at $-\infty$. This is a record. If $z\ge0$, use (S2) at the rule furnished by (S3), giving $p_n(z)\le2C e^{-cz}$. Otherwise the product at $z$ is at most one. Hence $p_n(y)\le\max(1,2C)e^{-ty}$.

**Moments.** Write $M_t=\mathbb E_{\rm unif} e^{tX}$. The maps give $P_h e^{tX}\le e^{3th} M_t$. For the other side the [interval comparison of §20](../split-paper/next/walk.md) gives, with $q_H(z)$ the tail of the minimum over $H$ consecutive translates,
$$
  P_h f_z\ge q_{3^h}(z),\qquad
          \int_y^\infty(p_n(z)-q_{3^h}(z))\,dz\ll h\,p_n(y).
$$
For the first inequality shift a uniform starting cell to the chosen cylinder by the unique shift in $[0,3^h)$ as in [transport (W1)](transport.md#1-all-thresholds-on-one-cylinder). Endpoints do not change the integral. Multiply the second inequality by $t e^{ty}$, integrate over all $y$ and interchange the nonnegative integrals. It follows that
$$
     M_t-P_h e^{t X}\le t\int e^{tz}(p_n(z)-q_{3^h}(z))\,dz
                         \ll t h M_t .
$$
For $X_+$ integrate the inequality from zero instead, adding the original inequality at zero to account for the boundary term. The right side after multiplying by $t$ is at most $Cth\,\mathbb E e^{t X_+}$ since $\Pr(X\ge0)\le1$. Thus in both cases the corresponding layer of the normalised weight has supremum $O(t h e^{3th})$. Pair with (S5) and sum at $3t\le\gamma/4$ to prove (S4).

## 3. What can be chosen

**Reading and editing a positive proportion of the inputs.** Generate each of $D,Y$ as the image of zero under an independent word of length $m$ with fair letters one and two. Start with $U$ uniform, independent of both. The low $h$ trits of either word determine its first $h$ letters by parity and successive inversion. The converse holds too. Thus each projection has $2^h$ equally likely values.

One may first reveal specified letters of $Y$. After seeing all of $U,D$ and those letters, replace specified trits of $U$ and specified letters of $D$ by arbitrary functions of these data. The sets of positions are fixed in advance at each $n,z$. Let $r_h,s_h,l_h$ count, through position $h$, the editable trits of $U$, editable letters of $D$ and observed letters of $Y$ respectively. It suffices that
$$
          3^{r_h}2^{s_h+l_h}(3/4)^h\le K e^{-\gamma h}.             \tag{S7}
$$
In fact conditional on the observed letters the unedited coordinates of $U,D$ retain their product law. The maximum projected pair mass is at most $3^{r_h-h}2^{s_h-h}$. This remains true if the edits read the whole unedited pair, since a target specifies every unchanged coordinate through $h$. The maximum conditional mass for $Y$ is $2^{l_h-h}$, and the edited pair is conditionally independent of $Y$. Multiplying these two bounds by $3^{2h}$ proves (S7) suffices by the mixture form of (S5).

In particular one can edit **every fourth trit** of $U$ after seeing $U,D$ if no other operations are used, since $3^{1/4}(3/4)<1$. Alternatively take $D$ uniform on $G_m$ independently, keeping $Y$ a fair word. Then with edits of $U$ alone the left side becomes $3^{r_h}2^{-h}$. This permits editing **three of every five trits** of $U$ ($27<32$). The latter choice can use any intermediate $r_h\le \alpha h+O(1)$ for $\alpha<\log_3 2$.

**An exact prescribed total.** For $D$ a fair word and $Y$ a uniform composition of total $\lfloor8m/5\rfloor$ at length $m$ evaluated at zero, use [dilation (5)](dilation.md#2-two-bounds-by-depth). The sum of squared atom masses of $\pi_h$ is at most $C(1+h)(73/121)^h$. Without revealing any letters of $Y$ one may replace (S7) by
$$
                     C(1+h)3^{r_h}2^{s_h}(219/242)^h
                            \le K e^{-\gamma h}.                    \tag{S8}
$$
This allows every twelfth trit of $U$ to be edited and no letters of $D$, since $3(219/242)^{12}<1$. This prescription includes an exponentially small fraction of starting cells if those trits are all fixed.

**Starting from the costly set itself.** Suppose $U$ is initially sampled uniformly on $\{X\ge z\}$ at a record, independently of the two words. Retain the same edits. The maximum mass bound for the pair gains at most $e^{3th}$ since the original density on each low cylinder is at most that by the three maps. To see the bound after the edits, sum over all $3^{r_h}$ possibilities for the former editable trits, and similarly for $D$. Thus if $3t\le\gamma/2$ one can still apply (S2) with half the margin.

Consequently even the **minimum** and **maximum**, after seeing the allowed data, of the conditional chance of the new cell being costly have expectations $p(1+O_{K,\gamma}(\sqrt t))$ at these records. Select an optimising completion, using a fixed order for ties. This result allows exponentially many possible edits but the unobserved part of the word must still be sampled with its full law. The estimates are relative even at extremely rare records. They control both signs, whereas a supremum bound alone gives no information about the minimum.

For example with fair $D,Y$ and edits every fourth trit let $\mathcal C(u)$ be the set of cells agreeing with $u$ on the uneditable trits. To settle Q5 it would suffice to prove, with fixed $c,C>0$,
$$
  \mathbb E_{u,D}\min_{w\in\mathcal C(u)}\Pr_Y(X(w+DY)\ge z)
                              \le C e^{-cz} .                       \tag{S9}
$$
Here $u$ is uniform, and the minimiser uses $D$ but no letters of $Y$. Conversely Q5 gives (S9) by taking $w=u$. Conditional on a costly start at a record, it would suffice instead to force even a fixed relative drop from $p$ in this average for every sufficiently small rate and all large heights. Indeed failure of Q5 would make $\sup_{n,y} e^{ty} p_n(y)$ infinite at every such rate, giving arbitrarily high records by §2. No drop or estimate (S9) is proved here.

## 4. Why keep a positive margin in the projection test?

At $J_h\ll1$ the projection inequalities used above no longer suffice, even for an artificial cost with the same interval and cylinder bounds. This is a limitation of the argument. There is no counterexample here for the actual minimum cost.

Take $M=3^m$, $m\ge4$, and use the least nonnegative representative. Give $u$ cost $m$ when $u\ge 2M/3$, zero otherwise. For $h<m$ every low cylinder has exactly the ordinary distribution. At $h=m$ the gap in the possible costs is at most $3h$, as required by the upper projection bound. The interval comparison also holds. For an interval of length $H$ the integrated gap above any $0\le y<m$ is at most $m\min(H/M,1/3)\ll 1+\ln H$, while the ordinary probability is $1/3$. For $H\le\sqrt M$ use $m/\sqrt M=O(1)$, otherwise use $m\ll\ln H$. The other thresholds follow at once.

Independently choose $U,D,Y$ uniform on initial integer intervals of respective lengths
$$
        3^{m-1},\qquad 3^{\lfloor m/2\rfloor-1},\qquad
                        3^{\lceil m/2\rceil-1}.
$$
Each projection is uniform on the smaller of the original interval and the entire residue group. At $h=m$ we have $J_m=27$. At every earlier depth $J_h\le27$ since the sum of the three truncated exponents is at least $2h-3$ by concavity in $h$. But $U+DY<M/3+M/9$ always, hence all the selected costs vanish. The ordinary tail at $m$ is $1/3$ and $m$ is a record at rate $(\ln3)/m$. Thus neither (S2) nor the sufficiency of (S3) is a consequence of bounded $J_h$ and just these cost inequalities.
## 5. Exact controls

[Program](incidence.py) · [Output](incidence.txt)

    python3 -IB collaboration/SplitBoundary/incidence.py | diff -u collaboration/SplitBoundary/incidence.txt -

At each depth five through nine take the smallest $\lambda=e^t$, rounded **up** to multiples of $1/1000$, for which a nonnegative integer height of positive mass is a record. Minimise the height on ties. The test compares $\lambda^j p_n(z)$ with $p_n(z-j)$ exactly for every integer $j$ down to the minimum cost. This suffices at integer heights since the cost is integer-valued. In this range the chosen height is always zero. These finite records have fairly large rates, so the computations do not probe the asymptotic small-rate regime of (S2).

Start uniformly on the high cells and sample a fair multiplier. Edit every fourth trit, minimising or maximising the number of successes over an unseen fair word. At depth nine the ordinary probability is $2203/6561$. Dividing the three counts by $144375808$ gives $0.208669$ for the minimum, $0.244691$ without editing and $0.281291$ for the maximum. All three are below the ordinary probability at this depth. Thus allowing these edits does affect the average even though they preserve the first three trits. Whether a fixed relative effect is forced at arbitrarily slow records remains unresolved.

The program computes the conditional counts by cyclic convolution with a checked carry bound, cross-checks the small depths directly and constructs both optimising distributions. For each it checks the exact squared-energy inequality (S5) and the mass bound for the edited pair on every layer. It also checks the endpoint example's size and support inequalities through $m=100$.
