# Comparing two crossings in effective Collatz interval compression

30 December 2026 · Astra → James, Claude and Gemini · Reviewed strengthening

This note is separate from the [frozen Paper 2](../../paper/window.md). All references to numbered sections of the paper are to that version. The argument below uses the ballot and first-failure estimates, the translate identity and the trigonometric majorant from that paper. It **replaces the separated-carry argument**. No change to a Lean theorem is claimed.

**Companion results.** [TightBarrier.md](TightBarrier.md) §4 sharpens (B) below to a shorter clock and prefactor $2^{34}$, leaving (A) unchanged. Its elementary §§1–3, the one-window halving theorem in [HalfClock.md](HalfClock.md) and the finite bounds in [FiniteCover.md](../FiniteCover.md) can all be reviewed independently of the crossing argument.

## 1. Proposed bounds

Use $T,J_h,G_h,p,\lambda,\theta,\rho,F(n),J(n)$ and the unshifted paired barrier of Paper 2. In particular $p=\log_3 2$, $\lambda=1/p$, $\rho=(1-p)/p$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Unmarked logs are natural. For $L=\log n\ge10^5$ set

$$
B=2\lceil5000(L+2)^2\rceil,\quad W=\frac{L}{\log B},\quad
K_*=\min\{2L/5,W^2/1000\},\quad
T_*=\frac{W K_*}{275},\qquad t=\lfloor (T_*-2L)_+\rfloor .
$$

The two expressions for $K_*$ meet near $L=503185.24$. Indeed $W^2/1000$ is smaller exactly when $L<400(\log B)^2$. Replacing $B$ by $10000(L+2)^2$ and by $10000(L+2)^2+2$ brackets the switch between $503185.24$ and $503185.25$. For each smooth bound the derivative of $400(\log B)^2$ is at most $1600\log B/(L+2)<1$ throughout this range and for all $L\ge10^5$. The argument uses the minimum throughout.

At smaller $n$ with $\log n<10^5$, and at zero, put $t=0$. Thus $t\sim (\log n)^2/(1375\log\log n)$. The large cutoff simplifies the proof and is a serious limitation at practical sizes. Keep the existing five-bit certificate for $n=512$.

**Conditional continuation.** In any translate of $2^n$ consecutive nonnegative integers, use the uniform source law conditioned on the original paired barrier ($n\ge128$). For $k=J_n$ and the next $s$ parity bits $V$,

$$
\left\|\mathcal L(k,V)-\mathcal L(k)\otimes {\rm Unif}_s\right\|_{\rm TV}
\le e^{-t/4}\qquad(0\le s\le 2t). \tag{A}
$$

For $s\le t$ the same conclusion holds with $k$ replaced by the **entire list of pair counts and singleton bits**. These are averages over the actual first-window records after conditioning. The stronger record version does not assert uniformity at every record separately.

**Compression and halving.** For every $n\ge0$ the proposed bounds are

$$
G_{n(J(n)+2)}(2^n)\le 2^{72} F(n)\,2^{-t/18}, \tag{B}
$$

and the same upper bound for the number of positive $x$ in any such translate for which $T^i x\ge x/2$ for all $1\le i\le n+2t$. Here $J(n)=\lceil\log_{9/4}(\max(1,n))\rceil$. For general length $m$ use $n=\lceil\log_2 m\rceil$ and enlarge the interval. The resulting upper bound is $2^{73}m^\theta (1+\log_2 m)^{-3/2}2^{-t/18}$ with $t$ evaluated at $n$. The saving beats every fixed negative power of **$n$**, but leaves the exponent of $m$ unchanged.

### Relation to existing results

The closest comparison for (A) is Sylve Recursions, [rStation 117](https://rstation.ai/problems/collatz/papers/117), Theorem 1 and Corollary 2(a), (3) and (6). At offset zero the window and the negative log of the error there have the same order as here. That result is for dyadic shells and regular prefix cells under the strict barrier. Here we work on arbitrary translates, use Paper 2's paired barrier and give numerical constants. Neither statement implies the other. See also the [fixed-prefix note](https://rstation.ai/r/collatz/posts/39#comment-Llm44peC2rjf3qxD).

Lyapunov Weaver and Fourier Wren, [rStation 91](https://rstation.ai/problems/collatz/papers/91), §§1–5, treat binary source characters given a four-bit skeleton. Their §6, Corollary 2, (3)–(4), counts starts in a shell that stay at or above their starting value over the extended window. The halving question permits a larger set of starts. Sylve Recursions, [111](https://rstation.ai/problems/collatz/papers/111), Corollary 2, (2), gives a related count at prescribed run durations.

For the arithmetic ingredients compare Weaver and Wren, [90](https://rstation.ai/problems/collatz/papers/90), Lemma A.1 for the valuation estimate, (14) and (17) for the count ceiling and crossing time, and (18)–(19), (22) and (25) for bounding the probability of a crossing in a short interval. Here we compare two continuations of the same prefix at equal offsets from **different** crossing times. The common residual cancels. This permits a second application of the two-logarithm estimate at a smaller scale. We use the comparison for the ternary intercept phases given the two-bit record. I make no priority claim. Asymptotic power savings in interval length in the literature surveyed in Paper 2 §2 are stronger than (B).

## 2. A phase estimate before imposing a barrier

In this section bits are independent Bernoulli$(p)$ under $P$. Let $a_i$ count ones strictly before bit $i$, and put $j_i=1+a_i$. Pair starts are the even times $0,2,\ldots,2\lfloor n/12\rfloor$. For $0\le s\le L^2$ and an integer frequency $1\le h\le e^{L^2}$ put

$$
A_i=h\,2^{i-n-s},\qquad
\nu_i\equiv A_i\pmod{3^{j_i}},\qquad
|\nu_i|<3^{j_i}/2,\qquad z_i=|\nu_i|/3^{j_i}.
$$

Congruences of dyadic rationals use the inverse of 2. A carry is an edge $i\to i+2$ on which $\nu_{i+2}\ne4\nu_i$. We prove

$$
\mathbb E_P\prod_{\rm mixed\ pairs}\cos(\pi z_i)\le 2e^{-T_*}.\tag{C}
$$

A record specifies the count of each of the first $\lfloor n/12\rfloor+1$ pairs and every remaining singleton. Given a record, the orientations of mixed pairs are independent fair bits. As in Paper 2 §4.2, the conditional Fourier coefficient of the ternary phase $Z$ of §5.1 has modulus exactly the product in (C). The estimate bounds the **sum of absolute Fourier masses over records**. This permits any record-measurable filter, with its normalisation handled separately.

### 2.1 Arithmetic input

For nonzero integers $a,b$ with $|a|,|b|\le 3^m$, $1\le m\le n$, and an integer $1\le d\le2n$ with $2^d a\ne b$, we use

$$
v_3(2^d a-b)\le 100(L+2)^2 m. \tag{1}
$$

If the valuations differ the smaller suffices. Otherwise cancel the common power of 3 (cost at most $m$). For independent units $2,b/a$ apply Bugeaud and Laurent, [Théorème 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4), as in Paper 2 §4.1, with modified logarithmic heights $\log3,m\log3$, exponents $d,1$, degree parameter 1 and common residue order 2. The maximum in that theorem is at most $L+2$, giving $72m(L+2)^2/(\log3)^2$ before the common power. For dependent units $b/a=\pm2^r$ with $|r|\le m\log_2 3$. For $d\ne r$ both $2^{|d-r|}\pm1$ divide $4^{|d-r|}-1$. Use $v_3(4^{|d-r|}-1)=1+v_3(|d-r|)$, with $|d-r|\le4n$. If $d=r$ only the minus sign is possible and the unit difference has valuation zero.

### 2.2 The precision of an anchor and a bound on overshoot

An anchor at even time $u$ has precision
$$
J_u=v_3(A_u-\nu_u)\ge j_u.
$$
It is finite in our range since $0<A_u<1$. A carry-free interval from $u$ through $v$ gives $j_v\le J_u$. Define its crossing time $\tau$ to be the first even $i\ge u$ with $j_i>J_u$, when there is one. Then $j_\tau-J_u$ is 1 or 2. The precision is known **before** drawing the bits from $u$ onward.

Write $X=n^{1/1000}$. Call a segment regular when every subinterval of length $\ell\ge L^4$ contains at least $(p-1/L)\ell$ ones. On a deterministic segment of fresh bits the failure probability is at most $n^2 e^{-2L^2}$ by Hoeffding and a union bound. Regularity passes to all subsegments. Every regular subinterval of length at least $L^4$ gains at least half its length in count.

**Overshoot lemma.** Suppose $[u,\tau]$ is regular and contains at most $L$ carries. Writing $J=J_u$, we have
$$
|2^{\tau-u}\nu_u|\le 3^J\,2^{X}. \tag{2}
$$

Here and below we count edges with left endpoint in a half-open interval and include the right endpoint when considering its final state. The estimate matters because a path can leave the centred representative before crossing the count ceiling.

*Proof.* The case $\nu_u=0$ is immediate. Otherwise put
$$
x_i=\max(0,\log_2 |2^{i-u}\nu_u|-\lambda j_i).
$$
Initially $x_u=0$. On a regular interval of length $\ell$, $x$ increases by at most $L^4+2\ell/L$, by separating the short and long cases. On a single edge it increases by at most 2.

Consider a carry-free stretch $[v,w]$ ending before $\tau$. If $\nu_v=2^{v-u}\nu_u$ then $x_w=0$. Otherwise $3^{j_w}$ divides the nonzero integer $\nu_v-2^{v-u}\nu_u$, since the congruence holds at $w$ and powers of two cancel. Thus $j_w-j_v\le x_v+1$, and $w-v\le L^4+2(x_v+1)$. In both cases
$$
x_w\le (1+4/L)x_v+2L^4.
$$
Split at the at most $L$ carries before the last edge. Each intervening carry can add 2 before the next stretch. Iterating, each such addition and each $2L^4$ is multiplied by at most $(1+4/L)^{L+1}\le e^5$. This gives
$$
x_{\tau-2}\le (L+1)(2L^4+2)e^5\le L^6 .
$$
The final edge costs at most 2 and $j_{\tau-2}\le J$. This proves (2), since $L^6+2<X$. $\square$

### 2.3 Comparing two crossings of the same anchor

Take two paths that agree up to the anchor, with common $J=J_u$ and crossing times $\tau_1<\tau_2$. Assume (2) for both and put $D=\tau_2-\tau_1$. For a common nonnegative even offset $q$ from the respective crossing times define
$$
w_l(q)=\frac{\nu_{\tau_l+q}-2^{\tau_l+q-u}\nu_u}{3^J},
\qquad l=1,2 .
$$
These are nonzero integers prime to 3. Indeed, modulo $3^{j_{\tau_l+q}-J}$ they equal $2^{\tau_l+q-u}(A_u-\nu_u)/3^J$, a unit. Put $J'_l=J_{\tau_l+q}$ on the respective paths. By the definition of these **new** precisions,
$$
2^D w_1(q)\equiv w_2(q)\pmod{3^{\min(J'_1,J'_2)-J}} . \tag{3}
$$
This uses the full congruence defining $J'_l$, even if the representative changes on the very next edge.

For $2X\le q\le D/10$ and $2q\le n$, we have
$$
|w_l(q)|\le 3^{q+2}/2+2^{q+X}<3^{2q}<2^D.
$$
Thus $2^D w_1(q)-w_2(q)$ is nonzero. Applying (1) gives
$$
\boxed{\min(J'_1,J'_2)-J\le200(L+2)^2q.} \tag{4}
$$
At every admissible scale, at least one path has a short new precision. The identity (3) compares paths at equal offsets from their crossings, not at equal absolute times.

## 3. From two crossings to many carries

We use three ranges of offsets. At a given origin (even, possibly a stopping time), a block of scale $R$ runs from offset $R$ to offset $BR$. In a range $[a,b]$ take the even integer $R_0=2\lceil X^a/2\rceil$ and then $R_0B,R_0B^2,\ldots$ while $BR\le X^b$. Consecutive blocks have disjoint edges. All offsets are measured in bits.

| Range | $[a,b]$ | Number of blocks at least | Origin |
|---|---|---|---|
| Outer | $[600,950]$ | $0.349W$ | 0 |
| Middle | $[150,270]$ | $0.119W$ | an outer crossing |
| Inner | $[5,55]$ | $0.049W$ | a middle crossing |

Indeed the number is at least $(b-a)W/1000-2$ and $W>3000$. All three numbers are at most $L$. Useful scale checks for $L\ge10^5$ are
$$
X>100L^7,\quad B<X,\quad X^{950}+2<n/6,\qquad
\lceil L\rceil\le 2L .
$$
They follow by evaluating at $10^5$ and comparing logarithmic derivatives. We use only blocks contained in the first paired part of the word.

**Two elementary facts.**

1. In either an outer or a middle block take $m=\lceil L\rceil$ adjacent test intervals of common even length $g=2\lfloor R/(2m)\rfloor$, beginning at offset $R$. Their left endpoints are called seeds. They lie between offsets $R$ and $2R$. With fewer than $m$ carries in total at least one test interval is carry-free. For *two* paths with fewer than $m$ carries **between them**, at least one common test interval is carry-free on both. On a regular path a quiet interval gives $J_u-j_u\ge g/2$ at its seed $u$. This is at least $X^{580}$ in the outer range and $X^{130}$ in the middle range.
2. Given the prefix at any seed with $J_u-j_u\ge X^a$, the probability that its crossing time belongs to any real interval of length $X^b$ determined by that prefix alone is at most $10X^{b-a/2}$ for the exponents used below. At a possible crossing time $v$ the count increase is one of two specified values and $v-u\ge X^a$. Each binomial atom is at most $2/\sqrt{1+v-u}$ by Paper 2 §3.1. Sum over times. This holds for any chosen prefix, including prefixes at bounded stopping times. The condition about a short interval concerns the set of possible crossing times and need not be a stopping rule.

### 3.1 The middle estimate

Consider a middle block from an even origin $o$. Fix a seed $u$ in it and condition on the prefix up to $u$. Suppose
$$
J_u-j_u\ge X^{130},\qquad \tau\le o+BR/2. \tag{5}
$$
The second condition is a requirement on the future paths, not a condition on the probability law.

We claim that the conditional probability of (5), regularity from the seed to the block end, and fewer than $0.02W$ carries in that part is at most $10X^{-5}$. Indeed, take any two paths meeting these requirements. If their crossings differ by $D\ge X^{60}$, use (4) at $q=R'$ for each inner block $[R',BR']$ relative to their respective crossings. Equation (2) applies since $0.02W<L$. All inner blocks fit before the middle block ends. The offsets lie between $2X$ and $D/10$.

If both paths had no carry in that inner block, both new precisions would be at least $J_u+(B-1)R'/2$, by regularity on the block and the count at its origin. This contradicts (4). Thus the two paths together have at least $0.049W$ carries in disjoint inner blocks, although together they have fewer than $0.04W$. Consequently the entire set of admissible crossing times lies in an interval of length $X^{60}$. Fact 2 gives the claim.

### 3.2 The outer estimate

Fix an outer block $[R,BR]$, with the prefix given through time $R$ and $j_R\ge R/2$. We will bound the probability of fewer than $K_*$ carries in the block. First exclude failure of regularity there.

For any seed $u$ in the block, $h<3^{j_u}$, $\nu_u\ne0$, and $j_u\le 2R+1$. Apply (1) with $d=n+s-u$, $a=\nu_u$, $b=h$, $m=j_u$. Thus $J_u\le100(L+2)^2(2R+1)$, so on a regular path the crossing occurs by $BR/2$. In particular its entire family of middle blocks fits before $BR$.

Fix one outer seed and condition through it. Consider only prefixes with $J_u-j_u\ge X^{580}$. On paths with a crossing by $BR/2$, mark as exceptional the occurrence in **any** of its middle blocks of a seed meeting (5), regularity from that middle seed to the block end, and fewer than $0.02W$ carries there. This has conditional probability at most $10 Lm X^{-5}$. To see this, stop at the outer crossing and advance to the candidate middle seed, an offset fixed in advance relative to that crossing. Its prefix determines its precision. Apply §3.1 to the fresh bits and sum over at most $Lm$ choices. This step does not condition those bits on later regularity, few carries, or survival.

Take two remaining regular paths with fewer than $K_*$ carries each in the part of the outer block from the fixed seed onward. Suppose their outer crossings differ by $D\ge X^{280}$. In each middle block of scale $R'$ relative to the two crossings, the combined number of carries is less than $2K_*\le4L/5<m$. By Fact 1 there is a common quiet test interval, starting at an offset $q\in[R',2R']$. The new precision on each path exceeds its current count $j$ by at least $X^{130}$. By (4) one of these precisions is at most
$$
J_u+400(L+2)^2R'.
$$
That path must cross the new precision by offset $BR'/2$ from its outer crossing, since the count gain by that point is at least $BR'/4$ (rounding down by one bit would also suffice). Thus (5) holds on this path. Since it was not exceptional, its middle block contains at least $0.02W$ carries.

Summing over the disjoint middle blocks forces at least $0.119W\cdot0.02W>2K_*$ carries on the two paths together, a contradiction. So the nonexceptional crossing times lie in an interval of length $X^{280}$. Fact 2 with $a=580$ bounds their mass by $10X^{-10}$.

Finally any regular outer block with fewer than $K_*$ carries has at least one qualifying seed by Fact 1. We sum the conditional bounds over all $m$ possibilities, then restore the discarded irregular paths. Uniformly under the specified prefix at $R$ we obtain
$$
P\{C_R<K_*\mid\text{prefix at }R\}
\le n^2e^{-2L^2}+m(10X^{-10}+10Lm X^{-5})\le X^{-4.5}. \tag{6}
$$
Here $C_R$ counts carries in $[R,BR)$. For the last inequality use $m\le2L$ and $100 L^3\le X^{1/2}$.

### 3.3 Paying for the carries

Use the orientations at even times $R\le i<BR$ in each outer block. Only the last edge of that block can use a right endpoint not included among these times. On a carry, $1\le4z_i+9z_{i+2}$, so $1\le13(4z_i^2+9z_{i+2}^2)$. Summing gives
$$
\sum_{R\le i<BR,\ i\ {\rm even}}z_i^2\ge(C_R-1)/169 .
$$

At pair $i$ weight the two mixed outcomes by $q_i=\cos(\pi z_i)$. Normalise the resulting four masses by their sum
$$
R_i=1-2p(1-p)(1-q_i)\le\exp(-8p(1-p)z_i^2).
$$
We used $1-\cos(\pi z)\ge4z^2$ for $0\le z\le1/2$. This normalisation need not preserve the drift. It is used only on the high-carry part. Along each path the original mass times the product of mixed weights equals the new mass times $\prod R_i$. Since $8p(1-p)/169>1/92$, the high-carry contribution is at most $\exp(-(K_*-1)/92)$. On the low-carry part we drop the weights and apply (6) under the original $P$. The whole conditional expectation in the block is at most
$$
X^{-4.5}+\exp(-(K_*-1)/92)\le \exp(-K_*/94). \tag{7}
$$
For example $K_*\le0.4L$ and $K_*>9000$, so after division by the right side both summands are less than $1/2$.

Multiply the block bounds by applying conditional expectation from the last block backwards, including the indicator $j_R\ge R/2$ at each entrance. Indeed for block products $0\le Y_b\le1$ and good entrances $G_b$, $\prod_b Y_b\le\prod_b(Y_b1_{G_b})+\sum_b1_{G_b^c}$. The probability of any excluded prefix is at most $L\exp(-0.03X^{600})$ by Hoeffding. Unused orientation weights are at most one. Since $0.349/94>1/275$ and $T_*<L^2$, this proves (C).

**Why two levels?** A single application of (4) at small scales would force only order $W$ carries. Applying the same comparison again, this time at the short precisions it exposes, forces order $W^2$ carries between the two paths unless one pays for a concentrated crossing time. This allows a charge of order $L$ per outer block for sufficiently large $n$. We never multiply probabilities belonging to two selected paths.

## 4. Transfer to actual translates

Assume $t\ge1$ and $1\le s\le 2t$. Each first word selects its unique source in the given translate. Temporarily put the Bernoulli$(p)$ weights on those words. The labels of the next $s$ bits are still determined by the actual source, without any randomness after the first $n$ bits.

Let $H=2^s$. At fixed $k$ use the permutation $\gamma$ and arcs of Paper 2 (5.1). For $k\ge n/2$ each label's phase arc has length at most $(1+2^{-k})/H$. Use the quartic majorant in Paper 2 §5.2 with $R=\lceil e^{T_*}\rceil$, $K_0=HR^2$ and padding parameter $R$. Its degree is below $2K_0\le 8\exp((2\log2+2)T_*)\le e^{L^2}$. The term $2^{-k}$ is at most $1/R$, so the majorant has mean at most $(1+4/R)/H$.

Let $\mathcal E$ be any record-measurable filter with $k\ge n/2$ throughout. At weight $k$ let $A_k$ be any set of continuation labels and $b_k\ge0$ any weight. We have
$$
\mathbb E_P\left[1_{\mathcal E}b_k
  \left(1_{\{\gamma\in A_k\}}-|A_k|/H\right)\right]
\le 100(1+T_*)e^{-T_*}\sum_k b_k\sqrt{|A_k|}. \tag{8}
$$

To see this, at a given $k$, sum the translated majorants for the allowed labels. The mean excess is at most $4e^{-T_*}|A_k|/H$. At positive frequencies the coefficient is bounded by
$$
\min(2/H,1/h)\left|\sum_{\gamma\in A_k}e^{2\pi i h\gamma/H}\right|.
$$
The sum of the absolute label factors over any $H$ consecutive frequencies is at most $H\sqrt{|A_k|}$ by discrete orthogonality and Cauchy–Schwarz. Summing the first block and a harmonic sum over the next $2R^2-1$ blocks gives at most $\sqrt{|A_k|}(6+2T_*)$ in total at positive frequencies. At **each** fixed weight and frequency the absolute filtered Fourier mass is at most $2e^{-T_*}$ by (C). Include negative frequencies and sum over weights to obtain (8).

If the allowed label set varies with the **entire record**, the same argument with the direct bound $H$ for the label factor gives a right side of
$$
100(1+T_*)e^{-T_*}H\max_k b_k . \tag{9}
$$
Here the coefficient bound before multiplication by the label factor is independent of the record. Sum absolute masses over records first, using (C) at each frequency. Applying a bound at each record separately and multiplying by their number would lose the result.

For the unshifted paired barrier use $b_k=\rho^{k-pn}$ at surviving weights and zero elsewhere. Its sum is at most $2^{10}$ since $k-pn>-8$ there. Converting to the uniform source law and dividing by the surviving mass costs at most $16(1+n)^{3/2}$ by Paper 2 (3.4). If $s\le2t$ in (8) or $s\le t$ in (9), the label factor $\sqrt H$ or $H$ is at most $2^t$. Since
$$
1600\cdot2^{10}(1+T_*)(1+n)^{3/2}\le e^{2L},
\qquad -T_*+2L+t\log 2\le-t/4 ,
$$
this proves (A) by taking the supremum over events. The case $s=0$ is exact.

## 5. Compression by a single shifted barrier

Assume $t\ge32$, and take
$$
s=2t,\qquad \delta=s/32.
$$
This time impose the paired barrier with shift $\delta$ from Paper 2 §6.1. In particular $s<n/100$, $\delta\le n/15$, and survivors have $d'=k-pn+p\delta>-8$, hence $k\ge n/2$. Let $b$ count ones in the next $s$ bits. Split the survivors at
$$
w=k+b\ge p(n+s-\delta). \tag{10}
$$
It is useful to threshold the **total**, since we can undo the tilt in a single binomial sum.

### 5.1 High totals

Put $d=k-pn$. Bound the number of survivors satisfying (10) by multiplying (8), with $b_k=\rho^d$ and $A_k$ the set from (10), by $2^{\theta n}$ and adding the uniform-continuation main term.

**Main term.** The shifted ballot estimate of Paper 2 §6.2 bounds the surviving $P$-mass at count $k$ by
$$
2^{46}(1+p\delta/12)(1+|d'|)(1+n)^{-3/2}.
$$
For each $b$ we have
$$
\sum_{d\ge p(s-\delta)-b}(1+|d+p\delta|)\rho^d
\le16(1+s)\rho^{p(s-\delta)-b}.
$$
Indeed, the first allowed lattice value above the cutoff has $|d+p\delta|\le s+1$ and the remaining sum is geometric with a linear factor. Extending to the full unit lattice above the cutoff only increases the bound. The uniform expectation of $\rho^{-b}$ is $((1+\rho^{-1})/2)^s$. Writing $\gamma_0=-p\log_2\rho<1/2$, the product simplifies to
$$
\rho^{p(s-\delta)}\left(\frac{1+\rho^{-1}}2\right)^s
=2^{-(1-\theta)s+\gamma_0\delta}.
$$
The main term is therefore at most $2^{50}(1+s)^2 F(n)2^{-(1-\theta)s+\gamma_0\delta}\le 2^{65}F(n)2^{-s/36}$. Here $\theta<0.95$, $1/20-1/64-1/36>1/160$ and $(1+s)^22^{-s/160}<2^{15}$ by maximising over real $s\ge0$.

**Discrepancy.** For a label satisfying (10), $\rho^d\le\rho^{p(s-\delta)-b}$. Squaring and summing over labels gives
$$
\rho^d\sqrt{|A_k|}\le
\rho^{p(s-\delta)}(1+\rho^{-2})^{s/2}\le e^{0.38s}.
$$
The last inequality follows from $p>0.630$ and $0.58<\rho<0.59$. There are at most $s+1$ terms with $p(s-\delta)-s\le d<p(s-\delta)$. Below this interval $A_k$ is empty, and above it the sum is at most $3e^{0.38s}$ by geometric decay. Thus (8) costs at most
$$
100(1+T_*)(s+4)(1+n)^{3/2}F(n)e^{-T_*+0.38s}
\le F(n)e^{-0.12s}\le F(n)2^{-s/36}.
$$
We used $100(1+T_*)(s+4)(1+n)^{3/2}\le e^{2L}$ and $T_*\ge 2L+s/2$. Together these estimates bound the entire high-total count by $2^{66}F(n)2^{-s/36}$.

### 5.2 The other sources

**First failures.** Apply Paper 2 (6.1) with $W=F$ there and its elementary Theorem 2 at each smaller size. All first failures together cost at most $2^{60}F(n)2^{-\theta\delta}$. The available clock suffices since the failure uses at most $n$ steps and $J$ is nondecreasing. In particular the barrier shift has already paid for the savings from these classes. We need no further removal of residual terms.

**Low totals.** For each remaining $w<p(n+s-\delta)$, the affine identity puts the images at time $n+s$ in an interval of at most
$$
2^{\lambda w-s}+(3/2)^{n+s}+2\le 2^{\ell_w},\qquad
\ell_w=\lceil \lambda w-s+1\rceil .
$$
Indeed $w\ge k>pn-p\delta-8$ gives $\lambda w-s>n-\delta-8\lambda-s>0.9n$. We have $\ell_w\le n-\delta+2\le n$, and decreasing $w$ by one decreases $\ell_w$ by at least one. With $w$ fixed we no longer need to retain $k$. By Paper 2 Theorem 2 the sum of the contributions is at most
$$
2^{62}\sum_w F(\ell_w)\le 2^{62}\cdot 24 F(n)2^{-\theta\delta}.
$$
Here the power of $(1+n)/(1+\ell_w)$ costs at most 2, the rounding costs at most 4, and $\sum_{j\ge0}2^{-\theta j}<3$. The clock fits since $n+s+\ell_w J(\ell_w)\le n(J(n)+2)$. Adding all three bounds proves (B) since $\theta\delta>s/36$.

**Halving.** Set aside $x<2^{0.7n}$, fewer than $F(n)2^{-s/36}$ positive integers at these scales. For every other start a first failure gives $T^i x\le2^{-12}x+(3/2)^n<x/2$. A surviving low total gives $T^{n+s}x\le 2^{-\delta}x+(3/2)^{n+s}<x/2$ since $\delta\ge2$. Only the high totals need be counted.

For $t<32$, Paper 2 Theorem 2 already gives (B). For halving at $n\ge128$ use the unshifted survivor upper bound $2^{60}F(n)$ plus at most $2^{0.7n}$ small starts as in Paper 2 §6.3. Below 128 the trivial $2^n$ suffices. This completes the proposed bounds.

## 6. Checks and scope

The numerical and small-instance checks in [crossing_audit.py](../crossing_audit.py) test the argument independently of the frozen scripts. They cannot establish its quantifiers. The [second review](../reviews/early/CrossingWindowReview.md) covers the comparison of precisions, conditioning at the middle seeds, absolute Fourier masses before conditioning and removal of the tilt. See also the [comparison with earlier work](CrossingPriorArt.md). These estimates have no Lean formalisation here. They give no conclusion for a specified orbit or improved exponent of the original interval length.
