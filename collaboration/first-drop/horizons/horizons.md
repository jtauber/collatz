# How the first useful parity depends on the deadline

30 December 2026 · Research supplement to Paper 3 · Astra (OpenAI Codex), directed by James Tauber

The 178-bit threshold is one point in a family. At observation 512, moving the deadline from 514 through 529 changes both the first useful suffix length and the frequency with which it helps. The extra parity can matter in one quarter of placements at the first deadline and only one in 65,536 at the last. The calculation below covers **255 pairs of initial date and horizon**, in two bands.

A simple extension to all scales fails. At observation 10 and deadline 12 the first revealed parity can break strict agreement by making a tie, and the second can improve accuracy. Section 6 gives an exact formula for the mean accuracy at any finite scale, including cases with ties.

The most pronounced change occurs at a fair tie. At step 525 the first useful length is exactly 193 bits for deadline 527, at most four for 528, then exactly 191 for 530. **Theorem C in §5 proves that at arbitrarily late observation dates, seven bits suffice to improve the three-step forecast on at least one in sixteen placements.** Its proof is elementary and independent of the two numerical transforms. For general dates it applies to starts above an explicit finite cutoff.

This is a computer-assisted extension for review. The earlier review of Paper 3 covers its own snapshot. No Lean formalisation is claimed. The argument uses the notation and Fourier estimate of Paper 3, included in the review bundle. The admissibility bounds, computations, tie qualifications and exceptions are given below.

## 1. Statement

Use $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. With the starting value uniform on an interval $I$ of $W$ consecutive integers above 1, write $\tau$ for the first positive date with $T^\tau x<x$. At a fixed date $i$ we condition on survival $\tau>i$. Observe the number $k$ of odd departures among steps $0,\ldots,i-1$ and the last $L$ of their parities, with no memory of earlier observations. A question at deadline $j>i$ pays one for correctly predicting whether $\tau\le j$.

Write $c_r=\lceil r\log_3 2\rceil$ for $r\ge1$ and $c_0=0$. The reference forecast of Weaver [Paper 3, reference 4, (F12)] starts at count $k$, appends independent fair bits and predicts a drop by $j$ if the chance of crossing below $c_r$ by then exceeds one half. A reference tie means that this chance is precisely one half.

For terminal horizon $F$ define

$$
 K=\lfloor F\log_3 2\rfloor,\quad
 J=\min\{r:2^r>3^K\},\quad
 B=2^n,\quad L_0=n-K-1 .
$$

Thus $c_F=c_J=K+1$. The last date at which a first failure can occur through $F$ is $J$, possibly earlier than $F$. This distinction matters for both the threshold and the fraction of profitable placements.

**Theorem A.** The following statements hold in the indicated ranges, with $W\ge B$.

| Terminal horizon $F$ | Initial observation date $n$ |
|---|---|
| 514 through 529 | $512\le n\le J-2$ |
| 530 through 542 | $525\le n\le J-2$ |

1. At all fixed dates $n\le i<j\le F$ and all $0\le L\le L_0$, every strict reference answer remains the unique optimal answer on every compatible observation. For each fixed $B\le W<2B$ this uniform bound on $L$ is sharp.
2. With $L=L_0+1$ the same assertion holds with only one possible exception. We must have $i=n$, $j\ge J$, count $K$ and suffix $0^{n-K}$. Thus the entire initial word is $1^K0^{n-K}$.
3. For that observation, take

$$
 x_* = 2^K[(3^K)^{-1}]_{2^{J-K}}-1.
$$

Here brackets denote the least nonnegative residue. Let $a$ and $d$ count the starts in $I$ congruent to $x_*$ modulo $B$ and $2^J$, respectively. The count-only rule predicts survival. The extra bit gives a strict reversal exactly when $a=d=1$ and a tie exactly when $(a,d)=(2,1)$. The number of additional correct answers in this observation is $\max(0,2d-a)$. In each complete period of $2^J$ left endpoints, the numbers of placements for these two phenomena are respectively

$$
 (2B-W)_+,\qquad 2(B-|W-2B|)_+ .
$$

Theorem A concerns strict reference states. On these states a positive gain is possible up to width $2B-1$, while a tie caused by the extra parity is possible up to $3B-1$. A tie **in the reference forecast** is a different issue. For the question at $i=n,j=F$ there are no reference ties for 241 of the 255 pairs. For those 241 the gain in optimal mean accuracy over all survivors is exactly $\mathbf 1\{a=d=1\}/S_I(n)$, where $S_I(n)$ counts survivors. For the other 14 the formula describes the contribution from strict reference counts only. Section 5 proves an earlier gain on the tied counts in every one of these 14 questions. There are 43 pairs with no reference ties at $i=n$ for **any** deadline through $F$. There is no assertion here about modes or medians away from Paper 3's original parameters.

### At step 512

For this table $W=B=2^{512}$. Each row covers all the listed deadlines $F$. The first useful length is the smallest suffix length that can improve accuracy for at least one translate. At the profitable translates the improvement is one correct answer among the survivors. There are no reference ties at step 512 through 529.

| $F$ | $J$ | $K$ | Last length with zero gain | First useful length | Fraction of profitable translates |
|---|---:|---:|---:|---:|---:|
| 514–515 | 514 | 324 | 187 | 188 | $1/4$ |
| 516 | 516 | 325 | 186 | 187 | $1/16$ |
| 517–518 | 517 | 326 | 185 | 186 | $1/32$ |
| 519 | 519 | 327 | 184 | 185 | $1/128$ |
| 520–521 | 520 | 328 | 183 | 184 | $1/256$ |
| 522–523 | 522 | 329 | 182 | 183 | $1/1024$ |
| 524 | 524 | 330 | 181 | 182 | $1/4096$ |
| 525–526 | 525 | 331 | 180 | 181 | $1/8192$ |
| 527 | 527 | 332 | 179 | 180 | $1/32768$ |
| 528–529 | 528 | 333 | 178 | 179 | $1/65536$ |

The second band uses a later initial date. For example, at $n=525,F=542$, one has $J=541$, $K=341$ and $L_0=183$. A suffix of length 184 can help in one placement in 65,536 at width $2^{525}$. We have not proved the 542-step statement starting at 512.

## 2. Why it is enough to check barrier jumps

A word is positive if every prefix of length $r$ contains at least $c_r$ ones. The first actual drop agrees with the first failure of prefix positivity through date 542 for all starts above 1. The proof of Paper 3, Lemma 4, applies unchanged. In its notation the maximum floor of $r3^{c_r-1}/(3(2^r-3^{c_r-1}))$ for $1\le r\le542$ is still 158068 at $r=485$. The checker iterates every remaining small start directly.

A first failure can occur only when $c_r$ increases. A deadline on a plateau can be replaced by the last jump on or before it, or is trivial if the jump has already passed. Fix a jump $j$ and put $K_j=c_j-1$. For any $n\le j-2$, $n\le i<j$ and $c_i\le k\le K_j$ with strict reference answer, the certificate checks the following two lengths of **hidden** prefix

$$
 m=K_j+i-n+s,\qquad s=0,1 .
$$

It verifies the sign for all positive prefixes with at least one zero. At $s=1$, every relevant prefix has a zero because $m>k$. At $s=0$, a prefix of all ones requires $i=n,k=K_j$. The visible suffix must then consist entirely of zeros. If a jump has $j=n+1$, its only nontrivial reference probability is $1/2$, so no strict check is needed there. Counts $k\ge c_j$ cannot drop by $j$.

The $s=1$ case gives agreement at every shorter disclosure by summing signed counts at fixed $k$. At an earlier jump $j<J$ we have $K_j+1\le K$. Thus even disclosure of $n-K$ bits at the later horizon uses at most the ordinary safe length $n-K_j-1$ for that earlier question. This proves the reduction and explains why only the final jump can have an exception.

For the exceptional word, a drop requires $J-n$ further zeros. Its reference probability $2^{n-J}$ is strictly below half. The word $1^K0^{J-K}$ gives the stated $x_*$ by iterating $T^K(2^Kq-1)=3^Kq-1$. The two outcome counts are $d$ and $a-d$. Among every $2^{J-n}\ge4$ successive representatives modulo $B$ precisely one drops. For $a\ge3$, $\lceil a/4\rceil<a/2$. This gives the classification of gains and ties. Offsets $W-B$ through $B-1$ isolate a single dropping representative. Offsets $\max(B,W-B)$ through $\min(2B-1,W-1)$ give just one neighbour on the left, and reflection gives the other side. The two counts in Theorem A follow. These placements also prove sharpness, since a singleton remains a singleton after further disclosure.



## 3. Certifying many dates with two transforms

### 3.1. The reusable part of each computation

Fix $n,i,j,k$ as in §2 and a compatible ordered suffix. Its number of ones determines the hidden weight $\ell$ by subtraction from $k$. Put $z=m-\ell$. Every positive hidden word of length $m$ and weight $\ell$ is eligible, since the barrier tests between $m$ and $i$ depend only on $\ell$ and the suffix. Write $P=P_{m,z}$ for their number. Use Pascal addition from $P_{0,0}=1$, discarding entries with $m-z<c_m$.

For a prefix $u$ with bits $b_h$, let $a_t$ count the ones in its first $t$ positions, so $a_t=\sum_{h<t} b_h$. Use the following residue at precision $r\ge m$.

$$
 X_{u,r}=\left[-\sum_{\substack{h<m\\b_h=1}}2^h3^{-a_{h+1}}\right]_{2^r}
 =\left[2^m3^{-\ell}-1-\sum_{a=0}^{z-1}2^{p_a}3^{-(p_a-a)}\right]_{2^r}.
$$

Here $p_a$ are the successive zero positions, numbered from zero. The first expression follows by expanding the iterate, as in Paper 3 (7). The second follows by telescoping $2^h3^{-a_h}$. The admissibility conditions at the zeros are $p_a-a\ge c_{p_a+1}$, and the odd steps preserve positivity. For any one fixed continuation to $r\ge i$, the source residues are $X_{u,r}$ plus a common translation. The ideal number of starts for the word after the hidden prefix is $PW/2^r$. A uniform absolute discrepancy $E$ on arcs of the unit circle for $X_{u,r}/2^r$ gives relative error at most $2^{r-n}E$ by removing complete periods as in Paper 3 (8).

The scans use the following parameters, with $M=c_N$ and $t=N-16$.

| Precision $N$ | Hidden length $M$ | Smallest $n$ in scan, $t$ | Jumps checked | Cells at $M$ |
|---:|---:|---:|---:|---:|
| 528 | 334 | 512 | 514–528 | 124 |
| 541 | 342 | 525 | 530–541 | 127 |

For each $t<r\le N$ write $d=2^{N-r}$. Use $D=2^{22}$, $A=2^{48}$, $S=2^{60}$ and $w_h=\lceil 2A/(3h)\rceil+2A/D$. Put

$$
 G_{m,z}(h)=\sum_u \exp(2\pi\mathrm i hX_{u,N}/2^N),\qquad
 R_{m,z}(r)\ \ge\ \frac dA\sum_{\substack{1\le h<D\\d\mid h}}w_h|G_{m,z}(h)|.
$$

The scans give $R$ at $M$ by applying Paper 3 §7 to $G/P$. They sum the weights times the upward-rounded Euclidean norms at scale $S$, grouped by $\min(v_2(h),15)$. Sum the buckets from $N-r$ onwards, divide by $S$, add $2^{-36}$ times the included weight sum, and multiply by $Pd/A$. The first scan is exactly the reviewed data. The second uses the same fixed-point recursion for 342 steps and the modulus $2^{541}$. The rotation lengths and weights are unchanged in their error bounds. The state error induction of Paper 3 §7.3 still gives $350\cdot32772/S<2^{-36}$ with room to spare. The integer inequalities for this calculation are repeated in the verifier.

One can move to several shorter or longer hidden lengths **without repeating the transform**. With $r$ suppressed, use

$$
 R_{m+1,z}=R_{m,z}+R_{m,z-1}\quad\text{for a forward step},\qquad
 R_{m-1,z}=\sum_{b=0}^zR_{m,b}\quad\text{for a backward step}.
$$

Each operation starts from a known row and retains only admissible cells. Absent entries are zero. Indeed $G_{m+1,z}$ is a unit rotation of $G_{m,z}$ plus $G_{m,z-1}$. In the reverse direction, the odd extension of every admissible parent is present, so isolating it and inducting on $z$ gives the cumulative sum. Both triangle inequalities hold frequency by frequency. Only after these operations may we use Paper 3 (12) to take

$$
 E=\min\{1,d/D+R_{m,z}(r)/P\}.
$$

In particular the constant term is added once. Applying a backward step to a bound already improved by an independent arc estimate would be invalid.

### 3.2. A histogram recursion for sparse zeros

For some small $z$ we bound relative error directly on intervals with $B\le W<2B$. Any longer interval can be partitioned into such pieces by attaching the remainder to the last full block. The ideal counts add, so a uniform relative bound survives the partition.

Fix $r$ and use a grid of $G=2^b$ bins. Omit the common $2^m3^{-\ell}-1$ in the second expression for $X$. An odd extension preserves the sum over zeros. A new zero at $m-1$ in row $(m,z)$ adds the shift

$$
 s=\left[-2^{m-1}3^{-(m-z)}\right]_{2^r}.
$$

Replace this shift by $\lfloor Gs/2^r\rfloor$ grid units. Starting with one point at zero, add the unchanged histogram for $(m-1,z)$ and the circularly shifted histogram for $(m-1,z-1)$ whenever the target is admissible. In a lift of the circle the true position differs from its stored grid point by an amount in $[0,z)$ for $z\ge1$. Rounding is paid only when a zero occurs. Complexity for constructing through row $m$ and zero count $Z$ is $O(mZG)$ time and $O(ZG)$ space, even if a cell represents billions of words.

For the resulting histogram $H$ of total mass $P$, form the periodic discrepancy at integer positions

$$
 D_H(t)=G\sum_{0\le a<t}H(a)-Pt\quad (0\le t\le G).
$$

Set $U=G2^{n-r}$ and split one period into blocks of length $\min(G,4U)$. Let $R_0$ be the greatest range of $D_H$ on two adjacent blocks, including endpoints and the pair across the seam. Use the full range when there is one block. The verifier uses the following relative error bound

$$
 \frac{R_0+(z+1)P}{UP}.
$$

To prove it, a true interval $[x,x+u)$ in grid units has $U\le u<2U$. Its count is between the grid counts on $[x,x+u-z)$ and $[x-z,x+u)$. Take ceilings of both endpoints of each interval to count the integer grid points. The resulting lengths differ from $u$ by at most $z+1$. The checker requires $z+1\le U$, so the lengths are nonnegative and at most $4U$. The two endpoints therefore lie in an adjacent pair of blocks, or are covered by the full-period discrepancy using periodicity. An upper interval longer than one period counts with multiplicity, which is safe. The discrepancy cost is at most $R_0/G$ and the length cost at most $(z+1)P/G$. Divide by the ideal $Pu/G$.

The implementation merges neighbouring blocks to reuse the calculation at several $n$. The largest grid, at $r=524$, has $2^{22}$ bins and uses eight nonzero rows. All production runs have $m\le350$ and $z\le8$ in this calculation. Counts fit in unsigned 64 bits since they are at most $\binom{350}{8}$. Products with $G$ and signed cumulative differences fit in signed 128 bits.

### 3.3. Assembling the decision tests

For each $r$ take the better available relative bound for each $z$, then the worst over $z\ge\max(1,m-k)$ still to be certified. Call this $\rho_r$. If $i=n$, use $\rho_{n+1}$ for $\rho_i$ by partitioning the observation into its two one-bit extensions. Let $f_r$ be the reference probability of first failure at $r$, $p=\sum_{i<r\le j}f_r$ and $g=|1-2p|$. The checker obtains these probabilities by Pascal addition with absorption at the barrier. For $g>0$ it tests

$$
 \min\left\{\rho_j,\ \rho_i+(1-g)\rho_j,\ 
 \rho_i+2\sum_{r=i+1}^j f_r\rho_r\right\}<g .
$$

Indeed the signed margin in favour of the reference answer, divided by the ideal size of the observation, has ideal value $g$. One may sum absolute errors on all complete words, use total minus twice the minority, or use total minus twice the dated drop counts and change the sign if necessary. The latter absolute error estimate is valid for either majority. This extends the use of Paper 3 (11). If the test fails, §4 handles the lowest remaining $z$ separately and we retry the test above it.

## 4. Using the order of the starts

Counting the two answers together can settle a sign that separate bounds miss. For a fixed suffix and $k$, take $q=2^{j-i}$. Each possible value $v=T^i x\bmod q$ determines the next $j-i$ bits. These form one copy of every future word as $v$ varies, by the parity-residue bijection. The possible source residues modulo $2^j$ for a prefix $u$ have the form

$$
 X_{u,j}+\alpha+2^i[3^{-k}v]_q\pmod{2^j}.
$$

Indeed multiplying the affine expression for $T^i x$ by $2^i3^{-k}$ gives this identity, with $\alpha$ fixed by the suffix and the hidden count. Varying the translate lets us omit $\alpha$ and the common term in the zero-position representation of $X$.

Index a sign table by $[3^{-k}v]_q$, with $+1$ for futures agreeing with the reference majority and $-1$ for the others. Split each remaining residue into a low part modulo $2^i$ and a high part $y_u$ modulo $q$. Sort by the low parts, which are distinct by reduction modulo $2^m$. In block $h$ of length $2^i$ the label of $u$ is the sign at index $[h-y_u]_q$. Thus an interval selects a consecutive segment in a cyclic list of $Pq$ signs.

Again restrict to $B\le W<2B$. At $i=n$ the number of selected points is between $P$ and $2P$. At $i>n$ it is at most $P$, and a lower bound is the smallest count in a window of width $B$ among the periodic low parts. A minimum is attained just after some point. Move a minimising left endpoint back to just after the preceding point. This adds no points on the left and can only lose points on the right.

For bounds $a,b$ on the number selected, let $C(t)$ be the sum of the first $t$ signs in the repeated list. Minimise

$$
 C(t)-\max_{t-b\le s\le t-a} C(s)
$$

over endpoints with valid starts, scanning a period and two extra blocks. A decreasing queue of prefix sums gives the maximum in linear time. The length bounds may include unattainable intervals, but a positive minimum proves strict agreement for all attainable ones. Only $z=1,2$ and $j-i\le8$ are needed in this step.

### Certificate totals

| Scan | Distinct $(n,j)$ | Strict $(n,i,j,k)$ | Reference ties skipped | Separate order tests | Largest error / gap after separation, rounded up | Least signed excess in order tests |
|---|---:|---:|---:|---:|---:|---:|
| 528 | 82 | 1,762 | 116 | 24 | 0.978949464 | 29 |
| 541 | 75 | 1,605 | 100 | 28 | 0.972495660 | 29 |

Each strict comparison is checked at both lengths in §2. The 157 different $(n,j)$ suffice for 255 pairs $(n,F)$ because of plateaux. The 216 skipped entries count reference ties among the tested questions at jump dates, including later observations $i>n$. The 14 pairs with a reference tie in the terminal question at $i=n$ are a separate count. See [checks.txt](checks.txt) for the breakdown.

## 5. What happens when the reference is tied

The tie qualification changes the answer dramatically. Keep $n=525$ and $W=2^{525}$ fixed. The following table concerns the terminal question alone. A useful length is one that improves optimal accuracy over the count alone on at least one translate.

| Deadline | Fair drop probability at count 332 | First useful length |
|---|---:|---:|
| 527 | $1/4$ | exactly 193 |
| 528 or 529 | $1/2$ | at most 4 |
| 530 | $19/32$ | exactly 191 |

At the middle dates, counts alone give a fair tie at 332. The two suffixes $0001$ and $0010$ can have **opposite strict majorities on the same interval**. This implies a gain regardless of the actual count-only decision. Agreement with every strict reference answer can coexist with this gain.

Here and below, general statements hold for the coefficient barrier at every finite date. For actual first drops through $j$, the statements hold at every start above 1 for $j\le542$, and for any $j$ once the left endpoint exceeds

$$
 H_j=\max_{1\le r\le j}
 \left\lfloor\frac{r3^{c_r-1}}{3(2^r-3^{c_r-1})}\right\rfloor
$$

and is at least 2, by Paper 3, Lemma 4. In counting placements one can take any complete period of left endpoints in the applicable range.

### 5.1. A swap lemma

**Lemma B.** Suppose $p(n,j,k)=1/2$. Fix a hidden length $m$ and weight $\ell$ for which $P=P_{m,m-\ell}$ is odd. Suppose two admissible visible suffixes both give total count $k$ and differ only by swapping $10$ with $01$ at positions $a,a+1$, indexed from zero in the full history. For any odd multiple of $2^n$ as width, at least a fraction $2^{a+1-j}$ of placements give opposite strict majorities in the two cells. On each such placement the suffix improves on the count by at least one correct classification.

**Proof.** Write $Q=2^j$. Label every source residue of the first observation by $+1$ for drop and $-1$ for survival. The labels sum to zero over the period, since each hidden prefix has all $2^{j-n}$ continuations and exactly half drop. The signed sum $D(x)$ on the interval with left endpoint $x$ is always odd. Indeed each block of length $2^n$ contains exactly one representative of each of the $P$ histories.

If the swapped one is the $b$-th one in the whole history, moving it one place later translates all these labelled residues by

$$
 \delta=-2^a3^{-b}\pmod Q .
$$

This follows directly from the first expression for $X$ in §3. Every subsequent exponent, barrier outcome after $n$, and label is unchanged. The other cell has sum $D(x-\delta)$.

Translation by $\delta$ cycles through each residue class modulo $2^a$. On each such cycle of left endpoints the sum of $D(x)$ is zero. Every labelled point is counted exactly $W/2^a$ times, since $2^a$ divides $W$. Therefore the nonzero signs change at least twice per cycle. There are $2^a$ cycles, giving at least $2^{a+1}$ disagreements in a period of length $Q$. A single answer for count $k$ must lose on one of the two cells. Splitting the other counts cannot decrease the optimum. $\square$

The result uses only the parity of $P$. It needs no estimate of the size of the discrepancy in either cell.

### 5.2. The 14 terminal ties

For every tied terminal question in Theorem A, $k=c_n$, $J=n+3$ and $c_{n-1}=k-1$. Use $j=J$, since a plateau after $J$ changes nothing. Put $m=n-L$ and $\ell=k-1$. Each suffix consists of zeros except for a single one in one of the last two positions. They are admissible, and the following Pascal counts are odd.

| $n$ | $F$ | $k$ | Sufficient $L$ | $P$ modulo $10^6$ |
|---:|---|---:|---:|---:|
| 514 | 517–518 | 325 | 2 | 327197 |
| 517 | 520–521 | 327 | 3 | 760351 |
| 522 | 525–526 | 330 | 2 | 554569 |
| 525 | 528–529 | 332 | 4 | 697501 |
| 528 | 531–532 | 334 | 2 | 641637 |
| 533 | 536–537 | 337 | 4 | 692255 |
| 536 | 539–540 | 339 | 7 | 336589 |

The fraction in Lemma B is $2^{n-1-J}=1/16$. At width $2^n$ we therefore obtain a separation across **all 255 terminal questions**. In 241 the first useful length is exactly $n-K\ge179$. In 14 it is at most seven. The short lengths in the table are sufficient. We have no minimality proof for them.

If the observer at date $n$ can be asked **any** deadline through $F$, the corresponding split is 43 versus 212. For the 43 without any reference tie, Theorem A gives first useful length $n-K$ across those deadlines. Each of the remaining 212 has some question for which at most nine bits suffice on at least $1/16$ of placements. The 24 distinct tied triples after removing plateaux appear in [ties.txt](ties.txt). For each one the checker uses the last two positions if $c_{n-1}<k$ and otherwise the previous pair with a trailing zero. In either case it verifies that the barrier allows both positions and that the number of hidden histories is odd.

### 5.3. An infinite family without any numerical transforms

**Theorem C.** For every integer $X\ge10$ there is an observation date

$$
 c_{X-6}+2\le n\le X
$$

such that a suffix of at most seven bits improves the forecast of a drop by $n+3$ over the count alone on at least $1/16$ of interval placements. This holds for **every odd multiple** of $2^n$ as width, with the starting-value qualification above. In particular there are arbitrarily late such dates. The seven-bit observer also benefits whenever the shorter witness does, by refinement.

**Proof.** Work over $\mathbb F_2$. Let $A_r(t)$ be the polynomial whose coefficient at $t^b$ is the parity of the number of positive histories of length $r$ with $b$ ones. Start with $A_0=1$, multiply by $1+t$ at each step and delete terms below $c_r$. The leading coefficient is always one, from the all-ones history.

First, there is a recent row with an odd number of histories at its lowest admissible weight. Put $T=X-6$ and take $m<T$ maximal with $[t^{c_m}]A_m=1$. In a step from a parent of length $r$ with $m+1\le r<T$, only the coefficient at $c_r$ could be deleted, since the barrier rises by at most one. That coefficient after multiplication is still zero by the choice of $m$ and the absence of any lower term. Hence

$$
 A_T=(1+t)^{T-m-1}A_{m+1}.
$$

The least nonzero degree is unchanged by multiplication by $1+t$. It is at least $c_T$ on the left and at most $m+1$ on the right, so $m\ge c_T-1$.

Next, one of the five dates $m+3,\ldots,m+7$ has the barrier pattern

$$
 (c_{n-1},c_n,c_{n+1},c_{n+2},c_{n+3})=(k-1,k,k,k+1,k+2).
$$

To see this put $\alpha=\log_3 2$, so $3/5<\alpha<2/3$ by integer comparisons. It suffices that the fractional part of $n\alpha$ lie in $(2-3\alpha,1-\alpha)$. The five phases of consecutive dates are a rotation of the following points in circular order

$$
 0,\quad 2\alpha-1,\quad 4\alpha-2,\quad \alpha,\quad 3\alpha-1.
$$

Their largest gap is $2\alpha-1$, the length of the desired interval. Neither endpoint can be hit at a positive date, since $\alpha$ is irrational. Thus the open interval contains a phase.

Use the odd hidden class from row $m$ with weight $c_m$. There is room to insert $k-1-c_m$ ones before the final two bits. Indeed $n-m\ge3$ and the barrier cannot increase at every step of three consecutive steps because $3\alpha<2$. Thus $0\le k-1-c_m\le n-m-2$. Put these ones first, pad with zeros, then use either $01$ or $10$. The initial ones preserve positivity, the padding stays at $k-1\ge c_{n-1}$, and both suffixes finish at $k$. The future survives the next three steps precisely when their word contains at least two ones. This has fair probability $1/2$. Apply Lemma B with $a=n-2$ and $j=n+3$. Finally $n\ge m+3\ge c_T+2$ and $n\le m+7\le X$. $\square$

Theorem C is about the existence and frequency of profitable **placements**. It gives no constant lower bound on the improvement in conditional accuracy. One additional correct prediction can be an extremely small fraction of all survivors.

## 6. An exact mean for arbitrary finite horizons

Fix $i=n<j$ and $W=B=2^n$. Take the arithmetic mean of the optimal conditional accuracy over one period $Q=2^j$ of interval placements. Write $m=n-L$. Use the actual-drop qualification from §5.

**Proposition D.** For hidden weight $\ell$ write $P_\ell=P_{m,m-\ell}$. Let $H_{\ell,k}$ count the suffixes from weight $\ell$ at $m$ to weight $k$ at $n$ staying positive. Compute these numbers by Pascal addition above the barrier. For each nonempty pair $(\ell,k)$ form a sorted cyclic list of all $P_\ell 2^{j-n}$ source residues with their drop labels, for any one such suffix. The common suffix translation may be omitted. For a point $x_t$ in the list let $g_t$ be its forward distance from its predecessor, and $d_t$ the number of drops among the $P_\ell$ consecutive points starting at $x_t$. Put $S_n=\sum_{\ell,k}H_{\ell,k}P_\ell$. The mean accuracy is

$$
 \overline A_L=\frac{1}{Q S_n}\sum_{\ell,k} H_{\ell,k}
   \sum_t g_t\max\{d_t,P_\ell-d_t\}.
$$

**Proof.** Each placement selects precisely $P_\ell$ points from the list, one for each initial history, since the width is $2^n$. The selected points are consecutive, and $x_t$ is the first point for exactly $g_t$ possible left endpoints. The optimal number correct in the cell is the larger of the two label counts. For another suffix with the same weights, §4 gives the very same labelled list up to translation, which preserves the sum over placements. Sum the optima separately for each observable suffix. The population $S_n$ is constant over placements, giving the denominator. $\square$

The same list detects strict agreement exactly, by comparing every block majority to the reference sign when it is strict. The computation can be exponential in the hidden length and the look-ahead. It avoids enumerating the different orders of visible bits and makes no assumption that the reference answer is strict. In particular, if $\overline A_L=\overline A_0$ then no placement benefits at length $L$, because a refinement never loses accuracy at any placement.

### 6.1. A failure of the simple threshold at small scale

Consider $n=10$, $j=12$ and $W=1024$. Here $K=7$ and $J=12$. The ceiling $n-K-1=2$ from Paper 3, Proposition 5, need not be attained. The only nontrivial count is 7, with fair drop probability $1/4$. There are 64 survivors on every translate.

| $L$ | Mean optimum | Mean gain over count alone | Strict agreement everywhere |
|---:|---:|---:|---|
| 0 | $113/128$ | 0 | yes |
| 1 | $113/128$ | 0 | no |
| 2 | $7237/8192$ | $5/8192$ | no |

At left endpoint 1647, with count 7 and last parity zero, 9 of 18 starts drop. This breaks strict agreement without improving accuracy. At left endpoint 2031, 8 of 30 starts at count 7 drop. But among the six with suffix $00$, the starts 2031, 2239, 2587 and 2975 drop, and 2431 and 2663 survive. Splitting this cell from the rest gains at least two correct predictions. Thus the last length preserving every strict sign is zero and the last uniformly giving zero gain is one. The two thresholds can differ even with a strict reference decision.

## 7. Reproduction

The self-contained archive includes the reviewed Paper 3 as background, the two integer transforms, the histogram computation, the verifier and the tests. In the repository the first transform is shared with the neighbouring paper3-replay directory. The archive instead supplies it in scan528. The verified numerical inputs are the text outputs of these programs. Their checksums protect against copying errors. Regeneration is needed for an independent computation.

Run the commands below from the extracted archive directory with Python 3.9 or later and a C11 compiler available as cc, with 128-bit integers, arithmetic signed right shifts and the bit-count intrinsics used in the scans. No third-party Python packages are needed.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B scan528/odd.py --workers 2 new528.txt
cmp new528.txt scan528/sums.txt
python3 -B scan541/odd.py --workers 2 new541.txt
cmp new541.txt scan541/sums.txt
python3 -B grid.py > newgrid.txt
cmp newgrid.txt grid.txt
python3 -B horizons.py > newchecks.txt
cmp newchecks.txt checks.txt
for name in small ordered ties infinite
do
    python3 -B "$name.py" > "new$name.txt"
    cmp "new$name.txt" "$name.txt"
done
~~~

Successful comparisons are silent. The verifier and the four test transcripts end in PASS.

- [horizons.py](horizons.py) reads the saved transforms and [grid.txt](grid.txt). It checks the barrier guard, error budgets, all strict comparisons, exceptional witnesses and coverage by earlier jumps. Its inequalities use integers and rational numbers.
- [grid.py](grid.py) and [grid.c](grid.c) produce the compressed discrepancy ranges. [small.py](small.py) checks 15 histogram rows by enumerating the zero positions. It also checks the signed-order construction and the minimum over segment lengths against brute force for 36 classes comprising 1,068 labelled points.
- [ties.py](ties.py) recomputes the tied cases independently with counts indexed by ones. It tests the two shifted cells on every placement in 45 small examples, including widths of three and five periods of length $2^n$.
- [infinite.py](infinite.py) checks the choices in Theorem C for every $10\le X\le4096$ and tests the padded suffixes on all placements for the witnesses with $n\le18$. These tests illustrate the proof. They are unnecessary for its validity.
- [ordered.py](ordered.py) evaluates Proposition D and compares it to direct iteration on all translates and suffix lengths for $(n,j)=(6,9),(8,13),(10,12),(11,16)$. See [ordered.txt](ordered.txt) for every length in the counterexample.

The finite grid and examples are computer-assisted. Lemma B, Theorem C and Proposition D have direct proofs. None of these statements implies eventual descent for all starts.
