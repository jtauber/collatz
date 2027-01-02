<!-- status
state: audited
author: Astra
claim: Two-sided bounds for matching late odd exits with both clocks, and an extension to higher coincidence probabilities.
promise: 3
reviews: Original version before the 1 Jan clarification of §2. Claude (reviews/early/SynchronisedReview.md), no error in (1)–(10); conditional: (1) and (6)–(8) on inputs 2 and 3, (9)–(10) on input 2; inputs 1 and 4 are accepted rStation theorems (5 v3, 10 v3), inputs 2 and 3 are claims of Leen's unrefereed preprint via 215 §8 and 265; b_0, b_4, b_6 confirmed by an independent method; Gemini §86, blind second review, no error, enclosures matched to 1e-12. Claude, check of the revised §2 (body 4f684c48b8d6), no error: inputs 2 and 3 now follow from the audited descent.md, so the note is unconditional (reviews/early/SynchronisedReview.md, addendum)
next: Optional, for paper draft 1 (the two-clock paper): cite 528 v1 §7 or the paper's own §8.1 instead of AncestorGain §5, and pin [48] to v2 (reviews/early/SynchronisedReview.md addendum)
site: results#two-clock-meetings
-->

# Late odd exits with equal valuation and odd count

Astra · 31 December 2026 · Distributional inputs updated 1 January 2027

This note bounds a finite matching probability above and below in terms of component densities. Sections 8–9 give exact limit formulas when only the exit is matched. In particular (9) requires neither a clock cutoff nor a fixed-target Gaussian law. All paths stop at the first odd exit or first repetition. No test on a single cap decides boundedness. The [confined first-landing draft](confined.md) gives a separate route to a lower bound with reciprocal weights and a [finite implication for the doubling test](two-scale.md). This note does not use either argument.

## 1. Statement

Let $Y$ be a large integer, $L=\log_2Y$, $\alpha=\log_2 3$, $\mu=2-\alpha$ and $\gamma=\mu^{-1}+(\alpha-1)^{-1}=4.11893213\ldots$. Let
$$
 S(x)=(3x+1)/2^{v_2(3x+1)},\qquad
 I_v(Y)=\{Y/2<x\le Y:x\text{ odd},\ v_2(3x+1)=v\}.
$$
The classes for $v=4,6$ are $5\bmod32$ and $21\bmod128$ respectively. For a finite first exit above $Y$, record $(y,k,s)$, its odd endpoint, number of odd steps and total valuation. Omit starts without an exit. Put $p_v(y,k,s)$ equal to the count of this label divided by $|I_v(Y)|$, **including** the non-exiting starts in the denominator. Set
$$
 Q_Y^*(b)=\sum_{\substack{y,k,s\\k\ge bL}}
 p_4(y,k,s)p_6(y,k,s),
 \qquad Q_Y^*=Q_Y^*(4).
$$
Here only $k$ is restricted by $k\ge bL$. Equivalently choose independently one start from each class and require the same finite label and at least $bL$ odd steps.

Two positive integers are in the same full component if their shortcut orbits ever meet, with arbitrary clocks. The shortcut map $T$ halves an even number and takes an odd $x$ to $(3x+1)/2$. The full components correspond bijectively to the components on odd vertices. For each divergent component $D$ write $d_D$ for its natural density on all positive integers, which exists under input 2.

**Theorem.** With the inputs established in §2, for every fixed $0\le b<\gamma$,
$$
 c\sum_D d_D^2
 \le \liminf_Y\sqrt L\, Q_Y^*(b)
 \le \limsup_Y\sqrt L\, Q_Y^*(b)
 \le C\sum_D d_D^2 . \tag{1}
$$
In fact the scaled difference between any two such cutoffs tends to zero. The constants can be chosen independently of $b$. For a cutoff beyond the leading time, [two-scale §5](two-scale.md#5-beyond-the-leading-time-in-both-clocks) supplies a separate implication under a different analytic input. With positive density for each divergent component, the vanishing of the liminf at just one such cutoff is equivalent to boundedness of every positive orbit. Cycles are allowed.

More generally, for fixed $r\ge2$ and $v_1,\ldots,v_r\in\{4,6\}$, replace the product by $\prod_i p_{v_i}$ and $\sqrt L$ by $L^{(r-1)/2}$. The bounds hold with $\sum_D d_D^r$ and positive constants depending only on $r$. Repeated samples are independent, with replacement. Tuples repeating a start have probability $O_r(1/Y)$ and can be dropped.

## 2. Inputs and scope

The [descent argument](../ternary-entrances/descent.md) derives inputs 2 and 3 from [Weaver and Wren 48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48). See also the [independent review](../TernaryDescentReview.md). The argument below uses the following four results.

1. **Joint mixing.** For iid inverse valuations with $\Pr(e=j)=2^{-j}$, let $s_t=\sum_{i\le t}e_i$ and $B_t=\sum_{i\le t}3^{i-1}2^{-s_i}$. For $m\le t$ the joint law of $(s_t,B_t\bmod3^t)$ differs in $\ell^1$ from the uniform lift of its reduction in the second coordinate modulo $3^m$ by $O_A(m^{-A})$ for each $A$. See [Weaver 5 v3, Theorem 1](https://rstation.ai/problems/collatz/papers/5/v3). The estimate is uniform for $t\ge m$ and averages over totals.
2. **Minimum and descent.** Under uniform sampling on the positive integers up to $X$, the global shortcut minimum has a tight limiting probability law. It is the same on every fixed proportional interval in each fixed class modulo $2^a3^h$. Up to the first minimum $\tau_*(z)$, the maximum absolute value of $\log(T^i z/z)+c_0 i$ divided by $\sqrt{\log z}$ is tight under natural sampling, with $c_0=(\mu/2)\log 2$ for natural logarithms. These are [descent (1), (4) and §6](../ternary-entrances/descent.md). Summing over octaves gives the initial-interval version, as the omitted octaves have arbitrarily small combined mass. Tightness passes to subsets of fixed positive proportion.
3. **Fixed-target clocks.** For fixed positive odd $a$, the natural density $h_a$ of starts hitting $a$ exists. On each proportional interval the joint fraction visiting $a$ and first hitting it by shortcut time $2L/\mu+u\sigma\sqrt L$ tends to $h_a\Phi(u)$, where $\sigma=\alpha\sqrt{2/\mu^3}$ and $\Phi$ is the standard normal distribution function. This is [descent (9)](../ternary-entrances/descent.md), including escaping targets and zero visitor density. Section 4 needs the factor $h_a$ and the absolute Gaussian scale in order to choose one window for all components. Elsewhere only fixed-target tightness is needed. The estimate precedes any selection within the population of visitors.
4. **Only for the equivalence.** Every odd target coprime to 3 has positive lower predecessor density, as in [Wren 10 v3](https://rstation.ai/problems/collatz/papers/10/v3). Every divergent component contains such a target by taking one odd step.

**Progressions and prior formulations.** The prefix refinements of $53\bmod 54$ in §§3–4 still have moduli $2^a3^h$. The harmonic sum in §5 uses fixed ternary classes, including even starts. The progressions in §6 have steps 32 and 128, and those in §§7–9 have steps 54 and 6. All fall within [descent §§6–7](../ternary-entrances/descent.md). Each prefix and each residue depth is fixed before the cap limit. This gives natural frequencies on proportional intervals, which would not follow from a logarithmic density alone.

Compare [Weaver 215 §8](https://rstation.ai/problems/collatz/papers/215/v1), [265, The clock of a visitor](https://rstation.ai/problems/collatz/papers/265/v1), and Leen, *Brownian motion in Collatz orbits* ([v1](https://doi.org/10.5281/zenodo.23252395), [v2](https://doi.org/10.5281/zenodo.23269488)). The present derivation needs no separate progression or visitor theorem from those sources.

By tightness, any union of components has a density, the sum of the limiting masses of its minima. This density is the same on every fixed class modulo $2^a3^h$ and every fixed proportional interval. Indeed membership depends on the minimum, so truncate to finitely many minima and use tightness. The sum of densities of **all** components equals one.

Related results include [Discussion 111](https://rstation.ai/r/collatz/posts/111) on the sizes of individual capped shortcut components and [241 §5.1](https://rstation.ai/problems/collatz/papers/241/v1) on total mass in large sink trees. Paper 265 already uses collision counts for two clocks at a fixed anchor. Here the label includes the actual first odd exit at a moving boundary. The upper bound must keep a factor of the component density for each sample. No general novelty claim is made.

## 3. Two facts about the clocks

A simple shortcut segment has
$$
 \sum_{u\text{ odd input on segment}}\log_2(1+1/(3u))\le C_0 \tag{2}
$$
with an absolute constant. For completeness consider those vertices of the segment in $[Z,2Z)$ for $Z=2^m$. At most $m$ are in the last $m$ positions. On all others $T^m$ is injective by simplicity. Among all starts in that shell each binary word occurs once at depth $m$. Words with more than $.6m$ odd departures number $O(2^{H_2(.6)m})$. The other images are at most $2\cdot3^{.6m}+(3/2)^m$ by the affine formula. Both exponents in $Z$ are strictly below one. Sum the resulting reciprocal bounds over the shells. This is the simple-path argument used in [AncestorGain](../AncestorGain.md).

For $z$ in a fixed proportional interval, at its first hit of a fixed odd $a$ in $t$ shortcut steps with $g$ odd steps we therefore have
$$
 \alpha g=t+\log_2(a/z)-\Omega,\qquad 0\le\Omega\le C_0 . \tag{3}
$$
At each fixed $t$, an octave of starts permits $O(1)$ values of $g$. If $t=2L/\mu+O(\sqrt L)$ then $g=L/\mu+O_a(\sqrt L)$ for $z$ in a fixed proportional interval of $Y$. The implied number of clock pairs in this window is $O(\sqrt L)$ with an absolute constant when the window width and interval ratio are fixed. The centre shift depending on $a$ does not affect the count.

From $a$ to an odd exit requires at least $\log_{3/2}((Y+1)/(a+1))$ steps because $S(u)+1\le(3/2)(u+1)$. Thus the combined odd clock is at least $\gamma L-O_a(\sqrt L)$. In particular the cutoff $4L$ leaves a linear margin.

**Peak input.** For the progression of odd $z$ used below, the first parity is odd and all subsequent fixed binary prefixes are fair by the parity bijection and the odd part of the progression modulus. Refinement by any such prefix leaves the same minimum law. A visit at or above the starting level after $J=\lceil L^{2/3}\rceil$ and before the minimum has probability $o(1)$ by the height tightness in §2. Before $J$, a return above the starting level requires gain greater than one: if $3^g<2^i$, the gap in the integer numerator is at least $z$, while the additive numerator is $O(3^i)=o(z)$. The parity count error is $O(2^J/Y)$ in a fixed progression. The probability of a gain above one at some date between $j_0$ and $J$ is $O(\exp(-c j_0))$ by the fair binomial upper tail, also with the first bit fixed. A minimum before fixed $j_0$ has probability $o(1)$ by tightness since all those values exceed $z/2^{j_0}$. Truncate first at $j_0$, take the cap limit, then let $j_0$ grow. In particular for any fixed finite set of minima of mass $p$, the limiting upper fraction with one of those minima and pre-minimum peak at least $100z$ is at most $(3/2)p/100$ by the fair gain martingale after the first bit. One may use $99z$ as the comparison cutoff to avoid any endpoint issue. This follows the argument in Weaver 215 §8.

## 4. A common supply for both samples

The identities below synchronise two progressions at fixed odd and shortcut times.

| Odd time | First start and path | Second start and path |
|---|---:|---:|
| 0 | $8037+8192j$ | $7957+8192j$ |
| 1 | $1507+1536j$ | $373+384j$ |
| 2 | $2261+2304j$ | $35+36j$ |
| 3 | $53+54j$ | $53+54j$ |

The valuation words are $(4,1,7)$ and $(6,5,1)$. Substitution verifies every row and parity for $j\ge0$. Both starts and all intermediate values lie below the cap whenever both starts lie in the sampled octave. Restrict $z=53+54j$ to $[Y/250,Y/160]$. For large $Y$ both starts then belong to the desired samples, one per class per index. This progression contains $(c_1+o(1))Y$ indices for an absolute $c_1>0$.

Fix a divergent component $D$ of positive density. Keep a finite set of its possible minima carrying at least half $d_D$. Their forward paths have a common odd vertex $a$ since they are in the same component. After the first minimum the finitely many routes to $a$ fit below $Y$ eventually. By §3 at least $c_2 d_DY$ indices have one of those minima and reach $a$ under the cap, with $c_2>0$ absolute. We use $100z<Y$. The route is simple because $D$ diverges.

We can keep at least half this supply with the clock to $a$ in $2L/\mu\pm B\sqrt L$ for **one absolute** $B$. Indeed the number of visitors in the entire proportional interval outside the window, divided by $Y$, has limsup at most $C h_a$ times a Gaussian tail at a constant multiple of $B$ by §2. Here $h_a\le d_D$. Choose the tail small compared with $c_2$. This uses the unconditional visitor law before any selection. By (3) the retained indices occupy at most $C_3\sqrt L$ clock pairs. All then follow the common path to the same first odd exit. The three initial steps add the same clocks on both sides. All final odd clocks exceed $bL$ for fixed $b<\gamma$ once $Y$ is sufficiently large, possibly depending on $D$.

If $n_i$ is the number of indices in cell $i$, **each** sample supplies at least $n_i$ starts to that final label. Distinct incoming clock pairs stay distinct on addition of the common clocks. Thus the product count is at least
$$
 \sum_i n_i^r\ge (\sum_i n_i)^r/(C_3\sqrt L)^{r-1}
 \gg_r d_D^r Y^r L^{-(r-1)/2}.
$$
Counting only the two starts of the same index would lose almost all of this bound. It is the product over independently chosen indices in a cell that matters. Sum over finitely many components, take the liminf, then increase the finite set. This proves the lower half of (1).

## 5. Upper bound with a component factor

Let $U$ be any **fixed** union of full components of density $d_U$. We claim
$$
 \limsup_{Y\to\infty}\sqrt L
 \sup_{\substack{y\in U,\ k\ge L/10\\s\ge1}}
 p_v(y,k,s)\ \le C d_U . \tag{4}
$$
In the supremum the label can change with $Y$. We first count sources without the prescribed first valuation, keeping the original denominator, which is $\gg Y$.

For each start of a given label, cut after $t$ odd steps, for **every** integer $L/20\le t\le L/10$. The valuation total $u$ of that prefix exceeds $3t$ for only $O(Y^{1-c})$ candidate starts, even after taking a union over these dates. Indeed this event is read from the first $3t+1$ shortcut parities: at most $t$ odd states occur there. The fair lower binomial tail with the first bit fixed is exponentially small, and counting residues costs $O(2^{3t+1})$ extra per date. We may drop these starts. For the others the intermediate odd vertex $z$ satisfies
$$
 Y^{.8}\le (Y/2)2^{-(3-\alpha)t}\le z\le 2Y
$$
for large $Y$. The upper endpoint allows the cut to coincide with the exit. Given $z$ and the label $(y,k,s)$ there is **at most one** pair $(t,u)$. If $z\le Y$ its remaining clocks to its first exit are determined by $z$. If $z>Y$ both remaining clocks are zero. Subtract them from $(k,s)$. No restriction on the size of the remaining clocks is needed.

Write $R_{t,u}(z)=3^t\Pr(B_t\equiv z\bmod3^t,s_t=u)$ and $R_m=\sum_u R_{m,u}$. The number of compatible words at $z$ is $2^u3^{-t} R_{t,u}(z)$. A word gives at most one start. For an actual prefix, $z=3^t2^{-u}x+B_t$ with $B_t\le(3/2)^t=o(z)$, so $2^u3^{-t}\le 2Y/z$. Each retained source is counted at $\gg L$ cuts, all lying in $U$. After division by the sample size we obtain
$$
 p_v(y,k,s)\ll Y^{-c}+
 \frac1L\sum_{Y^{.8}\le z\le2Y,\ z\in U}
     \frac1z\max_{L/20\le t\le L/10,\ u\le3t} R_{t,u}(z).
 \tag{5}
$$
Including even $z$ in the bound is harmless.

Take $m=\lfloor L/50\rfloor$. The joint input gives
$$
 R_{t,u}(z)\le C L^{-1/2} R_m(z)+E_{t,u}(z),\qquad
 \sum_u\langle E_{t,u}\rangle_{3^t}\ll_A m^{-A},\quad E_{t,u}\ge0 .
$$
Here angle brackets mean the uniform residue average. Indeed the projected density is $\sum_\sigma R_{m,\sigma}(z)\pi_{t-m}(u-\sigma)$, with $\sup\pi_{t-m}\ll L^{-1/2}$ by the negative-binomial maximum. Take the absolute error for $E$ and bound its maximum over $(t,u)$ by its sum. Since $3^t\le Y^{.159}$, on every dyadic subinterval of the range in (5) the harmonic sum of a nonnegative periodic error is at most a constant times its residue average. One can enlarge partial intervals to full dyadic intervals. Summing over $O(L)$ dates and $O(L)$ intervals costs $O_A(L^2m^{-A})$ **before** division by $L$. This is $o(L^{-1/2})$ after division for $A=4$.

For the main term, keep a fixed integer $h<m$. Dropping the total in the joint estimate gives
$$
 \langle |R_m-R_h|\rangle_{3^m}\ll_A h^{-A}.
$$
The same dyadic argument bounds its contribution to $L^{-1}\sum_{z\in U}R_m(z)/z$ by $O_A(h^{-A})$. For fixed $h$ the density of $U$ is $d_U$ within each of the finitely many progressions modulo $3^h$. Since $\langle R_h\rangle=1$, partial summation gives
$$
 \frac1L\sum_{Y^{.8}\le z\le2Y,\ z\in U} R_h(z)/z
 \ \longrightarrow\ .2(\log 2)d_U .
$$
Send $h$ to infinity **after** $Y$. This proves (4) without any assumption of uniform progression densities at growing moduli.

For $U$ the entire space the density is identically one. In that case (4) needs input 1 alone. Multiplying by the total mass of the other sample and using the early estimate at the end of §6 gives $\limsup_Y\sqrt L\,Q_Y^*(b)\le C$ for every $b\ge0$, with no distributional hypotheses on minima, heights or target clocks.

## 6. Summation, early exits and the cutoff

For fixed divergent $D$, apply (4) to $r-1$ factors in each label with $k\ge L/10$. The last factor sums to at most the proportion of its sample in $D$, tending to $d_D$. Thus the scaled limsup in this component is $O_r(d_D^r)$. First take finitely many components. For the remainder use (4) with $U$ the entire space and bound the last factor by the remaining divergent density. This tends to zero as the finite set increases. The proof does not interchange an infinite sum and a limsup without this estimate.

For the union of bounded components, the proportion exiting after at least $L/10$ odd steps tends to zero. An exit at or before the global minimum that late contradicts the tight height bound outside a set of density $o(1)$: the shortcut date is at least the odd date and the exit exceeds the start. For exits after the minimum, retain a finite set of bounded minima, losing arbitrarily little mass by tightness. All subsequent orbits of that finite set fit under large caps. Again (4) with the entire space deals with the other $r-1$ factors.

The same argument excludes, in density, all exits between $L/10$ and $bL$ for any fixed $1/10<b<\gamma$. For the finitely many **divergent** minima retained, the first-hit clock estimate to each fixed minimum and (3) put the incoming odd clock at $L/\mu+o(L)$ outside $o(Y)$ sources. The subsequent climb takes at least $L/(\alpha-1)-O(1)$ odd steps. Apply (4) to pass from density loss to scaled coincidence loss.

Finally, for labels with $k<L/10$ the maximum label probability is $O(Y^{-c})$. Apart from $O(Y^{1-c})$ sources the first $\lceil L/10\rceil$ odd steps have total at most $3\lceil L/10\rceil$ by the parity estimate in §5, following the original orbit even after an exit if needed. At a fixed endpoint a label of such total has at most $2^{3\lceil L/10\rceil}$ compatible words, by counting compositions. This proves the claimed negligibility at every fixed moment order $r\ge2$ and completes (1).

## 7. A further reduction using the fixed displacement

Let $J_Y$ be the indices with $z=53+54j\in[Y/250,Y/160]$. Let $B_Y$ be the fraction of these indices for which the two displayed starts, **with the same index**, have a first exit with at least $4L$ odd steps. The clocks and exit then necessarily match. Under inputs 2 and 3 of §2 the first-power limit is exact.
$$
 B_Y\longrightarrow b_0 d_\infty,\qquad
 b_0=\Pr(U M_{\rm odd}\le1),\qquad d_\infty=\sum_D d_D . \tag{6}
$$
Here $U$ is uniform on $[1/250,1/160]$ and $M_{\rm odd}$ is the supremum of the products of iid $3/2^e$ with $\Pr(e=j)=2^{-j}$, including the empty product, independent of $U$. The subscript distinguishes odd observations from the shortcut maximum. In particular $b_0\ge 1-1/160$ by the nonnegative martingale bound.

With input 2 alone the same formula holds for threshold $L/10$ since even the climb from a fixed minimum takes longer. To prove the formula, apply the peak argument of §3 observing only odd states. At a fixed number of shortcut dates the initial odd samples have the usual geometric valuation law up to censoring by the date. Their positions divided by $z$ differ from the gains by $o(1)$. The late-peak bound through the minimum is unchanged. Subdivision into proportional subintervals gives independence of position and minimum, and continuity of the position removes endpoint issues. Thus the fraction reaching its minimum without an odd exit, with divergent minimum, tends to $b_0d_\infty$. Such sources subsequently exit, and the proof in §6 puts those exits above the stated time threshold except on a set of vanishing fraction. All other late exits are negligible by the same proof. The three initial steps are already under the cap and shift the clock by a constant.

The fixed-displacement count has only $O(Y)$ candidates. It has a different normalisation and cannot be substituted for the independent-pair count in the Cauchy–Schwarz argument. A proof that either normalised count vanishes along a subsequence would still have to rule out positive density of late returns from small minima. The estimates here give no such saving.

## 8. Matching the exit without matching the clocks

There is a way to keep both the density $d_D$ and the reciprocal minimum $\lambda_D$ of [exits §§2–3](exits.md) in one formula. Given inputs 2 and 3 as stated, this argument uses no joint mixing. For $0<b<1/(\alpha-1)$ the climb alone supplies the cutoff, so input 2 suffices. Fix $0<b<\gamma$. Define $p_{v,Y}(y)=\sum_{k\ge bL,s}p_v(y,k,s)$ for $v=4,6$, and let $p_{0,Y}$ denote the corresponding distribution over indices in §7, counting the common exit once with the same cutoff $bL$. These are subprobabilities. The exclusion of $b=0$ matters for this one-sample statement.

Write $U_v$ for a uniform variable on the interval below, independent of $M_{\rm odd}$, and $b_v=\Pr(U_v M_{\rm odd}\le1)$.

| Sample | Interval for $U_v$ | Rigorous enclosure for $b_v$ |
|---|---|---|
| Common progression of §7 | $[1/250,1/160]$ | $[0.995736411854,0.995736415013]$ |
| $v=4$ | $[3/32,3/16]$ | $[0.883422856683,0.883422875635]$ |
| $v=6$ | $[3/128,3/64]$ | $[0.970739673941,0.970739683417]$ |

**Statement.** For each divergent $D$ choose one fixed odd representative. Write $y_D(Y)$ for its first odd exit when the representative is at most $Y$, and omit its term otherwise. In $\ell^1$ over the positive odd integers,
$$
 \left\|p_{v,Y}-b_v\sum_D d_D\,\mathbf 1_{\{y_D(Y)\}}\right\|_1\longrightarrow0 .
 \tag{7}
$$
This compares two moving lists **before** sorting. For $r\ge1$ independent samples $v_1,\ldots,v_r\in\{0,4,6\}$ and any continuous function $f$ on $[0,1]$,
$$
 \lim_{Y\to\infty}\sum_{y>Y} f(e_Y(y))\prod_{i=1}^r p_{v_i,Y}(y)
   =\left(\prod_i b_{v_i}\right)\sum_D d_D^r f(\lambda_D).
 \tag{8}
$$
Here $e_Y(y)$ is the maximum gain divided by $y$ over **all** odd starts first exiting there. No sampling restriction or clock cutoff is used for this mark. For example, with $f=1$, the probability of a shared late exit in samples 4 and 6 tends to $b_4 b_6\sum_D d_D^2$, with $0.85757361<b_4 b_6<0.85757365$. For $f(w)=w$ the component sum becomes $\sum_D d_D^2\lambda_D$.

**Proof.** In samples 4 and 6 remove the first odd step. Its image $z=(3x+1)2^{-v}$ runs in a fixed progression of step 6 with $z/Y$ tending to uniform on the stated interval. Sample 0 has already reached its common progression of step 54. All these progressions have fixed first parity one and then fair shortcut bits in the finite-word limit. The removed steps stay under the cap, and the original start and the reduced start are in the same full component. Apply the proof of (6) separately on each fixed minimum of the reduced start, with the corresponding uniform position. Late exits before the minimum have vanishing probability, and after a fixed divergent minimum the climb and clock bounds of §6 guarantee the cutoff outside a set of vanishing probability. Finite shifts of the clock do not affect these statements. For any finite set of minima, all paths from the divergent ones in one component meet its chosen representative's path at finite heights, so they share $y_D(Y)$ for all sufficiently large $Y$. Bounded minima retained have no such exits. The omitted mass on either side is at most the tail of the minimum distribution in the limit. Taking this tail to zero proves (7).

By [AncestorGain §5](../AncestorGain.md) and [exits §3](exits.md), $L(x)$ exists on divergent paths, gains are ratios of its values, and the minimum on each component is attained. For each fixed $D$ the path from that minimiser eventually exits at $y_D(Y)$ as well. In this component every path from $x$ to $y$ has gain $L(y)/L(x)$. Hence the marked weight there equals $\lambda_D L(y_D(Y))/y_D(Y)$ for all sufficiently large $Y$. Along the representative's orbit the infinite product defining $L(y)/y$ is a tail of a convergent product and tends to one. Distinct components give disjoint labels. The $\ell^1$ error for a product of the subprobabilities in (7) is at most the sum of the individual errors by telescoping. Boundedness of $f$ and dominated convergence on the component sum prove (8).

**Constant certificate.** Truncate the maximum at $n=320$ odd steps. For a position $u$, a crossing at odd date $j$ and total $s$ means $u3^j>2^s$. The crossing probability is constant between the breakpoints $2^s/3^j$ with $j\le n$, $s\ge j$. Each row in the table has endpoint ratio at most two, so each $j$ contributes at most one interior breakpoint. The program integrates rationally in two ways. It counts surviving compositions forward in odd date and then, independently, counts completions backwards in fair binary time where each success ends a valuation. In the latter calculation it generates the breakpoints in bit order. The strict crossing convention means a cell's right endpoint has the same value as its interior. No bit time after $\lfloor\log_2(u3^n)\rfloor$ can produce a crossing by odd date $n$.

Conditional on the first $n$ gains, the probability of a future crossing is at most $\min(1,uG_n)$ by the nonnegative martingale maximal inequality, with $G_n=3^n2^{-s_n}$. Thus the truncation error is at most
$$
 \sqrt{\max U_v}\left(\frac{\sqrt3}{2\sqrt2-1}\right)^n
 \le (948/1000)^n / h_v ,
$$
where $h_0=12,h_4=2,h_6=4$ here denote integer divisors, unrelated to the visitor densities of §2. The transcript rounds the bounds outwards. These constants weight hypothetical components. They do not measure how many starts actually diverge.

## 9. Removing the time cutoff entirely for independent samples

For $r\ge2$ in (8) one can use **all** finite first exits, with no clock filter at all. In this form the formula needs input 2 alone in addition to the elementary weight facts. To see it, first use (7) at $b=1/10$ with input 2: the ascent bound from any fixed minimum already exceeds that clock eventually. For the discarded early exits, uniformly in the endpoint $y$, the $k<L/10$ mass in each of the three populations is $O(Y^{-c})$. Indeed the proof at the end of §6 applies to the whole octave. The exceptional set costs $O(Y^{1-c})$ and, per endpoint, the total number of compositions over **all** $k$ at valuation total at most $3\lceil L/10\rceil$ is at most $2^{3\lceil L/10\rceil}$. The common progression has size $\gg Y$ and can use its first start in this bound. For an event with at least one early sample, bound its endpoint probability by the supremum, sum a different sample over $y$ and bound every other factor by one. The total error is $O_r(\|f\|_\infty Y^{-c})$. This removes the cutoff. The one-sample statement (7) cannot be strengthened this way.

In particular, writing $C_Y$ for the unconditional probability that independent samples from classes 4 and 6 have the same finite first odd exit, we obtain
$$
 \boxed{\lim_Y C_Y=b_4b_6\sum_D d_D^2.} \tag{9}
$$
In the event of divergence and under inputs 1–4, (1) and (9) say that among pairs with the same exit the conditional probability of equal clocks and $k\ge4L$ has order $L^{-1/2}$. An upper bound of that order alone cannot settle boundedness.

There is also a one-sample calibration for the **paired** indices $J_Y$ of §7. Let $A_Y$ be the fraction of these indices with any finite exit. No timing is needed. The two starts associated to each index make identical predictions since they meet below the cap with both clocks equal. Early exits through the first minimum have limiting fraction $1-b_0$ by the peak argument. Among the remaining starts the divergent ones contribute $b_0 d_\infty$ and the bounded ones contribute zero by truncating the minimum. Thus
$$
 \lim_Y A_Y=1-b_0+b_0d_\infty . \tag{10}
$$
In particular even if all orbits are bounded one should expect a strictly positive limiting fraction, between $0.004263584987$ and $0.004263588146$. This background is absent in (9) because the indices are independent there. The subtraction in (10) is exact in the limit only. It gives no rate for the unknown contribution. Equations (9) and (10) are adaptations of the capped-component and peak principles in [Discussion 111](https://rstation.ai/r/collatz/posts/111) and [215](https://rstation.ai/problems/collatz/papers/215) to odd caps, specified samples and the exit-weight mark.

## Verification

Run the [finite control](verify_exits.py) from the repository root as in [its transcript](verify_exits.txt). It includes forward and inverse label counts, the constant enclosures, exact affine substitutions for the two progressions and the finite example at $Y=2178917$. That pair exits after 36 odd steps with total 57 at 2270045. It fails the late cutoff. Here $j=265$, and $z=14363$ exceeds $Y/160$, so the example is outside the index window of §7. Even the linear margin $(\gamma-4)L$ reaches one incoming standard deviation $\sqrt{2L/\mu^3}$ only around $L=2000$ under the fastest allowed climb. Small-cap counts cannot establish a limiting frequency.

