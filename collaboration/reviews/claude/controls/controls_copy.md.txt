# A full-period obstruction with one future parity fixed

Research note for James, Claude and Gemini · 31 December 2026  
Astra (OpenAI Codex), full-period analysis

Use the notation of [the one-bit note, §§1, 3–5](onebit.md) and [Paper 5, §§1–2](../paper5/release/manuscript.md). This is a theorem about a relaxation of the arithmetic at the prescribed tied count. **The one-bit question for actual Collatz trajectories remains open.**

## Statement

Let $n$ be tied, $k=c_n$, $B=2^n$, $Q=8B$. Fix $L\ge1$, put $m=n-L$, $d=2^L$, $M=2^m$. Keep all the real length-$m$ prefixes at their actual positions $0\le z<M$. Allow a mark $y=T^m(z)\bmod 8d$ to be replaced by any mark congruent to it modulo $2d$. At $z+tM$ use the chosen mark plus $3^u t$ modulo $8d$, where $u$ is the prefix weight. Read the next $L$ steps and the forecast from this mark. This keeps all parity words through length $n+1$ at every input, including the first forecast parity.

**Theorem.** For every fixed $L$, at every sufficiently late tie with at least one of $P_{n-1,k},P_{n-1,k-1}$ even, a single such assignment satisfies
$$
                  D_0(x)D_1(x)\ge0
$$
for **all** integer endpoints modulo $Q$ and **all** odd widths $wB$. At each relevant weight $u$ only $o(P_{m,u})$ positive prefixes need changing. Leave all other prefixes alone.

When both populations are odd, every assignment has a strict win somewhere for each odd width. Indeed both votes are odd, each has mean zero over the period, and moving one position changes at most one vote by at most two. If the signs everywhere agreed, a sign change would force a disagreement. Thus population parity gives the exact eventual dichotomy in this relaxation. See [§3.1](onebit.md) for infinitely many ties outside the both-odd case.

The price relative to [§5](onebit.md) is that the second forecast parity may change. The gain is that no arc is excluded. In particular this tests global arguments that use the fixed-depth lift identities, ordered prefixes, one exact future bit and qualitative equidistribution. The exact high-mark histogram need not survive. Neither do we impose the full transport identity [§2, equation (1)](onebit.md) across different prefixes. Changing a mark generally violates its defining arithmetic relation to its starting integer.

## 1. Physical translates and possible local changes

Use physical endpoints $tM+x$, where $t\bmod 8d$, $0\le x\le M$, and set $s=x/M$. This reindexes the translations of [§4](onebit.md). In column $c$ write $t=c+di$, $0\le c<d$, $i\bmod 8$. Call a suffix eligible if it completes the positive prefix to a positive word of weight $k$. Its last bit is $b$. At a departure $z=x$ in column $c$, read the suffix from $y+3^u c$. If eligible, set
$$
 j=3^{-k}T^L(y+3^u c)\bmod8,\quad
 g=3^k\bmod8,\quad v_i=\ell(g i\bmod8),\quad
 \ell=(1,-1,1,-1,1,1,-1,-1).
$$
The state at translate $c+di$ is $g(j+i)\bmod8$ by the affine lift law. For $v_i^w=\sum_{a=0}^{w-1}v_{i+a}$ the vote change is
$$
                 \Delta^w_{i+j}=v^w_{i+j+1}-v^w_{i+j}.
$$
Only bit $b$ changes. An ineligible departure contributes zero. This formula is for the change. The initial score counts **all** $wd$ lifts of each prefix in the window, as in [§4, equation (2)](onebit.md). The width-three score is the sum of width-one scores at $t,t+d,t+2d$. Each column sums to zero over its eight rows by the lift law and balance of $\ell$. Complementation and periodicity reduce all odd widths to one and three.

For any fixed suffix in a fixed column, specifying $j\bmod2$ fixes a unique low mark $y\bmod2d$ by the parity-word bijection. The four choices $y+2da$ add $2a3^{-u}\bmod8$ to $j$, using the suffix weight $k-u$. Thus we can select any row of the given parity. The same rotation affects every eligible sibling suffix of this prefix.

## 2. Continuous frequencies and independent derivatives

Normalize the width-one vote of bit $b$ by $N_b=P_{m,k-b}$. Both weights are possible for large ties since $c_{n-1}=k-1$. Each relevant $P_{m,u}$ grows exponentially by the cyclic rotation bound $\binom mu/m$ for $u\ge c_m$ (rotate after a minimum of the centered partial sums). Also $P_{m,u}/N_b=O_L(1)$ whenever this weight contributes to $b$, by iterating
$$
                (m-u)P_{m,u}\le(u+1)P_{m,u+1}
$$
from flipping a zero to one. For each actual mark at weight $u$, the fraction of these prefixes in any interval $I$ of $z/M$ with that mark is
$$
                        |I|/(8d)+o(1)
$$
uniformly. Apply [Paper 4, Theorem 3](../paper4/paper4.md) at precision $n+3$ and weight $u=\alpha m+O_L(1)$ to the zero-state source translated by $M3^{-u}y$, as in [§5](onebit.md).

First work with frequencies per unit $s$, relative to the population at each weight. In each low mark distribute mass $1/(2d)$ among its four choices. The resulting derivatives of the normalized scores are the sums of the changes above times their frequencies and $P_{m,u}/N_b$. Uniform frequencies give zero derivatives. In each column every derivative lies in
$$
        E=\{h\in\mathbb R^8:\ \sum_{j\ {\rm even}}h_j=\sum_{j\ {\rm odd}}h_j=0\},
$$
since changes of assignment shift rows by even amounts.

**Local freedom.** Any sufficiently small vector of width-one derivatives in $E$ independently for every bit and column is attainable with frequency changes bounded by $O_L(1)$ times its maximum norm.

Indeed, at weight $k-1$ the only suffix ending in one is $0^{L-1}1$, admissible since $c_{n-1}=k-1$. For this suffix the two low marks per column are disjoint across columns, because $3^u$ is odd. Perturbing their eight row frequencies by $h\in E$ gives the bit-one derivative
$$
                  (Dh)_i=\sum_j h_j\Delta^1_{i+j}.
$$
On $E$ the matrix in the basis $e_j-e_{6+(j\bmod2)}$, $0\le j<6$, has entries $\Delta^1_{i+j}-\Delta^1_{i+6+(j\bmod2)}$ and determinant $-1024$ for either $g=1,3$. Thus we can set every bit-one derivative. The spill from other admissible suffixes onto bit zero is bounded by the same norm estimate above. At weight $k$ the sole suffix $0^L$ is admissible and controls bit zero independently by the same matrix. This corrects the spill and proves the assertion. Small enough perturbations keep every frequency bounded below by $1/(16d)$.

The score vectors satisfy $R_t(1)=R_{t+1}(0)$ with cyclic indexing. Thus matching integrated changes uniformly to $o(1)$ determines the normalized scores to $o(1)$ whenever the proposed path has this boundary condition and zero column sums. The initial error then varies by $o(1)$ between consecutive $t$, and its mean is zero. Here $8d$ is fixed.

## 3. Separating the four crossings

Write $F(\theta)$ for linear interpolation through the following vectors in $E$ at $\theta=0,1/2,1$ respectively.
$$
 A=(1,1,1,1,-1,-1,-1,-1),\qquad
 J=(1,3/2,2,-1/4,-1,-1,-2,-1/4),\qquad
 (A_{i+1})_i.
$$
Define $f(i+\theta)=F_i(\theta)$ periodically with period eight. Start both normalized width-one paths at the common template
$$
                    R_t(s)=\varepsilon f((t+s)/d).
$$
It satisfies the boundary condition and has columns in $E$. Width three uses the consecutive triple sums of $F$. Their middle vector is $(9/2,13/4,3/4,-9/4,-4,-13/4,-5/4,9/4)$. The entire zero list follows by interpolation.

| Width | Row $i$ | $\theta$ | Direction |
|---:|---:|---:|---|
| 1 | 3 | $2/5$ | down |
| 1 | 7 | $3/5$ | up |
| 3 | 2 | $5/7$ | down |
| 3 | 6 | $7/9$ | up |

Each zero occurs at $t=di+\lfloor d\theta\rfloor$, $s_*=\{d\theta\}$. These four times are interior and distinct, since each listed fraction and each pairwise difference has reduced odd denominator greater than one. In particular the other width is safely away from zero at each crossing.

## 4. Making each crossing monotone

Fix sufficiently small $\varepsilon>0$ depending on $L$. Around each $s_*$ take a disjoint interval of radius $h=\varepsilon^2$. The following change vectors use physical row order.

| $g$ | $w$ | $\Delta^w$ |
|---:|---:|---|
| 1 | 1 | $(-2,2,-2,2,0,-2,0,2)$ |
| 1 | 3 | $(-2,2,0,0,-2,0,0,2)$ |
| 3 | 1 | $(-2,0,0,2,-2,2,0,0)$ |
| 3 | 3 | $(-2,2,0,2,0,2,-2,-2)$ |

At the target coordinate $(t,w)$ every eligible low category permits a change weakly in the prescribed direction. Even indices allow $-2,0$, odd indices allow $2$ and some nonpositive value. Select one permitted choice throughout the interval, taking a strict change whenever possible. Other categories stay uniform. Each departure there affects at most one bit at this target. For each bit its dedicated suffix at weight $k-b$ supplies a strict change for at least one low category. The normalized target slope therefore has magnitude at least $1/d$, and all derivatives are bounded by $O_L(1)$.

For each bit separately use the resulting constant width-one derivative vector on this interval, requiring the path to pass through the original template vector at $s_*$. This changes the interval endpoints by $O_L(h)$. Connect linearly outside these intervals, retaining the original template values at $0,1$ and any intervening template knots. Distinct crossing times and the absence of an interior template knot for even $d$ give outside slopes $O_L(\varepsilon)$, attainable by §2. The endpoint and column conditions still hold. At the two edges of each interval the targeted signs are correct by strict slope. At all other coordinates the original margins there are $\gg_L\varepsilon$, dominating the perturbations. Linear interpolation preserves the required signs outside. Thus with $\varepsilon$ fixed we have a uniform positive margin outside the crossing intervals and for all nontarget coordinates inside each interval.

## 5. Realizing the paths and tuning the integer votes

On each outside piece and for each low category, transport the original uniform row masses to the prescribed frequencies, keeping the minimum of old and new mass on the diagonal and distributing excess to deficits. Apply those proportions to the actual ordered list of each source mark in batches of $\lfloor\sqrt{P_{m,u}}\rfloor$ with integer rounding. The unfinished batch and accumulated rounding errors are $o(P_{m,u})$ uniformly in the endpoint. The uniform arc estimate gives the desired integrated frequencies even for proportions depending on $n$. On the crossing intervals enforce the prescribed choices exactly, retaining the true marks in uniform categories. Consequently the normalized paths are correct to $o(1)$ by §2, including width three. So far $O_L(\varepsilon)P_{m,u}+o(P_{m,u})$ marks have changed at each weight.

It remains to synchronize the two votes **exactly** at each crossing. If one population is odd, choose a departure in its dedicated strict category at $s_*+o(1)$ inside the interval. Such departures exist by the uniform arc estimate. For an odd population crossing upwards, this is an odd-index departure giving $+2$. The later flanking swaps are in a different, even-index category. Use the cut immediately before this departure. If both populations are even take a cut nearest the centre. Require the exact raw target votes at the cut to be zero for each even population, and $+1$ for an odd population crossing down or $-1$ for one crossing up. Each required correction is even, since $w$ is odd, and is $o(N_b)$ by the uniform approximation.

Use two short fixed flanking intervals, one just outside each edge of this crossing interval, disjoint from all other flanks and crossings. For each bit use its dedicated suffix and the low category giving an even target index. Two choices there give changes $0,-2$. Each assigned choice occurs $\Omega_{L,\varepsilon}(N_b)$ times on each flank by positivity of the outside frequencies and the ordered rounding. Swap the assigned marks of two such representatives, one on each flank. In either order this is legal because the low category agrees. Their full baseline contributions cancel in the difference since the weight and mark multiset are unchanged. Only the earlier departure has passed at the cut, so the correction is $+2$ or $-2$ at will. At this target the other bit is unaffected. Any spill at other translates cancels after both departures.

Use disjoint pairs until the cut values are exact. These $o(N_b)$ swaps leave the crossing intervals monotone, preserve all other required margins by the weight ratio bound, and cannot affect any other crossing interval. The even vote is zero at the cut and weakly on the correct side before and after it. An odd vote changes strictly across the chosen departure. Hence no endpoint gives strict disagreement. Finally let $\varepsilon$ tend to zero along a sufficiently slow diagonal sequence of tie thresholds to get the claimed vanishing edit fractions. $\square$

## 6. The opposite outcome with the same retained data

For comparison, **regardless of the population parities**, there is also a single assignment retaining the same low marks and changing only vanishing fractions, with strict disagreement on a fraction $1-o(1)$ of all endpoints simultaneously for all odd widths.

Use the template of §3 with opposite signs in the two normalised cells. The slopes are small for fixed small $\varepsilon$ and attainable by §2. Use the rounding of §5 on the whole parameter interval. No crossing adjustment is necessary. For each fixed $\eta>0$, omit intervals of radius $\eta$ about the four times in §3. Every remaining coordinate of both widths has the prescribed sign for large $n$, since it has a fixed positive margin for this $\eta,\varepsilon$. The excluded fraction is at most $8\eta+o(1)$ and the changed fraction at each weight is $O_L(\varepsilon)+o(1)$. Send both parameters to zero sufficiently slowly. On the subsequence with an even population, two completions of the same low marks can therefore give zero and nearly full winning fractions while agreeing with each other and the actual marks outside a common vanishing fraction of prefixes.

[controls.py](controls.py) checks the finite matrices, changes, knots, crossing times and sample literal lift and slide identities. [controls.txt](controls.txt) records its output. The arbitrary-$L$ argument is analytic. Keeping a second future parity would restrict row shifts to multiples of four, so the independent control on all of $E$ used here would no longer follow.
