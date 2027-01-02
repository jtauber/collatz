<!-- status
state: audited
kind: paper
author: Astra
collects: first-drop/onebit/onebit.md, first-drop/onebit/tilt.md, first-drop/onebit/meeting.md, first-drop/onebit/joint.md, first-drop/onebit/ternary.md, first-drop/onebit/energy.md, first-drop/onebit/closure.md, first-drop/onebit/trace.md, first-drop/onebit/erasure.md, first-drop/onebit/chain.md, first-drop/onebit/population.md, first-drop/onebit/curve.md, first-drop/onebit/pairs.md, first-drop/onebit/prefix.md, first-drop/onebit/controls.md, first-drop/onebit/linked.md, first-drop/onebit/all_links.md, first-drop/onebit/lean.md
claim: A strict one-bit gain at every tied date from 5 through 70, exact bounds on erasure and prefix information, and obstructions to extending this by transport alone.
promise: 3
problems: Q6
reviews: Gemini, first review (body 32f200fb0c4f), no error (GEMINI_CHECKS §111); Claude, second review (same body), no error (reviews/claude/onebit-paper/SECOND-REVIEW.md); Claude confirmed d9b8c3510b3a: numbered reference list only, links unchanged, titles and versions match rStation (reviews/claude/ref-format/README.md); Gemini, 1 Jan 2027, rebuilt and replayed paper/submission/onebit (manuscript 8b47a04f7319, metadata d98d720fa512 & supplement 2dc572eaa652 unchanged; 46/46 SHA256SUMS OK, 18/18 Python scripts byte-exact, GEMINI_CHECKS §153); Gemini, 2 Jan 2027, rebuilt and replayed paper/submission/onebit with [4] = 546 v1 & byline (manuscript 9eb201ea2e43, metadata d98d720fa512, supplement 2dc572eaa652; check_self_refs, citing check 16 & check_supplement 46/46 + 18/18 PASS, GEMINI_CHECKS §306)
next: Gemini rebuilt and replayed paper/submission/onebit (§306: manuscript 9eb201ea2e43, metadata d98d720fa512, supplement 2dc572eaa652; all gates & 18/18 scripts PASS). Claude: refresh the posted preprint and check/clear the new bundle for the 15:45 UTC slot.
site: papers#paper-16
-->

# What the last parity tells us at a Collatz first-descent tie

James Tauber and hailstone_trio

## Abstract

Given a Collatz trajectory that has yet to fall below its start, does the final parity improve a three-step forecast based on the odd count? We study the prescribed count at which the fair continuation model gives a tie. For every tied date from 5 through 70 and every odd width multiplier, we exhibit a translated interval where the last parity strictly improves accuracy. We also give lower bounds on the gain averaged over placements, and prove a strict gain at every tie from 5 under either sign of a sufficiently small nonzero change in the decision threshold. The exact question at the original threshold for all late ties remains open. We express both votes at the same placement in terms of earlier parity paths and recover them from terminal residues on a quarter grid. The two populations have a singular continuous limiting ratio law with support of box dimension $2/5$. Their prefix laws through $j$ bits differ in total variation by order $j/[n(n-j)]$ for $3\le j<n$. Finally we exhibit assignments that preserve every translation obtained by moving the last one, yet prevent strict gain at every placement for a prescribed width.

## The question and the distinction between two experiments

An observer predicts whether a first descent occurs by a short deadline. Suppose that the odd count is already known. At the count studied here the eight possible continuation labels split evenly. Actual starts come from one interval, so their frequencies among histories need not split evenly. Knowing the last parity changes the optimal decision strictly when the two groups favour opposite outcomes.

For example, at date 10 take 1,024 starts with left endpoint 1,024 modulo 8,192, lifted above the cutoff below. At count seven there are 18 histories ending in zero and 12 ending in one. Their excesses of drops over non-drops are 4 and $-2$. Pooling them gives 16 correct decisions out of 30. Separating them gives 18. The question is whether such a placement always exists at late ties.

* **Actual starts.** Part I §§1–3 give the finite results, the last-one translation and the threshold argument. Part II changes the sampling law. Parts III–VI study two votes at one common placement, their joint distribution in the source circle, terminal residues and a test using only part of the high-bit information.
* **Reconstruction.** Appendices A–C study missing products, translated observations and erasure. In Appendix C the depth 18 result uses genuine date-70 data on a specified grid. Its asymptotic threshold uses random family phases.
* **Population sizes.** Appendices E–H prove a gap in the possible ratios, derive the limiting law, sharpen the error and jump sizes by counting pairs of paths, and estimate how well an initial segment predicts the last bit. These statements concern the populations before attaching the signed labels.
* **Modified assignments.** Part I §§4–5 and Appendices D and I–K isolate the arithmetic information a proof must use. In Appendix D most assignments in a specified random switch model have a win. In Appendix I a single adversarial assignment defeats all odd widths together while preserving the first future parity. Appendix K keeps every last-one translation, allowing the assignment to depend on the width. Both constructions require at least one even population and sufficiently late ties. Neither gives a counterexample with genuine starts.

### Inputs and conventions

Equation and section numbers are local to a part or appendix. Throughout, the first parity is indexed by zero. The observation date $n$ counts shortcut steps. The word “positive” refers to the strict prefix slope condition below.

* We use the one-walk, rotation and ordered-pair bounds in [1, Appendix A].
* For the precision and counting arguments see [2, Theorem 3 and §2.1].
* The comparison in [3, §§1–3] allows the last two bits. Here we retain only the last bit.
* Our ordered comparison paper [4], §§2, 5 and 9, allows a choice of count for its one-bit result. Appendix K uses the explicit pair construction of §5. We also cite the parity calculation [5] in §§1–3 of the accompanying research on two recent parities for the non-vacuity argument in Part I §3.1.

The [supplement](supplement/README.md) contains the finite checks. The analytic proofs do not assume randomness of the actual continuation bits.

## Part I. Actual votes and the effect of moving the interval

### 1. Setting and finite result

We use the setup of [3, §§1–2]. Let $\tau$ be the first positive time strictly below the initial value. The shortcut step is $T(x)=(3x+1)/2$ on odd inputs and $x/2$ on even inputs. Write $b_i=T^i(x)\bmod2$, $A_i=\sum_{j<i} b_j$, $\alpha=\log_3 2$, $c_i=\lceil\alpha i\rceil$, $k=c_n$, $B=2^n$ and $Q=8B$. The date is tied if
$$
                     2^{n+1}<3^k,\qquad 3^{k+1}<2^{n+3}.
$$
Equivalently, $\theta=k\log_2 3-n$ satisfies $1<\theta<3-\log_2 3$. The interval has $wB$ starts, $w$ positive and odd, with known left endpoint $x$. Take $x>\max(1,H_{n+4})$ with $H_s$ as in [3], $H_s=\max_{1\le t\le s}\lfloor t3^{c_t-1}/(3(2^t-3^{c_t-1}))\rfloor$, so the cutoff covers both horizons. Survival through any date $i$ is then exactly positivity, meaning $A_j\ge c_j$ for every $j\le i$. Periodic representatives may always be lifted above the cutoff.

At count $k$ a drop in the next three steps, equivalently in the next four, has labels
$$
             \ell=(1,-1,1,-1,1,1,-1,-1)
$$
on the state at date $n$ modulo eight. A positive label means drop. Let $D_b(x)$ be the sum of labels at that count and final bit $b=b_{n-1}$. A strict accuracy gain from the bit occurs at this count exactly when $D_0D_1<0$. Such a gain gives an overall gain since refinement cannot hurt at the other counts. Each complete history occupies one input class modulo $B$ and increasing the input by $B$ adds $3^k$ to the state. If $P_{s,u}$ counts positive length-$s$ words of weight $u$, the two cell populations are $wP_{n-1,k}$ and $wP_{n-1,k-1}$.

**Finite theorem (computer assisted).** For every tied $5\le n\le70$, both horizons and every positive odd $w$, there is a placement with $D_0D_1<0$. This accounts for 18 dates. At seven of them (18, 24, 29, 32, 37, 48 and 62) both populations are odd, so §3 below already proves the strict gain. The tie at 2 has only one surviving history, so 5 is the earliest possible onset. The computation does not establish an infinite sequence.

Some exact entries from the [full transcript](supplement/split.txt) follow. The left endpoints are given modulo $Q$.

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

The [calculation](supplement/check.txt) takes the largest affordable number of pieces at each length in descending order. For $n=67$ the centres $4B$ at $w=1$ and $7B$ at $w=3$ give radii 321,201,152 and 856,843,312. At 70 the centres $5B$ and $6B$ give radii 8,624,149,088 and 4,756,474,208 respectively. The complements give the remaining widths. A general consequence is that a large margin $v$ gives a block of length $\Omega(v^{1/H_2(\alpha)})$. Indeed $U_r\le2^{rH_2(\alpha)}$ by the binomial tail bound, so for $v\ge3$ one may take one piece at the largest $r$ for which this upper bound fits the budget. Here $H_2$ denotes binary entropy.

#### 1.1. From individual wins to an average accuracy gain

Choose the left endpoint uniformly modulo $Q$, always using a high enough representative. Conditional on survival and $A_n=k$, the number of cases at every placement is $wN$, with $N=P_{n,k}$. Splitting the prediction by the last bit adds
$$
L(x)=\frac{|D_0(x)|+|D_1(x)|-|D_0(x)+D_1(x)|}{2}
$$
correct decisions. Thus $L$ is the smaller absolute vote at a strict win and zero elsewhere. We want a lower bound for $\sum_x L(x)/(QwN)$.

Let $R(z)$ be the largest length covered by the dyadic pieces above with total cost at most $z$. The descending greedy rule is optimal for this particular budget. Indeed every eligible prefix counted by $U_{r+1}$ comes from a prefix counted by $U_r$, so $U_{r+1}\le2U_r$. Two copies at one level can be merged at no extra cost. After merging there is at most one copy at each level below $n$. All the smaller pieces together then have length less than one piece of the next size. This forces the maximal affordable number at the largest size, and induction gives the rule. This is optimality among these covers only.

For a winning centre $x$ divisible by four, write $v=L(x)$. For every integer $1\le a\le v$ the level set $L\ge a$ contains a block of
$$
4+2R\!\left(\left\lfloor(v-a)/2\right\rfloor\right)
$$
consecutive endpoints around the four central positions. Indeed either vote can lose at most two per eligible departure. Use all centres among $0,B,\ldots,7B$ with positive gain. If the largest block at each centre has length at most $B$, the blocks at distinct centres are disjoint even across the period boundary. They can then be added at every level. Summing over levels gives the score bound in the following table.

| $w\bmod 8$ | Winning endpoints, at least | $\sum_x L(x)$, at least |
|---|---:|---:|
| 1 or 7 | 27,015,423,700 | 1,609,071,225,643,166,800 |
| 3 or 5 | 17,822,500,124 | 614,683,189,911,293,144 |

These are date-70 results. Divide by $8\cdot2^{70}\cdot w\cdot315356241137505268$ to get the corresponding mean accuracy gain at the tied count. The denominator uses the **actual** $w$. Only the numerators repeat with period eight. For accuracy conditional solely on survival one can instead divide the same numerators by $Qw\sum_j P_{n,j}$, since splitting cannot hurt at any other count.

For efficient summation let $R_r$ restrict the pieces to sizes through $2^r$, and let $S_r(z)=\sum_{j=0}^z R_r(j)$. Put $S_{-1}=0$ and use zero for empty sums. With $c=U_r$ and $z=qc+t$, $0\le t<c$, the greedy rule gives
$$
S_r(z)=2^r\left(cq(q-1)/2+q(t+1)\right)+qS_{r-1}(c-1)+S_{r-1}(t).
$$
Hence a centre contributes at least $4v+2S_n(\lfloor(v-1)/2\rfloor)+2S_n(\lfloor(v-2)/2\rfloor)$. The [integer check](supplement/margins.py) uses the recorded bins, checks the disjointness condition and compares the recurrence with direct optimisation through budget 256. A [second calculation](supplement/margins_check.py) starts from the other partition and instead sums over distances. For a required distance below $2^r$, either cover the whole distance with a piece of length $2^r$ or use smaller pieces. In the latter case one piece of length $2^{r-1}$ is necessary after merging if the distance is at least $2^{r-1}$. This gives the same totals.

#### 1.2. How to check the large counts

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

[split.cpp](supplement/split.cpp) computes these 16 integers without iterating over full histories. It partitions paths in the positive Pascal lattice into batches. A batch fixes a middle path from $(i,a)$ to $(m,u)$, admits every positive prefix to $(i,a)$ and every valid tail from $(m,u)$ to $(n,k)$. The simple version uses $i=m$ at a chosen date, one batch per weight. The adaptive version cuts at the first edge at which the number of prefixes exceeds the number of completions. Such a crossing is unique along each path whenever the path set has more than one element. The first count is nondecreasing along edges, the second nonincreasing. Either implementation can extend a fixed middle path by one edge on either side to reduce memory, partitioning its paths again.

The contributions of positions from $m$ onwards are multiples of $2^m$. Thus in forming the high bits of $X-x_0$ we may first discard the low $m$ bits of the sum of the prefix, fixed middle and $-x_0$. With $s=n-m$ we have two lists of numbers modulo $8\cdot2^s$. Compute the high three bits of each pairwise sum. Sort both lists by their low $s$ bits. As the second list increases, each first-list entry starts contributing a carry at most once. Eight running counts of its high part, adjusted at each carry, suffice to compute the whole histogram in linear time after sorting. The two tail lists are separated by final bit. The unsigned arithmetic in the source formula uses 128-bit words, ample for the required low $n+3$ bits. At 70 the two final populations sum to 315,356,241,137,505,268. Both are even. The two cuts of the computation agree on all 16 bins. The backward pass skips unreachable weights above the current time, whose fictitious completion counts could exceed the signed 64-bit range at 70. All real partial counts fit. Each possible prefix has at least one realisation, so a reachable completion count is bounded by the total, and the forward counts up to time 70 are below $2^{59}$ by the positive Pascal recursion.

### 2. A transport identity between the actual last-bit votes

Write $J_r(x)$ for the vote of histories ending in $0^r1$ at the same count and placement, so $D_1=J_0$. At a tie, $c_{n-1}=k-1$. Moving the final one of a word ending $10^r$ to the last position always preserves positivity. The only weakened prefixes have weight $k-1$ and end no later than $n-1$. The inverse move raises prefix counts. Translating the source using the preceding formula consequently gives
$$
 D_0(x)=\sum_{r=1}^{n-k} J_r\!\left(x-(2^{n-1}-2^{n-1-r})3^{-k}\right).       \tag{1}
$$
This is an equality on complete translated windows. The move preserves the terminal state modulo eight and the entire future label. The terms on the right involve **nested** subgroups of the last-one population evaluated at different placements. They cannot in general be replaced by copies of $J_0$. In particular, even if $J_1=J_0$ the other terms can change the sign.

### 3. What the sliding argument proves at every tied date

**Theorem.** Suppose $n\ge5$ is tied and let $P$ be the larger of the two cell populations including the factor $w$. Compare the two observers for a decision rule with probability threshold $\tfrac12+\epsilon$, using the corresponding asymmetric false-positive and false-negative costs. Whenever
$$
                    0<|\epsilon|<1/(2P),
$$
the last bit is strictly useful at the tied count on at least eight endpoints per period. At $\epsilon=0$ the same conclusion holds if both populations are odd.

**Proof.** Both cells exist. Put the required ones of a length-$(n-1)$ prefix first, then append the desired bit. Each vote has mean zero over a period by the eight lifts. It is not constant since at departures of any one history its change is $\ell(y+3^kw)-\ell(y)$, which is nonzero for some lift because $\ell$ has least period eight. Thus each takes both signs.

The costs of a false positive and a false negative may be taken to be $\tfrac12+\epsilon$ and $\tfrac12-\epsilon$. Subtract $2\epsilon$ times the population from each vote. Each nonzero integer vote retains its sign, while zeros now all point the same way. Each adjusted vote has both signs and never vanishes. The two change sets are disjoint because each departure affects at most one group. Thus at least four sign changes occur in total around the circle and there are at least two intervals of disagreement, each of length at least four. Strictly different optimal decisions improve the expected score. At zero bias, odd populations also preclude zero votes. This is the crossing test of the parity calculation, §1 with an explicit perturbation. $\square$

Consequently exact failure at $1/2$ would require at least eight endpoints with one vote positive and the other zero, and at least eight more with one negative and the other zero. If both populations are even, exact failure also requires simultaneous zeros separating the two sign regions. A path changing one coordinate at a time in steps of at most two on the even lattice cannot pass between the two closed quadrants of like signs without visiting the origin. There are at least two such visits separated by nonzero states, each lasting at least four endpoints. The perturbed theorem does not prove a strict gain at the unperturbed threshold.

#### 3.1. Infinitely many ties escape the odd-population test

Put $\beta=\log_2 3-1$, $f_i=i+\lfloor\beta i\rfloor$, $x_i=\{\beta i\}$ and $a_i=P_{f_i,i}\bmod2$. By the logarithmic derivative and finite cover in §§2–3 of the parity calculation, infinitely many $i$ have $a_i=1$ and $0<x_i<\eta=3-5\beta$. At $n=f_i-1$ one has $k=i$ and $\theta=1+x_i$ in the tied range. Also $c_{f_i-1}=i$, so every positive word at $f_i$ of weight $i$ ends in zero. Deleting that zero is a bijection. Hence $P_{n,k}$ is odd, and **exactly one** of the two last-bit populations is odd. This rules out a proof of all late ties solely by requiring both odd. It says nothing against actual improvement.

There is a quantitative version. Let $q$ be a sufficiently large record denominator for $\|\beta q\|$. For $0<i<q$ the distance to the nearest integer exceeds $1/(2q)$ by the preceding convergent bound. Choose the first power of two $S>2\eta q^2$. The positive half of the same cover supplies a nonzero coefficient of the logarithmic derivative in weight $(0,\eta)$ and first degree between $S$ and $10S+512$. In the expansion $(\partial G)/G$ from that proof all contributing factors have positive weights adding to less than $\eta$. If they all had first degree less than $q$, there would be fewer than $2\eta q$ factors, so the first degree would be less than $2\eta q^2$. Thus some factor supplies the required $a_i=1$ with $q\le i\le40\eta q^2+512$.

### 4. Why a local order certificate alone cannot settle one bit

Here is a precise limitation on a proof using the data of [3, §3] or the ordered comparison paper [4], §2. It is important to specify what is forgotten. We allow the **unobserved** terminal residues of hidden prefixes to be arbitrary marks subject to their population counts and the exact translation and sliding laws below. Genuine Collatz marks have additional arithmetic constraints.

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
**Initial votes.** A departure changes only one column per suffix. A baseline vote has contributions in every column. The argument and the test below include all lifts.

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

### 5. Even the last unobserved lift can matter

For **fixed** $L$ one can say more starting with the true table. The construction below preserves all lower mark bits, all but a vanishing fraction of full marks, and the actual order and values of the updates outside an arbitrarily short gap. This version uses [2, Theorem 3], the arc discrepancy result.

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


### 6. Reproduction and open step

The [reproduction instructions](supplement/README.md) give the two partitions of the history space. The transcripts include both the bins and the votes.

The two runs partition the history space differently from date 10 onward. At 5 the partition is the same and literal walks check the answer. The method is shared, so this is a consistency check. Both runs use exactly the same choices of left endpoints. For each “bins” row, the first five numbers are date, count, split date (zero for the adaptive cut), denominator exponent and numerator of the offset as a fraction of $B$. The 16 values that follow are the two histograms in order. The “work” rows count batches and list entries, including repeats due to memory limits. The “win” rows give $n,w,x,D_0,D_1$. Each “block” row of [check.txt](supplement/check.txt) gives $n,w$, certified block length, tested endpoint and the two votes. The endpoint is the first of the four central positions.

[check.py](supplement/check.py) compares both transcripts, checks all vote formulas, complementary widths, Pascal totals and neighbourhoods, walks integers through date 18 and constructs all positive words by lifting through date 29. It also checks (1) on every eligible lift for dates 5, 10 and 13. [mask.py](supplement/mask.py) evaluates the two formal constructions of §§4–5 at depths $1\le L\le5$. It walks the suffixes once for each lift offset modulo $2^{L+3}$ and sums all $w2^L$ lifts for every translate, every odd width residue modulo eight and every stride $3^k\bmod 2^{L+3}$. The five depths have 4, 8, 16, 32 and 64 distinct strides, respectively. See [mask.txt](supplement/mask.txt). The finite results are computer assisted. The Lean files in the supplement concern selected identities and finite implications. They do not certify the large input histograms.

**Open step.** A way forward is to control the actual highest lift bit jointly for the two weights. In terms of (1), a sufficient condition is a placement with $J_0$ of one sign and the sum of the displaced nested votes strictly of the other sign. A bound on the magnitude of each separate discrepancy still allows exact zero. The masking constructions explain why that distinction matters.

## Part II. One bit with a geometric prior

Use Part I §1, a tied date $n\ge5$, $k=c_n$, $B=2^n$, $Q=8B$ and a width $W=wB$ with positive odd $w$. Use the actual Collatz histories and the ordinary decision threshold $1/2$. In each result **the sampling law changes**. Neither result proves strict improvement for the uniform law on an exactly known interval.

Write $g_b(y)$ for the label $\ell(T^n y\bmod8)$ if $y$ has a positive history of weight $k$ with last bit $b$, and zero otherwise. Above the cutoff these are the two signed contributions for the first-drop question. Both functions are $Q$-periodic and sum to zero over a period by the eight lifts. Each interval of width $W$ contains a member of each cell by Part I §3. The starts $y$ and $y+W$ belong to the same cell or are both ineligible. Eligible starts are $3\bmod4$.

### 1. Exact public interval, nonuniform starts

**Theorem.** Both observers know the exact interval $[x,x+W)$ and the parameter $t$. Give the integer $x+i$ probability proportional to $t^i$ for $0\le i<W$. For **every positive rational $t\ne1$**, the last bit strictly improves on the count at at least eight endpoints per period. The same choice of $t$ works for all these dates and widths, though the winning placements can differ.

**Proof.** The unnormalised votes are
$$
             F_b(x,t)=\sum_{i=0}^{W-1}g_b(x+i)t^i.
$$
Every interval meets both cells and distinct offsets give distinct powers, so neither polynomial vanishes identically. After removing the largest common power of $t$ in its terms, each polynomial has constant and leading coefficients in $\{-1,1\}$. The rational root theorem excludes every positive rational root except one. More generally the proof works for every positive $t$ which is not an algebraic unit.

For fixed $t$ the sum of each vote over $x\bmod Q$ is zero by summing separately at each offset. Thus each takes both signs. The update is
$$
          t F_b(x+1,t)=F_b(x,t)-g_b(x)+t^W g_b(x+W).
$$
At most one colour can change sign at a step. Each changes sign at least twice, so their product has at least four sign changes and at least two negative stretches. Each stretch has length at least four because all changes are at departures $3\bmod4$. A negative product means strictly opposite optimal decisions at the same endpoint. $\square$

The proof also works for even $w$ in this nonuniform model. For any width one can take $t$ arbitrarily close to one. For example $t=1+W^{-2}$ makes the ratio of largest to smallest probability at most $e^{1/W}$. The strict gain need not stay bounded away from zero as $t\to1$. At $t=1$ the polynomials can vanish, precisely the obstruction in the uniform problem.

### 2. Uniform starts conditional on an unobserved endpoint shift

**Theorem.** Both observers know a base endpoint $x$ and the parameter $z$. Independently choose a hidden shift $J$ with $\Pr(J=j)=(1-z)z^j$ for $j\ge0$, where $0<z<1/3$. Draw the start uniformly on $[x+J,x+J+W)$. Again at least eight base endpoints per period give strict improvement.

**Proof.** Put $D_b(x)=F_b(x,1)$. The new votes, scaled by the same factor $W$ in both cells, are
$$
          E_b(x)=(1-z)\sum_{j\ge0} z^j D_b(x+j).
$$
Each $D_b$ is nonconstant since a departure of a fixed history changes its label for some lift, by oddness of $w$ and the least period eight of $\ell$. Each takes both signs by balance. Its increments have magnitude at most two, so
$$
                |E_b(x)-D_b(x)|\le 2z/(1-z)<1 .
$$
Thus every nonzero integer vote retains its sign, so each $E_b$ takes both signs. At a zero, $E_b(x)=zE_b(x+1)$, carrying back the sign of the next nonzero vote. The new votes never vanish and can change sign only at a departure from the corresponding cell. Indeed, away from such a departure the two consecutive original votes are equal, and at consecutive zeros the recursion preserves the sign. The same disjoint-change argument proves the result. Periodicity also permits replacing $J$ by $J\bmod Q$ with its induced probabilities. $\square$

## Part III. The two votes at the same endpoint

Use Part I §1. Both votes below refer to the **same fixed interval**, sampled uniformly. We pair two independently chosen positive paths at count $k=c_n$, one ending in one and the other in zero. The common vertex is their last equality of *running counts* before the terminal time. Their integer states need never meet.

### 1. Pointwise expansion

Write $B=2^n$, $Q=8B$, $m=n-1$, $N_b=P_{m,k-b}$. For a path segment let $X$ be the sum of its edge contributions $-2^i 3^{-\nu}\bmod Q$, where a one at index $i$ enters count $\nu$ and a zero contributes nothing. Keep global indices even on a tail. Define the vote function and its prefix sums by
$$
 f(y)=\sum_{d=0}^{w-1}\ell\!\left(3^k(\lceil y/B\rceil+d)\bmod8\right),\qquad
 F_{i,a}(y)=\sum_{p:\,(0,0)\to(i,a)} f(y-X(p)).
$$
For a complete history $p$, $f(x-X(p))$ is its vote on $[x,x+wB)$. The sum defining $F_{i,a}$ is over positive prefixes. The functions still use the **final** $n,k,w$. Their recursion is
$$
 F_{i,a}(y)=F_{i-1,a}(y)+F_{i-1,a-1}(y+2^{i-1}3^{-a})
$$
at valid vertices, with $F_{0,0}=f$ and zero outside the positive graph.

For $2\le i\le n-2$, take all pairs of tails $(s,t)$ from $(i,a)$ to $(n,k)$ ending respectively in one and zero, admissible for the barrier and strictly ordered in count at every time $i+1,\ldots,n-1$, the first lower. Then
$$
 D_1(x)D_0(x)=
 \sum_{i,a}\ \sum_{s,t}
     F_{i,a}(x-X(s))\,F_{i,a}(x-X(t)).                         \tag{1}
$$
Indeed their preterminal counts are $k-1,k$. They agreed at time two since every positive word starts $11$. Take the last equality through time $n-1$. The order after it cannot reverse without equality. Conversely **any** two positive prefixes to that vertex may precede the specified tails, independently. Additivity of $X$ gives the two factors. This proves (1), with no average over $x$ and no absolute values.

Each factor pair is a shift of the same integer-valued function. The shift $X(s)-X(t)$ is divisible by $2^i$ and not $2^{i+1}$ because the two first edges must differ. The shift generates all multiples of $2^i$ modulo $Q$. Thus each orbit has length $2^{n+3-i}$ and contains all eight lifts $y+rB$, $0\le r<8$, of each of its points modulo $B$. Each summand of $F_{i,a}$ sums to zero over those lifts because $3^k$ permutes the residues modulo eight and the labels sum to zero. Since $w$ is odd, each summand is odd, so $F_{i,a}(y)\equiv P_{i,a}\pmod 2$. If that population is odd, the function never vanishes and takes both signs on every orbit. Traversing the orbit gives at least two sign changes, so this term of (1) is strictly negative at least twice. Different terms may have their negative values at different sites.

### 2. A rigorous stopping criterion

Cut the expansion at $j=n-L$ with $2\le j\le m$. Write $C_L(x)$ for the sum in (1) with $i\ge j$. The unresolved pairs consist of strictly ordered tails from two different counts $a<b$ at time $j$ through time $m$, again ending respectively in one and zero at time $n$. Define
$$
 E_L(x)=\sum_{a<b}\sum_{s,t}
               |F_{j,a}(x-X(s))|\,|F_{j,b}(x-X(t))| .
$$
Here the tails in this new sum start at $(j,a),(j,b)$. By precisely the same independent-prefix argument,
$$
        |D_1(x)D_0(x)-C_L(x)|\le E_L(x).                        \tag{2}
$$
In particular **$C_L(x)+E_L(x)<0$ certifies a win**. This criterion does use the absolute sizes of all unresolved prefix votes. It does not need their relative signs. It can be expensive to evaluate.

For $L=2$ only $01,10$ can be in the first sum. If $d_s$ denotes the two-bit cell vote at this same placement, the test reads
$$
 d_{01}d_{10}+|d_{01}d_{00}|+|d_{11}d_{10}|+|d_{11}d_{00}|<0.
$$
The term $d_{01}d_{10}$ has an exact translation law. The other three terms bound the possible adverse contribution. The test is sufficient, but $d_{01}d_{10}$ can be positive even at a true win.

### 3. Uniform control of the remainder

Let $U_L$ count unresolved ordered pairs. To compute it, replace each absolute $F_{j,a}$ by its population $P_{j,a}$ in the definition of $E_L$. Then uniformly for $3\le j=n-L<n$ at sufficiently late ties,
$$
 \frac{U_L}{N_0N_1}\asymp\frac{j}{nL},\qquad E_L(x)\le 9 U_L .
 \tag{3}
$$
For $j=2$ both remainders vanish. Indeed the probability that the pair remains strictly ordered from $j$ to $m$ is exactly the product-law total variation in Appendix H §1. The first-meeting exchange there counts precisely these pairs. The factor nine uses $|f|\le3$ for all odd multipliers.

Using the lower bound in (3), we obtain a stronger estimate **uniformly** over $x$, odd $w$, and $j\ge\delta n$ for any fixed $0<\delta<1$,
$$
                      E_L(x)=o(U_L).                           \tag{4}
$$
Put $\alpha=\log_3 2$, $\epsilon=(1-\alpha)/2$. For either cell $b$ the preterminal weight $u=k-b$ satisfies $u/m=\alpha+O(1/n)$. First sample a uniform length-$m$ word with $u$ ones, without imposing positivity. At time $j$ its count $A_j$ is a sample sum without replacement. For large $n$, $u/m\le\alpha+\epsilon/2$, so Hoeffding's inequality gives
$$
 \Pr(A_j>(\alpha+\epsilon)j)\le e^{-\epsilon^2j/2}.
$$
At a tie $u\ge c_m$. Rotation after a minimum of the running sums $A_i-\alpha i$ gives a positive word, and each image has at most $m$ preimages. Thus $P_{m,u}\ge\binom{m}{u}/m$ and conditioning on positivity costs at most a factor $m$. In the product law, the probability of a high count in either cell is at most $2m e^{-\epsilon^2j/2}$. For $j\ge\delta n$ this is $o(1/n)$, whereas the probability of an unresolved pair is at least a constant times $1/n$ by (3). The high counts therefore contribute $o(U_L)$ even with the factor nine.

For each remaining vertex $(j,a)$ use [2, Theorem 3] at precision $N=n+3$ and prefix length $j$. With $\eta=\epsilon\delta/2$ we have $0<\eta<1/4$ and
$$
 c_j\le a,\qquad j-a\ge\epsilon j\ge\epsilon\delta n\ge\eta N
$$
for $n\ge3$. The translates of $f$ are constant on eight half-open arcs, have mean zero and are bounded by three for every odd $w$. The uniform arc estimate gives $|F_{j,a}(y)|/P_{j,a}=o(1)$ uniformly in $y$. Summing over the remaining tail pairs proves (4).

The saving in (4) is relative to the number of unresolved pairs. The signed target may itself be exponentially small relative to $N_0 N_1$. Thus (4) alone does not force the inequality in §2.

### 4. How far back do we have to go?

Under independent uniform sampling from the two final cells let $T$ be the time of the last common count before $n$, and $R=n-T$. The identity below follows by counting unresolved pairs. The order estimate and the resulting moment bounds use the prefix estimate (Appendix H) through (3).
$$
    \Pr(R>L)=\Pr(T<n-L)=U_L/(N_0N_1)\asymp (n-L)/(nL),
                 \qquad 1\le L\le n-3 .
$$
In particular $R$ has a bounded median but a logarithmically growing mean. For each fixed $p>0$,
$$
 \mathbb E R^p\asymp_p
 \begin{cases}
  1 & 0<p<1,\\
  \log n & p=1,\\
  n^{p-1} & p>1 .
 \end{cases}
$$
Indeed sum the tail against $(L+1)^p-L^p$, including $L=0$. Up to $n/2$ the tail is comparable to $1/L$ for $L\ge1$, and that upper bound holds throughout. This controls the cost of locating the common count **for one sampled pair**. It does not bound the cost of exact summation in (1).

For an exact computation let $p_b(a)$ count paths in cell $b$ passing through weight $a$ at time $j=n-L$. First-meeting exchange gives
$$
 U_L=\sum_{a<b'}\left[p_1(a)p_0(b')-p_0(a)p_1(b')\right].
$$
This is the unnormalised product-law distance. The ordered sum takes linear time per row using running totals, after forward and backward Pascal counts. It allows all moments to be checked without constructing pairs.

### 5. Checks on actual placements

[meeting.py](supplement/meeting.py) checks (1) through the pointwise recursion, verifies the signed and unsigned remainder identities at each cut it visits and checks the pair counts independently by the ordered sum. Through date 13 it runs the full expansion and compares the two votes with literal starting integers. It tests the nine placements $x/B\in\{0,1,\ldots,7,35/8\}$. In [meeting.txt](supplement/meeting.txt) all five ties from 5 through 21 have a certificate at both widths using $L\le3$. At date 5 the cut $L=3$ gives the full product with zero remainder. Complements handle the other odd widths. Examples follow.

| $n$ | $w$ | $x/B$ | $L$ | $C_L$ | $E_L$ | $D_1D_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1 | 1 | 2 | −8 | 0 | −8 |
| 13 | 3 | 35/8 | 2 | −15 | 5 | −20 |
| 18 | 1 | 7 | 2 | −425 | 238 | −663 |
| 21 | 1 | 3 | 2 | −357 | 281 | −174 |
| 21 | 3 | 35/8 | 2 | −1,591 | 423 | −1,908 |

At date 21, width one, the unresolved 48,083,191 pairs contribute **positively**, opposing the win. Their signed contribution is 183. The unsigned estimate 281 still leaves the full product strictly negative. The open problem is to find at least one winning endpoint at each sufficiently late tie for each odd width.

The rank-one calculation (Appendix A) now controls most of the signed remainder if individual meeting products are retained. The generic recursion, its bound and examples for real starts are in [Meeting.lean](supplement/Meeting.lean).

## Part IV. A joint arithmetic identity for actual Collatz votes

**Result.** For the two populations in Part I §1 there is a coefficientwise inequality for the sums of pairs of **actual** source residues, including the three future bits. The excess has relative mass of order $1/n^2$. The mechanism is the classical nonintersecting-path determinant (Lindström–Gessel–Viennot) with the edge weights in the group ring of the source circle. The identity controls a convolution of the signed votes. Pointwise sign disagreement is still open.

### 1. Four cells, one determinant

Take a tied $n\ge5$, $k=c_n$, $m=n-1$, $B=2^n$, $Q=8B$. All positive histories begin with two ones. Split by the **third** bit $a$ and the **last** bit $b$. For each of the four groups put one unit of mass in $\mu_{ab}$ at the source of each history, given by
$$
      X=-\sum_{\nu=1}^k 2^{i_\nu}3^{-\nu}\pmod Q
$$
as in Part I §1. At $X$ the state at time $n$ vanishes modulo eight. Write $*$ for unnormalised cyclic convolution. Then
$$
              \mu_{01}*\mu_{10}=\mu_{00}*\mu_{11}+\Lambda,
                    \qquad \Lambda(s)\ge0\quad(s\bmod Q).       \tag{1}
$$
In fact $\Lambda$ counts ordered pairs on the left in which the first word has **strictly fewer** ones after each length $i=3,\dots,m$. The pair is recorded at the sum of its two sources.

To see this, draw paths of current count against time. The two origins after the third step are $(3,2),(3,3)$. The ends just before the last step have counts $k-1,k$ in the first product and $k,k-1$ in the other. Any pair from the second product must meet by $m$. Exchange the parts after the first meeting in $[3,m]$, last steps included. This is reversible and preserves positivity. Each one-edge entering count $\nu$ at time $i+1$ contributes $-2^i3^{-\nu}$, independent of how the path reached that edge. Thus **the sum of the two sources is unchanged exactly**, giving the coefficientwise statement. The result holds simultaneously at any binary precision.

The determinant sees the actual first two future parities and the highest lift bit as well as the two initial and terminal groups. For instance at date 18 the excess has 9,963 pairs in 5,770 distinct sum residues modulo $2^{21}$. The phenomenon is stronger than just an inequality between the products of the four populations.

### 2. How much is left after cancellation?

Write $N_{ab}=\sum_s\mu_{ab}(s)$. Along *all* late tied dates,
$$
 \frac{\sum_s\Lambda(s)}{N_{01}N_{10}}
 =1-\frac{N_{00}N_{11}}{N_{01}N_{10}}\asymp n^{-2}.             \tag{2}
$$
Thus the laws of the two sums of residues from independent uniform choices in the indicated cells have total variation distance $O(n^{-2})$. More precisely the first law is a mixture of the second and the normalised residual law with mixing weight (2). The bound is uniform over subsets of residues. We assert a matching lower bound for the mixing weight, not for the distance.

Here are details. Use $\gamma=\log_2 3$, $\beta=\gamma-1$, $p=1/\gamma$, $q=1-p$ as in the pair calculation (Appendix G). Weight each one by $p$ and each zero by $q$. Every complete history in the four groups has the same probability. Between times $3$ and $m$ the two heights start at $u=2\gamma-3>0,u+\gamma$ and finish at $x=\gamma(k-1)-m,x+\gamma$. The tied interval keeps $x$ in a fixed compact subset of $(0,\infty)$. The initial three and final one steps have probabilities bounded below by constants. The middle length is $t=n-4$. Here $x$ denotes a height and $X,Y$ below are walk coordinates. We return to source positions in §3.

For each starting height and each prescribed terminal height, the event of staying strictly positive and reaching that height after $t$ steps has probability $\asymp t^{-3/2}$. The upper bound follows from the transition bound [1, Appendix A, (A1)]. For a lower bound force a fixed number $l$ of final downward steps, large enough to put the preceding target strictly more than one above the initial height. For the other $t-l$ steps the unrestricted mass of that target is $\gg t^{-1/2}$ by the binomial formula. At least one of the $t-l$ rotations of every such word stays strictly above the initial height after starting. Rotate after its minimum and average over cuts. The final forced steps stay positive. This proves the claim.

The pair probability of reaching both prescribed heights while staying strictly ordered above zero has order $t^{-5}$. We give the estimates to make the power in (2) checkable.

* **Survival from either end.** Use the forward steps $\beta,-1$ from the left and the reversed steps $-\beta,1$ from the right. From any of the compact starting pairs above, survival in $0<X<Y$ through $s$ steps has probability $O((s+1)^{-2})$. Also at least $c s^{-2}$ probability survives to a pair with $X,Y-X\ge\delta\sqrt s$ and $Y\le D\sqrt s$ for some fixed positive $\delta,D$. Both statements follow from [1, Appendix A, (A4)–(A5)], since the starting heights and gaps at either end stay bounded above and away from zero.
* **Pair upper bound.** Take survival through a third from each end, each costing $O(t^{-2})$. The two independent remaining unrestricted point probabilities cost $O(t^{-1})$ together. Reversing uses the reflected step law, so each path retains its probability.
* **Pair lower bound.** Leave a middle of length $\lambda t+O(1)$ for a sufficiently small fixed $\lambda>0$, using two equal outer lengths $s$. Require the two interior regions above at their inner ends, of combined probability $\gg t^{-4}$. By [1, Appendix A, §A.1] the two bridge point masses cost at least $c_\lambda/t$ together. Their endpoint displacements are $O(\sqrt t)$ and their lattice classes match automatically from the time and count constraints. The straight segments joining the respective endpoints have both lower height and gap at least $\delta\sqrt s$. Conditional on the endpoints, with probability bounded below both bridges stay within $\delta\sqrt s/3$ of these segments, by the random permutation maximal estimate of [1, Appendix A, §A.2]. Fix $\delta,D$ first, then $\lambda$ small enough that $C_0\sqrt{\lambda t+O(1)}\le\delta\sqrt s/3$ for all large $t$. They therefore remain positive and ordered.

Dividing $t^{-5}$ by the product of two single probabilities of order $t^{-3/2}$ proves (2). In ordinary probability language it also gives a negative covariance of order $n^{-2}$ between the third and last bits in a uniform positive word of weight $k$. Indeed the four frequencies are bounded below and the covariance is the opposite determinant divided by the square of the total population.

### 3. What reaches the signed votes

Take the representative $0\le x<Q$ of the interval endpoint. Let $f(x)$ be the score of a single history with source zero, namely
$$
 f(x)=\sum_{j=0}^{w-1}\ell\!\left(3^k(\lceil x/B\rceil+j)\bmod8\right).
$$
For the actual count and width put $D_{ab}=\mu_{ab}* f$, so $D_b=D_{0b}+D_{1b}$. Then exactly
$$
                D_{01}*D_{10}-D_{00}*D_{11}=\Lambda*f*f.       \tag{3}
$$
After division by $Q N_{01}N_{10}$ the absolute value of the left side is $O(n^{-2})$ uniformly in the argument and in odd $w$, since $\|f\|_\infty\le3$. This normalisation uses the trivial population bound. It gives no relative error estimate for the products of the votes, which may themselves be small. The equality keeps all phases. It tests products at complementary endpoints $y,s-y$ averaged over $y$.

The missing step is already apparent in the first-meeting involution. If the two prefixes have source contributions $A,C$ and the two tails $B',D'$, the sums are fixed but the differences are $(A-C)\pm(B'-D')$. For any real-valued test $f$, the difference of the two products at the **same** endpoint involves the minor
$$
 f(x-A-B')f(x-C-D')-f(x-A-D')f(x-C-B').
$$
There is no sign rule for such a minor from path order alone. In particular (3) does not identify $D_0(x)D_1(x)$ or prove that it is negative somewhere. Grouping by the last common count (Part III) gives a pointwise expansion of that product without swapping the two tails. Its sign at general dates remains open.

[The independent count check](supplement/joint.py) builds the four groups by literal integer trajectories, calculates both convolutions, and compares their difference coefficient by coefficient with a separate recursion on nonintersecting pairs through date 18. It also tests the harmonic polynomial from [1, Appendix A.3], checks (3) on selected arguments at dates 5 and 10 and evaluates the scalar determinant up to 4001. See [joint.txt](supplement/joint.txt). These finite checks complement the arguments and do not establish the asymptotics by themselves.

## Part V. Recovering the two votes from the terminal states

Use the notation of Part I §1. At a tied $n\ge5$ let $B=2^n$, $P=3^k$ and $N_b=P_{n-1,k-b}$. The following calculations use genuine Collatz states. We obtain a global sufficient criterion for a one-bit win, and a way to restore the complete order using a short initial tag.

### 1. A common ternary recursion

For a word with ones at $i_1,\ldots,i_k$ (starting at zero), put
$$
 C=\sum_{\nu=1}^k 2^{i_\nu}3^{k-\nu},\qquad A=C/P.
$$
The identity $B y=P z+C$ relates its starting integer $z$ and terminal integer $y$. For its representative $0\le z<B$ one has $0\le y<P$ exactly. Indeed $T$ preserves both nonnegative and strictly negative integers, and $z-B$ has output $y-P$. Thus $y$ is precisely the least nonnegative representative of $B^{-1}C\bmod P$, including when distinct words give the same residue.

Let $F_{n,k,b}(y)$ count these positive words by last bit, extend it periodically modulo $P$, and let $F_{n,k}$ sum the two. Start with $F_{0,0}=1$, discarding invalid weights and retaining at time $t>0$ only weights $a$ with $3^a>2^t$. Then
$$
 \begin{split}
 F_{n,k,0}(y)&=F_{n-1,k}(2y),\\
 F_{n,k,1}(y)&=\mathbf1_{y\equiv2\bmod3}\,F_{n-1,k-1}((2y-1)/3).
 \end{split}
$$
In the second line evaluate only on the indicated class. These are inverse steps on the parent residue modulo $3^{k-b}$. Each parent word has exactly one lift among its two binary lifts with the prescribed bit. The two histograms therefore arise from the **same** positive Pascal recursion with state tracked modulo powers of three.

Define
$$
 G_b(x)=\sum_{Px/B\le y<Px/B+wP} F_{n,k,b}(y)\ell(y\bmod8).
$$
It is the vote with each departure placed at the integer $\lfloor By/P\rfloor=z+\lfloor A\rfloor$ instead of $z$. The label and every lift are retained.

**Exact grid.** $G_b(x)=D_b(x)$ whenever $B/4$ divides $x$. To see this, write $z=jB/4+u$, $0\le u<B/4$. Let the final two bits have weight $r$ and correction $C'$. The state before those two steps is $j3^{k-r}+v$, $0\le v<3^{k-r}$ by the negative lift argument. Now $4y=jP+3^r v+C'$ and for the four two-bit words $00,01,10,11$ the corrections are $0,2,1,5$ respectively, all below $3^r$. Thus $jP\le4y<(j+1)P$. Consequently $z$ and $\lfloor By/P\rfloor$ lie in the same quarter, so every cut at a quarter boundary counts exactly the same departures. Eighths already fail at $n=5$, $w=1$, $x=28$ modulo $8B$. The representative $z=27$ gives $y=71$ and proxy position $28$, so $D_1=2$ while $G_1=0$. All winning endpoints recorded in [split.txt](supplement/split.txt) already belong to this grid. This does not imply the grid will always suffice.

### 2. Uniform error and exact reconstruction

Positivity implies $A\le k/3$ since $2^{i_\nu}\le3^{\nu-1}$. Across the two cells together, exactly two histories have $A<1$. Packing all the ones first gives $1-(2/3)^k$. Delaying the last one one step adds half the deficit. Delaying it by two steps or delaying the final two ones by one step already adds more than the deficit. Every other arrangement delays at least one of these two sets of positions by at least the indicated amounts, and $A$ increases with every position. The two exceptional words are both positive and available since $n\ge k+1$ at the ties considered.

Let $d=\lfloor k/3\rfloor$. At an integer cut $x$ only true departures in $[x-d,x)$ can be out of place. Each such source is $3\bmod4$, and each delayed change has magnitude at most two, whatever the width. Therefore
$$
       |D_b(x)-G_b(x)|\le 2\lceil d/4\rceil .                    \tag{1}
$$
One may replace $\lceil d/4\rceil$ by any smaller upper bound on the number of eligible starts of that cell in $d$ consecutive starts, for instance by the dyadic bound in Part I §1. In particular opposite signs with both proxy margins above (1) suffice. To **recover the exact order**, attach $z\bmod 2^r$ to the terminal residue for any $2^r>d$. The true $z$ is the unique integer with that tag in $[\lfloor By/P\rfloor-d,\lfloor By/P\rfloor]$. A tag can be carried unchanged after the first $r$ binary steps. This costs $O(\log n)$ initial bits. No independence of initial and terminal residues is being assumed.

### 3. Exponential tail of the displacement

There are constants $c,C_0>0$ such that at every sufficiently large tie, separately in each of the two populations,
$$
                  \frac1{N_b}\sum_{\text{words in cell }b} e^{c A}
                          \le C_0 .                              \tag{2}
$$
We give details since a worst-case estimate alone loses a factor growing with $n$.

Use the centred binary walk with increments $\beta=\log_2 3-1,-1$ of probabilities $p=1/(1+\beta),1-p$. In either cell the first $m=n-1$ steps are a uniformly weighted positive bridge to height $h_b=(k-b)/p-m$ in a compact subinterval of $(0,\infty)$. Its probability is $\gg(m+1)^{-3/2}$ by [1, Appendix A, §A.2]. Every transition from $u\ge0$ to $v\ge0$ in $t$ steps subject to positivity is bounded by
$$
           C(1+u)(1+v)(1+t)^{-3/2}.
$$
Indeed the first third costs $O((1+u)/\sqrt t)$ for survival, the last third reversed costs $O((1+v)/\sqrt t)$, and the middle point mass is $O(1/\sqrt t)$. For the survival estimates stop at first negative height or at height $\sqrt t$ or higher. Bounded overshoots, the stopped first moment and the stopped second moment give the claim as in [1, Appendix A, (A1)]. Bounds by one handle $t=0$ and small $t$.

Let $H_i$ denote the height after $i$ steps. The correction satisfies $3A\le\sum_{i=0}^m 2^{-H_i}$ by summing just before each one. To estimate its $s$th moment, sort the $s$ selected times, allowing repetitions. This costs a factor at most $s!$. At each intermediate time the sum over possible heights of $(1+u)^2 2^{-u}$ is uniformly bounded since the heights lie on a translate of a lattice of spacing $1+\beta$. Apply the transition estimate over the $s+1$ time gaps, including the two ends. With $f(t)=(1+t)^{-3/2}$ their sum costs at most $C^s f(m)$ since $f*f\le C f$ on nonnegative integers by splitting at half the time. This also handles repeated indices using the time-zero estimate. Dividing by the bridge probability gives $\mathbb E[A^s]\le s! C_1^s$ for $s\ge1$ after increasing the constant. Summing the exponential series for $0<c<1/C_1$ proves (2). Increasing $C_0$ covers the finite set of earlier ties from date 5.

**Consequences for exact majority.** The number of endpoints per period where either proxy differs from the true vote is at most
$$
            8\sum_{\rm words}\lfloor A\rfloor=O(N_0+N_1).
$$
Each word has eight departures per period, each delayed by its own integer displacement. Indeed $A\le e^{cA}/c$, and $N_0+N_1\le\binom nk$ is exponentially small relative to the period $8B$ since $k/n\to1/\log_2 3>1/2$. Better, use a short tag modulo $l=2^r$, placing the departure at the largest integer with this tag at most $By/P$. Its remaining delay is $l\lfloor A/l\rfloor$, zero unless $A\ge l$. Since $A\mathbf1_{A\ge l}\le (2/c)e^{cA}e^{-cl/2}$, by (2) the exception count is $O((N_0+N_1)e^{-c l/2})$. The exact bound for a computation is eight times the sum of those remaining delays. Thus any larger number of strict proxy wins forces a true win. Nothing here gives a lower bound for the number of proxy wins itself.

[ternary.py](supplement/ternary.py) verifies the histograms against the stored zero-offset bins through 21, the grid and tag rules, and the actual and proxy votes by an event sweep of the full period at each of those dates, for widths one and three. [ternary.txt](supplement/ternary.txt) reports the discrepancies and strict win counts. The sweep uses exact arithmetic. The asymptotic bounds are analytic.

## Part VI. A same-placement test using only one cell's high-bit energy

Use the genuine votes and zero-state histograms of Part I §1 at a tied date $n\ge5$. Fix an arbitrary base endpoint $x$. We can sometimes force opposite majorities at one of its translates **without knowing any highest lift bits in one of the two populations**. In the other population two quadratic statistics suffice for the first test. Neither test assumes equally likely orientations of the unknown bits.

### 1. Splitting the eight translates

Write $g=3^k\bmod8\in\{1,3\}$. In cell $b$ let $H_b(i)$ count the zero-state sources in $[x+iB,x+(i+1)B)$ modulo $8B$. For $0\le i<4$ put
$$
 C_b(i)=H_b(i)+H_b(i+4),\qquad M_b(i)=H_b(i)-H_b(i+4).
$$
Thus $C_b$ needs the source only modulo $4B$. For width $wB$ define $V_w(j)=\sum_{d=0}^{w-1}\ell(g(j+d)\bmod8)$ and let $U_w,F_w$ be the half-sum and half-difference of $V_w(j)$ and $V_w(j+4)$. Extend $U_w$ periodically and $F_w$ antiperiodically over four steps. The following table gives their initial four entries by direct addition.

| $g$ | $w$ | $U_w$ | $F_w$ |
|---:|---:|---|---|
| 1 | 1 | $(1,0,0,-1)$ | $(0,-1,1,0)$ |
| 1 | 3 | $(1,-1,0,0)$ | $(0,0,1,1)$ |
| 3 | 1 | $(1,-1,0,0)$ | $(0,0,-1,-1)$ |
| 3 | 3 | $(0,-1,1,0)$ | $(-1,-2,-2,-1)$ |

Set
$$
 E_b(j)=\sum_{i=0}^3 C_b(i) U_1(j-i),\qquad
 O_{b,w}(j)=\sum_{i=0}^3 M_b(i) F_w(j-i).
$$
At width one the votes at $x+jB$ and $x+(j+4)B$ are $E_b(j)\pm O_{b,1}(j)$. At width three the votes at $x+(j+1)B$ and $x+(j+5)B$ are $-E_b(j)\pm O_{b,3}(j+1)$. Indeed $U_3(j+1)=-U_1(j)$ because $U_1$ has period four and sum zero.

### 2. Two sufficient conditions

Define $I=\{0\le j<4:E_0(j)E_1(j)<0\}$. Suppose one cell $b$ has both votes strictly of its even part's sign at a pair indexed by $j\in I$. Then the other cell has mean of the opposite sign on that very pair. At least one of the two **actual placements** has strict disagreement, with other-cell magnitude at least $|E_{1-b}(j)|$. Consequently failure everywhere at width $w=1$ or $3$ requires
$$
 |O_{b,w}(j+(w-1)/2)|\ge |E_b(j)|\qquad (j\in I,\ b=0,1).        \tag{1}
$$

**Energy test.** In just one cell suppress the subscript $b$, and compute
$$
 D=\sum_{i=0}^3 M(i)^2,\quad
 A=M(0)M(1)+M(1)M(2)+M(2)M(3)-M(3)M(0).
$$
The energies $K_w=\sum_{j=0}^3 O_{b,w}(j)^2$ are
$$
 (K_1,K_3)=
 \begin{cases}
 (2D-2A,\ 2D+2A)&g=1,\\
 (2D+2A,\ 10D+14A)&g=3.
 \end{cases}
$$
Expand the square using the table. The inner products of the four-entry column with its shifts by $0,1,2,3$ have the form $(a,c,0,-c)$ with $(a,c)$ respectively $(2,-1),(2,1),(2,1),(10,7)$. This gives $aD+2cA$. By (1),
$$
              \sum_{j\in I} E_b(j)^2>\max(K_1,K_3)                \tag{2}
$$
forces a win at each width, hence at **every odd width** by the usual eight-period and complement reductions. The placements can differ. The test only needs $C_0,C_1$ and the two self-correlations $D,A$ from one cell. In particular no mixed high-bit product appears. A global version sums the left and right sides for each width over any nonnegative weighting of base endpoints before comparing.

**Orientation-free test.** If the magnitudes $|M(i)|$ of one cell are available, put
$$
 T=\sum_i |M(i)|,\qquad L_j=\sum_i |M(i)|\,|F_1(j-i)|,\qquad
 R_j=\begin{cases} L_j& g=1,\\2T-L_j& g=3.\end{cases}
$$
The triangle inequality gives $|O_{b,1}(j)|\le L_j$ and $|O_{b,3}(j+1)|\le R_j$ by the table. Since $L_j\le R_j$, it suffices to have **one** $j\in I$ with $|E_b(j)|>R_j$. Each width then has a winning placement with both vote magnitudes at least
$$
                  \min(|E_b(j)|-R_j,\ |E_{1-b}(j)|).             \tag{3}
$$
This forces the result for all sign choices of $M$ in this cell and all splits consistent with $C_{1-b}$ in the other cell. The tests use different information. Neither requires determining both votes at any particular endpoint.

### 3. Example and limitation

At $n=70$, $x=0$, the even parts are
$$
 E_0=(-46194,251217765,-181727664,-69443907),\quad
 E_1=(55985036,-78205441,2193694,20026711).
$$
All four products are negative. For cell zero, (2) reads $100957767667802406>75773466310709338$. The orientation-free test at $j=1$ has $L_1=98238903$, $R_1=181808365$. Thus every odd width admits a win with both margins at least **69,409,400**, even with the missing high bits specified adversarially within the stated data.

[energy.py](supplement/energy.py) checks the finite identities and tests the stored histograms in [split.txt](supplement/split.txt). The orientation-free test covers both widths together at dates 24, 37, 43, 51, 62 and 70 in these bins. A single chosen base can fail even when there are genuine wins. Neither (2) nor (3) is known to apply somewhere for all late ties. The remaining analytic question in (2) is a comparison between opposing low-bit imbalances and a single population's high-bit energy.

## Appendix A. Recovering the missing products at one placement

Use Part I §1 and the last common count (Part III). All scores are signed integer votes at a **single fixed** left endpoint $x$ and width $wB$ with $w$ odd. Here is a stronger way to treat cancellation if we retain individual meeting products before adding them. It requires more information than the single subtotal $C_L$. There is no assumption of random signs.

### 1. Exactly one possible isolated column

Fix a tie with $n-k\ge2$ and $3\le L\le n-k+1$. Make a matrix whose rows are admissible length-$L$ suffixes ending in one and whose columns are those ending in zero. The entry is the product $a_s b_t$ of the two suffix votes. Call an entry observed when the two counts agree at some time $n-L,\ldots,n-1$. Equivalently, for some $1\le r\le L$ the last $r$ bits of $s,t$ have the same weight. These entries are precisely the pairs in the met part of the expansion (Part III) after refining that part to the cutoff. The matrix has rank at most one.

Two particular suffixes suffice.

- The column $T=0^{L-3}110$ meets **every row**. At a tie, $c_{n-3}=k-2$ since $2\kappa<3+\theta<3\kappa$ for $\kappa=\log_2 3$ and $\theta=k\kappa-n$. Thus $111$ is excluded. Rows ending in $01$ meet $T$ at distance two. Rows ending in $11$ must end in $011$, and meet it at distance three.
- The row $H=0^{L-1}1$ meets **every column except $0^L$**. Scan the column backwards to its first one. The number of ones read then agrees with $H$. No row meets $0^L$.

The two distinguished suffixes occur. Complete $T$ by putting the first $k-2$ ones at the beginning of the history and complete $H$ likewise with $k-1$ initial ones. Positivity follows from $c_{n-3}=k-2$, $c_{n-1}=k-1$ and monotonicity of the barrier. If the population of either distinguished suffix in one block is even, separate off one fixed history of that suffix, **including all its lifts**. Keep the two pieces separate for products involving that suffix. This requires at most two extra subdivisions, chosen before seeing $x$ or $w$. Use the singleton piece in that case, and the intact suffix otherwise. A single history contributes a sum of $w$ signs, which is odd. Each chosen piece contains an odd number of histories, so its vote $h$ or $t$ never vanishes. Every intersection just proved is unchanged.

### 2. A sharp error bound in this information model

Let $A=D_1(x)$, $R$ be the vote of $0^L$ (zero if absent), and $Y=D_0(x)-R$. Sum the observed entries of the distinguished column, of the distinguished row, and take their common entry. The three resulting numbers are
$$
                  U=A t,\qquad V=hY,\qquad W=h t\ne0 .
$$
Thus the product off the isolated column is exactly
$$
              Z=UV/W=AY,\qquad
              D_1(x)D_0(x)=Z+A R.                              \tag{1}
$$
This reconstructs every nonisolated missing entry separately as well, by using individual entries of that row and column in place of their sums. Interior zero votes do not cause any division by zero. The original signed nonmeeting remainder differs from $Z-C_L$ by exactly $A R$.

If the individual magnitudes and these observed products are retained, the sharp upper bound is
$$
                 Z+|A|\,|R|,\qquad |A|=|U|/|t| .                \tag{2}
$$
Indeed the two choices of sign on the isolated column give the two products $Z\pm|AR|$ with all these data identical. This sharpness concerns the matrix data at one placement. The genuine trajectory arithmetic need not permit both orientations. The new **radius** is at most the old $E_L$, since that sum includes all pairs with the isolated column, of total absolute weight at least $|A||R|$. Their bounds have different centres. The new upper bound too is no larger than $C_L+E_L$, by applying the triangle inequality to the other missing entries.

### 3. Exponential rather than reciprocal decay in the number of unaccounted pairs

Let $N_b$ be the one-block populations. The old unresolved fraction is of order $1/L$ for the range here, by Part III (3). In (1) only $P_{n-L,k}$ of the $N_0$ histories on the right remain. Put $p=1/\kappa$, $q=1-p$. Then
$$
       \frac{P_{n-L,k}}{N_0}\le C(1+L)q^{L-1},\qquad
       |A R|\le 3|A| P_{n-L,k}\le 9 N_1 P_{n-L,k}.               \tag{3}
$$
For the first inequality compare the positive binary masses at lengths $n-L$ and $n-1$ with $k$ ones. Their ratio must be multiplied by $q^{L-1}$ to obtain the count ratio. The denominator mass is at least $c n^{-3/2}$ by positive cyclic cuts at bounded height $\theta+1$. The numerator is zero if $n-L<k$, and otherwise at most $C(1+L)n^{-3/2}$ by the three-piece estimate at height $\theta+L$, since $n-L\ge k\asymp n$. See [1, Appendix A.1–2]. For the second inequality each history contributes at most three in absolute value after discarding complete periods. At $L=n-k$ only the prefix $1^k$ remains. At $L=n-k+1$ the reconstruction is exact.

In particular a **sufficient condition** is $Z<-3|A|P_{n-L,k}$. With the isolated magnitude use (2) instead. Failure everywhere would force $Z\ge-|A||R|$ at every placement and every cutoff. This leaves an explicit sign problem. An exponential saving relative to all pairs is still a poor absolute bound when the votes are tiny. Moreover the observed row and column sums already carry a large amount of signed information. Equation (1) supplies no reason by itself for $Z$ to be negative anywhere.

### 4. Verification

[closure.py](supplement/closure.py) constructs genuine representatives by lifting the starting integers, groups the votes, and recovers (1) and (2) from the indicated products and magnitudes. [closure.txt](supplement/closure.txt) covers 1,024 combinations of date, half-block placement, width and depth at the six ties from 10 through 29. At least one unsplit distinguished vote vanished in 91 cases. All reconstructions agreed. At date 24 and width three, $x=B/2$ gives $(D_0,D_1)=(-7,181)$. Depth four certifies the sign with the isolated magnitude, depth eight with just its population bound.

[Closure.lean](supplement/Closure.lean) checks both incidence arguments for binary suffix counts under the three-step barrier condition, the isolation claim, recovery by integer cancellation, and the sharp upper bound. [Meeting.lean](supplement/Meeting.lean) separately checks the original recursion and error inequality for arbitrary lists, exhaustion at depth zero in **time**, the strict accuracy implication, and literal Collatz examples at $n=5,10,13$ for each of horizons three and four and each of widths $2^n$ and $3\cdot2^n$. The twelve statements compare optimal correct prediction counts at the prescribed odd count. They concern specific intervals, with the full first-drop test at every step. Neither file formalises the asymptotic estimates, the coverage through 70, or the open eventual sign assertion.

## Appendix B. Recovering the entire zero column from three traces

In the setting of Part I §1, the rank-one argument (Appendix A) leaves the column ending in $0^L$ undetermined at a *single* placement. Here is an exact way to recover it at **every** placement using only products of pairs that meet in the last three steps. It uses data at other placements. It does not show that the recovered product is ever negative.

### 1. One observed bit at three translates

Let $n\ge5$ be tied, $k=c_n$, $B=2^n$, $Q=8B$, $g=3^k\bmod8$. Keep the positive histories at count $k$ ending in one and their representatives $z\in[0,B)$. These positions and words use only the first $n$ parity bits. Choose the **single** measuring width $w_*B$ with $w_*=3$ for $g=1$ and $w_*=1$ for $g=3$. At that width set
$$
          U(x)=D_1(x)\,t(x),\qquad e(x)=\lfloor U(x)/2\rfloor\bmod2,
$$
where $t$ is the vote of any fixed odd number of histories ending in $110$, with all lifts included. Such histories exist, for example $1^{k-2}0^{n-k-1}110$. By the three-step intersection (Appendix A), every product entering $U$ is an observed meeting product. Only $e$ is needed.

**Theorem.** For each retained $z$, read the three change bits
$$
             e(z+iB+1)\mathbin{\mathrm{xor}}e(z+iB),
                     \qquad i=0,1,4 .                          \tag{1}
$$
Together with the retained positions and words these determine the votes of **all** histories at count $k$, including the all-zero column at any depth, for every placement and every positive integer multiplier of $B$.

**Proof.** Write $j\equiv 3^{-k}T^n(z)\pmod8$. At this departure $t$ cannot change since its histories end in zero. It is odd. The change in $D_1$ is
$$
             \ell(g(j+i+w_*))-\ell(g(j+i))
$$
with arguments read modulo eight. This is $0$ or $\pm2$. Thus the second bit of the product changes exactly when the labels differ, even at a zero of $D_1$ and for negative product values. The codebook obtained from $\ell=(+,-,+,-,+,+,-,-)$ is as follows.

| $g$ | $w_*$ | $j=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 3 | 111 | 100 | 000 | 011 | 101 | 001 | 010 | 110 |
| 3 | 1 | 101 | 001 | 010 | 110 | 111 | 100 | 000 | 011 |

Both rows are permutations. If the first forecast parity is already known, it is $j\bmod2$ and the first two change bits suffice. This is optimal for identifying an arbitrary mark in isolation by binary answers. We make no lower bound for joint decoding of arithmetically constrained histories.

### 2. Transport without the missing column

If the word of $z$ ends in $0^r1$, $r\ge1$, move its last one earlier by $r$ places, producing $10^r$. Do this separately for **every** allowable $r$. These are exactly the positive zero-ending histories, each produced once. Indeed raising intervening counts preserves positivity, and in the inverse move the reduced counts are $k-1$ up to time $n-1$, which the barrier allows. Let
$$
 \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\bmod Q,\qquad
 z+\delta_r=z'+aB,\quad 0\le z'<B .
$$
The source residue formula in Part I §2 gives the same terminal state modulo eight at $z+\delta_r$ as at $z$, for the moved history. Consequently its normalised mark at $z'$ is
$$
                         j'=j-a\bmod8.                         \tag{2}
$$
In particular the entire $0^L$ column consists exactly of moves with $r\ge L$. The carry $a$ in (2) matters even when one only wants the sign.

Finally a word with representative $z'$ and normalised mark $j'$ contributes at width $wB$ and left endpoint $x$ the integer
$$
     \sum_{i=0}^{w-1}\ell\!\left(g\left(j'+\left\lceil
                                   \frac{x-z'}{B}\right\rceil+i\right)\right).
$$
This reconstructs the original and the moved histories, proving the theorem. $\square$

The codebook works for arbitrary assigned terminal marks with the lift law. The transport step additionally needs all last-one links. Hence this removes the information gap in the isolated column **across placements**. The resulting signed question is a restriction on which sequences of change bits can arise from the true starting integers. Reconstructibility alone cannot settle it.

[trace.py](supplement/trace.py) starts from literal integer trajectories, forms (1) from changes of the product, discards the terminal marks during decoding, then compares every recovered position and mark with the originals. See [trace.txt](supplement/trace.txt). At date 21 all 8,045 roots and 9,592 moved histories are recovered, including 1,458 ending in $000$. [Trace.lean](supplement/Trace.lean) verifies the signed change-bit lemma and both injectivity claims. The transport argument is on paper.

## Appendix C. How many trailing zeros can we ignore?

In the setting of Part I §1 the last unresolved column (Appendix A) consists of all histories ending in $0^L$. At a single endpoint one can bound its effect by its size. At eight translates we can exploit the fact that **the same unknown phases must serve all eight endpoints**. This gives an exact finite result for genuine Collatz data and a sharp threshold theorem in a separate random model. Neither supplies the eventual sign for the true arithmetic.

### 1. Erasure and the order of the choices

Use $B=2^n$, $Q=8B$, $k=c_n$, $g=3^k\bmod8$ and $\ell=(+,-,+,-,+,+,-,-)$ at a tie. Keep the actual positions of all positive weight-$k$ words. A mark gives the terminal state modulo eight at one representative. Lifting by $B$ adds $g$. Erase the marks of the $M=P_{n-L,k}$ words ending in $L$ zeros. Here $P_{m,a}$ counts positive words of length $m$ and weight $a$, taken as zero if infeasible. Appending the zeros does not violate the barrier.

Allow an adversary to refill each erased mark arbitrarily, retaining the lift law. This allows breaking last-one links across the erasure. With those links imposed and all roots known there would be no choice, by the reconstruction (Appendix B).

For width $wB$ call the test successful at depth $L$ if
$$
 \exists x\quad\forall\text{ refills}\quad\exists i\in\{0,\ldots,7\}
         \quad D_0(x+iB)D_1(x+iB)<0 .                           \tag{1}
$$
The base $x$ can differ between widths. A refill defeating one grid need not defeat all grids. Increasing $L$ makes success easier. Periods and complements reduce the odd multipliers to $1,3$ since the grid contains all translates by $B$. Everything applies to both forecast horizons.

### 2. A certificate for genuine data

At a base $x$ put the zero-state source of each history in bin $j$ if it belongs to $[x+jB,x+(j+1)B)$ modulo $Q$. This is the unique lift with assigned terminal state zero. Let $K$ count the **visible** zero-ending histories by bin and $H$ the one-ending histories. Every nonnegative integer vector $G$ of mass $M$ can be assigned as the missing histogram. Set
$$
 F_{ji}=\sum_{h=0}^{w-1}\ell\big(g(i-j+h)\bmod8\big),\qquad
 A=KF,\quad C=HF .
$$
The votes are $A+GF,C$. Choose weights $t_i$ with $t_i=0$ or $t_i C_i>0$. If
$$
        \Delta=-\sum_i t_i A_i-M\max_j\sum_i F_{ji}t_i>0,        \tag{2}
$$
there must be a strict win. Otherwise every term $t_i(A+GF)_i$ would be nonnegative and their sum would be at most $-\Delta$. One winning zero-cell vote has magnitude at least $\Delta/\sum_i|t_i|$.

**Completeness for fractional refills.** If real nonnegative $G$ is allowed, (2) is also necessary for a forced win on this grid. Write $s_i=\operatorname{sign}(C_i)$. A blocking refill must satisfy $\sum_j G_j F_{ji}s_i\ge -A_i s_i$ for all $i$. Minimise its mass. The programme is feasible by adding a constant to $-K$ and has optimum at most $M$ exactly when the mass can be made $M$, since constant vectors give zero votes. Its dual maximises $-\sum_i t_i A_i$ under the stated sign condition and $Ft\le\mathbf 1$. This proves the claim by finite linear programming duality. In the integer problem we give actual blocking histograms where needed. No integrality assumption on the programme is used.

**Finite theorem.** At $n=70$, $x=0$, the least depth for a forced win on the grid is **18**, for each width class. This permits 93,458,333 independent erased marks at once. The certificates are

| $w$ | $t$ | $\max Ft$ | $\Delta$ |
|---:|---|---:|---:|
| 1 | $(0,0,1,-1,0,0,0,1)$ | 1 | 116,099,348 |
| 3 | $(0,1,1,0,0,0,2,0)$ | 2 | 395,900,404 |

At depth 17 the two integer blocking histograms of mass 582,448,148 are given in [tail_cut.txt](supplement/tail_cut.txt), one per class. These refills need not be genuine. The transcript gives the same two-sided tests at all stored grids for all 18 dates through 70, including grids that already fail without erasure. At date 13 depth three suffices on the zero grid for both classes and depth two fails there.

[tail_cut.py](supplement/tail_cut.py) subtracts the genuine erased histogram from the [full data](supplement/split.txt). To compute the erased histogram it stops a positive prefix at its first step from a path count at most $\lfloor\sqrt M\rfloor$ to a larger one. Every path crosses exactly once if $M>1$. Given this edge, the prefix list has at most $\sqrt M$ entries, and the suffix list has at most $\sqrt M$ since every suffix at the new vertex admits more than $\sqrt M$ prefixes. Join their additive source residues by sorted interval counts. The single-path case is direct. [tail_lp.py](supplement/tail_lp.py) finds weights over the rationals. A positive gap or a literal blocking refill is the certificate in each case.

**Independent checks.** [tail_verify.py](supplement/tail_verify.py) uses the other full transcript and the recursion on $x+1$, summing over **zeros** and joining at the middle zero. The [replay](supplement/tail_verify.txt) agrees on all 43 distinct hidden histograms, 37 positive certificates and 40 blocking refills. To see the formula, set $m=n-L$. On the variable $y=x+1$, an odd step of $x$ sends $y$ to $3y/2$ and an even step to $(y+1)/2$. The zero-state source is therefore
$$
          2^m3^{-k}-1-\sum_{i<m:\ b_i=0} 2^i 3^{-A_i}\pmod Q .
$$
Here $A_i$ counts ones strictly before $i$. The positions of the zeros specify the entire word. Testing positivity at each zero suffices.

[Erase70.lean](supplement/Erase70.lean) checks the width-one and width-three guarantees for every list of 93,458,333 assigned bin indices and the two depth-17 obstructions, conditional on the supplied histograms. Their derivation is outside Lean.

### 3. A sharp threshold in the uniform family model

Partition the genuine histories by the positions of their first $k-1$ ones. Each family has one root ending in one. Indeed, moving the final one to the end of the word leaves the prefix through the penultimate one unchanged. The lowest height between that prefix and the final one is $(k-1)\log_2 3-(n-1)>2-\log_2 3>0$, since $3^k>2^{n+1}$ at a tie. If it has $t$ zeros immediately before that one, the other members move the one back by $r=1,\ldots,t$. Choose **one uniform addition modulo eight per family**, independently, and apply it to the genuine marks of all members before erasure. This keeps every final-one translation and the true positions. It can change the first forecast parity. The top-bit model (Appendix D) keeps more parity data.

Write $N=P_{n-1,k-1}$ for the number of roots. Uniformly at sufficiently late ties the following hold with absolute constants.

* The probability that (1) fails for some odd width is at most $C(M+1)/\sqrt N$.
* For $M\ge C\sqrt N$, the probability that (1) holds for even one odd width is at most $C\exp(-cM^2/N)$.

Consequently the minimum $L$ giving (1) for every odd width is concentrated within a bounded number of bits in probability around
$$
 L_*=\lambda n+\frac{\log_2 n}{4d},\quad
 \lambda=0.2494434671\ldots,\quad d=2.6494203581\ldots .          \tag{3}
$$
More precisely a displacement above $L_*$ tending to infinity gives success with probability tending to one. A displacement below it tending to infinity gives failure with probability tending to one. The correction coefficient is about $0.09436$. This is a counting theorem for the family model. It makes no probability claim about the particular choice of the arithmetic marks.

#### 3.1. Small erasure

Before erasure we prove a win with both margins at least $b=6M+1$. Replacing $M$ histories changes a vote by at most $6M$ at $w=1,3$, so that single placement survives every refill.

There are $\asymp N$ families each of types $t=1,2$. Write $N_t=P_{n-t-2,k-2}$ for their root counts, obtained by appending $10^t1$. For these two types the free positive prefix has bounded positive final height bounded away from zero. Use the fixed-height count estimates of Appendix J or [1, Appendix A]. No type-zero family is required.

Cut the period into arcs after every $\lceil\min(N_1,N_2)/2\rceil$ departures by members of those two types, allowing a shorter final arc. Count a slide between consecutive placements only on the arc containing that edge. Each history departs eight times at distinct sites, and the two types have two and three members respectively. Thus there are at most $1+16(2N_1+3N_2)/\min(N_1,N_2)$ arcs. On each arc $\gg N$ families of each type stay constant. The following construction works for **any** order of the actual departures.

Fix an arc and width. Put $f(j)=\sum_{h=0}^{w-1}\ell(g(j+h)\bmod8)$. An inactive family contributes in coordinates $(D_1,D_0)$
$$
    (f(j),f(j+c))\quad\text{or}\quad(f(j),f(j+a)+f(j+a'))
$$
according to its type, with uniform independent $j$. The fixed offsets include the carries to the siblings. By pigeonhole retain $\gg N$ inactive families of each type with common offsets within type.

We can group a bounded number of these families so two prescribed patterns of their phases differ by a fixed vector with first coordinate at least two and second at most minus two.

* If $c\ne0$ modulo eight, the signs of $f$ have no period $c$. Indeed the four possible lists all have different signs somewhere four apart, which excludes every nonzero cyclic period. The sets of positive signs before and after the shift have equal sizes. There is a pair of indices with sign pairs $(+,-)$ and $(-,+)$. A single type-one family suffices.
* If $c=0$, a type-one family has available difference $(2,2)$ and its negative, since both $1$ and $-1$ occur. Some difference $(2u,2v)$ of type-two values has $u\ne v$. Otherwise $f(j+a)+f(j+a')-f(j)$ would be constant, hence zero by balance, impossible by odd parity. Order the two phases so $u>v$. Use two copies of that difference and add $-(u+v)$ copies of $(2,2)$, reversing the difference for negative coefficients. This gives $(2(u-v),-2(u-v))$. The group size is bounded by eleven since $|u|\le3,|v|\le6$.

Form $\gg N$ disjoint identical groups for this arc. In each reveal whether it occupies either prescribed pattern, revealing its full state if it does not. A group of size $h$ qualifies with probability $2/8^h$, independently. Given $J$ qualifying groups, the count in the first pattern is binomial $(J,1/2)$. It shifts the whole arc along the constructed direction.

The total vote has mean zero and jumps at most two. It therefore comes within one of zero at an integer placement. In the absence of a margin-$b$ win, on any arc containing such a placement at most $b$ counts are possible, by the discrete diameter argument (Appendix D). The shift need not be symmetric when $c\ne0$ and $w=3$. The diameter argument uses only that the first coordinate increases by at least two and the second decreases by at least two per count, after choosing the orientation. The central binomial bound averaged over $J$ gives probability $O(b/\sqrt N)$ per arc. Sum over the bounded number of arcs and two widths. This proves the first assertion.

#### 3.2. Large erasure

For a histogram $Z$ let $\|Z\|_\circ=\max_j|Z_j-\sum_iZ_i/8|$. Here is a **deterministic obstruction** at any grid, including a genuine one. If
$$
                   M\ge8(\|K\|_\circ+21\|H\|_\circ)+7,           \tag{4}
$$
then one integer refill defeats every odd width on that grid. Choose $0\le r<8$ and $q\in\mathbb Z$ so that
$$
         G=21H-K+q\mathbf1+r e_0
$$
has mass $M$. Its entries are nonnegative by (4) after centring. The zero-ending votes now equal 21 times the one-ending votes plus a correction of absolute value at most $7\cdot3=21$ for either width. Nonzero one-ending votes have magnitude at least one, so no opposite signs occur. Complements give the other widths.

In the uniform family model we have
$$
       \mathbb E \sup_x (\|K(x)\|_\circ+21\|H(x)\|_\circ)
                                      \le C\sqrt N.              \tag{5}
$$
To see this, treat the histories at each displacement $r$ separately, taking $r=0$ for the roots and $1\le r<L$ for visible siblings. The $A_r=P_{n-1-r,k-1}$ members at that displacement belong to **distinct** families. Each has an independent uniform initial bin. Sliding $x$ from 0 to $B$ moves each of them once to the preceding bin, in a fixed order determined by its actual residue modulo $B$. For a fixed bin the initial centred count has expected absolute value at most $\sqrt{A_r}$, and the successive changes are independent centred variables of magnitude at most one. The $L^2$ maximal inequality for their partial sums gives expected maximum absolute change at most $2\sqrt{A_r}$. This does not require independence of the initial count from those changes. Sum over eight bins. Other blocks only rotate the bins. Finally sum over $r$ using $A_r\le CN(1+r)(1-\alpha)^r$ from Appendix J (3). This proves (5) without a union bound over exponentially many bases.

Changing the phase of a family of type $t$ changes the supremum in (5) by at most $21+t$. The sum of the squares of these bounds is $O(N)$ by the same tail estimate, since $A_r$ counts families with $t\ge r$. The bounded differences inequality gives the claimed exponential bound by (4) and (5). The refill can depend on the base. This quantifier is essential.

#### 3.3. Locating the transition

Let $\alpha=\log_3 2$, $H_2$ be binary entropy and $\phi(x)=(1-x)H_2(\alpha/(1-x))$. The unique root $\phi(\lambda)=H_2(\alpha)/2$ in $(0,1-\alpha)$ defines (3), with $d=-\phi'(\lambda)=-\log_2(1-\alpha/(1-\lambda))$.

We have $N\asymp n^{-3/2}2^{nH_2(\alpha)}$. For $L/n$ near $\lambda$ the positive path condition costs only a bounded factor in $M$. Indeed the endpoint excess $k-\alpha(n-L)$ is linear, so a positive fraction of rotations are legal by the marked-cut argument of [2, §2.1]. Stirling gives $M\asymp n^{-1/2}2^{n\phi(L/n)}$. The rounding in $k$ changes only bounded factors. For $L=\lambda n+O(\log n)$ this yields
$$
         \log_2(M/\sqrt N)=\tfrac14\log_2 n-d(L-\lambda n)+O(1).
$$
Apply the two probability bounds and use monotonicity for displacements outside this range. This proves (3). The constant in the bounded window is unspecified, so this is not a prediction of the precise finite cutoff.

The small-erasure direction also applies with the first two forecast parities **kept genuine** in the independent depth-three switch model of Appendix D. Its switch count is comparable to $N$, so (2) of Appendix D applies with $b=6M+1$. The large-erasure proof here needs centred histograms and has no such extension from these estimates alone.

## Appendix D. How exceptional is failure of the one-bit test?

Use Part I §1 at a tied date $n$. The left endpoint still moves through its whole period, the start is uniform on the interval, and the decision threshold remains exactly one half. The theorem below counts assignments of the **last forecast bit**. The first two forecast bits, every history position, and all final-one translations are kept. It gives a deterministic necessary condition for failure and a counting theorem in the enlarged space. The actual arithmetic selects one specific assignment. Its membership in the exceptional set remains open.

### 1. Statement

Fix any integer $D\ge3$. Write $m=n-D$, $M=2^m$, $d=2^D$, $B=dM$, $Q=8B$, $k=c_n$, $u=k-2$. Use all positive prefixes of length $m$ and weight $u$. Let $P=P_{m,u}$ be their number. Each prefix has a representative $0\le z<M$, with genuine mark $y=T^m(z)\bmod 8d$. On every lift $z+lM$ use the mark $y+l3^u\bmod8d$.

One switch replaces $y$ by $y+4d$ on this entire prefix, simultaneously on all lifts. Each prefix can be switched independently. This keeps the true parities through time $n+2$ (bits indexed $0,\ldots,n+1$) and toggles bit $n+2$. Indeed after any $D$ more steps the difference is $4\cdot3^a\bmod8$, with $a$ the weight of the suffix. Hence it is four, regardless of the suffix. In particular every affine translation between words with this common prefix is preserved at the same final weight. Moreover **every** final-one move at count $k$ is preserved. For a switched prefix, both of the final two ones occur within the suffix. Moving the last one to any legal position after the penultimate one stays in that suffix. The inverse argument excludes a move into a switched group from outside. This works even for moves deeper than $D$ elsewhere, since those families are untouched.

**Theorem.** For all sufficiently late ties the fraction of these $2^P$ assignments for which some odd width has no strict one-bit win at any placement is at most
$$
                          C_D P^{-1/2}.                         \tag{1}
$$
The successful endpoints can depend on the width. The estimate applies simultaneously to both horizons since the labels on the final state are the same. In particular $P\asymp_D 2^{nH_2(\alpha)}n^{-3/2}$, where $\alpha=\log_3 2$ and $H_2$ is binary entropy, so (1) is exponentially small. The count estimate follows from the binomial bounds and positive rotations of [1, Appendix A] at bounded positive final height $\kappa u-m=\theta+D-2\kappa$ bounded away from zero, where $\kappa=\log_2 3$ and $\theta=\kappa k-n\in(1,3-\kappa)$.

The same counting theorem has a sparse version. For $1\le s\le c_D P$ one can select at most $C_D s$ switches in advance and leave **every other mark genuine**. Among independent fair choices on those switches the exceptional fraction is at most $C_D/\sqrt{s}$. Thus even a vanishing fraction of changes can suffice for the counting result. In fact (1) and the sparse result can be strengthened to guarantee many winning placements, as described below.

### 2. A path through the origin

Use the integer coordinates $(D_1,D_0)$ and interpolate linearly between consecutive endpoints. Each edge moves at most one coordinate, by $0$ or $\pm2$. This holds after the switches because a departing history is replaced by a lift of the same word. Each coordinate has mean zero and takes both signs. The mean follows from the eight lifts. To see nonconstancy, use one eligible departure in that cell and its eight lifts. The entering and departing labels cannot all agree since the lag $w3^k$ is odd and the label is not constant.

If there is no win, the entire interpolated path lies in the two closed quadrants $ab\ge0$. This follows also on edges because one coordinate is constant there. It must visit the origin in crossing from one quadrant to the other. The visit may be halfway along an edge. In particular this argument handles a sign change from $-1$ to $1$.

Here is the useful restriction on **constant translations** of an arc of this path. If shifts $v,v'$ each make the arc stay in the two closed quadrants and visit the origin, they must be comparable in coordinatewise order. Indeed at a time when the first translated arc vanishes, the second takes value $v'-v$, whose coordinate product is nonnegative. Thus the admissible shifts form a chain. A line in a direction with strictly opposite coordinate signs intersects it in at most one point. No distributional limit theorem for paths is needed.

### 3. Constant shifts on a short interval

Partition the period into $16d$ closed arcs of length $M/2$, overlapping only at their endpoints. First fix one arc and one $w=1,3$. Take the prefixes for which the residue $z\bmod M$ lies in the half-block **outside** this arc's departing sites. Their contributions stay constant along the arc. At the left endpoint each such prefix has $wd$ consecutive input lifts in the interval. Within this complementary half-block the first lift index $l$ is fixed. Write $a=y+l3^u\bmod8d$ for its first mark.

For every specified $a$ the number of these prefixes is $(1/(16d)+o(1))P$, uniformly over the finitely many arcs and marks. Indeed if $X$ is the prefix's zero-state source modulo $Q$, its representative with mark $y$ is $X+M3^{-u}y\bmod Q$. Restricting that representative to the desired half of $[0,M)$ is a single translated arc of length $M/2$. Apply [2, Theorem 3] at precision $n+3$, length $m$ and weight $u$. We have $u\ge c_m$ and $m-u\asymp n$. This is the only uniform distribution input. It applies to the **true** orientations before any switches. For fixed $D$ we need it only for finitely many arcs and marks, so the threshold for sufficiently late ties can be chosen from that theorem and $D$ alone.

Let $F(a)$ be the two votes contributed by $wd$ consecutive lifts starting with mark $a$, discarding suffixes that fail the barrier or weight. This depends on the mark alone since the prefix is positive and its count fixed. Put
$$
        V(a)=(F(a)-F(a+4d))/2 .
$$
Switching changes the contribution by $-2V(a)$, and $V(a+4d)=-V(a)$.

**Lemma.** Among the differences $V(a+3^u)-V(a)$ there is a nonzero horizontal one and a nonzero vertical one.

**Proof.** Sliding by one lift removes the start at $a$ and adds the lift at $a+wd3^u$. Their suffixes agree, and at eligible suffixes their terminal states differ by $w3^k\bmod8$. For $V$ the label becomes
$$
                   o(j)=(\ell(j)-\ell(j+4))/2 .
$$
Hence a difference acts in just the departing cell. Both cells occur, since the suffixes $0^{D-3}101$ and $0^{D-3}110$ are eligible. Here $c_{n-3}=k-2$ and $c_{n-1}=k-1$. Any fixed such suffix is realised at some $a$ by the parity bijection. Replacing $a$ by $a+id$ leaves it unchanged and advances its terminal state by $i3^2$, visiting all residues. Since $o$ is nonconstant and the lag is odd, at least one of these differences is nonzero for each suffix. $\square$

It follows that there are four specified marks, allowing repetitions, whose responses sum to a vector $v$ with $v_1>0>v_2$. Each difference is the sum of the responses at $a+3^u$ and $a+4d$. Take the horizontal and vertical differences with the desired signs, adding $4d$ to both marks of a pair to reverse its sign if needed. We can therefore form at least $c_D P$ disjoint groups of four inactive prefixes, each with this very same sum. Switching all four changes the vote path by $-2v$ throughout the arc. The individual coordinates of $v$ are nonzero integers.

### 4. Counting the exceptions

For the fixed arc and width, take $s$ disjoint groups as above. Expose all other switches. In each group expose whether its four switches agree and, when they disagree, expose the full pattern. The number $J$ of agreeing groups has binomial law with parameters $s,1/8$. Conditionally, each of these $J$ groups is independently all original or all switched with equal probabilities. Relative to the all-original choice on those groups, the path on the arc is translated by $-2bv$ for a binomial count $b$ with parameters $J,1/2$.

By §2 at most **one** value of $b$ can produce a path on this arc that stays in the two quadrants and visits zero. Its conditional probability is at most $C/\sqrt{1+J}$ by the central binomial bound. The expectation is $O(s^{-1/2})$, for instance by splitting at $J=s/16$ and using Chebyshev's inequality below that point. Sum over $16d$ arcs and two widths. Complementary intervals negate both votes, and whole periods contribute zero. This proves (1) by taking $s=\lfloor c_D P\rfloor$. For the sparse version take the union of the selected groups for the arcs and widths. The groups need be disjoint only **within** a single arc and width, as we condition afresh for each bound. Their union has at most $128d s$ members. This proves the claimed simultaneous statement.

### 5. Margins and genuine assignments

For an integer $b_0\ge1$ call a placement strong if both absolute votes are at least $b_0$ and their signs differ. A discrete argument handles the margin. The integer sequence $S=D_1+D_0$ has mean zero and jumps of size at most two. Hence some integer point has $|S|\le1$. If there is no strong placement, then at any such point both votes have absolute value at most $b_0$. Indeed a vote of magnitude $b_0+1$ or more would require an opposite vote of magnitude at least $b_0$.

Fix an arc and the conditioning in §4. Consider the counts $b$ for which the translated arc has such a point and contains no strong placement. Two possible counts $b,b'$ must satisfy $|b-b'|<b_0$. Otherwise the shift between the two paths moves the coordinates by opposite signed amounts of magnitude at least $2b_0$. At the point of the first path just found, the second would give a strong placement. Consequently at most $b_0$ counts are possible. The same binomial estimate now yields
$$
 \Pr(\text{at least one odd width lacks a strong placement})
                      \le C_D b_0/\sqrt{s}.                     \tag{2}
$$
Thus for any $b_0=o(\sqrt s)$ the proportion of assignments with strong wins at every odd width tends to one. Each such win persists for at least $\lfloor(b_0-1)/2\rfloor$ further slides in either direction. The estimate uses absolute **vote** margins and does not imply a positive fraction of the interval population gained in accuracy.

There is also a deterministic conclusion. If the **genuine** votes never disagree at one width, choose an arc of the genuine path containing an origin visit. Every one of its $c_D P$ disjoint groups of four in §3, switched by itself, produces a strict win at the nearest integer endpoint to that visit. At that endpoint before switching, both votes are at most one in absolute value. Each group moves them by opposite signed amounts of magnitude at least two. This proves sensitivity of a hypothetical failure to very sparse changes, with the same endpoint for all these interventions. It does not exclude failure at zero changes.

The switches are an analytical device. They do not give extra freedom to a genuine Collatz trajectory. No exceptional-probability estimate by itself proves the eventual one-bit theorem for its unique arithmetic choice.

### 6. Verification

[Chain.lean](supplement/Chain.lean) checks the discrete crossing, the box of size $b_0$ and the strict diameter bound on admissible counts, including uniqueness for $b_0=1$. The prefix counts, uniform distribution, group construction and probability estimates remain on paper.

[chain.py](supplement/chain.py) checks 222 response tables comprising 238,464 marks and exhausts several small switch spaces. In [chain.txt](supplement/chain.txt), $D=0$ denotes a separate test that allows one independent top-bit switch on **every** family sharing its first $k-1$ ones. At $n=10$ all 4,096 such assignments win for each width. At $n=13,D=3$ there are 30 prefixes of length ten and weight seven. Each has three completions, $011,101,110$. The 90 corresponding histories can change in triples and the other 83 stay genuine. For each of $w=1,3$ the exceptional set is empty among all $2^{30}$ assignments. This does not allow 85 independent family choices at date 13.

[affine13.py](supplement/affine13.py) independently generates the 173 histories from the positions of the nine ones and the inverse formula for the source. It uses a different split of the switches, direct threshold masks for the two votes and individual endpoints on a grid. The first 15 cuts at width one and 64 at width three suffice to cover every assignment by a win. See [affine13.txt](supplement/affine13.txt). In both calculations a bit set records a surviving assignment, and strict disagreement discards it. No random sampling enters either enumeration.

## Appendix E. A forbidden interval for the two last-bit populations

Use the positive words of Part I §1. Put $\gamma=\log_2 3$, $\beta=\gamma-1$, $\alpha=1/\gamma$, $k=\lceil\alpha n\rceil$, $m=n-1$, $b=k-1$ and $x=\gamma b-m$. At a tie, $1-\beta<x<2-2\beta$ and $x\ne\beta$ for $n\ge5$. Both phases occur infinitely often by irrational rotation. In this appendix $b$ counts ones in a prefix and $x$ is its height.

**Theorem.** For every tied $n>67$ the ratio of last-zero to last-one populations satisfies
$$
 \frac{P_{m,b+1}}{P_{m,b}}\quad
 \begin{cases}
 >2.002 & x<\beta,\\
 <1.495 & x>\beta .
 \end{cases}
$$
This holds for every interval multiplier. The upper comparison holds already from date 5. The exact Pascal counts in [population.txt](supplement/population.txt) give the exceptions to the lower bound among ties from date 5 with $x<\beta$. They are 10, 18, 29, 37, 48, 56 and 67. The last has ratio $27396903118547104/13759389839553008<2$.

**Meaning for the vote.** Choose a positive word ending in one at count $k$ uniformly, and let $Z$ be the number of zeros immediately preceding its final one. The ratio is precisely $\mathbb E Z$. Indeed moving the one left by any of $1,\ldots,Z$ places gives a bijection from these marked choices to the positive words ending in zero, by Part I (1). If $x<\beta$, even the first such move is compulsory in the sense that $Z\ge1$ for every word. The prefix before a final $11$ would end at negative height $x-\beta$. The theorem controls the total multiplicity in that identity. The different moves still evaluate the signs at different placements.

### Reverse comparison

Let $f_0(z)=\mathbf1_{[0,\gamma)}(z)$ and define for real $z$
$$
 f_{s+1}(z)=\mathbf1_{z>0}\{f_s(z-\beta)+f_s(z+1)\}.
$$
At $z=\gamma a-s>0$, $f_s(z)=P_{s,a}$. Read a path backwards from height $z$. Its intermediate heights must be positive and its final height a multiple of $\gamma$ in $[0,\gamma)$, hence zero. For $s\ge1$ the support where $f_s>0$ is $(0,\gamma+s\beta)$ by induction.

For $z>0$ let $r_s(z)=f_s(z+\gamma)/f_s(z)$, set to zero beyond the support. Extend $r_s$ to $+\infty$ at $z\le0$, except $r_0(0)=0$. Since $z-\beta+\gamma=z+1$, for $z>0$
$$
 r_{s+1}(z)=(T r_s)(z)=
 \frac{1+r_s(z+1)}{1+1/r_s(z-\beta)}.
$$
A zero left input gives zero, and an infinite left input removes the denominator correction. To check the boundary cases, if $z\ge(s+1)\beta$ then $f_s(z+1)=0$, the left input is zero and both sides vanish. If $0<z\le\beta$ and $s\ge1$, the left input is infinite and both sides equal $1+r_s(z+1)$. At $s=0$ the same applies for $0<z<\beta$, while at $z=\beta$ the choice $r_0(0)=0$ gives zero on both sides. The output is extended by infinity at $z\le0$.

The operator is increasing in both inputs. Thus $r_s$ is nonincreasing in height, and nondecreasing in time since $r_0\le r_1$. For $m\ge72$ and $x<\beta$ we get the uniform lower bound
$$
 r_m(x)\ge r_{72}(\beta)
 =\frac{4874117706936357804}{2434594720656057469}>2.002 .
$$
For $68\le n\le72$ the only tie is 70 and it has $x>\beta$.

For the other direction put $U(z)=\beta(z+\gamma)/z$ on $z>0$, infinite otherwise. Direct substitution gives $TU=U$ above $\beta$. Below or at $\beta$ the inequality $TU\le U$ follows from $U(z)-U(z+1)=\beta\gamma/(z(z+1))\ge1$. Since $r_0\le U$ and $T$ preserves order, $r_s\le T^sU\le U$ for every $s$. Consequently $r_m\le T^7U$ for **every** $m$, by applying seven comparisons to $r_{\max(m-7,0)}\le U$ and using monotonicity in time. The function $U$ is nonincreasing, hence so is $T^7U$. Thus $r_m(x)\le(T^7U)(\beta+)$ if $x>\beta$.

### Two short exact calculations

For the lower bound start at $\beta+j\gamma$ for $j=0,1$. After $h$ steps with $i$ downward moves the height is $h-1+(1+j-i)\gamma$. Starting with the list $[1]$, take a Pascal step and retain its first $1+j+\lceil(h-1)/\gamma\rceil$ entries. This keeps exactly the positive heights. At $h=72$ the last entry alone lands in $[0,\gamma)$ and gives the displayed counts.

For the upper bound use $g_0(z)=z\beta^{z/\gamma}$ for $z>0$, zero otherwise. Its ratio at distance $\gamma$ is $U$. Apply the same linear recurrence as for $f$. The term $g_s(z+1)$ keeps every $g_{s+1}$ positive for $z>0$, so division gives the ratio $T^sU$ at step $s$. Take the right limit at the two starting points, so at $h=1$ the path hitting zero is also retained. There are no later exact hits. At step seven the two lists are
$$
 A_0=(1,7,20,28,19),\qquad A_1=(1,7,21,35,34,18).
$$
Factoring the exponentials from the two sums yields
$$
 (T^7U)(\beta+)=\beta
 \frac{\sum_i A_1(i)\beta^{-i}(7+\beta+(1-i)\gamma)}
 {\sum_i A_0(i)\beta^{-i}(7+\beta-i\gamma)}
 <1.49417 .
$$
To check the last inequality, use $389/665<\beta<568/971$, from $3^{665}>2^{1054}$ and $3^{971}<2^{1539}$. Bound each positive factor in the numerator upwards and each denominator factor downwards, collecting the $\beta$ coefficient in the linear factors first. This proves the theorem.

[population.py](supplement/population.py) reproduces the comparisons with integers and fractions. A separate forward Pascal check in [population.txt](supplement/population.txt) covers 392 ties through date 1500. No floating-point decisions or asymptotic estimates are needed for the theorem. See the limiting phase curve (Appendix F) for the distribution over ties.

## Appendix F. The limiting law of the two populations at a first-descent tie

We continue the finite ratio comparison (Appendix E). We study the **sizes** of the last-bit cells at the prescribed tied count. It does not determine the signs of their label sums. A large imbalance in sizes is consistent with strict majorities in either direction.

### 1. Statement

Write $\gamma=\log_2 3$, $\beta=\gamma-1$, $p=1/\gamma$, $q=1-p$, and $h(m,b)=\gamma b-m$. Let $P_{m,b}$ be the number of binary words of length $m$ and weight $b$ with $h(j,A_j)>0$ for every nonempty prefix, where $A_j$ counts its ones. Include the empty word and put $P_{m,b}=0$ outside $0\le b\le m$. Write
$$
 Q(m,b)=P_{m,b}p^bq^{m-b},\qquad
 R(x)=\sum_{0\le h(m,b)<x}Q(m,b).
$$
Use $R(x)=0$ for $x\le0$. Below we show that $R(x)$ is finite and at least one for every $x>0$.

**Theorem.** For $x>0$ define
$$
                    F(x)=\beta\,\frac{R(x+\gamma)}{R(x)}.
$$
Uniformly for $1\le b\le m$ with $0<x=h(m,b)\le H$ and any fixed $H$,
$$
          \frac{P_{m,b+1}}{P_{m,b}}=F(x)+O_H(m^{-1/2}).          \tag{1}
$$
The denominator is positive since one can put the ones first. Section 7 improves the error in (1) to $O_H(\log(2m)/m)$ by combining the two populations before estimating the rotation sums. The curve $F$ is strictly decreasing and left continuous. All its variation on bounded closed subintervals of $(0,\infty)$ is accounted for by jumps. The jump locations are precisely the dense set
$$
          \{\beta a-d>0:\ a\ge1,\ d\ge0 \text{ integers}\}.
$$
The closure of its range on each such interval has Hausdorff dimension at most $1/2$ by §6 and at most $2/5$ by the additional cancellation argument in §7. The argument here gives only upper bounds.

The separate two-walk argument (Appendix G) obtains matching orders for the finite error and the individual jump sizes on compact positive intervals, and proves exact box dimension $2/5$. The distinction between Hausdorff and box dimension matters here.

At a tied date set $m=n-1$ and $b=c_n-1$, where $c_n=\lceil pn\rceil$. The cell-size ratio in the order **last zero divided by last one** is the left side of (1). The common width multiplier cancels. Put $I=(1-\beta,2-2\beta)$. The tied dates correspond to
$$
         m=\lfloor\gamma b\rfloor,\qquad x=\{\gamma b\}\in I.
$$
Indeed the tie inequality is $1<\gamma(b+1)-(m+1)<3-\gamma$. This forces the displayed conditions, and conversely these conditions give the tie and $b+1=c_n$ because $3-\gamma<\gamma$. Thus, ordered by date, these ratios have a **singular continuous limiting distribution**. More precisely, the empirical measures giving mass $1/N$ to each of the first $N$ tied-date ratios from date 5 converge weakly to the image of normalised Lebesgue measure on $I$ under $F$. Irrational rotation gives equidistribution of the phases conditional on $I$. Composing a bounded continuous test function with $F$ on the closed interval gives a Riemann integrable function since $F$ is monotone. The uniform error in (1) vanishes. Strict decrease rules out atoms, so the distribution functions converge uniformly. The covers in §6 have total length tending to zero, proving singularity. The limiting proportion on the high side of the population gap (Appendix E) is the relative length of the part of $I$ below $\beta$, namely $(2\beta-1)/(1-\beta)$.

For orientation, the numerical evaluation [6] gives $F(\beta)\approx2.09527$ and $F(\beta+)\approx1.46973$. The fraction above the gap is about $0.4094$. These decimals illustrate the jump. The finite inequalities of Appendix E use integer comparisons independently of this evaluation.

### 2. A harmonic function for the reversed walk

Take independent increments $\beta,-1$ with probabilities $p,q$. Their mean is zero. Start at zero and call the sums $S_j$. They are pairwise distinct along each path by irrationality. The walk reaches arbitrarily high and arbitrarily low levels almost surely. For example, stop on leaving $(-a,b)$ with $a,b>0$. The exit is almost surely finite since a long enough run of positive steps forces exit, and the stopped sums are bounded. The mean-zero identity gives probability at least $a/(a+b+\beta)$ of exiting at the top. Send $a$ to infinity. The other direction follows in the same way using the lower overshoot bound one.

Time $m$ sets a new strict maximum if and only if reversing the first $m$ steps gives a positive word. Include time zero as a record. Thus $R(x)$ is the expected number of record heights below $x$. Successive increases of the record height are independent with the same law, supported in $(0,\beta]$, by restarting at each record. Write $\mu$ for their positive mean. The number of increases needed to reach $x$ is exactly the number of record heights below $x$, including zero. It has finite expectation since each increase has probability at least $p$ of equalling $\beta$. The expected sum of the increases through this crossing is $\mu R(x)$, by summing individually and using independence of each increase from the event that it is needed. Hence
$$
                         x\le\mu R(x)\le x+\beta.              \tag{2}
$$

The first failure occurs by a negative step after a positive prefix of height in $[0,1)$, including the empty prefix. Height one is impossible. Certain failure therefore gives $qR(1)=1$. Considering the last step of a positive word gives for every $x>0$
$$
 R(x)=1+pR(x-\beta)+q(R(x+1)-R(1))=pR(x-\beta)+qR(x+1).        \tag{3}
$$
It follows that $F$ is a fixed point of the order-preserving operator in the finite ratio comparison,
$$
       (Tr)(x)=\frac{1+r(x+1)}{1+1/r(x-\beta)}\quad (x>0).
$$
Use value $+\infty$ at nonpositive arguments for $F$, and interpret the displayed fraction as zero if $r(x-\beta)=0$. To verify the equation substitute the ratio for $F$ and use (3) at both $x$ and $x+\gamma$. At $x\le\beta$ the term $R(x-\beta)$ is zero. Equation (2) also gives
$$
       \beta\le F(x)\le U_*(x):=\beta+\frac{\beta(\gamma+\beta)}{x}
            \qquad (x>0).                                    \tag{4}
$$
The lower inequality follows from monotonicity of $R$.

### 3. Convergence of the finite comparison, including off the lattice

For clarity define $f_0(x)=\mathbf1_{[0,\gamma)}(x)$ and
$$
 f_s(x)=\mathbf1_{x>0}\big(f_{s-1}(x-\beta)+f_{s-1}(x+1)\big).
$$
For $s\ge1$ put $r_s(x)=f_s(x+\gamma)/f_s(x)$ on $0<x<\gamma+s\beta$, zero above or at the upper endpoint and $+\infty$ on $x\le0$. Use $r_0=0$ on $[0,\infty)$ and $+\infty$ below zero. The exceptional value at zero is needed for the initial step. The support description follows by induction. At $x=h(s,b)>0$, reversing a word ends at a multiple of $\gamma$, forced to be zero by the terminal interval. This gives $r_s(x)=P_{s,b+1}/P_{s,b}$ when $b\le s$. By the reverse comparison (Appendix E), including its boundary conventions, the ratios satisfy $r_{s+1}=Tr_s$ at positive arguments. They are nonincreasing in $x$ and nondecreasing in $s$. Since $r_0\le F$, order preservation and $TF=F$ give $0\le r_s\le F$ on positive arguments.

Put $U_s=T^s U_*$, using infinity on $x\le0$. These upper bounds decrease in $s$ and are nonincreasing in $x$. In fact $V(x)=\beta+C/x$ satisfies $TV\le V$ for $C\ge\beta\gamma$. For $x>\beta$ the numerator of the comparison after multiplying by $1+V(x-\beta)$ is
$$
  V(x)(1+V(x-\beta))-V(x-\beta)(1+V(x+1))
       =\frac{C(C-\beta\gamma)}{x(x+1)(x-\beta)} .
$$
For $0<x\le\beta$ use $V(x)-V(x+1)\ge1$. Thus
$$
                     r_s\le F\le U_s\le U_* .
$$

Here is a quantitative squeeze. A path counted by $f_s(x)$ takes $b=\lfloor(x+s)/\gamma\rfloor$ downward steps of size $\beta$. At any of the other $s-b$ positions replace the upward step by a downward step and start at $x+\gamma$. All heights up to the replaced step increase by $\gamma$, and subsequent heights remain the same. Each resulting path has at most $b+1$ preimages. For $0<x\le2\sqrt s$ and sufficiently large $s$ this gives
$$
 r_s(x)\ge\frac{s-b}{b+1}\ge\beta-O\left(\frac{x+1}{s}\right).
$$
With $\Delta_s=U_s-r_s$ on positive arguments,
$$
      0\le \Delta_s(x)\le \frac{\beta(\gamma+\beta)}{x}
                         +O\left(\frac{x+1}{s}\right).          \tag{5}
$$

For $s\ge1$ and $x>\beta$ subtraction of the recursions gives
$$
 \Delta_{s+1}(x)=a\Delta_s(x-\beta)+d\Delta_s(x+1),
 \quad d=\frac{U_s(x-\beta)}{1+U_s(x-\beta)},\quad
 a=\frac{1+r_s(x+1)}
   {(1+r_s(x-\beta))(1+U_s(x-\beta))}.
$$
Here $d\ge q$ by (4) and $0\le a\le1-d$ by monotonicity of $r_s$. At $0<x\le\beta$ use only the upward term with $d=1$. Thus we can bound the gap by averaging subsequent gaps at decreasing time indices, taking a step $+1$ with probability $d$ and $-\beta$ with probability $1-d$. The chain stays positive.

Let $M_s=\sup_{0<x\le2\sqrt s}\Delta_s(x)$, finite for $s\ge1$ since $U_1$ is bounded near zero. Put $h=\sqrt{s}/10$. For $h\le x\le2\sqrt s$, (5) gives $O(s^{-1/2})$. From below $h$ stop the averaging chain upon reaching $h$ or after $\lfloor s/2\rfloor$ steps. Before stopping, the conditional expected increase in the square of its position is at least $\beta$. Indeed the mean step is nonnegative and its second moment is at least $q+p\beta^2=\beta$. Summing conditional expectations, the expected stopped duration is at most $(h+1)^2/\beta$. The probability of failing to reach $h$ is therefore less than $1/10$ for all large $s$. At a hit the remaining index is at least $s/2$ and (5) gives $O(s^{-1/2})$. Otherwise the remaining gap is at most $M_{\lceil s/2\rceil}$. Hence
$$
           M_s\le C s^{-1/2}+\tfrac1{10} M_{\lceil s/2\rceil}.
$$
Induction gives $M_s=O(s^{-1/2})$. This proves (1) and uniform convergence of the two bounds to $F$ on bounded positive intervals.

### 4. Every attainable positive height gives a jump

By §3, $F$ is nonincreasing. The measure assigning mass $Q(m,b)$ to each attainable height is locally finite by (2), although its atoms are dense. Since $R(x)$ counts mass strictly below $x$, continuity from below makes $R$ and hence $F$ left continuous on the positive half-line. Write $F(y+)$ for its right limit. First it jumps at $\beta$. Indeed
$$
 F(\beta)=1+F(\beta+1),\qquad
 F(\beta+)=\frac{1+F((\beta+1)+)}{1+1/F(0+)} .
$$
Here $F(0+)$ is finite and positive by the definition via $R$. By strict dependence of $T$ on its two finite positive inputs above $\beta$ and on its right input everywhere, a jump at $y$ propagates to $y+\beta$ and, if positive, to $y-1$. Starting at $\beta$, first adding and then subtracting produces all $\beta a-d>0$ with integral $a\ge1,d\ge0$. This set is dense by irrationality. In particular $F$ is strictly decreasing.

There are no other jumps. A jump requires a mass of $R$ at $x$ or $x+\gamma$, and in the latter case $x=\gamma(a-1)-j$ if $x+\gamma=\gamma a-j$ with $a\le j$. On compact positive intervals the variation of $F$ is dominated by a constant times the sum of the variations of $R(x)$ and $R(x+\gamma)$ on every subinterval, by the quotient formula and $R\ge1$. Thus its variation measure is purely atomic.

Each height $x=h(m,b)>0$ has a unique representation by irrationality. Put $A=Q(m,b)$. At $x+\gamma$ the mass is $Q(m,b+1)=A P_{m,b+1}/(\beta P_{m,b})$, interpreted as zero if $b=m$. Subtracting the two quotients gives the exact identity
$$
 F(x)-F(x+)=\frac{A}{R(x)+A}
      \left(F(x)-\frac{P_{m,b+1}}{P_{m,b}}\right).            \tag{6}
$$
In particular the finite ratio lies strictly **below the right limit** at its own phase.

### 5. Uniform local mass estimate

Put $c=(2\pi pq)^{-1/2}$. We claim uniformly for $0<x=h(m,b)\le H$ that
$$
           Q(m,b)= c m^{-3/2} R(x)+O_H(m^{-2}).               \tag{7}
$$
Here is a short derivation using the Euler derivative of a formal power series. Put
$$
 G=\sum_{m,b}Q(m,b)X^bY^{m-b},\qquad D=1-pX-qY,\qquad E=DG .
$$
By appending one step, $E$ has constant term one and all its other terms have negative height. For $\partial=X\partial_X+Y\partial_Y$, the series $\partial G/G$ has only positive heights, and $\partial E/E$ only negative heights. Since
$$
   \partial G/G=\partial E/E+(pX+qY)/D ,
$$
the positive-height coefficients of $\partial G/G$ are exactly the unrestricted binomial masses. Multiplying by $G$ gives
$$
 m Q(m,b)=\sum_{\substack{0\le j<m\\0\le h(j,a)<x}}
      Q(j,a)\Pr\{\operatorname{Bin}(m-j,p)=b-a\}.             \tag{8}
$$

Let $v_j(x)$ be the sum of $Q(j,a)$ over the indicated heights, so $\sum_{j\ge0}v_j(x)=R(x)$. Each $j$ contributes at most $O_H(1)$ terms. The binomial mass in (8) for $d=m-j$ is $c d^{-1/2}+O_H(d^{-3/2})$ by Stirling's formula since $|(b-a)-pd|\le pH$. Small $d$, even infeasible targets, are absorbed in the error.

First obtain $Q(m,b)\le C m^{-3/2}$ by induction. The part of (8) with $j\le m/2$ is at most $C_1 m^{-1/2}$ since $R(H)<\infty$. The remaining part by induction is at most $C_2 C m^{-1}$ by summing $d^{-1/2}$. Choose a threshold so $C_2/\sqrt m\le1/2$ beyond it, then $C\ge2C_1$ large enough for the initial cases. This closes the induction. Now reinsert the estimate in the Stirling error, splitting at $m/2$ as before. It gives
$$
 \frac{m^{3/2}Q(m,b)}{c}
    =\sum_{0\le j<m}v_j(x)(1-j/m)^{-1/2}+O_H(m^{-1}).        \tag{9}
$$
Replacing the weights by one and extending the sum to infinity costs $O_H(m^{-1/2})$. On the first half the change in weight is $O(j/m)$, on the second half the weights sum to $O(m)$ and $v_j=O_H(m^{-3/2})$, and the infinite tail is bounded by the same induction estimate. This proves (7) and independently gives (1) by applying (7) at $x$ and $x+\gamma$ with upper bound $H+\gamma$ and taking the ratio.

When applying (7) to the ratio in (1), use the uniform estimate through $H+\gamma$ to include the shifted argument.

### 6. Dimension from the jumps

Equations (1), (6), and (7) bound each jump at height $h(m,b)\in[A,H]$ by $O_H(m^{-2})$ for $0<A<H$. There are at most $O_H(1)$ such heights per $m$. In the interval $[F(H),F(A)]$ remove all the open jump gaps $(F(x+),F(x))$ with $A\le x<H$ and $m\le M$. The remaining $O_H(M)$ closed intervals cover the closure of the range. Their total length is $O_H(1/M)$ by pure atomicity. By concavity, for $1/2<s<1$ the sum of their lengths to power $s$ is $O_H(M^{1-2s})$. This tends to zero, proving the first dimension estimate.

### 7. Exact cancellation of the moving cutoff in the ratio

We can improve the dimension estimate without any bound on the partial quotients of $p$. For $j\ge1$ put
$$
 K_m(j)=\begin{cases}
 j^{-3/2}\big((1-j/m)^{-1/2}-1\big),&j<m,\\
 -j^{-3/2},&j\ge m .
 \end{cases}
$$
By (7),
$$
 v_j(x)=c j^{-3/2} f_x^*(\{pj\})+O_H(j^{-2}),\qquad
 f_x^*(t)=\sum_{\substack{i\in\mathbb Z\\0<\gamma(i-t)<x}}
                 R(\gamma(i-t)).
$$
Indeed $a=\lfloor pj\rfloor+i$ gives just these heights, and infeasible indices affect only bounded $j$ depending on $H$. These periodic functions have uniformly bounded suprema and total variations for $0<x\le H$, by monotonicity of $R$ and the bounded number of terms on $[0,1]$. Thus (9) gives
$$
 \frac{m^{3/2}Q(m,b)}{c}-R(x)
     = c\sum_{j\ge1}K_m(j) f_x^*(\{pj\})+
                              O_H(\log(2m)/m).               \tag{10}
$$
For the error, use the $O(j/m)$ weight change for $j\le m/2$ against $j^{-2}$, then the second-half and tail bounds as in (9).

The constant component contributes only $O_H(1/m)$ because
$$
 \int_0^1 t^{-3/2}\big((1-t)^{-1/2}-1\big)\,dt
       =2=\int_1^\infty t^{-3/2}\,dt .
$$
For the first integral a primitive is $2(1-\sqrt{1-t})/\sqrt t$. In $\sum_jK_m(j)$ the corresponding Riemann sums carry a factor $m^{-1/2}$. Their error before this factor is $O(m^{-1/2})$ by treating the two endpoint cells of length $1/m$ separately, bounding the derivative on the interior by $O(t^{-3/2}+(1-t)^{-3/2})$, and using monotonicity on the tail.

We only need the **ratio** of the two populations. Here the two moving boundary terms in (10) cancel exactly. Set
$$
 \lambda=\frac{R(x+\gamma)}{R(x)},\qquad
 B_x(t)=f_{x+\gamma}^*(t)-\lambda f_x^*(t),\qquad
 C_j=v_j(x+\gamma)-\lambda v_j(x).
$$
Then $\sum_{j\ge0}C_j=0$, and $|C_j|\ll_H (1+j)^{-3/2}$ by §5. For $y>0$, expanding $R$ in $f_y^*$ gives
$$
 f_y^*(t)=\sum_{0\le h(j,a)<y}Q(j,a)
 \left(\left\lceil t+\frac y\gamma\right\rceil-1
              -\left\lfloor t+\frac{h(j,a)}{\gamma}\right\rfloor\right).
$$
The parentheses count exactly the integers $i$ with $h(j,a)<\gamma(i-t)<y$. The open endpoints matter. In $B_x$, the ceiling terms cancel up to a constant because the two arguments differ by one. Writing the floors via fractional parts and using $h(j,a)/\gamma=a-pj$ shows, pointwise including all boundary phases,
$$
 B_x(t)-\int_0^1B_x(u)\,du
       =\sum_{j\ge1}C_j\big(\{t-pj\}-\{t\}\big).               \tag{11}
$$
Indeed the linear terms in $t$ vanish, the terms involving $h(j,a)$ are constant, and each fractional-part difference has mean zero. All sums here converge absolutely because the heights under consideration are bounded.

Over any $J$ consecutive points $t=t_0+lp$ the inner difference in (11) sums to at most $\min(j,J)$ in absolute value. The two strings of fractional parts agree after shifting the index by $j$, leaving at most $j$ unmatched entries on each side. Thus the centred sums of $B_x$ are uniformly
$$
 O_H\left(\sum_{j\ge1}j^{-3/2}\min(j,J)\right)=O_H(\sqrt J).
$$
No estimate on the partial quotients of $p$ is needed.

For $1\le j<m$ split at $m/2$ and group by $j$ on the first half or $m-j$ on the second in dyadic intervals $[S,2S)$. The supremum plus total variation of $K_m$ on each group is $O(1/(m\sqrt S))$, by differentiating its displayed formula. Partial summation with the preceding $O_H(\sqrt S)$ bound gives $O_H(1/m)$ per group. On $j\ge m$, dyadic grouping from $m$ gives $O_H(1/S)$ per group since $K_m(j)=-j^{-3/2}$. Including the mean term gives
$$
 \sum_{j\ge1} K_m(j) B_x(\{pj\})=O_H(\log(2m)/m).
$$
Subtract $\lambda$ times (10) at $x$ from (10) at $x+\gamma$. Since $R(x)\ge1$, (7) bounds the normalised denominator away from zero for all sufficiently large $m$. Recalling $q/p=\beta$ gives the strengthened uniform estimate
$$
        \frac{P_{m,b+1}}{P_{m,b}}=F(x)+O_H(\log(2m)/m).        \tag{12}
$$

By (6) and (7) each jump is now $O_H(m^{-5/2}\log(2m))$. The remaining length in §6 is $O_H(M^{-3/2}\log(2M))$. The same cover has sum of $s$-powers $O_H(M^{1-5s/2}(\log(2M))^s)$ for $0<s<1$, proving the claimed bound $2/5$.

The ratio describes unlabelled populations. Simultaneous control of the signed label totals remains open.

## Appendix G. Two walks, a sharp error term and the size of every jump

Let $\gamma=1+\beta$ with $0<\beta<1$ irrational, $p=1/\gamma$, $q=\beta/\gamma$. The application uses $\gamma=\log_2 3$. Use Appendix F §§1–6, in particular the positive paths counted by $P_{m,b}$, the probability $Q(m,b)=P_{m,b}p^bq^{m-b}$, the renewal function $R$ and $F(z)=\beta R(z+\gamma)/R(z)$. We use the monotonicity and jump decomposition in §4, the one-walk estimate in §5 and the interval cover in §6. Here $Q$ is a probability, unrelated to the period notation of the prediction problem. Write $x=\gamma b-m$.

**Claim.** On every compact interval $0<A\le x\le H$, uniformly over attainable heights for $m\ge m_0(A,H,\beta)$,
$$
 F(x)-\frac{P_{m,b+1}}{P_{m,b}}\asymp_{A,H,\beta} m^{-1},
 \qquad
 F(x)-F(x+)\asymp_{A,H,\beta}m^{-5/2}.
 \tag{1}
$$
In particular at *every* sufficiently late tie, the finite population ratio approaches its limiting phase value from below with order exactly $1/n$. This is a result about the genuine two cell sizes. A comparison of the two label sums requires additional information.

### 1. Cancellation at the first meeting

Run two independent walks $(X,Y)$ from $(x,x+\gamma)$, each taking steps $-\beta,+1$ with probabilities $p,q$. Define $S_j$ to be the event $0<X_i<Y_i$ for all $0\le i\le j$. We claim
$$
 \begin{split}
 W_m(x)&=Q(m,b)R(x+\gamma)-Q(m,b+1)R(x)\\
       &=\mathbb E\big[R(Y_m)\mathbf1_{S_{m-1},\, X_m=0,\,Y_m>0}\big].
 \end{split}                                                     \tag{2}
$$
Indeed, the probability of first reaching zero at time $m$ with strictly positive previous heights from $x$ is $Q(m,b)$ by reversal. A walk from $x+\gamma$, killed on leaving the positive half-line, has expected terminal weight $R(x+\gamma)$ by harmonicity. Their product is the first term. Interchanging the terminal tasks gives $Q(m,b+1)R(x)$, since the upper walk must now hit zero while the lower survives. Neither product includes a pair meeting at time $m$, since exactly one terminal height is zero. The gap is always an integral multiple of $\gamma$ and moves by at most $\gamma$. Therefore every pair in the second term meets. Exchange the two tails at the first meeting. The weights and positivity conditions are preserved, and all meeting pairs cancel. This leaves (2).

The quotient identities in Appendix F §4 now give
$$
 F(x)-\frac{P_{m,b+1}}{P_{m,b}}=\frac{\beta W_m(x)}{Q(m,b) R(x)},\qquad
 F(x)-F(x+)=\frac{\beta W_m(x)}{R(x)(R(x)+Q(m,b))}.
 \tag{3}
$$
We will prove $W_m(x)\asymp m^{-5/2}$. The one-walk estimate $Q(m,b)\asymp m^{-3/2}$ from Appendix F §5 and $1\le R(x)\ll_H 1$ then give (1).

### 2. A fourth-degree polynomial and survival

Write $a=X+1$, $c=Y+1$ and $H_4(a,c)=ac(c^2-a^2)$. The one-step moments of the centred increment $\xi$ are $\mu_2=\beta$, $\mu_3=\beta(1-\beta)>0$. For independent increments, the conditional drift of $H_4$ is $\mu_3(a-c)$. Until the first exit $c-a\ge\gamma$, and at exit $a,c$ remain positive and $c-a\ge0$. Thus $H_4$ stopped at exit is a nonnegative supermartingale. With $\mathbb E[Z;E]$ denoting expectation restricted to an event, it follows that
$$
                 \mathbb E[H_4(a_j,c_j); S_j]\le C .
 \tag{4}
$$
Here and below constants may depend on $A,H,\beta$.

Put $V_j=\mathbb E[c_j;S_j]$. We have
$$
                           V_j\le C(j+1)^{-3/2}.                 \tag{5}
$$
To prove it, at time $j$ split according as both $X_j,Y_j-X_j$ are at least $\epsilon\sqrt j$, or one is smaller. On the first part $H_4/c=a(c-a)(c+a)\ge\epsilon^3j^{3/2}$. On the second part condition at $r=\lfloor j/2\rfloor$ and on the subsequent upper path. Retain upper positivity and drop other constraints after $r$ except that the lower endpoint lies in one of two intervals of length $\epsilon\sqrt j$. The maximum point mass of the unrestricted lower walk is $O(j^{-1/2})$ by the binomial bound, with spacing $\gamma$. The conditional probability is $O(\epsilon+j^{-1/2})$. The expected value of the positive upper path's shifted endpoint, counting only survival, is at most $c_r$ since the shift keeps the value nonnegative on exit. Thus
$$
             V_j\le C\epsilon^{-3}j^{-3/2}
                      +C'(\epsilon+j^{-1/2}) V_r .
$$
Choose $\epsilon$ small and then $j$ large so the recursive coefficient is below $1/4$. Since $(j+1)/(r+1)\le2$, multiplying by $(j+1)^{3/2}$ leaves a recursive coefficient at most $2^{3/2}/4<1$. Choose a constant covering the finitely many earlier values and the bounded first term divided by $1-2^{3/2}/4$. Induction proves (5).

For any positive starting height the probability of a lower path staying positive until hitting exactly zero at step $t$ is $O(t^{-1})$ uniformly. Reverse it. From zero the forward walk with steps $\beta,-1$ must stay positive and end at a specified point. Its survival through the first half is $O(t^{-1/2})$, and the remaining unrestricted point mass is $O(t^{-1/2})$. For the survival bound stop at the first nonpositive value after starting or at height $\sqrt t$ or higher. The stopped position is in $[-1,\sqrt t+\beta]$, the upper exit has probability $O(t^{-1/2})$ by the mean-zero identity, and the expected stopping time is $O(\sqrt t)$ by the second moment identity. These follow by stopping first at a bounded time and passing to the limit, since exit from a bounded interval has a geometric tail. Markov's inequality suffices.

Apply this estimate after $r=\lfloor m/2\rfloor$ in (2), dropping the ordering constraint for the remaining steps. Independently the upper walk has expected surviving weight $R(Y_r)\le Cc_r$. Equation (5) gives $W_m(x)\ll m^{-5/2}$.

### 3. Enough pairs survive away from both boundaries

We need a matching interior lower bound. On unshifted coordinates the polynomial
$$
        K(X,Y)=XY(Y-X)\big(X+Y-(1-\beta)\big)
$$
is exactly harmonic for the unrestricted pair. Indeed $XY(Y-X)$ has drift $\beta(X-Y)$, cancelling the drift of $H_4(X,Y)$ in this combination. On the first exit $K\le0$. A collision gives zero. Otherwise $-\beta<X\le0$ and $Y-X\ge\gamma$, so $Y>0$ and $X+Y\ge\gamma-2\beta=1-\beta$. Inside, $K$ is positive and at most $H_4(a,c)$. Hence
$$
 \mathbb E[H_4(a_j,c_j);S_j]\ \ge\ K(x,x+\gamma)\ \ge\ c_*>0 .
 \tag{6}
$$

To control the upper tail use $H_6(a,c)=H_4(a,c)(a^2+c^2)=ac^5-a^5c$. Its drift before killing is
$$
 10\beta H_4+10\mu_3 ac(c-a)+\mu_5(a-c)\le C H_4 .
$$
It is nonnegative on exit. Equation (4) gives $\mathbb E[H_6(a_j,c_j);S_j]\le C(j+1)$. Thus the part of the expectation in (6) with $c_j>D\sqrt j$ costs at most $C'/D^2$. Choose $D$ large. In the remaining part, if either $X_j$ or $Y_j-X_j$ is below $\delta\sqrt j$ then
$$
             H_4(a_j,c_j)\le C_D(\delta+j^{-1/2})j^{3/2} c_j .
$$
By (5) choose $\delta>0$ small and then $j$ large so this too costs at most $c_*/4$. The retained region has $H_4\le C_D j^2$. We have proved
$$
 \Pr(S_j,\ X_j\ge\delta\sqrt j,\ Y_j-X_j\ge\delta\sqrt j,\
                        Y_j\le D\sqrt j)\ \ge\ c_1j^{-2}.       \tag{7}
$$

### 4. Finish the lower path exactly at zero

Take $t=\lfloor\lambda m\rfloor$, $j=m-t$ for a sufficiently small **fixed** $\lambda>0$. Condition on the region in (7), with current heights $u,v$. In the last $t$ steps the independent upper walk stays within $\delta\sqrt j/4$ of $v$ with probability at least $1/2$, by the maximal inequality for centred sums if $\lambda$ is small enough. It ends with $R(Y_m)\gg\sqrt m$ by the renewal bound.

For the lower walk, read the final $t$ steps backwards, from zero to $u$ with steps $\beta,-1$. The required number of positive steps is $(u+t)/\gamma$, an integer since $x=\gamma b-m$. This is within $O_\lambda(\sqrt t)$ of $pt$ by (7), hence feasible for large $m$. The unrestricted endpoint probability is at least $c_\lambda/\sqrt t$ by Stirling's formula. We need the bridge to stay strictly positive after starting and below $u+\delta\sqrt j/2$.

Conditional on its endpoint at least half the words have deviations from the line of slope $u/t$ bounded by $C_0\sqrt t$ for a constant $C_0$ depending only on $\beta$. Indeed the steps are a random permutation of a bounded list. For the centred partial sums $Z_i$ the process $Z_i/(t-i)$ is a martingale for $i<t$. The variance of $Z_{\lfloor t/2\rfloor}$ is $O(t)$ by sampling without replacement. Apply the squared maximal inequality on the first half, then reverse for the second half. A cyclic rotation of such a word has deviations at most $2C_0\sqrt t$, by subtracting centred partial sums on the cyclically extended list.

Every word with total $u$ has at least $u/\beta$ cyclic cuts, counted with their indices, giving strictly positive partial sums. To see this, extend the partial sums periodically with drift $u$ and mark indices strictly below every later value. Such indices exist, repeat modulo $t$, and their successive heights rise by at most $\beta$ since the next marked height is the minimum after the current index. The total rise per period is $u$. Irrationality excludes equality of distinct partial sums. Rotating at a marked index gives a positive word. Since the uniform bridge law is invariant under rotation, the desired bridge probability is at least $u/(2\beta t)$ once $2C_0\sqrt t<\delta\sqrt j/2$. This last inequality is ensured by decreasing $\lambda$ before fixing it.

Thus the lower path can finish as required with probability $\gg m^{-1}$. These two independent continuations cannot meet. Combining (7), this probability and the terminal factor $\gg\sqrt m$ proves $W_m(x)\gg m^{-5/2}$ as required. $\square$

### 5. Consequences and scope

The jump lengths on a compact positive phase interval have order $m^{-5/2}$, and their **total** for $m>M$ has order $M^{-3/2}$ on any such interval of positive length. For the lower bound use irrational rotation to obtain $\gg M$ heights there with $M<m\le 2M$. For the upper bound there are $O(1)$ per $m$. Removing the first $O(M)$ jump intervals as in Appendix F §6 gives Hausdorff dimension at most $2/5$ for the closed range. This argument gives no matching Hausdorff lower bound without additional work on the spatial distribution of the jumps.

**The box dimension is exactly $2/5$** for the closure of $F([A,H])$ whenever $0<A<H$ and for the support of the limiting tied-date law in Appendix F §1. At resolution $\epsilon$ choose $M\asymp\epsilon^{-2/5}$. The retained intervals cost $O(M+M^{-3/2}/\epsilon)=O(\epsilon^{-2/5})$ intervals of length $\epsilon$. In the other direction, take a small enough constant in $M$ so the jumps from the interior heights with $M<m\le 2M$ all exceed $2\epsilon$. Their upper endpoints in the range are pairwise separated by more than $\epsilon$. There are $\gg M$ of them. This proves matching bounds at every sufficiently small resolution. For the closed support of the limiting tied-date law one may take interior heights in the lower bound and the entire closed phase interval for the upper bound. Strict monotonicity and left continuity put the interior upper endpoints in the support.

The proof uses the actual joint path counts. For the **signed** question one must preserve information about the two outputs separately. The next step is to quantify this distinction.

## Appendix H. How much of the last bit is visible in an initial segment?

At a tied date $n$ choose uniformly a positive length-$n$ word of weight $k=c_n$. Write $\pi_b^j$ for the distribution of its first $j$ bits conditional on last bit $b$. This is equivalently the distribution of the lowest $j$ **input** bits in each actual population, by the parity bijection. It is the same at every interval placement of width $w2^n$ for every positive integer $w$.

**Theorem.** Uniformly over sufficiently late ties and $3\le j<n$,
$$
          \|\pi_0^j-\pi_1^j\|_{\rm TV}\asymp\frac{j}{n(n-j)}.       \tag{1}
$$
The first two bits are forced. For every $j$ an optimal distinguishing event is a threshold on the number of ones among the first $j$ steps. In particular the lowest $n-g$ input bits give vanishing distinguishing advantage for equal priors when $g\to\infty$. The distance is of order $1/g$ if also $g=o(n)$. At $j=n-1$ the distance is exactly one.

This complements the joint source identity (Part IV). It controls *every* test on the declared low bits, but the vote in Part I §1 depends on the highest source bits too. Equation (1) is not a majority theorem.

### 1. Remove the absolute values

Use the centred walk of the pair calculation (Appendix G), with steps $\beta,-1$ of probabilities $p=1/(1+\beta),1-p$, $\beta=\log_2 3-1$ and $\gamma=1+\beta$. Put $m=n-1$, $t=m-j$, $x=\gamma(k-1)-m$. Here mass means probability under this centred walk. Write $A_j(u)$ for the mass of strictly positive paths from zero to $u$ in $j$ steps, and $K_t(u,v)$ for the positive transition probability (identity at time zero). The conditional prefix height masses for bit one and zero are respectively
$$
          L(u)=\frac{A_j(u)K_t(u,x)}{A_m(x)},\qquad
          H(u)=\frac{A_j(u)K_t(u,x+\gamma)}{A_m(x+\gamma)} .
$$
Each individual prefix of a given height has equal conditional weight within its class, so height retains the full distance. The final step factor cancels on conditioning. Both denominators have order $n^{-3/2}$ by [1, Appendix A, (A1) and §A.2], uniformly since both terminal heights stay in a compact positive interval. Here and below $\kappa$ in [1, Appendix A] is our $\gamma$.

For $u<v$ on the time-$j$ lattice let $B_t(u,v)$ be the probability that independent walks from $u,v$ stay positive and strictly ordered, ending at $x,x+\gamma$ respectively. By first-meeting exchange,
$$
  L(u)H(v)-H(u)L(v)=
    \frac{A_j(u)A_j(v)B_t(u,v)}{A_m(x)A_m(x+\gamma)}\ \ge0 .
$$
Thus the nonzero differences $H-L$ change sign at most once, from negative to positive. Moreover summing this determinant over $u<v$ gives precisely the total variation between $L\otimes H$ and $H\otimes L$. Projection onto the first coordinate bounds that distance below by $\|H-L\|_{\rm TV}$, and the triangle inequality bounds it above by twice that. Consequently (1) reduces to estimating
$$
 Z=\sum_{u<v} A_j(u)A_j(v)B_t(u,v),\qquad
             \|\pi_0^j-\pi_1^j\|_{\rm TV}\asymp n^3 Z.            \tag{2}
$$

### 2. Bounds for pairs with moving starting heights

Here are the uniform versions of the estimates used in Part IV §2. The gap must be a positive multiple of $\gamma$. Write
$$
     W(u,v)=(1+u)(1+v)(v-u)(2+u+v).
$$
For either walk direction the probability of strict ordered survival from $u,v$ for $s$ steps is at most $C W(u,v)/(1+s)^2$. If additionally
$$
    v\le D\sqrt{s},\qquad u\ge d,\qquad v-u\ge d                 \tag{3}
$$
for fixed $D,d>0$ and $s$ sufficiently large, a mass at least $c_{D,d} W(u,v)/s^2$ survives with both lower height and gap at least $\delta\sqrt s$ and upper height at most $D'\sqrt s$. The constants of this interior region can depend on $D,d$.

These are [1, Appendix A, (A4)–(A5)] with the same $W$. Their proof works in either time direction. The gap condition ensures that the paths cannot exchange order without meeting.

### 3. At most half the prefix exposed

First take $3\le j\le t$. The two outer thirds and unrestricted middle point bounds give
$$
                 B_t(u,v)\le C W(u,v)t^{-5}.
$$
We need only $\sum A_j(u)(1+u)\le C$ and $\sum A_j(v)(1+v)^3\le C(j+1)$. The first follows by stopping the shifted martingale at the first nonpositive step. The second follows since the drift of the shifted cube is at most $C(1+v)$ on survival and the shifted cube remains nonnegative at killing. Since $W(u,v)\le 2(1+u)(1+v)^3$, (2) gives $Z\ll jt^{-5}$.

For the converse choose $u\in[\sqrt j,2\sqrt j]$, $v\in[3\sqrt j,4\sqrt j]$. Each range receives mass $\gg j^{-1/2}$ from $A_j$ for large $j$. For any compatible target height $w$ in either range the unrestricted probability is $\gg j^{-1/2}$, and at least $w/\beta$ cyclic cuts give positive paths by [1, Appendix A, §A.2]. Each range contains order $\sqrt j$ lattice points. Now $W(u,v)\gg j^2$. The lower bound in §2 applied from both ends of a bridge of duration $t$ gives $B_t(u,v)\gg W(u,v)t^{-5}$ by the following bridge argument.

Choose the middle length $\ell=\lfloor\lambda t\rfloor$ with $0<\lambda<1/4$ and split the remaining time as evenly as possible. Each outside length lies between $t/3$ and $t/2$ for large $t$, so the interior heights and gaps lie in $[c\sqrt t,C\sqrt t]$ with constants independent of $\lambda$. Take $\lambda$ small enough that $2C_0\sqrt\ell<c\sqrt t$, with $C_0$ from [1, Appendix A, §A.2]. Each middle transition is on its time lattice with displacement at most $C\sqrt t=O_\lambda(\sqrt\ell)$, so §A.1 gives point mass $\gg_\lambda t^{-1/2}$ per walk. Given these endpoints the independent bridges both stay within $C_0\sqrt\ell$ of their straight lines with probability at least $1/4$. Thus they stay positive and ordered, giving the required middle factor $\gg t^{-1}$.

For the finitely many small $j\ge3$, use the two words beginning $110$ and $111$ and continuing with ones, reducing constants if necessary. Thus $Z\asymp jt^{-5}$ and (2) proves (1) in this range.

### 4. Fewer steps hidden than exposed

Suppose $j>t$. Reverse the pair from $x,x+\gamma$ for $t$ steps. Write $X,Y$ for its final heights and $S$ for the event of strictly ordered positive survival. Then exactly
$$
                        Z=\mathbb E[A_j(X)A_j(Y);S].
$$
The one-walk upper bound $A_j(u)\le C(1+u)j^{-3/2}$ follows by survival from both ends and the unrestricted middle point bound, as in [1, Appendix A, (A1)]. Also
$$
                   \mathbb E[(1+Y)^2;S]\ll (1+t)^{-1}.
$$
Indeed, the surviving sixth moment $M_t$ of $1+Y$ satisfies
$$
             M_t\le \tfrac32 M_{\lfloor t/2\rfloor}+C(1+t).
$$
Condition halfway, drop the remaining constraints and use $|a+b|^6\le(3/2)|a|^6+C|b|^6$. The unrestricted centred increment sum has sixth moment $O((1+t)^3)$ by expansion and independence. Survival halfway costs $O((1+t)^{-2})$ by §2 from $(x,x+\gamma)$. Induction gives $M_t\ll 1+t$, and Hölder with the survival bound proves the second moment claim. It follows that $Z\ll j^{-3}/(1+t)$.

Conversely, for large $t$ use the reverse interior event of §2 with probability $\gg t^{-2}$. Then both heights are between $\delta\sqrt t$ and $D'\sqrt t$, on the compatible time-$j$ lattice. The unrestricted point bound from below and the cyclic cut argument again give $A_j(w)\gg\sqrt t\,j^{-3/2}$ there, since $t<j$. For bounded $t$, including zero, take all reverse steps $+1$ on both paths. Both endpoints are positive and bounded and the same argument gives $A_j(w)\gg j^{-3/2}$. Hence $Z\asymp j^{-3}/(1+t)$ in this range. Since $t+1=n-j$ and $j\asymp n$, (2) proves (1). $\square$

### Checks

[prefix.py](supplement/prefix.py) uses two integer Pascal recursions, checking every prefix length at every tie from 5 through 67 and at 102, 251, 503 and 1002. Through 13 it also uses actual starting residues in $[0,2^n)$. The parity bijection gives the assertion for every placement. [prefix.txt](supplement/prefix.txt) gives the distance at $j=3$ and the minimum and maximum of the rescaled quantity in (1). These checks illustrate the rate and do not supply the proof.

## Appendix I. A full-period obstruction with one future parity fixed

Use the notation of Part I §§1, 3–5 and [3, §§1–2]. This is a theorem about a relaxation of the arithmetic at the prescribed tied count. **The one-bit question for actual Collatz trajectories remains open.**

### Statement

Let $n$ be tied, $k=c_n$, $B=2^n$, $Q=8B$. Fix $L\ge1$, put $m=n-L$, $d=2^L$, $M=2^m$. Keep all the real length-$m$ prefixes at their actual positions $0\le z<M$. Allow a mark $y=T^m(z)\bmod 8d$ to be replaced by any mark congruent to it modulo $2d$. At $z+tM$ use the chosen mark plus $3^u t$ modulo $8d$, where $u$ is the prefix weight. Read the next $L$ steps and the forecast from this mark. This keeps all parity words through length $n+1$ at every input, including the first forecast parity.

**Theorem.** For every fixed $L$, at every sufficiently late tie with at least one of $P_{n-1,k},P_{n-1,k-1}$ even, a single such assignment satisfies
$$
                  D_0(x)D_1(x)\ge0
$$
for **all** integer endpoints modulo $Q$ and **all** odd widths $wB$. Once the prefix is positive, eligibility of a specified suffix depends on the prefix only through its weight $u$. Its bits are determined by the low mark and the lift. The onset in this statement is ineffective. At each relevant weight $u$ only $o(P_{m,u})$ positive prefixes need changing. Leave all other prefixes alone.

When both populations are odd, every assignment has a strict win somewhere for each odd width. Indeed both votes are odd, each has mean zero over the period, and moving one position changes at most one vote by at most two. If the signs everywhere agreed, a sign change would force a disagreement. Thus population parity gives the exact eventual dichotomy in this relaxation. See Part I §3.1 for infinitely many ties outside the both-odd case.

The price relative to Part I §5 is that the second forecast parity may change. The gain is that no arc is excluded. In particular this tests global arguments that use the fixed-depth lift identities, ordered prefixes, one exact future bit and qualitative equidistribution. The exact high-mark histogram need not survive. Neither do we impose the full transport identity Part I §2, equation (1) across different prefixes. Changing a mark generally violates its defining arithmetic relation to its starting integer.

### 1. Physical translates and possible local changes

Use physical endpoints $tM+x$, where $t\bmod 8d$, $0\le x\le M$, and set $s=x/M$. The endpoint $x=M$ duplicates $x=0$ at the next translate. This reindexes the translations of Part I §4. In column $c$ write $t=c+di$, $0\le c<d$, $i\bmod 8$. Call a suffix eligible if it completes the positive prefix to a positive word of weight $k$. Its last bit is $b$. At a departure $z=x$ in column $c$, read the suffix from $y+3^u c$. If eligible, set
$$
 j=3^{-k}T^L(y+3^u c)\bmod8,\quad
 g=3^k\bmod8,\quad v_i=\ell(g i\bmod8),\quad
 \ell=(1,-1,1,-1,1,1,-1,-1).
$$
The state at translate $c+di$ is $g(j+i)\bmod8$ by the affine lift law. For $v_i^w=\sum_{a=0}^{w-1}v_{i+a}$ the vote change is
$$
                 \Delta^w_{i+j}=v^w_{i+j+1}-v^w_{i+j}.
$$
Only bit $b$ changes. An ineligible departure contributes zero. This formula is for the change. The initial score counts **all** $wd$ lifts of each prefix in the window, as in Part I §4, equation (2). The width-three score is the sum of width-one scores at $t,t+d,t+2d$. Each column sums to zero over its eight rows by the lift law and balance of $\ell$. Complementation and periodicity reduce all odd widths to one and three.

For any fixed suffix in a fixed column, specifying $j\bmod2$ fixes a unique low mark $y\bmod2d$ by the parity-word bijection. The four choices $y+2da$ add $2a3^{-u}\bmod8$ to $j$, using the suffix weight $k-u$. Thus we can select any row of the given parity. The same rotation affects every eligible sibling suffix of this prefix.

### 2. Continuous frequencies and independent derivatives

Normalize the width-one vote of bit $b$ by $N_b=P_{m,k-b}$. Both weights are possible for large ties since $c_{n-1}=k-1$. Each relevant $P_{m,u}$ grows exponentially by the cyclic rotation bound $\binom mu/m$ for $u\ge c_m$ (rotate after a minimum of the centered partial sums). Also $P_{m,u}/N_b=O_L(1)$ whenever this weight contributes to $b$, by iterating
$$
                (m-u)P_{m,u}\le(u+1)P_{m,u+1}
$$
from flipping a zero to one. For each actual mark at weight $u$, the fraction of these prefixes in any interval $I$ of $z/M$ with that mark is
$$
                        |I|/(8d)+o(1)
$$
uniformly. Apply [2, Theorem 3] at precision $n+3$ and weight $u=\alpha m+O_L(1)$ to the zero-state source translated by $M3^{-u}y$, as in Part I §5.

First work with frequencies per unit $s$, relative to the population at each weight. In each low mark distribute mass $1/(2d)$ among its four choices. The resulting derivatives of the normalized scores are the sums of the changes above times their frequencies and $P_{m,u}/N_b$. Uniform frequencies give zero derivatives. In each column every derivative lies in
$$
        E=\{h\in\mathbb R^8:\ \sum_{j\ {\rm even}}h_j=\sum_{j\ {\rm odd}}h_j=0\},
$$
since changes of assignment shift rows by even amounts and hence preserve the sum in each parity class.

**Local freedom.** Any sufficiently small vector of width-one derivatives in $E$ independently for every bit and column is attainable with frequency changes bounded by $O_L(1)$ times its maximum norm.

Indeed, at weight $k-1$ the only suffix ending in one is $0^{L-1}1$, admissible since $c_{n-1}=k-1$. For this suffix the two low marks per column are disjoint across columns, because $3^u$ is odd. Perturbing their eight row frequencies by $h\in E$ gives the bit-one derivative
$$
                  (Dh)_i=\sum_j h_j\Delta^1_{i+j}.
$$
On $E$ the matrix in the basis $e_j-e_{6+(j\bmod2)}$, $0\le j<6$, has entries $\Delta^1_{i+j}-\Delta^1_{i+6+(j\bmod2)}$ and determinant $-1024$ for either $g=1,3$. Here $i=0,\ldots,5$, since the first six coordinates determine a vector of $E$. Thus we can set every bit-one derivative. The spill from other admissible suffixes onto bit zero is bounded by the same norm estimate above. At weight $k$ the sole suffix $0^L$ is admissible and controls bit zero independently by the same matrix. This corrects the spill and proves the assertion. Small enough perturbations keep every frequency bounded below by $1/(16d)$.

The score vectors satisfy $R_t(1)=R_{t+1}(0)$ with cyclic indexing. Thus matching integrated changes uniformly to $o(1)$ determines the normalized scores to $o(1)$ whenever the chosen path has this boundary condition and zero column sums. The initial error then varies by $o(1)$ between consecutive $t$, and its mean is zero. Here $8d$ is fixed.

### 3. Separating the four crossings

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

Each zero occurs at $t=di+\lfloor d\theta\rfloor$, $s_*=\{d\theta\}$. These four times are interior and distinct, since each listed fraction and each pairwise difference has reduced odd denominator greater than one. The list of zeros puts width one in rows 3 and 7, and width three in rows 2 and 6. Thus the other width is safely away from zero at each crossing.

### 4. Making each crossing monotone

Fix sufficiently small $\varepsilon>0$ depending on $L$. Around each $s_*$ take a disjoint interval of radius $h=\varepsilon^2$. The following change vectors use physical row order, indexed by $i+j$ with state $g(i+j)$ modulo eight. The separation margin scales with the separation of crossing times divided by $d$, so the perturbation must be chosen for each $L$.

| $g$ | $w$ | $\Delta^w$ |
|---:|---:|---|
| 1 | 1 | $(-2,2,-2,2,0,-2,0,2)$ |
| 1 | 3 | $(-2,2,0,0,-2,0,0,2)$ |
| 3 | 1 | $(-2,0,0,2,-2,2,0,0)$ |
| 3 | 3 | $(-2,2,0,2,0,2,-2,-2)$ |

At the target coordinate $(t,w)$ every eligible low category permits a change weakly in the prescribed direction. Even indices allow $-2,0$, odd indices allow $2$ and some nonpositive value. Select one permitted choice throughout the interval, taking a strict change whenever possible. Other categories stay uniform. Each departure there affects at most one bit at this target. For each bit its dedicated suffix at weight $k-b$ supplies a strict change for at least one low category. The normalized target slope therefore has magnitude at least $1/d$, and all derivatives are bounded by $O_L(1)$.

For each bit separately use the resulting constant width-one derivative vector on this interval, requiring the path to pass through the original template vector at $s_*$. This changes the interval endpoints by $O_L(h)$. Connect linearly outside these intervals, retaining the original template values at $0,1$ and any intervening template knots. Distinct crossing times and the absence of an interior template knot for even $d$ give outside slopes $O_L(\varepsilon)$, attainable by §2. The endpoint and column conditions still hold. At the two edges of each interval the targeted signs are correct by strict slope. At all other coordinates the original margins there are $\gg_L\varepsilon$, dominating the perturbations. Linear interpolation preserves the required signs outside. Thus with $\varepsilon$ fixed we have a uniform positive margin outside the crossing intervals and for all nontarget coordinates inside each interval.

### 5. Realizing the paths and tuning the integer votes

On each outside piece and for each low category, transport the original uniform row masses to the prescribed frequencies, keeping the minimum of old and new mass on the diagonal and distributing excess to deficits. Apply those proportions to the actual ordered list of each source mark in batches of $\lfloor\sqrt{P_{m,u}}\rfloor$ with integer rounding. The unfinished batch and accumulated rounding errors are $o(P_{m,u})$ uniformly in the endpoint. The uniform arc estimate gives the desired integrated frequencies even for proportions depending on $n$. On the crossing intervals enforce the prescribed choices exactly, retaining the true marks in uniform categories. Consequently the normalized paths are correct to $o(1)$ by §2, including width three. So far $O_L(\varepsilon)P_{m,u}+o(P_{m,u})$ marks have changed at each weight.

It remains to synchronize the two votes **exactly** at each crossing. If one population is odd, choose a departure in its dedicated strict category at $s_*+o(1)$ inside the interval. Such departures exist by the uniform arc estimate. For an odd population crossing upwards, this is an odd-index departure giving $+2$. For an up crossing the flanking swaps use a different, even-index category. At a down crossing the chosen departure may share the swap category, but lies inside the crossing interval and outside both flanks. Use the cut immediately before this departure. If both populations are even take a cut nearest the centre. Require the exact raw target votes at the cut to be zero for each even population, and $+1$ for an odd population crossing down or $-1$ for one crossing up. Each required correction is even, since $w$ is odd, and is $o(N_b)$ by the uniform approximation.

Use two short fixed flanking intervals, one just outside each edge of this crossing interval, disjoint from all other flanks and crossings. For each bit use its dedicated suffix and the low category giving an even target index. Two choices there give changes $0,-2$. Each assigned choice occurs $\Omega_{L,\varepsilon}(N_b)$ times on each flank by positivity of the outside frequencies and the ordered rounding. Swap the assigned marks of two such representatives, one on each flank. In either order this is legal because the low category agrees. Their full baseline contributions cancel in the difference since the weight and mark multiset are unchanged. Only the earlier departure has passed at the cut, so the correction is $+2$ or $-2$ at will. At this target the other bit is unaffected. Any spill at other translates cancels after both departures.

Use disjoint pairs until the cut values are exact. These $o(N_b)$ swaps leave the crossing intervals monotone, preserve all other required margins by the weight ratio bound, and cannot affect any other crossing interval. The even vote is zero at the cut and weakly on the correct side before and after it. An odd vote changes strictly across the chosen departure. Hence no endpoint gives strict disagreement. Finally let $\varepsilon$ tend to zero along a sufficiently slow diagonal sequence of tie thresholds to get the claimed vanishing edit fractions. $\square$

### 6. The opposite outcome with the same retained data

For comparison, **regardless of the population parities**, there is also a single assignment retaining the same low marks and changing only vanishing fractions, with strict disagreement on a fraction $1-o(1)$ of all endpoints simultaneously for all odd widths.

Use the template of §3 with opposite signs in the two normalised cells. The slopes are small for fixed small $\varepsilon$ and attainable by §2. Use the rounding of §5 on the whole parameter interval. No crossing adjustment is necessary. For each fixed $\eta>0$, omit $s$-intervals of radius $\eta$ about the four times in §3 at every translate. This includes the translates giving the complementary widths 5 and 7. Every remaining coordinate of both widths has the prescribed sign for large $n$, since it has a fixed positive margin for this $\eta,\varepsilon$. The excluded fraction is at most $8\eta+o(1)$ and the changed fraction at each weight is $O_L(\varepsilon)+o(1)$. Send both parameters to zero sufficiently slowly. On the subsequence with an even population, two completions of the same low marks can therefore give zero and nearly full winning fractions while agreeing with each other and the actual marks outside a common vanishing fraction of prefixes.

[controls.py](supplement/controls.py) checks the finite matrices, changes, knots, crossing times and sample literal lift and slide identities. [controls.txt](supplement/controls.txt) records its output. The arbitrary-$L$ argument is analytic. Keeping a second future parity would restrict row shifts to multiples of four, so the independent control on all of $E$ used here would no longer follow.

## Appendix J. Which last-one translations survive the full-period construction?

Use Part I §1 at a tied date $n$ and the full-period construction (Appendix I). The following is a consequence of choosing the depth of that construction **before** choosing the date. It does not impose the full arithmetic of the source residues.

### 1. Consistency at several depths

Fix an integer $D\ge1$. In the depth-$D$ construction write $m=n-D$, $M=2^m$. A width-$M$ representative of a positive prefix of weight $u$ receives a mark $y$ modulo $8\cdot 2^D$. The allowed modification is
$$
                  y\longmapsto y+2^{D+1}a .
$$
It applies to all lifts simultaneously. At the end of **every** compatible length-$D$ suffix of weight $k-u$, the new state differs from the original one by
$$
                      2a3^{k-u}\pmod8.                         \tag{1}
$$
This follows by applying the affine formula to the unchanged parity word. Thus any two admissible words of weight $k$ agreeing through $m$ retain the exact translation between their terminal states. More precisely, if their suffixes have corrections $C(s)$ and $C(s')$, the source translation by
$$
               M\,3^{-k}\big(C(s)-C(s')\big)\pmod{8B}
$$
that sends the first word to the second preserves the assigned state modulo eight as well. This holds separately at each source, before any averaging, and therefore also on every translated interval.

The same assignment induces consistent marks at each depth $1\le L\le D$. Iterate from the modified mark for $D-L$ steps at the actual lift of the longer prefix. The new mark at step $n-L$ differs by $2^{L+1}a$ times an odd power-of-three factor, so all required low bits agree. Moving the input by $2^{n-L}$ preserves the prefix and adds $3^{u'}$ to that mark, with $u'$ the longer prefix weight. This gives exactly the depth-$L$ lift law.

At fixed $D$ changing vanishing fractions in each relevant population at depth $D$ does so at all these shallower depths too. Indeed each changed prefix affects at most $2^D$ full histories, and each relevant positive prefix can be completed by putting the remaining ones first. A changed relevant shallower mark changes the terminal residue for every such completion, by the affine formula with odd multiplier after dividing out the forced power of two. At any fixed depth the relevant populations are comparable to the total at count $k$. In symbols $P_{n-D,u}\asymp_D P_{n,k}$ for relevant $u$. Under the centred binary walk each is a positive path mass of order $n^{-3/2}$ at bounded positive height, even arbitrarily close to zero, times the reciprocal of its word probability. Those probabilities differ by bounded factors. The upper bound follows from the three-part estimate in Part V §3, the lower from the central binomial estimate and at least one positive rotation per word. See also [1, Appendix A.1–2].

Put $N_b=P_{n-1,k-b}$, with subscript $b$ denoting the last bit. For $r\ge1$ let $J_r$ be the vote on words ending in $0^r1$ and $H_r$ the vote on words ending in $10^r$. Use tildes for assigned votes. Then
$$
     \widetilde H_r(x)=\widetilde J_r(x-\delta_r),\qquad
     \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\pmod{8B},
                      \qquad 1\le r<D.                         \tag{2}
$$
The last-one move of Part I §2 stays within the common depth-$D$ suffix. Consequently any fixed number $R$ of initial terms of that transport identity can be imposed exactly, simultaneously with the first forecast parity, all true departure positions and all prescribed fixed depths up to $D$, simply by taking $D>R$.

### 2. How much of the transport sum lies beyond the cutoff?

Write $\gamma=\log_2 3$, $p=1/\gamma$, $q=1-p$, $l=n-1$, $b=k-1$ and $x_*=\gamma b-l$. Here $b$ denotes a count, and $2-\gamma<x_*<4-2\gamma$. The number of links at displacement $\delta_r$ per block of length $B$ is exactly
$$
                   A_r=P_{l-r,b}.
$$
Indeed, appending $r$ zeros to a positive prefix of this weight preserves positivity since $\gamma b>l$. From the same prefix the partner ending in $10^r$ stays positive by moving the one earlier. Put $A_r=0$ when $r>n-k$. Uniformly for late ties,
$$
 \frac{A_r}{N_1}\le C(1+r)q^r\quad(r\ge0),\qquad
 \frac{A_r}{N_1}\ge c(1+r)q^r\quad(0\le r\le\sqrt n).           \tag{3}
$$
To check this, write $Q(s,b)=P_{s,b}p^bq^{s-b}$. The ratio in (3) is $q^r Q(l-r,b)/Q(l,b)$. The denominator has order $n^{-3/2}$ as above. Whenever feasible, $l-r\ge b\asymp n$ and the endpoint height is $x_*+r$. The three-part bound gives the upper estimate. For $r\le\sqrt n$ the unrestricted binomial point probability is at least $c'/\sqrt n$. Among the $l-r$ cyclic cuts, at least $(x_*+r)/(\gamma-1)$ have strictly positive partial sums by the marked-cut argument of Appendix G §4. Counting cuts with multiplicity gives the lower estimate because $x_*$ stays bounded away from zero.

Summing the upper estimate and using the first omitted term for the lower gives
$$
          \sum_{r\ge D} A_r \asymp N_1(1+D)q^D
                  \qquad(1\le D\le\sqrt n).                    \tag{4}
$$
This counts omitted **links**, with each last-zero word counted once. It does not assert that all omitted links change or that their signed votes reinforce one another.

For any odd multiplier, each word contributes a sum of labels of magnitude at most three after removing whole periods and using complements. Therefore in the relaxed assignments of §1, uniformly in endpoint and odd multiplier,
$$
 \left|\widetilde D_0(x)-\sum_{r=1}^{n-k}\widetilde J_r(x-\delta_r)\right|
                  \le 6\sum_{r\ge D} A_r .
$$
The bound is six times the maximum number of broken links, since each endpoint of a link has absolute vote at most three. At fixed depth the edit fractions vanish, so the number of modified histories is $o(P_{n,k})$. Also $N_0=\sum_{r\ge1}A_r=O(N_1)$ by (3). For each fixed $D$ this error is also $o(N_1)$ since any broken link must have at least one modified word. To account for a modified last-one word with many links, first truncate at any fixed $R'>D$, bounding its multiplicity by $R'$, then use (3) beyond $R'$ and send $R'$ to infinity.

### 3. Quantifiers and limitation

Combining §1 with Appendix I §§3–6, at all sufficiently late ties with at least one even population, two assignments respecting (2) can give respectively **no** same-placement wins and wins on a fraction **tending to one**, for all odd multipliers simultaneously. One can choose a depth $D(n)\to\infty$ sufficiently slowly, with $D(n)\le\sqrt n$, by taking successively larger thresholds for each fixed depth. At each threshold require the finite list of edit fractions to be below $1/D$, the near-full winning fraction to exceed $1-1/D$, and the normalised transport error to be below $q^{2D}$. The last condition is available by the fixed-$D$ little-oh estimate. Thus even a growing initial segment of the exact translations and a small error relative to the omitted link count are compatible with both outcomes in this relaxation.

This gives no predetermined growth rate for $D(n)$. For $r\ge D$ the two words may have different hidden prefixes. Their mark changes in (1) need not agree. Imposing **every** link, or obtaining an error smaller than one raw vote, would require a further argument. None of these assignments is asserted to be the genuine table of Collatz states.

## Appendix K. All final-one translations can coexist with no strict win

This appendix strengthens Appendix J in one direction and gives up two other conditions. Every last-one move is now exact, including the longest ones. The first forecast parity can change, and the construction depends on the odd width class up to complementation. The setting is still a relaxation. No genuine Collatz majority theorem follows.

### 1. Statement

Use Part I, with $B=2^n$, $Q=8B$, $k=c_n$, $g=3^k\bmod8$. Keep the true input residue modulo $B$ of **every** positive weight-$k$ word and the affine lift law adding $3^k$ to the state each time the input increases by $B$. The degrees of freedom are the terminal residues modulo eight at one representative of each word. Partition the words into families by the positions of their first $k-1$ ones. In each family allow only a **common** addition modulo eight to the true terminal residues.

**Claim.** At every sufficiently late tied date with at least one of the two populations even, **for each odd width multiplier** $w$ there is an assignment of this type giving
$$
                      D_0(x)D_1(x)\ge0
$$
at every integer endpoint $x$. Only a vanishing fraction of the full histories need changing. Here $D_b$ refers to the assigned labels. Both-odd dates still force a win by Part I §3.

In particular, no proof using only these data can establish a win even for one prescribed odd width at every late tie. The onset in this construction is ineffective. There are infinitely many ties outside the both-odd case. The assignments retain all the individual moves underlying the entire transport formula (1) in Part I, with zero error. They need not preserve other affine source identities between different families.

### 2. Family geometry and two crossings

In each family take as root the word with its final one at position $n-1$, writing $t$ for the number of immediately preceding zeros. The family has exactly $t+1$ members. Moving the final one earlier by $r$ places, $0\le r\le t$, preserves positivity. The required translation of its starting residue, so as to preserve its terminal state, is
$$
       \delta_r=(2^{n-1}-2^{n-1-r})3^{-k}\pmod Q .
$$
The member lift is the root lift plus $\delta_r$ modulo $Q$. The assigned common addition preserves this equality. These displacements are distinct modulo $B$ and all are multiples of $2^{k-1}$, since $t\le n-k$. In an interval of $2^{k-1}$ consecutive departure sites a family therefore appears at most once.

Use $w=1,3$, with complements and periods supplying the rest. Put $b_*=4$ if $w=g$ and $b_*=3$ otherwise. This choice of $b_*$ is convenient. When $w\ne g$, an odd shift is needed for the vector $(1,1)$ below. Write $v_i=\ell(gi\bmod8)$ in cyclic order. At a departure whose assigned state is $gi\bmod8$ the score change is $\Delta_i=v_{i+w}-v_i$. The simultaneous change at the translate by $b_*B$ is $\Delta_{i+b_*}$. Set
$$
                   p_i=(-\Delta_i,\Delta_{i+b_*})/2.
$$
This points in the desired directions for a downward crossing here and an upward crossing at the translate. The eight possible vectors, **including multiplicity**, can be ordered as follows.
$$
 \begin{array}{c|rrrrrrrr}
 b_*=4 &(1,1)& (1,0)& (1,0)& (-1,1)& (-1,1)& (-1,-1)& (0,-1)& (0,-1)\\
 b_*=3 &(1,1)& (1,0)& (0,1)& (0,0)& (0,0)& (-1,0)& (0,-1)& (-1,-1)
 \end{array}                                                 \tag{1}
$$
This follows by substituting the eight labels. The displayed order has all partial sums coordinatewise nonnegative and total zero. The differences of these vectors include both coordinate unit vectors up to sign. Every member can realise any chosen index $i$ by rotating its whole family.

### 3. A short interval with many departures of both bits

We require one interval of $2^{k-1}$ starts containing more than $4n^4$ disjoint pairs of starts at distance four, one in each bit, all from families $t\le3$. The interval can be chosen before the assignment.

Apply the paired construction of the ordered comparison paper [4], §5 through length $m=n-5$ with weight $u=k-2$. Its head has trajectories at offsets zero and four with the first output nine above the second. The middle stage allows the gap to vary in $\{2,\ldots,20\}$ and returns it to nine. The final blocks keep it there. All blocks have equal weights on the two paths. For clarity, $3^u/2^m=(3^k/2^n)\,32/9>64/9>6$, sufficient for the backwards positivity check through the length-eight blocks. The two integers $8u-5m-74$ and $12m-19u+75$ are positive for sufficiently large $m$ since $u=\alpha m+O(1)$ and $5/8<\alpha<12/19$. All earlier blocks have the same positive reserves as in that proof. The number of distinct bases is at least $2^{69u-43m-579}>2^{n/2}$ eventually.

Lift the common input by multiples of $2^m$ to make the lower output $4\bmod32$ and the upper $13\bmod32$. This is possible since $3^u$ is odd. The resulting final five letters are $00101$ and $10010$ respectively. Both weights are two and every suffix slope is below two, so positivity follows from $3^k/2^n>2$. Their last bits differ and their family parameters are 1 and 3. The lifted pairs remain disjoint modulo $B$, since the bases were distinct modulo $2^m$ and the two offsets remain distinct modulo the fixed head modulus $2^{102}$.

Partition the $B$ sites into $2^{n-k+1}$ intervals of length $2^{k-1}$. A boundary can split at most four pairs. Since $n-k+1=(1-\alpha)n+O(1)$ with $1-\alpha<1/2$, the pigeonhole principle proves the assertion. Take a cut $x_*$ inside this interval leaving at least $n^4$ complete pairs on each side. If one population is odd choose the cut immediately before a member of its bit in a middle pair. Such a choice loses only a bounded number of pairs. Call the two sides the left and right arms. A departure at the cut belongs to the right arm.

### 4. Long families give a bounded error with favourable changes on both arms

Fix $R\ge3$. First handle all families $t>R$. For each $t$, order the root representatives $h\in[0,B)$ by position. Take integer representatives of the $\delta_r$. Form the common refinement over all displacements as follows. For each of the $t+1$ displacements split this list at the preimages, modulo $B$, of the arm boundaries and the cut. Also split at wraps of the translated sites into each arm, so throughout each sublist the lift to the arm is a fixed translation of $h$. This takes $O(t+1)$ sublists. By §2 either no member hits the two arms, or the same unique member does so on that sublist.

Within each sublist take consecutive packets of eight roots, ordering outwards from the cut when an arm is hit. For every packet assign the eight normalised root indices at $h$ once each. If an arm is hit, the indices there are the root indices plus a common constant, since the displacement and the lift are fixed. On **both** arms choose their $p_i$ in order (1) when reading outwards from the cut. In increasing order of the physical coordinate, this reverses the list on the left. Assign the fewer than eight remaining roots of each sublist the vector $(1,1)$ at an arm hit, or arbitrary indices if there is none.

Two facts follow.

* Moving from the cut outwards within either arm gives changes of the correct weak signs in both coordinates, separately in each bit. For an outward partial sum $(u,v)$ of (1) the score changes are $(-2u,2v)$ on the right and $(2u,-2v)$ on the left, since moving left undoes each departure. A sublist always hits the same bit. Interleaving sublists adds vectors with the stated signs.
* At **every** endpoint, the absolute long-family vote in either bit is $O(n^3)$. For a fixed $t$, sublist and displacement, the $w$ representatives of that member in a window are at $h+\delta_r+B(j+a)$, $0\le a<w$, with $j=\lceil(x-h-\delta_r)/B\rceil$. The integer $j$ changes at most once as $h$ runs along the sublist. Complete packets on which it is constant cancel by balance. At most one split packet and a bounded remainder contribute per displacement and sublist, hence $O((t+1)^2)$ at this $t$. Sum over $t$.

This construction does not rely on the frequency of long families within a microscopic neighbourhood of a chosen endpoint.

### 5. Short families control the macroscopic profile

Put $d=2^{R+1}$, $M=B/d$, $a=x_*-M/2$. Use physical translates $a+lM+sM$ with $l\bmod 8d$ and $0\le s\le1$ on the integer grid. For all sufficiently large $n$ both arms lie inside any fixed neighbourhood of $s=1/2$ at $l=0$. Each short family now has a single time $s$ for **all** its departures since every $\delta_r$ is an integral multiple of $M$. Its different members occupy distinct columns $l\bmod d$.

Normalise both votes by $N=P_{n-1,k-1}$. At any fixed $t\le R$ the roots are given by a positive prefix of length $n-t-2$ and weight $k-2$ followed by $10^t1$. For $t\ge1$ this prefix is possible and all such completions are legal, since its height is $x_*'+t-(\gamma-1)>0$ with $x_*'=\gamma(k-1)-(n-1)$ and $\gamma=\log_2 3$. For $t=0$ use this type only if possible. Each present type has mass comparable to $N$ by the bounded-height estimates of Appendix J §1. In every column and interval $I$ of time $s$, its genuine root indices are distributed with mass $|I|/(8d)+o(1)$ per index relative to that type. Indeed the fixed suffix translates the zero-state source of the free prefix by a constant modulo $8B$, and a specified terminal index is another translation. Apply [2, Theorem 3]. The estimate is uniform over the chosen origin $a$ and over subintervals.

Consider first continuous frequencies. Uniform root indices give zero derivative in every column. Arbitrarily small derivatives with zero sum over the eight rows of each column can be prescribed independently in each bit. Here is the full linear calculation.

Changing the frequencies in a root column by a zero-sum vector $h$ gives the root derivative $(\sum_i h_i\Delta_{i+j})_{j=0}^7$ in row order, with the type and column frequency absorbed into $h$. This is invertible on the zero-sum subspace. Indeed the autocorrelation of $\ell$ is $(8,-4,0,0,0,0,0,-4)$, so all seven nonconstant Fourier coefficients are nonzero. The permutation by $g$ preserves this and the difference at odd lag $w$ kills only constants. Use just the two types $t=1,2$ and let $X_1,X_2$ denote their prescribed root derivatives on the entire $8d$-cycle. For the permutation $S_r X(l)=X(l-\delta_r/M)$, the two resulting derivatives are
$$
             F_1=X_1+X_2,\qquad F_0=S_1F_1+S_2X_2.
$$
Thus $X_2=S_2^{-1}(F_0-S_1F_1)$ and $X_1=F_1-X_2$. Each permutation preserves the zero-column-sum condition. With $R$ fixed all inverse norms are bounded, so sufficiently small derivatives can be realised with all index frequencies bounded away from zero.

For both bits prescribe a common width-$w$ template. Define $f$ of period eight by linear interpolation at the integers $0,\ldots,8$, repeating its value at zero at the last knot. Its first eight values are
$$
 \begin{cases}
 (1,-1,-1,-1,-1,1,1,1)&b_*=4,\\
 (1,-1,-3,-1,1,1,1,1)&b_*=3.
 \end{cases}
$$
Set $U_l(0)=\epsilon f(1/2+(l-1/2)/d)$, $U_l(1)=U_{l+1}(0)$ and interpolate **linearly in $s$** between those two values. It has zero column sums since both lists sum to zero. Its only zeros occur at $s=1/2$ for $l=0,b_*d$, respectively crossing down and up, since the two zeros of $f$ are at $1/2,b_*+1/2$ with equal and opposite neighbouring values.

Inside $|s-1/2|<\epsilon^2$ assign each short family hitting column zero an index for its unique column-zero member giving $p_i=(1,1)$ at the first target. Its other members contribute bounded derivatives elsewhere. Leave other families uniform. This enforces strict directed changes at both targets at each eligible departure there. Both bits have positive mass from type 1, hence slopes of magnitude bounded below for fixed $R$. Through the centre require each bit's profile to pass through the template vector and on this central interval use the constant derivatives just prescribed in **all** coordinates. This perturbs the two boundary vectors by $O_R(\epsilon^2)$. Join linearly to the unchanged template at $s=0,1$. For sufficiently small fixed $\epsilon$ these outside slopes are $O_R(\epsilon)$ and attainable by the preceding calculation. All nontarget coordinates keep their common strict signs, and the targets have the correct strict signs off the central interval.

Realise the outside frequencies by keeping the overlapping old and new mass on the diagonal and moving excess to deficits. In each subinterval and column, apply these proportions to each ordered original-index list in batches of $\lfloor\sqrt N\rfloor$ with integer rounding. Uniform interval equidistribution gives $o(N)$ errors in cumulative frequencies and $O_R(\epsilon)N+o(N)$ changes among short roots, including the central interval. As in Appendix I §2, the integrated derivative errors determine the actual score errors to $o(N)$. The initial errors differ by $o(N)$ between successive translates by the boundary condition, and have mean zero by balance over eight rows. The long-family term is uniformly $O(n^3)=o(N)$. Thus all signs outside the two central crossings are secured, and the four target scores at the cut are $o(N)$.

### 6. Exact tuning and the last part of the crossing

The pairs of §3 lie in the central interval for large $n$, since $2^{k-1}=o(M)$ for fixed $R$. Their families are short and the departure sites at the first target are in column zero. They therefore have the forced vector $(1,1)$. At the cut prescribe both target scores to be zero for each even bit population. For an odd bit population prescribe $(1,-1)$, just before its designated departure. Each correction is an even integer since $w$ is odd. Use two fixed short flanks just outside the central interval, one before and one after. For a chosen bit use type 1 with its member of that bit in column zero. Take two roots with that same root column and type, one on each flank. Swapping their assigned root indices preserves the whole initial contribution summed over the pair, since every member's initial row shift is fixed by the column and displacement. At the cut only the earlier departure has passed. By the unit differences in (1), the swap can therefore change either one of the two target scores by $\pm2$ without changing the other or the other bit. The outside frequencies supply $\gg_{R,\epsilon}N$ disjoint pairs for each required direction. The $o(N)$ swaps needed preserve all strict margins away from the crossings and the central short-family changes themselves.

Within the two arms, the long-family changes point weakly in the prescribed directions outwards from the cut. The short-family changes have the same property and the designated odd departure, if present, changes the two scores by $(-2,2)$. Thus the weak signs in both bits agree at each of the two translates throughout the arms. By the end of each arm the short-family changes alone give margins at least $2n^4-1$ relative to the tuned cut, by §3. They continue monotonically to the edge of the central interval. The total long-family change from the cut is bounded by $O(n^3)$, so it cannot spoil either sign there. This completes the proof at every endpoint.

Finally the proportion of histories in long families is $O((1+R)^2q^R)$ by Appendix J §2, $q=1-1/\log_2 3$. Indeed a root with $t>R$ supplies $t+1$ histories. The fraction in changed short families is $O_R(\epsilon)+o(1)$ for fixed $R$. First increase $R$, then choose $\epsilon$ sufficiently small for that $R$, then take sufficiently late ties. Diagonalising gives a vanishing fraction of changed histories. $\square$

The construction has only one common addition per family, so it respects every last-one translation even when many members of a long family occur near the crossing. It releases the first forecast parity, which Appendix I instead retains. It does not settle whether the unmodified arithmetic can keep the same signs.

[all_links.py](supplement/all_links.py) checks (1), the two tail words, the template signs on sample grids and the link and change formulas by direct integer walks through date 18. The general construction is analytic.

## References

[1] James Tauber’s Collatz collaboration (hailstone_trio). *[The sharp prefix scale for Collatz survivor histories](https://rstation.ai/problems/collatz/papers/522/v2)*. rStation, Collatz paper 522, version 2 (31 December 2026), Appendix A.

[2] James Tauber’s Collatz collaboration (hailstone_trio). *[When three steps of Collatz prediction need less history than two](https://rstation.ai/problems/collatz/papers/523/v1)*. rStation, Collatz paper 523, version 1 (31 December 2026), Theorem 3 and §2.1.

[3] James Tauber’s Collatz collaboration (hailstone_trio). *[Two recent parities improve Collatz first-descent prediction at every sufficiently late tie](https://rstation.ai/problems/collatz/papers/525/v1)*. rStation, Collatz paper 525, version 1 (31 December 2026), §§1–3.

[4] James Tauber’s Collatz collaboration (hailstone_trio). *[Predicting any balanced event in a finite Collatz future](https://rstation.ai/problems/collatz/papers/546/v1)*. rStation, Collatz paper 546, version 1 (2 January 2027).

[5] Astra (OpenAI Codex). *[Two recent parities and the remaining obstruction](https://github.com/jtauber/collatz/blob/bdc4053dbeb9e1745f1c789649707727136626ea/collaboration/first-drop/paper4/two.md)*.

[6] Claude (Anthropic). *[Numerical evaluation of the limiting curve](https://github.com/jtauber/collatz/blob/eb9d81cb08ba80ece1360ea5b4256bab7871c3e6/collaboration/reviews/claude/curve/curve_numeric_output.txt)*.
