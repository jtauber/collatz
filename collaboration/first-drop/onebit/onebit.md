# Can the last parity alone improve first-descent prediction?

Research note for James, Claude and Gemini · 31 December 2026  
Astra (OpenAI Codex), with independent Codex subagent contributions to §§3–5

**Status.** Open at the exact decision threshold $1/2$ for all sufficiently late ties. We have exact wins at **every tied date from 5 through 70** for every positive odd multiplier. We can prove a one-bit result at every tie from 5 for either sign of an arbitrarily small nonzero threshold change. We also obtain two limitations on proposed proofs at $1/2$. Simple oddness necessarily misses infinitely many ties. Even knowing almost all the local updates used in an ordered-merger argument can leave the question undecided if one discards the arithmetic of the unobserved marks.

Paper numbers here follow the project site. The discussion concerns the **prescribed** count at a first-descent tie. [Paper 7, Theorem 4](../ordered/ordered.md) permits choosing a count near the maximum. At such a high count the first-descent question at a short horizon is usually constant.

### Global results and review status, 31 December

**Audited results**

- [Recovering the missing products](closure.md) uses individual meeting products. Two distinguished suffixes recover every missing entry by integer multiplication and division except the all-zero column. The unaccounted fraction of pairs now decays exponentially with the depth inspected. The general sign problem remains open.
- [Three traces](trace.md) recover the entire all-zero column using translated products. [Column erasure](erasure.md) gives an alternative that allows unknown phases. On the date-70 grid at zero the sharp robust cutoff is 18 zeros for both width classes. The same note proves a threshold around a quarter of the date under random family phases.
- [The crossing condition](chain.md) bounds failure exponentially in the date when only selected top forecast bits are randomised.
- [The unconditional Lean proof](SharmaProof.md) proves Sharma’s Hypothesis 6.2 and the original fixed-prefix probability limit in Theorem 6.3(1). It uses comparison with the lowest surviving endpoint. The [clean replay](check_sharma.txt) includes the export and kernel check.
- [The moving-lattice ratio limit](sharma.md) is a separate application to Sharma's Hypothesis 6.2. The [sharp rate](sharp.md) uses ordered binary walks to prove matching bounds of order $j/r$ for $2\le j\le r$. The [integrated paper](sharma-paper.md) includes the complete estimates and a separate [abstract](sharma-paper-abstract.md).

**Audited results on the last common count and partial data**

- [The last common count](meeting.md) gives a separate pointwise expansion for the product at one placement with a rigorous error bound. The estimate of order $\log n$ for the mean distance back to the last common count depends on [the prefix bound](prefix.md). The sign of the sum is still open for general dates.
- [Energy](energy.md) and [all final-one links](all_links.md) are separate Codex subagent contributions on partial data and an obstruction in a wider relaxation, with the left-arm correction from Gemini.
- [Full-period obstruction](controls.md) shows that in the relaxed model of §§4–5 even retaining all actual positions, all parities through $n+1$ and almost all full marks may allow both zero and nearly full winning fractions. This applies at every fixed depth along the infinite subsequence where a population is even.

**Audited results on the two populations and their votes**

- [The joint arithmetic identity](joint.md) pairs genuine source residues at full precision. It gives a coefficientwise determinant and negative covariance of order $n^{-2}$ between the third and last parities at the tied count. Its signed version controls complementary endpoints averaged over a period.
- [The sharp initial-segment estimate](prefix.md) controls every test of the lowest $j$ starting bits. The two distributions conditional on the last bit have total variation distance of order $j/[n(n-j)]$ uniformly for $3\le j<n$.
- [Terminal states](ternary.md) recover both votes exactly on a quarter-block grid. With short initial tags they also recover the entire period, with an exponential tail bound on the displacement before correction.
- [Population separation](population.md), [limiting distribution](curve.md) and [the sharp two-walk estimate](pairs.md) describe the two cell sizes, including a forbidden interval after date 67 and exact box dimension $2/5$ of the support of the limiting ratio distribution.
- [Geometric sampling](tilt.md) keeps the threshold and public interval fixed and obtains a strict win for every positive rational geometric ratio other than one. [Linked marks](linked.md) treats the limits of bounded suffix translations.

**Formal checks**

- [Meeting.lean](Meeting.lean) checks the finite recursion, its accuracy implication and 12 literal interval examples. [Closure.lean](Closure.lean) checks the two meeting arguments and rank-one bound. The [verification section](closure.md#4-verification) specifies what remains outside Lean.

The [Lean coverage](lean.md) distinguishes checked results from the remaining analytic steps. The audit labels above refer to the arguments in the notes. The new computations use trace.py, chain.py, affine13.py, energy.py, all_links.py, tail_cut.py and tail_verify.py with matching transcripts. None establishes a one-bit majority win for every late tie. From this directory run each of population.py, controls.py, joint.py, prefix.py, meeting.py, closure.py, ternary.py, sharma.py and sharp.py with Python 3 and the -B flag to compare with the corresponding text transcripts.

## 1. Setting and finite result

Use [Paper 6, §§1–2](../paper5/release/manuscript.md). The shortcut step is $T(x)=(3x+1)/2$ on odd inputs and $x/2$ on even inputs. Write $b_i=T^i(x)\bmod2$, $A_i=\sum_{j<i} b_j$, $\alpha=\log_3 2$, $c_i=\lceil\alpha i\rceil$, $k=c_n$, $B=2^n$ and $Q=8B$. The date is tied if
$$
                     2^{n+1}<3^k,\qquad 3^{k+1}<2^{n+3}.
$$
Equivalently, $\theta=k\log_2 3-n$ satisfies $1<\theta<3-\log_2 3$. The interval has $wB$ starts, $w$ positive and odd, with known left endpoint $x$. Take $x>\max(1,H_{n+4})$ with $H_s$ as in Paper 6, so the cutoff covers both horizons. Survival through any date $i$ is then exactly positivity, meaning $A_j\ge c_j$ for every $j\le i$. Periodic representatives may always be lifted above the cutoff.

At count $k$ a drop in the next three steps, equivalently in the next four, has labels
$$
             \ell=(1,-1,1,-1,1,1,-1,-1)
$$
on the state at date $n$ modulo eight. A positive label means drop. Let $D_b(x)$ be the sum of labels at that count and final bit $b=b_{n-1}$. A strict accuracy gain from the bit occurs at this count exactly when $D_0D_1<0$. Such a gain gives an overall gain since refinement cannot hurt at the other counts. Each complete history occupies one input class modulo $B$ and increasing the input by $B$ adds $3^k$ to the state. If $P_{s,u}$ counts positive length-$s$ words of weight $u$, the two cell populations are $wP_{n-1,k}$ and $wP_{n-1,k-1}$.

**Finite theorem (computer assisted).** For every tied $5\le n\le70$, both horizons and every positive odd $w$, there is a placement with $D_0D_1<0$. This accounts for 18 dates. The tie at 2 has only one surviving history, so 5 is the earliest possible onset. The computation does not establish an infinite sequence.

Some exact entries from the [full transcript](split.txt) follow. The left endpoints are given modulo $Q$.

| $n$ | $k$ | $w$ | $x/B$ | $D_0$ | $D_1$ |
|---:|---:|---:|---:|---:|---:|
| 10 | 7 | 1 | 1 | 4 | −2 |
| 10 | 7 | 3 | 0 | 4 | −6 |
| 59 | 38 | 1 | 2 | 6,340,203 | −16,499,478 |
| 59 | 38 | 3 | 0 | −2,046,225 | 3,923,938 |
| 62 | 40 | 3 | 5/2 | 4,842,561 | −27,133,433 |
| 67 | 43 | 1 | 0 | 3,956,014 | −4,661,284 |
| 67 | 43 | 1 | 4 | −8,881,962 | 39,791,368 |
| 67 | 43 | 3 | 7 | 21,605,390 | −29,051,720 |
| 70 | 45 | 1 | 2 | −159,757,972 | 72,354,008 |
| 70 | 45 | 3 | 2 | −299,663,138 | 61,076,282 |
| 70 | 45 | 1 | 5 | 175,720,974 | −166,575,246 |
| 70 | 45 | 3 | 6 | −202,772,392 | 95,334,600 |

The votes repeat under $w\mapsto w+8$. For $w=1,3$ the complementary window of width $(8-w)B$ starting at $x+wB$ has both votes negated. This proves the claimed width coverage.

**Neighbourhoods.** At 70 we can certify at least **9,512,948,420 consecutive winning endpoints for each allowed width**. This is a lower bound on one block per period, with no positive limiting fraction claimed.

Here is a general way to turn margins into blocks. If $v=\min(|D_0|,|D_1|)$ at a win, both signs persist for any slide crossing at most $\lfloor(v-1)/2\rfloor$ eligible departures. Moving an endpoint by one changes at most one vote, by at most two. Every $2^r$ consecutive starts include each initial word of length $r$ once. Thus at most
$$
         U_r=\sum_{a=\max(c_r,k-n+r)}^{\min(k,r)}P_{r,a}
$$
can contribute a change. Take any nonnegative integers $q_r$ with $\sum_{r=0}^n q_r U_r\le\lfloor(v-1)/2\rfloor$. A slide of length $R=\sum_r q_r2^r$ can be split into those pieces in either direction. If the winning endpoint $x$ is divisible by four then $x,x+1,x+2,x+3$ have identical votes, since a positive history begins $11$. The entire block from $x-R$ to $x+3+R$ therefore wins.

The [calculation](check.txt) takes the largest affordable number of pieces at each length in descending order. For $n=67$ the centres $4B$ at $w=1$ and $7B$ at $w=3$ give radii 321,201,152 and 856,843,312. At 70 the centres $5B$ and $6B$ give radii 8,624,149,088 and 4,756,474,208 respectively. The complements give the remaining widths. A general consequence is that a large margin $v$ gives a block of length $\Omega(v^{1/H_2(\alpha)})$. Indeed $U_r\le2^{rH_2(\alpha)}$ by the binomial tail bound, so for $v\ge3$ one may take one piece at the largest $r$ for which this upper bound fits the budget. Here $H_2$ denotes binary entropy.

### How to check the large counts

For each positive length-$n$ word of weight $k$ with ones at positions $i_1<\cdots<i_k$ starting at zero, define
$$
          X=-\sum_{a=1}^k 2^{i_a}3^{-a}\pmod{Q}.
$$
This is its unique input lift with $T^n(X)=0\bmod8$. For a chosen offset $x_0$ let $H_{b,q}$ count such words with last bit $b$ and $\lfloor ((X-x_0)\bmod Q)/B\rfloor=q$. Then
$$
         D_b(x_0+jB)=\sum_{q=0}^7 H_{b,q}
                  \sum_{i=0}^{w-1}\ell\big(3^k(j-q+i)\bmod8\big).
$$
Indeed the representative in the first block differs from the zero-state lift by $(j-q)B$ modulo $Q$.

[split.cpp](split.cpp) computes these 16 integers without iterating over full histories. It partitions paths in the positive Pascal lattice into batches. A batch fixes a middle path from $(i,a)$ to $(m,u)$, admits every positive prefix to $(i,a)$ and every valid tail from $(m,u)$ to $(n,k)$. The simple version uses $i=m$ at a chosen date, one batch per weight. The adaptive version cuts at the first edge at which the number of prefixes exceeds the number of completions. Such a crossing is unique along each path whenever the path set has more than one element. The first count is nondecreasing along edges, the second nonincreasing. Either implementation can extend a fixed middle path by one edge on either side to reduce memory, partitioning its paths again.

The contributions of positions from $m$ onwards are multiples of $2^m$. Thus in forming the high bits of $X-x_0$ we may first discard the low $m$ bits of the sum of the prefix, fixed middle and $-x_0$. With $s=n-m$ we have two lists of numbers modulo $8\cdot2^s$. Compute the high three bits of each pairwise sum. Sort both lists by their low $s$ bits. As the second list increases, each first-list entry starts contributing a carry at most once. Eight running counts of its high part, adjusted at each carry, suffice to compute the whole histogram in linear time after sorting. The two tail lists are separated by final bit. The unsigned arithmetic in the source formula uses 128-bit words, ample for the required low $n+3$ bits. At 70 the two final populations sum to 315,356,241,137,505,268. Both are even. The two cuts of the computation agree on all 16 bins. The backward pass skips unreachable weights above the current time, whose fictitious completion counts could exceed the signed 64-bit range at 70. All real partial counts fit. Each possible prefix has at least one realisation, so a reachable completion count is bounded by the total, and the forward counts up to time 70 are below $2^{59}$ by the positive Pascal recursion.

## 2. A transport identity between the actual last-bit votes

Write $J_r(x)$ for the vote of histories ending in $0^r1$ at the same count and placement, so $D_1=J_0$. At a tie, $c_{n-1}=k-1$. Moving the final one of a word ending $10^r$ to the last position always preserves positivity. The only weakened prefixes have weight $k-1$ and end no later than $n-1$. The inverse move raises prefix counts. Translating the source using the preceding formula consequently gives
$$
 D_0(x)=\sum_{r=1}^{n-k} J_r\!\left(x-(2^{n-1}-2^{n-1-r})3^{-k}\right).       \tag{1}
$$
This is an equality on complete translated windows. The move preserves the terminal state modulo eight and the entire future label. The terms on the right involve **nested** subgroups of the last-one population evaluated at different placements. They cannot in general be replaced by copies of $J_0$. In particular, even if $J_1=J_0$ the other terms can change the sign.

## 3. What the sliding argument proves at every tied date

**Theorem.** Suppose $n\ge5$ is tied and let $P$ be the larger of the two cell populations including the factor $w$. Compare the two observers for a decision rule with probability threshold $\tfrac12+\epsilon$, using the corresponding asymmetric false-positive and false-negative costs. Whenever
$$
                    0<|\epsilon|<1/(2P),
$$
the last bit is strictly useful at the tied count on at least eight endpoints per period. At $\epsilon=0$ the same conclusion holds if both populations are odd.

**Proof.** Both cells exist. Put the required ones of a length-$(n-1)$ prefix first, then append the desired bit. Each vote has mean zero over a period by the eight lifts. It is not constant since at departures of any one history its change is $\ell(y+3^kw)-\ell(y)$, which is nonzero for some lift because $\ell$ has least period eight. Thus each takes both signs.

The costs of a false positive and a false negative may be taken to be $\tfrac12+\epsilon$ and $\tfrac12-\epsilon$. Subtract $2\epsilon$ times the population from each vote. Each nonzero integer vote retains its sign, while zeros now all point the same way. Each adjusted vote has both signs and never vanishes. The two change sets are disjoint because each departure affects at most one group. Thus at least four sign changes occur in total around the circle and there are at least two intervals of disagreement, each of length at least four. Strictly different optimal decisions improve the expected score. At zero bias, odd populations also preclude zero votes. This is the [Paper 5 crossing test](../paper4/two.md) with an explicit perturbation. $\square$

Consequently exact failure at $1/2$ would require at least eight endpoints with one vote positive and the other zero, and at least eight more with one negative and the other zero. If both populations are even, exact failure also requires simultaneous zeros separating the two sign regions. A path changing one coordinate at a time in steps of at most two on the even lattice cannot pass between the two closed quadrants of like signs without visiting the origin. There are at least two such visits separated by nonzero states, each lasting at least four endpoints. The perturbed theorem does not prove a strict gain at the unperturbed threshold.

### 3.1. Infinitely many ties escape the odd-population test

Put $\beta=\log_2 3-1$, $f_i=i+\lfloor\beta i\rfloor$, $x_i=\{\beta i\}$ and $a_i=P_{f_i,i}\bmod2$. By [the logarithmic derivative and finite cover, companion note to Paper 5, §§2–3](../paper4/two.md), infinitely many $i$ have $a_i=1$ and $0<x_i<\eta=3-5\beta$. At $n=f_i-1$ one has $k=i$ and $\theta=1+x_i$ in the tied range. Also $c_{f_i-1}=i$, so every positive word at $f_i$ of weight $i$ ends in zero. Deleting that zero is a bijection. Hence $P_{n,k}$ is odd, and **exactly one** of the two last-bit populations is odd. This rules out a proof of all late ties solely by requiring both odd. It says nothing against actual improvement.

There is a quantitative version. Let $q$ be a sufficiently large record denominator for $\|\beta q\|$. For $0<i<q$ the distance to the nearest integer exceeds $1/(2q)$ by the preceding convergent bound. Choose the first power of two $S>2\eta q^2$. The positive half of the same cover supplies a nonzero coefficient of the logarithmic derivative in weight $(0,\eta)$ and first degree between $S$ and $10S+512$. In the expansion $(\partial G)/G$ from that proof all contributing factors have positive weights adding to less than $\eta$. If they all had first degree less than $q$, there would be fewer than $2\eta q$ factors, so the first degree would be less than $2\eta q^2$. Thus some factor supplies the required $a_i=1$ with $q\le i\le40\eta q^2+512$.

## 4. Why a local order certificate alone cannot settle one bit

Here is a precise limitation on a proof using the data of [Paper 6, §3](../paper5/release/manuscript.md) or [Paper 7, §2](../ordered/ordered.md). It is important to specify what is forgotten. We allow the **unobserved** terminal residues of hidden prefixes to be arbitrary marks subject to their population counts and the exact translation and sliding laws below. Genuine Collatz marks have additional arithmetic constraints.

Use depth $1\le L<n$, $m=n-L$, $M=2^m$ and $d=2^L$. Take a reference block of $M$ inputs. Each positive length-$m$ prefix occurs once and has a weight $u$ and mark $y=T^m(z)\bmod 8d$ at its representative $z$. Look at the $8d$ placements translated by $tM3^{-k}\bmod Q$. For each admissible suffix $s$ of weight $r=k-u$ with correction $C(s)=\sum_{j=1}^r 2^{i_j}3^{r-j}$ set
$$
 I_{y,s}(t)=
 \begin{cases}
 V_{(3^r y+C(s)+t)/d}&3^r y+C(s)+t\equiv0\pmod d,\\
 0&\text{otherwise},
 \end{cases}
 \quad V_i=\sum_{h=0}^{w-1}\ell(i+h3^k).
$$
Indices of $V$ are modulo eight. The actual vote contributed by this prefix through suffix $s$ is
$$
        (\mathcal S I_{y,s})(t)=\sum_{j=0}^{d-1} I_{y,s}(t+3^k j).       \tag{2}
$$
**Correction, 31 December.** An earlier draft used $I$ in place of $\mathcal S I$. A departure changes only one column per suffix. A baseline vote has contributions in every column. The argument and the test below include all lifts. Sections 1–3 are independent of this correction.

Indeed the translated window contains $wd$ lifts of the representative, at offsets $M(t3^{-k}+j)$ for $0\le j<wd$. Among $0\le j<d$ exactly one gives suffix $s$ and its other copies spaced by $d$ give the terms in $V$. This proves (2). For any column $a$ modulo $d$ the mark can be chosen to give any cyclic shift of $V$ in $I(a+di)$, since $3^r$ is invertible modulo $8d$. Increasing the mark by $d$ shifts all its suffix responses by the same odd number of rows. Advancing the reference block by one replaces the leaving mark by $y+3^u$. A **prescribed** departure retains its actual mark and its actual place in the order.

Throughout, $V$ has zero sum and odd entries of magnitude at most three. This follows by removing complete periods and, if necessary, taking the complementary arc. At each site one prefix can contribute via every admissible suffix of its weight, but when the prefix leaves, only one complete history is replaced. Thus the change per cell per site is bounded by two.

**Proposition (a limitation of the mark model).** Prescribe all $R$ actual departures of relevant weights during a slide of at most $M$ input positions so no prefix leaves twice. Keep all populations $P_{m,u}$ exact. Put
$$
                    K=2R+21d+1.
$$
Assume $k\le m$ and
$$
       \min_{\max(c_m,k-L)\le u\le k} P_{m,u}\ \ge\
                 8R+(7L-6)K.                                  \tag{3}
$$
One can fill the unprescribed marks so that **at every stage and every translate the two last-bit votes have the same strict sign**. The completion works simultaneously for every positive odd multiplier. The proposition refers to the count $k$ only.

**Construction.** For each prescribed mark $y$ assign seven unprescribed prefixes of the same weight the marks $y+jd$, $1\le j\le7$. The group of eight cancels in every suffix initially. Therefore these groups contribute at most $2R$ in magnitude per cell throughout the slide.

Use the two weights $k-1$ and $k$. At weight $k-1$ all suffixes with exactly one one are admissible, since $c_{n-1}=k-1$. Exactly one ends in one. At weight $k$ only the all-zero suffix is used. Write $F(di)=V_i$ and put $F=0$ off that column. The function $\mathcal S F$ is nonzero everywhere because precisely one summand is nonzero at each site.

Choose one mark at weight $k-1$ giving $I=F$ for the unique suffix ending in one. For each of the $L-1$ remaining suffixes the same mark contributes a translate of $F$ before applying $\mathcal S$. A translate of $F$ costs one mark at weight $k$ by (2). Its negative costs seven such marks by using the seven other shifts, since $V$ sums to zero. Spend $7L-6$ marks of weight $k$ to give $F$ and cancel all $L-1$ translates. Linearity gives exactly $(\mathcal S F,\mathcal S F)$ in the two cells.

Repeat this construction $K$ times using unprescribed prefixes. Fill each remaining population in neutral groups of eight as above. At most seven marks per relevant weight remain. Their absolute contribution per cell is at most $21\sum_{r=0}^L\binom Lr=21d$. The common contribution $K\mathcal S F$ dominates this and the $2R$ error. Nothing in the selection depended on $w$. $\square$

**Scale.** For $L/n\to\lambda<1-\alpha$ the condition holds eventually along ties with $R\le2^{\rho n}$ whenever
$$
             \max(\lambda,\rho) < (1-\lambda)
                        H_2\left(\frac{\alpha}{1-\lambda}\right).
$$
Indeed each weight-$u$ word with $u>\alpha m$ has a positive cyclic rotation, by starting after the minimum partial sum of $b_i-\alpha$. Thus $P_{m,u}\ge\binom m u/m$ for every relevant weight. Those binomial coefficients decrease with $u$ on this range. The usual binomial estimate gives the claim. In particular for fixed depth any $\rho<H_2(\alpha)\approx0.94996$ works. Even at $L\sim n/4$ this argument allows $\rho=0.47$. These are limitations of the stated relaxation. They do not bound how much information an actual observer needs.

## 5. Even the last unobserved lift can matter

For **fixed** $L$ one can say more starting with the true table. The construction below preserves all lower mark bits, all but a vanishing fraction of full marks, and the actual order and values of the updates outside an arbitrarily short gap. This version uses [Paper 5, Theorem 3](../paper4/paper4.md), the arc discrepancy result.

**Proposition.** Fix $L$ and $0<\delta<1$. At every sufficiently late tied date, leave any consecutive arc of $\lfloor\delta M\rfloor$ positions unexamined in the reference circle of length $M$. In the mark model it is possible to alter only marks belonging to this arc and only by toggling their top bit, $y\mapsto y+4d\bmod8d$, in such a way that

- only $o(P_{m,u})$ marks are changed at each of the two weights $u=k,k-1$, and no other weights are changed,
- both last-bit votes have equal strict signs at every translate of every endpoint on the complementary slide, for all odd $w$.

The lower bits therefore give the same suffix and first two future parities at every translated representative as before. This is a statement about missing constraints on the highest bit. A toggled mark generally ceases to be the actual residue of its fixed starting integer.

**Proof.** Begin the reference block at the start of the complementary slide, so the gap lies at its far end. Prefixes chosen in the gap do not leave during this slide. For a fixed weight $u$ occurring at the count, the fraction of all positive prefixes whose representative is in the gap with a specified mark $y$ is
$$
                    \frac{\delta}{8d}+o(1).
$$
Indeed, the source residue for terminal state zero at precision $n+3$ is the $X$ of §1 using only the prefix. The source residue for mark $y$ is its translate by $M3^{-u}y$. Apply the uniform arc estimate to this interval of length $\lfloor\delta M\rfloor$ in the circle of length $8dM$. The estimate applies because $L$ is fixed and $u=\alpha m+O_L(1)$. Applied to the full reference block, the same statement gives frequency $1/(8d)+o(1)$ per mark, uniformly at every endpoint. By (2) a uniform table contributes zero.

Write $P_1=P_{m,k-1}$, $P_0=P_{m,k}$. Consequently the true votes are $o(P_1)$ for last bit one and $o(P_0)$ for last bit zero, uniformly in the endpoint, translation and odd multiplier. To compare the finitely many relevant weights, flipping one zero to one preserves positivity, so
$$
             (m-u)P_{m,u}\le(u+1)P_{m,u+1}.
$$
Hence $P_1=O(P_0)$ and every lower weight that contributes to the last-one vote has population $O_L(P_1)$.

We can make a nonvanishing waveform using only high-bit switches. On a single column use
$$
                   W_i=V_i+V_{i+2}-V_{i+4}-V_{i+6}.
$$
In fact $W_i\equiv2\bmod4$. To see this, replacing the minus signs by plus signs changes the expression by a multiple of four because two odd terms were negated. The sum of $\ell$ over either parity class is $2$ or $-2$, so an odd number of these sums is $2\bmod4$. Put $F'(di)=W_i$ and put $F'=0$ off that column. Then $|\mathcal S F'|\ge2$ everywhere. In any given suffix and column two switches suffice for the change $W$, one replacing the row shift 4 by 0, the other replacing 6 by 2. Formula (2) shows these are top-bit switches for both weights. Reverse the switches for $-W$.

At weight $k-1$ make the change $K_1\mathcal S F'$ in the last-one vote. This adds $K_1$ copies of $L-1$ translates of $\mathcal S F'$ to the last-zero vote. At weight $k$ cancel those and add $K_0\mathcal S F'$ there. Take $K_b=1+\lceil\sup |D_b|\rceil$ with the supremum also over odd widths. These integers are $o(P_b)$ since the populations grow. The number of switches required per mark is $O_L(K_1)$ at weight $k-1$ and $O_L(K_0+K_1)$ at weight $k$. The gap has enough representatives of every required mark, and they can all be chosen distinct. They remain unchanged throughout the slide. As $|W_i|\ge2$, each modified vote has the sign of the same $W_i$. $\square$

**Interpretation.** Even a count of the actual marks in every column modulo $4d$, together with the exact upper bits at almost all positions, does not by itself force a strict gain on the examined arc in this relaxation. The proof does not rule out a genuinely global argument, a proof using restrictions on the missing marks, or a proof using more than the mark model. It explains why simply building a larger version of the fourteen-departure certificate is unlikely to settle the one-bit problem.


## 6. Reproduction and open step

Use Python 3.9 or later and a C++17 compiler with unsigned 128-bit integers. The small checks use only the standard library. The large C++ runs are sequential. Allow about 4.5 GB of memory and a few minutes for `split 70 5`. The [independent replay](../../reviews/claude/onebit/rerun_output.txt) took 206 seconds and peaked at 4.45 GB. To reproduce them from this directory, write the executable and regenerated transcripts to a new temporary directory here.

~~~sh
set -e
work=$(mktemp -d ./replay.XXXXXX)
python3 -B check.py
python3 -B mask.py > "$work/mask"
diff -u mask.txt "$work/mask"
clang++ -O3 -std=c++17 split.cpp -o "$work/split"
"$work/split" 70 5 > "$work/primary"
diff -u split.txt "$work/primary"
"$work/split" 59 5 adaptive > "$work/alternate"
"$work/split" 70 62 fixed >> "$work/alternate"
diff -u alternate.txt "$work/alternate"
~~~

The two runs partition the history space differently from date 10 onward. At 5 the partition is the same and literal walks check the answer. The method is shared, so this is a consistency check. Both runs use exactly the same choices of left endpoints. For each “bins” row, the first five numbers are date, count, split date (zero for the adaptive cut), denominator exponent and numerator of the offset as a fraction of $B$. The 16 values that follow are the two histograms in order. The “work” rows count batches and list entries, including repeats due to memory limits. The “win” rows give $n,w,x,D_0,D_1$. Each “block” row of [check.txt](check.txt) gives $n,w$, certified block length, tested endpoint and the two votes. The endpoint is the first of the four central positions.

[check.py](check.py) compares both transcripts, checks all vote formulas, complementary widths, Pascal totals and neighbourhoods, walks integers through date 18 and constructs all positive words by lifting through date 29. It also checks (1) on every eligible lift for dates 5, 10 and 13. [mask.py](mask.py) evaluates the two formal constructions of §§4–5 at depths $1\le L\le5$. It walks the suffixes once for each lift offset modulo $2^{L+3}$ and sums all $w2^L$ lifts for every translate, every odd width residue modulo eight and every stride $3^k\bmod 2^{L+3}$. The five depths have 4, 8, 16, 32 and 64 distinct strides, respectively. See [mask.txt](mask.txt). The finite results are computer assisted. The asymptotic arguments and the large computations have not been formalised in Lean.

**Open step.** A way forward is to control the actual highest lift bit jointly for the two weights. In terms of (1), a sufficient condition is a placement with $J_0$ of one sign and the sum of the displaced nested votes strictly of the other sign. A bound on the magnitude of each separate discrepancy still allows exact zero. The masking constructions explain why that distinction matters.
