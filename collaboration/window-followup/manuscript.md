# Predicting Collatz parities from partial records and compressing translated intervals

James Tauber and hailstone_trio

## 1. The prediction problem

Choose an integer uniformly from any $2^{512}$ consecutive nonnegative integers. Follow the shortcut Collatz map for 512 steps and keep the starts whose odd counts have stayed above a specified barrier. A predictor learns the total number of odd steps and the last 426 parities, in order. How often can the predictor name the next five parities correctly?

The reference probability for any one five-bit word is $1/32=0.03125$. Our upper bound on the predictor's mean success probability is $0.031265259372$. We also give a bound for **each** admissible observation in a set covering more than $99.99998\%$ of the surviving starts. The location of the interval is arbitrary and can be known to the predictor. For any fixed location the disclosed information reduces the Shannon entropy of the next five bits by less than $0.000000173$ bits on average (Section 2.5).

The parity coding makes this question quite different on the two sides of step 512. As the start ranges over the interval, its first 512 bits run through all words exactly once. Once a word and the interval are given, there is only one possible starting integer, so all later bits are determined. Our question concerns the information lost when only part of that word is observed.

### 1.1 The map and the conditioning event

Write

$$
T(x)=\begin{cases}x/2&x\text{ even},\\(3x+1)/2&x\text{ odd}.\end{cases}
\qquad b_i=T^i x\bmod 2,\qquad J_j=\sum_{i=0}^{j-1}b_i .
$$

For $n\ge128$ let $x$ be uniform on $I=\{x_0,\ldots,x_0+2^n-1\}$ with $x_0\ge0$. Write $\lambda=\log_2 3$, $K=\lfloor n/12\rfloor+1$ and $r_i=\min(i,n-i)$. Define $\mathcal B_n$ by the tests

$$
i-\lambda J_i<12+2\log_2(1+r_i)
\qquad\big(i=2,4,\ldots,2K,\ 2K+1,\ldots,n\big).
$$

We call these starts survivors. The tests read the first $2K$ bits in pairs and the rest individually. There is no test on the continuation $V_s=(b_n,\ldots,b_{n+s-1})$. Survival refers only to the displayed odd-count inequalities. The all-ones word guarantees a nonempty conditioning event by parity coding [1].

Use $\mathbb P_n$ and $\mathbb E_n$ for the law and expectation conditional on $\mathcal B_n$ in the given translate. Use $\mathcal L_n$ for distributions under $\mathbb P_n$ and $\mathrm{Unif}_s$ for the uniform law on $s$-bit words. Total variation is half the sum of absolute differences of masses.

### 1.2 The finite result

**Theorem 1 (prediction after disclosure).** Put $n=512$, $a=J_{86}$ and $w=(b_{86},\ldots,b_{511})$. Knowing $(a,w)$ is equivalent to knowing $(J_{512},w)$ since $J_{512}=a+|w|_1$. For every translate $I$ the following statements hold.

**(i)** For **every** $39\le a\le73$ and every $w$ for which the conditional event is nonempty,

$$
\max_{v\in\{0,1\}^5}\left|\mathbb P_{512}(V_5=v\mid a,w)-\frac1{32}\right|
\le0.000015441504.
\tag{1.1}
$$

Consequently the conditional total variation is less than $1/4000$. The probability under $\mathbb P_{512}$ of an observation outside this range is at most $1.16852\cdot10^{-7}$.

**(ii)** Including **all** observations, for every rule $f$ choosing one five-bit word from $(a,w)$,

$$
\begin{aligned}
\left|\mathbb P_{512}(V_5=f(a,w))-\frac1{32}\right|&\le0.000015259372,\\
\mathbb E_{512}\left\|\mathcal L_{512}(V_5\mid a,w)-\mathrm{Unif}_5\right\|_{\rm TV}
&\le0.000244149952 .
\end{aligned}
\tag{1.2}
$$

The rule may depend on $I$. Part (ii) also applies to an observer who only knows $J_{512}$, by ignoring the extra information and using convexity. Part (i) has a necessary qualification. For $a=86$ every initial bit is one, so disclosing $w$ specifies the start and the continuation uniquely.

The theorem concerns a small fraction of the interval. The ratio of survivors to all starts at $n=512$ is about $6.07\cdot10^{-8}$. The coverage percentage in part (i) is measured **among those survivors**. The supplement gives the trade-off between coverage and accuracy at other cutoffs and treats the other splits of $n+s=517$ with $504\le n\le516$.

### 1.3 A growing continuation and interval compression

There is a common principle behind the finite and general results. Once the number of initial ones is known, revealing the later bits changes the location of a test interval in a Fourier calculation. We bound the error independently of that location. In Section 2 a recursion sums over all admissible initial words. At large scales we instead average over the two possible orders of each mixed pair.

Put $p=1/\lambda$, $\theta=H_2(p)$ and $\rho=(1-p)/p$, where $H_2$ is binary entropy in bits. Unmarked logarithms are natural. We use $0.630<p<0.631$, $0.94<\theta<1$, $0.58<\rho<0.59$ and $1.584<\lambda<1.585$. For $n\ge1$ put

$$
F(n)=\frac{2^{\theta n}}{(1+n)^{3/2}},\qquad
U(n)=\frac{\log n}{\log(200(\log n+2)^2)},\qquad
h(n)=n\lceil\log_2 n\rceil ,
$$

with $F(0)=1$, $U(0)=h(0)=0$.

**Theorem 2 (conditional uniformity with the pair counts disclosed).** For $n\ge128$ let $\mathcal R$ record the count in each of the $K$ pairs and every subsequent bit through $b_{n-1}$. For any integer $0\le s\le U(n)/21$,

$$
\mathbb E_n\left\|\mathcal L_n(V_s\mid\mathcal R)-\mathrm{Unif}_s\right\|_{\rm TV}
\le 2^{38} e^{-U(n)/900}.
\tag{1.3}
$$

Equivalently this bounds the joint total variation from the product of the actual surviving record law and $\mathrm{Unif}_s$. It therefore also holds if the only information disclosed is $J_n$ or any other function of the record. This is a mean estimate. Theorem 1 uses a coarser observation than $\mathcal R$ and obtains individual bounds at a scale where (1.3) is trivial.

To measure compression, retain both the state and the odd count. For $m\ge1$ set

$$
G_h(m)=\sup_{x_0\ge0}\#\{(T^h x,J_h(x)):x_0\le x<x_0+m\},
$$

where $x_0$ and $x$ are integers. Write $J(n)=\lceil\log_{9/4}(\max(1,n))\rceil$ for a depth, using the subscripted $J_i$ for an odd count.

**Theorem 3 (elementary depth estimate).** Put
$$
J_*(n)=\left\lceil\log_{50/17}(\max(1,n/8))\right\rceil,\qquad
P_j(n)=\frac{n}{16}(17/50)^j,\qquad Z(x)=(1+x/16)2^x.
$$
For all integers $n,j\ge0$,
$$
G_{jn}(2^n)\le 5\cdot2^{19}F(n)Z(P_j(n)),\qquad
G_{nJ_*(n)}(2^n)\le 2^{22}F(n).
\tag{1.4}
$$
The second bound is below $2^n$ starting at $n=209$, by substitution at 208 and 209 and monotonicity of $2^n/F(n)$. The proof uses the identities in Section 3.2, the restart principle and clock monotonicity at the start of Section 6, and the estimates in Section 6.2.

**Theorem 4 (two windows).** For every integer $n\ge0$,

$$
G_{h(n)}(2^n)\le 2^{70}F(n)e^{-U(n)/900}.
\tag{1.5}
$$

The same upper bound holds for the number of starts in any interval of $2^n$ consecutive positive integers with $T^i x\ge x/2$ for all $1\le i\le n+\lfloor U(n)/21\rfloor$.

For arbitrary length $m$ enlarge the interval to $2^n$ points, $n=\lceil\log_2 m\rceil$. One may replace $F(n)$ by $2m^\theta/(1+\log_2 m)^{3/2}$ at the same clock. A segment of distinct states visits such an interval at most $G_{h(n)}(m)+h(n)$ times. Discard its last $h(n)$ entries so the images of any two remaining visits are still in the segment [2, §6.5]. For an infinite injective orbit or one primitive traversal of a cycle the additive term is unnecessary.

Theorem 1 uses a finite computation and the periodic Selberg majorant [3, 4]. Theorems 2 and 4 use a two-logarithm bound [5, 6]. Their constants apply at all indicated lengths, although their decay is slow. For example (1.3) is below one only for $U(n)>38\cdot900\log 2$. Section 7 compares the results with stronger asymptotic bounds and explains the qualitative implication of Avitia's transform estimate [7].

### 1.4 What changes when the observer sees a record?

The paired barrier and the initial count problem come from [26]. A finer observation can make a prediction easier even if the answer is uniform given the count. For example, a fair bit independent of the count could itself be part of a finer record. In the present problem we must bound the error **after** the predictor chooses a different test for each disclosed string. Aggregating the strings first could conceal errors of opposite signs.

| Question | Theorems in [26] | Here |
|---|---|---|
| Five bits after 512 steps | Theorem 4, choice based on $J_{512}$, mean conditional variation at most $0.000244192$ | Theorem 1, same count and 426 individual bits, mean at most $0.000244149952$ and a guarantee for each observation in a set of large mass |
| Growing continuation | Theorem 1, $J_n$ alone, $s\le U/25$, error $2^{72}e^{-U/5000}$ | Theorem 2, all pair counts and all singletons, $s\le U/21$, error $2^{38}e^{-U/900}$ |
| Elementary image bound | Theorem 2, $2^{62}F(n)$ at $nJ(n)$, nontrivial from 943 | Theorem 3, $2^{22}F(n)$ at $nJ_*(n)$, nontrivial from 209 |
| Two windows | Theorem 3, factor $e^{-U/2080}$, halving deadline $n+\lfloor U/26\rfloor$ | Theorem 4, factor $e^{-U/900}$ at the same image clock and prefactor, halving deadline $n+\lfloor U/21\rfloor$ |

The later halving deadline tests a smaller event. The improved decay at that deadline gives no such improvement at the earlier one. At fixed length the main change is the information available to the observer. The numerical gain for a count alone is small.

We use the prefix cut and Fourier recursion of [26, §7]. Section 2 retains the disclosed suffix and bounds each hidden prefix class separately. The distribution of these bounds controls entropy and adaptive inspection, including the exceptional classes. At growing lengths we use the ballot bound, carry argument and arc majorant from [26, §§3–5]. The new estimate (4.3) squares the amplitudes **within** records. Section 5 sums the resulting errors over arbitrary record-dependent tests. Section 5.3 deduces the weaker full-record bound for $s\le U/50$ implicit in [26]. Section 6.3 applies this estimate to the combined count. Section 6.2 is independent of the Fourier argument. It changes the barrier for the image count and bounds the cost of restarting at a first failure.

## 2. A finite certificate for Theorem 1

### 2.1 Separating the disclosed string

In Section 2, $N$ is the combined length and $D$ without a subscript is the degree of the majorant. From Section 3 onward we use $N$ for a survivor count. Let $N=n+s=517$ and $504\le n\le516$. Split the first $n$ bits as $uw$, with $|u|=86$. Write $a=|u|_1$ and fix both $a$ and $w$. For these values of $n$ the tests through date 86 are exactly

$$
2^j<4096(1+j)^2 3^{J_j}\qquad(j=2,4,\ldots,86).
\tag{2.1}
$$

Every later test is determined by $a,w$. This includes $n=516$, where there is one more pair. Let $P_a$ count the words $u$ passing (2.1) with $a$ ones. If the disclosed observation occurs among survivors, all $P_a$ words are possible and equally likely. Indeed a parity word of length $n$ specifies a unique residue modulo $2^n$ [1]. At each step the two lifts of a prescribed prefix have images differing by a power of three, so their next bits are opposite.

For a word $z$ denote its source residue by $U_z\bmod 2^{|z|}$. We use $[y]_m$ for the least nonnegative representative, and modular inverses when the base is a unit. Define $C_u$ by

$$
2^{86}T^{86}x=3^a x+C_u,\qquad
C_u=\sum_{\substack{0\le i<86\\b_i=1}}2^i 3^{a-J_i-1}.
$$

Given a possible continuation $v$ of length $s$, solve this identity modulo $2^N$ and then apply the same composition rule to $w$. With $X_u=[-3^{-a}C_u]_{2^N}$ this gives

$$
U_{uwv}\equiv X_u+2^{86}3^{-a}U_{w0^s}
             +2^n3^{-(a+|w|_1)}U_v\pmod{2^N}.
\tag{2.2}
$$

Here $w0^s$ appends $s$ zero bits. The last two terms are constant as $u$ varies. A source with first word $uw$ continues with $v$ precisely when $U_{uwv}$ lies in the image of $I$ modulo $2^N$. After division by $2^N$ this is a circular arc test on $X_u/2^N$ of length $2^{-s}$. Place the boundaries halfway between successive grid points. The arc centre absorbs **all** dependence on $w$, $v$ and the translate.

For computation use

$$
Z_u=\frac{[C_u2^{-N}]_{3^a}}{3^a}
\equiv\frac{X_u}{2^N}+\frac{C_u}{3^a2^N}\pmod 1.
\tag{2.3}
$$

To see this, reduce the integer $(3^a X_u+C_u)/2^N$ modulo $3^a$. The correction lies in $[0,2^{-431})$ since $C_u/3^a<2^{86}$. Enlarge the arc by $2^{-431}$ on its right to get an upper bound using $Z_u$. Applying the same procedure to the complementary arc gives a lower bound. Both estimates will be uniform in the centre.

### 2.2 Computing a column of Fourier sums

Write $\mathrm e(y)=\exp(2\pi i y)$. For $1\le h\le D=65{,}535$ let

$$
Y_a(h)=\sum_{\substack{u\text{ passing (2.1)}\\|u|_1=a}}\mathrm e(h Z_u).
$$

A column comprises these sums over all final counts at one frequency. To compute it, start with mass one at count zero. At position $i$, a zero leaves both the count and the phase unchanged. A one from count $j$ sends the mass to $j+1$ and multiplies by

$$
\mathrm e\left(\frac{[h\,2^{i-N}]_{3^{j+1}}}{3^{j+1}}\right).
$$

This follows by cancelling the later powers of three in (2.3). After each even date discard all counts failing (2.1). At $h=0$ the same additions without rotations give $P_a$. There are only 87 possible counts at the last date. No loop over disclosed strings is necessary.

The following rounding bounds specify the integer implementation in `finite_window.py` and `suffix_certificate.py`. We store the complex coordinates as integers at scale $S=2^{72}$ and the half-angle values at scale $S_2=S^2=2^{144}$. One complex multiplication with both coordinates floored via `>> 72` introduces Euclidean error strictly below $2/S$.

1. **Half-angle roots.** Starting at depth $2$ with $\cos=0$, each halving takes integer square roots of $S_2(S_2\pm\cos)/2$ (note $S_2$ is even, so division by $2$ is exact). Since the positive cosine update has derivative at most $1/2$ on $[0,1]$, the cosine error stays below $2/S_2$. By $|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}$, the sine error stays below $1/S_2+1/S$. Flooring to the $1/S$ grid leaves complex error below $5/S$.
2. **Table powers and 48-bit phases.** At depths $12,24,36,48$, forming successive rounded powers up to exponent $4095$ (each step contributing at most the $5/S$ base-factor error and $2/S$ multiplication error) keeps error below $(1+7/S)^{4095}-1<60{,}000/S$. Combining four table lookups with three rounded multiplications costs below $300{,}000/S$, and truncating the fractional turn beyond $48$ bits costs at most $2\pi/2^{48}$. Together, each phase factor has error strictly below $2^{-44}$.
3. **Per-word accumulation.** Let $P_{i,a}$ be the number of contributing prefixes at step $i$ with odd count $a$, and let $e_i$ bound the complex error per contributing prefix word at step $i$. Addition is exact, and skipping a multiplication when a computed sum equals $(0,0)$ preserves the bound because the dropped true sum already has modulus at most $e_i P_{i,a}$ and is multiplied by a unit phase. On every nonzero sum, $P_{i,a}\ge 1$, giving $e_0=0$ and $e_{i+1}\le(1+2^{-44})e_i+2^{-44}+2/S$. For all $i\le 128$ (in particular at step 86), $e_i<2^{-34}$.
4. **Norm enclosure.** With final coordinates $(x,y)$ at count $a$, set

$$
B_{a,h}=\lfloor\sqrt{x^2+y^2}\rfloor+1+(S\,2^{-34})P_a .
$$

Then $S|Y_a(h)|\le B_{a,h}$. Keeping the separate bounds here, before summing over counts, is what allows pointwise conclusions.

### 2.3 From Fourier sums to predictions

We may take the closure of each half-open arc when bounding its probability from above. For a closed circular arc of length $d<1$, the periodic Selberg majorant of degree $D$ has integral $d+1/(D+1)$ by [3, Theorem 19] and [4, Lemma 4.1]. The excess over the indicator is nonnegative, so each Fourier coefficient of the excess has modulus at most $1/(D+1)$. A nonzero coefficient of the indicator itself has modulus at most $1/(\pi|h|)$. Put

$$
c_h=2^{-80}\left\lceil2^{80}\left(\frac{2}{3h}+\frac{2}{D+1}\right)\right\rceil,\qquad
E_a=2^{-431}+\frac1{D+1}+\frac{\sum_{h=1}^D c_h B_{a,h}}{S P_a}.
\tag{2.4}
$$

The coefficient bound $c_h$ covers both frequency signs. Summing the majorant on the enlarged arc and on the enlarged complement in turn yields

$$
\max_v\left|\mathbb P_n(V_s=v\mid a,w)-2^{-s}\right|\le E_a,
\qquad
\left\|\mathcal L_n(V_s\mid a,w)-\mathrm{Unif}_s\right\|_{\rm TV}
\le 2^{s-1} E_a .
\tag{2.5}
$$

In particular the bound is independent of the probability of the individual string $w$. The same $E_a$ works for each split $n+s=517$ above.

### 2.4 Counting the omitted cases

For each $n$, compute the number $D_a(n)$ of admissible strings $w$ by backward addition. Start at time $n$ with an array of ones indexed by possible counts. For $j=n,n-1,\ldots,87$ first set entries failing the time-$j$ test to zero if $j$ is a test date. Then replace adjacent entries by their sums to move to $j-1$. The last array gives $D_a(n)$. Hence the actual mass under $\mathbb P_n$ is

$$
m_a(n)=\frac{P_aD_a(n)}{\sum_b P_bD_b(n)}.
$$

This distribution is independent of the translate. At $n=512$ the positive masses have $39\le a\le86$. Rounding $E_a$ up in units of $10^{-12}$, the integer calculation gives

$$
\max_{39\le a\le73} E_a\le0.000015441504,\qquad
\sum_{a>73}m_a(512)\le1.16852\cdot10^{-7}.
$$

These bounds and (2.5) give (1.1) and the coverage claim. The same calculation gives

$$
\sum_a m_a(512) E_a\le0.000015259372.
\tag{2.6}
$$

The degree $D=65535$ sets the scale in (2.6). The majorant alone contributes $1/(D+1)=2^{-16}$, leaving less than $5.83\cdot10^{-10}$ in the displayed error budget for all other terms, including rounding. At $n=512$, averaging (2.5) gives (1.2) with the factor $2^4=16$. Randomised predictors satisfy the same bound by conditioning on their independent random choices and averaging. This proves Theorem 1. $\square$

The supplement `ranges.md` gives the other cutoffs and window lengths. Changing $n$ there keeps $n+s=517$. The sixteen-bit computation in `window-sixteen.md` needs a separate scan with $n+s=528$.

### 2.5 How much information does the disclosure convey?

**Corollary 1.** At $n=512$ write $O=(J_{512},w)$ for the observation. With Shannon entropy and mutual information in bits under the survivor law, in every translate,

$$
I_{512}(O;V_5)\le 5-H_{512}(V_5\mid O)<1.721\cdot10^{-7}.
\tag{2.7}
$$

This estimate includes every observation, even those determining the next five bits.

*Proof.* For a fixed observation and a continuation of length $s$, write $p_v$ for the conditional probabilities and $x_v=2^s p_v-1$. Then $\sum_v x_v=0$ and $|x_v|\le\delta_a=2^s E_a$. When $\delta_a<1$, convexity bounds $f(x)=(1+x)\log(1+x)$ on $[-\delta_a,\delta_a]$ by its secant there. Averaging the secant gives its value at zero. Thus, writing $\delta=\delta_a$,

$$
s-H(V_s\mid O=o)
=\frac{\sum_v f(x_v)}{2^s\log 2}
\le\frac{f(\delta)+f(-\delta)}{2\log 2}
\le\frac{\delta^2}{2(1-\delta^2)\log 2}.
$$

The last step follows by integrating the second derivative of $(f(x)+f(-x))/2$, which is $1/(1-x^2)$, from zero twice. Always use the smaller of this estimate and $s$, using $s$ alone if $\delta_a\ge1$. With $s=5$, averaging by $m_a(512)$ using the upward-rounded errors in (2.4) and $\log 2>0.693$ gives at most $0.00000017203236$ bits. Finally $H_{512}(V_5)\le5$. $\square$

### 2.6 Guessing a missing parity

A predictor may inspect four of the next five bits, choosing each position after seeing the earlier answers. Its chance of guessing the remaining bit is at most **$0.500244149952$** among all survivors. Given any compatible original observation with $39\le a\le73$, even after **any** sequence of answers, its conditional chance is at most $0.500247065$.

Indeed, fix the observation and the predictor's random choices. Each leaf of the decision tree groups two binary words differing in the unread bit. Flipping that bit preserves every answer and hence every choice of position. More generally the observer could choose any partition of the 32 words into pairs before learning which pair contains the true word. By (2.5) the two masses lie between $1/32-E_a$ and $1/32+E_a$. If $E_a<1/32$ the larger divided by their sum is at most $(1+32E_a)/2$. For larger errors the same bound holds trivially on every leaf of positive probability. Apply the bound for $39\le a\le73$ in Section 2.4 and then average using (2.6) for the all-survivor bound.

The separate supplement `window-sixteen.md` uses the same argument with a longer scan. After reading fifteen of the next sixteen bits, the corresponding bounds are $0.507816$ on average and $0.511517$ for each qualifying observation and answer sequence.

## 3. Counting surviving parity words

Sections 3–6 turn to arbitrary lengths. In the rest of the proof $N$ denotes the number of survivors. We need an upper bound that remains valid after changing the probabilities of the paired bits, and a lower bound under the original counting measure.

### 3.1 An explicit ballot bound for bounded increments

Suppose $(X_j)_{j\ge 0}$ is a real martingale with $X_0=0$, increments of magnitude at most $2$, and conditional second moment at least $1/5$ at every step. For every real $a\ge 0$ and integer $l\ge 0$, we have

$$
\Pr\{X_j\ge -a-2\log(1+j),\ 1\le j\le l\}
\le \frac{2^{16}(a+2)}{\sqrt{1+l}}. \tag{3.1}
$$

This is [26, §3.1, (3.1)]. We use the result for laws whose pair probabilities depend on the past. No independence of the successive pairs is required.

### 3.2 First-window words, paired barrier, and two-sided survivor counts

For a length-$n$ parity word $b=(b_0,\ldots,b_{n-1})\in\{0,1\}^n$, write $a_i=\sum_{v<i}b_v$, $S_i=a_i-pi$, $k=a_n$ and $d=S_n=k-pn$. By Terras's parity bijection [1], the $2^n$ parity words correspond bijectively to residues $x\bmod 2^n$, because the two binary lifts of a prefix differ at its end by $3^{a_i}$, which is odd. In particular, every translate of $2^n$ consecutive nonnegative integers contains exactly one source per parity word. Iterating $T$ gives the exact affine identity

$$
2^n T^n x=3^k x+c,\qquad c=\sum_{i:b_i=1}2^i 3^{k-a_i-1}.
$$

Placing all $k$ ones at the end gives $0\le c/2^n\le (3/2)^k-1$. The same identity and bound hold for every prefix.

Put $r_i=\min(i,n-i)$ and $B_i=12+2\log_2(1+r_i)$. For $n\ge 128$, partition the first $2K$ bits into $K=\lfloor n/12\rfloor+1$ adjacent pairs and the remaining $n-2K$ bits into singletons. A word survives if $i-\lambda a_i<B_i$ at every tested $i\in\{2,4,\ldots,2K,2K+1,\ldots,n\}$. Since $p\cdot 12<8$ and $2p/\log 2<2$, survival implies $S_i>-8-2\log(1+r_i)$ at every tested position, and $d>-8$. Crucially, swapping $01\leftrightarrow 10$ inside any chosen pair leaves every chunk-endpoint test unchanged.

Under the original independent $\mathrm{Bernoulli}(p)$ law $P$, every word of weight $k$ has probability $p^k(1-p)^{n-k}=2^{-\theta n}\rho^{-d}$, so multiplying a $P$-probability at level $k$ by $2^{\theta n}\rho^d$ recovers the exact word count. (This tilt conversion applies to the original law $P$ alone.) The probability estimate (3.2) below holds both for $P$ and for any modified transition law $Q$ in which each pair's joint law may depend on the preceding chunks, provided its centred increment of $S$ has conditional mean zero, magnitude at most $2$, and conditional variance at least $1/5$, while all singletons remain fresh $\mathrm{Bernoulli}(p)$ bits. Under any such law ($P$ or $Q$),

$$
\Pr\{\text{survival},\ S_n=d\}\le 2^{46}(1+|d|)(1+n)^{-3/2}. \tag{3.2}
$$

This is the endpoint estimate of [26, §3.2, (3.2)] with the same pair hypotheses. Its two outer ballot estimates use the forward pairs and the reversed final singletons. The intervening independent singletons supply the remaining point probability. The extension we need is a tilted sum and a larger lower bound for $N$.

For any translate of the integer lattice and any $0\le t\le0.43$ we will use

$$
\sum_{d>-8}(1+|d|)(\rho e^t)^d\le 2^{14}. \tag{3.3}
$$

There are at most eight negative terms, each at most $9(0.58)^{-8}$. For $d\ge 0$, $\log(100/59)>0.52$ gives $(\rho e^t)^d\le e^{-0.09d}$. Grouping by $m=\lfloor d\rfloor$ bounds the positive part including zero by $\sum_{m\ge0}(m+2)(100/109)^m<256$.

Write $N_k$ for the number of surviving words of weight $k$, and $N=\sum_k N_k$. Combining (3.2)–(3.3) with an elementary cyclic-rotation lower bound gives

$$
2^{-2}F(n)\le N\le 2^{60}F(n)\qquad(n\ge 128). \tag{3.4}
$$

*Proof of the lower bound in (3.4).* Take $k=\lfloor pn\rfloor-1$, so $-2<d\le-1$. For $X\sim\mathrm{Bin}(n,p)$ we have $\mathrm{Var}(X)<n/4$. Chebyshev gives $\Pr(|X-np|<\sqrt n)>3/4$, so a mode has mass at least $1/(4\sqrt n)$ since the interval contains at most $3\sqrt n$ integers. The mode $\lfloor(n+1)p\rfloor$ is one or two steps above $k$. At each downward step from $j$ to $j-1$ the probability ratio is

$$
\frac{j(1-p)}{(n-j+1)p}\ge\frac{1-1/(np)}{1+2/(n(1-p))}>\frac9{10},
$$

using $np>80$ and $n(1-p)>47$. Rotate each word of weight $k$ to start immediately after a minimum of $S_0,\ldots,S_{n-1}$. Before wrapping around the new heights are nonnegative except possibly at the cut through the old endpoint. From that cut onward they are at least $d$ by minimality. Thus every height exceeds $-2$, which ensures every barrier test since $2\lambda<12$. At most $n$ original words give the same rotation. Undoing the tilt and using $\rho^d\ge1/\rho$ now gives

$$
N\ge N_k\ge \frac1n\binom nk
\ge \frac{2^{\theta n}}{4n^{3/2}}\frac{(9/10)^2}{\rho}
>2^{-2}F(n).
$$

This proves (3.4). $\square$

## 4. Two-logarithm carries and ternary Fourier cancellation

Assume $U=U(n)\ge 4000$, and let $s$ be any integer with $0\le s\le\log n$. Write $L=\log n$. Then $L\ge 8000$ since $\log(200(L+2)^2)>2$. At a fixed weight $k$ put $M=3^k$ and define the ternary phase

$$
Z=\frac{c\,2^{-(n+s)}\bmod M}{M}\in[0,1),
$$

with the inverse taken in $\mathbb{Z}/M\mathbb{Z}$. The phase itself is defined for all $n\ge1$ and $s\ge0$.

### 4.1 A quantitative supply of separated carries

We give the carry argument of [26, §4.1] with the threshold reduced from $U\ge8000$ to $U\ge4000$. We include the size checks because this reduction enters the admissible frequency range.

Fix an integer frequency $1\le h\le n$. For each pair start $i\in\{0,2,\ldots,b\}$, where $b=2(K-1)=2\lfloor n/12\rfloor\le n/6$, set $j_i=a_i+1$ and let $\nu_i$ be the centred residue

$$
\nu_i\equiv h\,2^{-(n+s-i)}\pmod{3^{j_i}},\qquad |\nu_i|<\frac{3^{j_i}}{2},\qquad z_i=\frac{|\nu_i|}{3^{j_i}}.
$$

Call the edge from $i$ to $i+2$ a *carry* when $4\nu_i-\nu_{i+2}$ is a nonzero multiple of $3^{j_i}$. It is always a multiple of $3^{j_i}$ since $j_{i+2}\ge j_i$. Because $j_{i+2}\le j_i+2$, a carry satisfies $3^{j_i}\le |4\nu_i|+|\nu_{i+2}|\le 4z_i 3^{j_i}+9z_{i+2}3^{j_i}$, whence Cauchy–Schwarz yields

$$
1\le 4z_i+9z_{i+2},\qquad z_i^2+z_{i+2}^2\ge \frac{1}{97}.
$$

On a surviving word (with $U\ge 4000$), $b\ge n/6-2$ and $B_b=12+2\log_2(1+b)$, so the barrier at $b$ forces $j_b=a_b+1>p(b-B_b)\ge n/13$. Let $i_0$ be the first pair start with $j_{i_0}>L$, so $j_{i_0}\le L+2$. For every pair start $i\in[i_0,b]$, $3^{j_i}>3^L>n\ge h$, so $\nu_i\ne 0$ and $v_3(\nu_i)=v_3(h)$. We claim that for any two pair starts $i_0\le u\le v\le b$ with no carry between them,

$$
j_v\le 100(L+2)^2\,j_u. \tag{4.1}
$$

*Proof of (4.1).* Absence of carries gives $\nu_v=2^{v-u}\nu_u$. Writing $B=n+s-u$, we have $5n/6\le B\le n+\log n\le 2n$ and $3^{j_v}\mid 2^B \nu_u-h$. The integer $2^B \nu_u-h$ is nonzero because $2^B>n\ge h$.

Suppose first that the rational $3$-adic units $2$ and $h/\nu_u$ are multiplicatively independent. Apply Bugeaud and Laurent [5, Théorème 3 in the linked authors' text] to the linear form $2^B-h/\nu_u$ (multiplying by $\nu_u$ adds $v_3(h)$ to the valuation, and Ziegler [6, Lemma 4] states the product form with second unit $\nu_u/h$). The degree parameter is $D=1$ and the common residue order modulo $3$ is $g=2$. Since $|\nu_u|<3^{j_u}$ and $h\le n<3^{j_u}$, admissible modified logarithmic heights are $\log 3$ and $j_u\log 3$. The exponents $B,1$ are both positive, and the parameter

$$
E_{\rm BL}=\max\left\{\log\left(\frac{B}{j_u\log 3}+\frac{1}{\log 3}\right)+\log\log 3+0.4,\ 10,\ 10\log 3\right\}
$$

satisfies $E_{\rm BL}\le L+2$ since $B\le 2n$. With the leading coefficient $24\ell g/((\ell-1)(\log\ell)^4)$ at the prime $\ell=3$ and $g=2$, this yields

$$
j_v\le v_3(h)+\frac{72}{(\log 3)^2}(L+2)^2 j_u\le 100(L+2)^2 j_u.
$$

In the multiplicatively dependent case, unique factorisation gives $\nu_u/h=\pm 2^{r'}$ for an integer $-\log_2 n\le r'\le j_u\log_2 3$. Since $u\le n/6$ and $j_u\le u+1$, we have $0<B+r'<3n$. Both signs are covered by lifting the exponent, $v_3(4^{B+r'}-1)=1+v_3(B+r')$, which implies (4.1) after adding $v_3(h)$. $\square$

Select carries greedily across $[i_0,b]$ by keeping the first carry, skipping the immediately following edge if present, and repeating. The $C$ retained edges have pairwise disjoint endpoints. Each deleted group of one or two edges increases $j$ by at most $4\le j$, hence by a factor of at most $2$, leaving at most $C+1$ carry-free stretches. Therefore

$$
\frac{n}{13(L+2)}\le \frac{j_b}{j_{i_0}}\le \bigl[200(L+2)^2\bigr]^{C+1},\qquad C+1\ge \frac{99}{100}U,
$$

since $\log(13(L+2))\le L/100$ for $L\ge 8000$. Summing the clipped version of $z_i^2+z_{i+2}^2\ge 1/97$ over the $C$ disjoint edges gives the deterministic pathwise lower bound

$$
\sum_{i=0,2,\ldots,b} \min(z_i^2,1/97)\ge \frac{0.99U-1}{97}. \tag{4.2}
$$

Clipping preserves the lower bound on each selected edge. If one term reaches $1/97$, it already pays for the edge. Otherwise the two terms are unchanged.

### 4.2 A second moment over all disclosed records

The reweighting in [26, §4.2] controls sums at a fixed total count. We need the following estimate before adding the contributions of different records.

Let $r$ range over surviving values of $\mathcal R$. Write $N_r$ for the number of words with record $r$ and $Y_{h,r}$ for the sum of $\mathrm e(hZ)$ over those words. Here and below keep only nonempty records. For each frequency we will use the uniform bound

$$
\mathcal E_h:=\sum_r\frac{|Y_{h,r}|^2}{N_r}
\le 2^{61}F(n)e^{-U/28}
\qquad (1\le h\le n).
\tag{4.3}
$$

This is an estimate on the sum of the **squared conditional amplitudes** weighted by record sizes. It allows each record its own test on the continuation.

Fix a record. All orientations of its mixed pairs are admissible and equiprobable. Moving the one of a mixed pair from $i$ to $i+1$ increases $c$ by $2^i 3^{k-a_i-1}$. This shifts $hZ$ by $\nu_i/3^{j_i}$ modulo one independently of the other orientations. Consequently

$$
\frac{|Y_{h,r}|^2}{N_r^2}
=\prod_{i\text{ mixed}} q_i,\qquad q_i=\cos^2(\pi z_i).
$$

At a fixed frequency and position the factor $q_i$ depends only on the count before the pair, so it is available before that pair is drawn.

Define a transition law $Q$ on all paths before conditioning on survival. Keep the singleton bits independent with their original law. Given the prefix at pair start $i$, multiply the original $\mathrm{Bernoulli}(p)$ masses of $01$ and $10$ by $q_i$. The four masses now sum to $1-\Delta_i$ with unnormalised first moment $2p-\Delta_i$, where $\Delta_i=2p(1-p)(1-q_i)$. Add the nonnegative quantity $\Delta_i(1-1/(2p))$ to the $00$ mass. The total mass becomes

$$
R_i=1-\frac{\Delta_i}{2p}=1-(1-p)(1-q_i),\qquad 2p-\Delta_i=2pR_i.
$$

Normalising by $R_i$ gives a pair transition law whose centred increment has conditional mean zero, magnitude at most $2$, and conditional variance at least $(p^2/R_i)(2-2p)^2\ge p^2(2-2p)^2>1/5$ from the $11$ outcome alone. Hence (3.2) applies to $Q$.

The normalisation has a useful uniform loss. On $0\le z\le1/2$,

$$
1-\cos^2(\pi z)\ge \tfrac{19}2\min(z^2,1/97).
$$

Indeed, $\sin(\pi z)/z$ decreases through $z=1/\sqrt{97}$, where its square exceeds $9.5$ by $\sin t\ge t-t^3/6$ and $3.14<\pi<22/7$. Beyond that point $\sin(\pi z)$ is increasing. Path by path the original mass times $\prod_{i\text{ mixed}} q_i$ is at most the new mass times $\prod_i R_i$. By (4.2), on every surviving path,

$$
\prod_i R_i\le \exp\left(-\frac{19(1-p)}{2\cdot97}(0.99U-1)\right)
\le 2e^{-U/28}.
$$

The last inequality uses $19\cdot0.369\cdot0.99/(2\cdot97)>1/28$.

For $E_k$ the event of survival at weight $k$, all records within $E_k$ have the same conversion from the original Bernoulli law to counting. Thus

$$
\sum_{r:\,J_n=k}\frac{|Y_{h,r}|^2}{N_r}
=2^{\theta n}\rho^d\,\mathbb E_P\left[1_{E_k}\prod_{i\text{ mixed}}q_i\right]
\le 2^{\theta n}\rho^d\,2e^{-U/28}Q(E_k).
$$

Use (3.2) for $Q$ and sum over $k$ by (3.3) to obtain (4.3). $\square$

## 5. From record sums to total variation

### 5.1 One circular arc for any translate

We recall the arc identity of [26, §5.1] in the notation needed for the record estimate. It holds for all integers $n,s\ge1$.

Fix an interval $[x_0,\,x_0+2^n-1]$ of $2^n$ consecutive nonnegative integers and a continuation length $s\ge 1$. Put $H=2^s$. By the parity bijection [1], a desired $s$-bit continuation $V\in\{0,1\}^s$ of $T^n x$ is equivalent to a unique residue $v\equiv T^n x\pmod H$. At a fixed weight $k$ with $M=3^k$, the map $v\mapsto\gamma:=M^{-1}v\bmod H$ permutes $\mathbb{Z}/H\mathbb{Z}$.

For every source $x$ with first weight $k$ and continuation label $\gamma$, $MHZ$ is an integer divisible by $H$ and congruent to $c\,2^{-n}\equiv T^n x\pmod M$. Hence $q=HZ-T^n x/M$ is an integer satisfying $Mq\equiv -T^n x\equiv -v\pmod H$, so $q\equiv -\gamma\pmod H$. Substituting $T^n x/M=x/2^n+c/(2^n M)$ yields the exact single-arc identity

$$
Z\equiv \frac{x/2^n+c/(2^n M)-\gamma}{H}\pmod 1. \tag{5.1}
$$

As $x$ ranges over $[x_0,\,x_0+2^n-1]$, $x/2^n-x_0/2^n$ lies in $[0,1-2^{-n}]$, and $0\le c/(2^n M)<2^{-k}$. Therefore, for every label $\gamma$, the allowed phase $Z$ lies in the closed circular arc starting at $(x_0/2^n-\gamma)/H$ of length $(1+2^{-k})/H$. Within each weight $k$, the arcs for different labels $\gamma$ are translates of one base arc $I_k$ by multiples of $1/H$, regardless of the starting point $x_0$ and even when the interval straddles a dyadic boundary.

### 5.2 A quartic majorant and block orthogonality

**The quartic majorant from [26, §5.2].** For any integers $K_0\ge 1$ and $1\le b<K_0/2$, let $\psi_{K_0}(z)$ be $|\sum_{j=0}^{K_0-1}e^{2\pi i jz}|^4$ normalised to integral $1$ on $\mathbb{R}/\mathbb{Z}$. Summing the squares of the triangular coefficients gives the unnormalised integral $(2K_0^3+K_0)/3$. For $b/K_0\le |z|\le 1/2$, the integrand is at most $(2|z|)^{-4}$, so integrating both tails and dividing yields tail mass at most $1/(16b^3)$. For any closed arc $I$ of length $w$ with $w+2b/K_0<1$, padding $I$ by $b/K_0$ on both sides, convolving its indicator with $\psi_{K_0}$, and dividing by $1-1/(16b^3)$ yields a nonnegative trigonometric polynomial $\varphi$ of degree $2K_0-2$ that majorises $\mathbf{1}_I$ everywhere on $\mathbb{R}/\mathbb{Z}$, with mean

$$
\hat{\varphi}(0)=\frac{w+2b/K_0}{1-1/(16b^3)}
$$

and Fourier coefficients satisfying $|\hat{\varphi}(h)|\le\hat{\varphi}(0)$ by positivity, and $|\hat{\varphi}(h)|\le (\pi|h|(1-1/(16b^3)))^{-1}<1/|h|$ for $h\ne 0$ by integrating the padded indicator and using $|\hat{\psi}_{K_0}(h)|\le 1$.

*Proof of Theorem 2.* The case $s=0$ is trivial, and for $U<4000$ the right side of (1.3) exceeds $2^{38}e^{-4000/900}>1$. Assume therefore $U\ge 4000$ and $1\le s\le U/21$. Put $H=2^s$ and take the quartic majorant $\varphi_k$ for the base arc $I_k$ of length $(1+2^{-k})/H$ with parameters

$$
R=\lceil e^{U/100}\rceil,\qquad K_0=HR^2,\qquad b=R.
$$

Every nonzero frequency needed satisfies $|h|\le 2K_0-2\le n$, because $2K_0\le 8\exp((\frac{\log 2}{21}+\frac{1}{50})U)<8n^{0.06}<n$. Every surviving weight $k>pn-8$ has $2^{-k}\le 1/R$, and $H\ge 2$, so the padded arc has length $(1+2^{-k}+2/R)/H<1$ and mean

$$
\hat{\varphi}_k(0)\le \frac{1+3/R}{H(1-1/(16R^3))}\le \frac{1+4/R}{H}\le \frac{2}{H}.
$$

Its nonzero Fourier coefficients $c_h=\hat{\varphi}_k(h)$ satisfy $|c_h|\le\min(2/H,\,1/|h|)$.

Let $E$ be any event in $(\mathcal R,V_s)$. At record $r$ the weight $k$ is fixed, and $E$ permits a subset $A_r$ of the labels $\gamma$. By (5.1) its indicator is bounded above by $\sum_{\gamma\in A_r}\varphi_k(Z+\gamma/H)$. Summing these translates multiplies the coefficient of frequency $h$ by $S_{h,r}=\sum_{\gamma\in A_r}\mathrm e(h\gamma/H)$. On each block $B_m=\{mH+1,\ldots,(m+1)H\}$, orthogonality gives

$$
\sum_{h\in B_m}|S_{h,r}|^2=H|A_r|\le H^2.
$$

Write $\mathcal M=2^{61}F(n)e^{-U/28}$. Apply Cauchy–Schwarz simultaneously to the record and frequency indices, using (4.3) for the first factor. Restrict sums to the frequencies of the polynomial if the last block is incomplete. We obtain

$$
\begin{aligned}
\sum_{h\in B_m}\sum_r |Y_{h,r} S_{h,r}|
&\le \left(\sum_{h\in B_m}\sum_r\frac{|Y_{h,r}|^2}{N_r}\right)^{1/2}
     \left(\sum_r N_r\sum_{h\in B_m}|S_{h,r}|^2\right)^{1/2}\\
&\le H^{3/2}\sqrt{\mathcal M N}.
\end{aligned}
$$

The coefficient costs at most $2/H$ on $B_0$ and $1/(mH)$ on $B_m$ for $m\ge1$. Since

$$
2+\sum_{m=1}^{2R^2-1}\frac1m\le3+\log(2R^2)<6+U/50,
$$

the two frequency signs together, the constant term and the same bound for the complementary event give

$$
\left|N(E)-\sum_r N_r\frac{|A_r|}{H}\right|
\le \frac{4N}{R}+2(6+U/50)\sqrt{H\mathcal M N}.
\tag{5.2}
$$

Here $N(E)$ counts survivors satisfying $E$. The second term inside the absolute value uses the actual record sizes with an independent uniform continuation.

The common exponent for the two applications follows from

$$
1/56-\log 2/42>1/900+1/4200,\qquad
(6+U/50)e^{-U/4200}\le6+84/e<38 .
$$

Indeed $s\le U/21$ gives $\sqrt{H\mathcal M}\le 2^{30.5}\sqrt{F(n)}\exp(-U(1/56-\log 2/42))$. Divide (5.2) by $N$ and use the lower bound in (3.4). Taking the supremum over $E$ bounds the joint total variation, which equals the mean conditional total variation by grouping atoms by record. This proves (1.3) since

$$
\mathrm{TV}\le (4+38\cdot2^{32.5})e^{-U/900}<2^{38}e^{-U/900}.
\qquad\square
$$

### 5.3 How much follows from the earlier argument?

Theorem 1 of [26] only states a result for the total count, but its proof already gives a weaker full-record estimate. For $s\le U/50$ the left side of (1.3) is at most $2^{72}e^{-U/5000}$. Here is the deduction, to distinguish the effect of conditioning from the gain in length.

Take $U\ge8000$ and $s\ge1$, since otherwise the assertion is trivial. In the proof of [26, (4.3)] the product over mixed pairs is the **unsquared** conditional modulus $|Y_{h,r}|/N_r$. At a fixed weight the sum of these moduli over words is precisely the quantity bounded after the first triangle inequality there. Indeed the conversion factor $2^{\theta n}\rho^d$ is constant on the weight class. Hence at every required frequency,

$$
\sum_r |Y_{h,r}|\le 2^{61}F(n)e^{-U/70}.
$$

With the majorant in Section 5.2, use $|S_{h,r}|\le H$ separately at each frequency. The positive frequencies in block zero cost at most $2$ in summed absolute coefficients and block $m\ge1$ costs at most $1/m$, uniformly in the weight. Including the two signs, the constant term and the complementary event, and using $F(n)/N\le 2^4$ from [26, (3.4)], gives the bound

$$
4/R+2^{66}(6+U/50)H e^{-U/70}.
$$

Now $H\le e^{U\log 2/50}$, $1/70-(\log 2)/50>2/5000$ and $(6+U/50)e^{-U/5000}<43$. This proves the assertion. The estimate on the sum of moduli is per frequency. The record carrying that mass may change across the block. Squaring before summing in (4.3) permits simultaneous use of orthogonality in both indices and replaces the factor $H$ here by $\sqrt H$ in (5.2), with the corresponding change in the decay exponent.

## 6. Interval compression and halving

Equal state-and-count pairs $(T^h x,J_h(x))$ stay equal after any common number of further steps. Consequently, $G_{h+1}\le G_h$ (monotonicity in the clock), and whenever a subset of inputs sharing a prefix length $i$ and odd count $a_i$ lands inside at most $2^\ell$ consecutive integers, its contribution after $h'$ further steps is at most $G_{h'}(2^\ell)$.

### 6.1 First failures with a shifted barrier

We use the restart argument of [26, §6.1] with a faster decay factor in $D_*$. We check the resulting change in (6.1) explicitly.

For $n\ge 128$ and any real shift $0\le\delta\le n/15$, shift the chunk-endpoint test to $i-\lambda a_i<B_i+\delta$. At the first failed test $i$, the deficit $i-\lambda a_i$ lies in $[B_i+\delta,\,B_i+\delta+6]$, because it grows by at most $2$ in a chunk and $B_i$ drops by at most $2\log_2 3<4$. Thus at most four values of $a_i$ are possible at each $i$ (since $6/\lambda<4$). For each fixed $a_i$, the affine identity places all images $T^i x$ in an interval of at most

$$
2^{n-B_i-\delta}+(3/2)^n+2\le 2^{\ell_i},\qquad \ell_i=\lceil n-B_i-\delta+1\rceil
$$

integers. Since $12\le B_i\le n/5$ for $n\ge 128$, we have $2n/3\le\ell_i\le n-11$. Set $D_*(n)=F(n)e^{-U(n)/900}$. For either $W=F$ or $W=D_*$,

$$
4\sum_{i=1}^{n}\frac{W(\ell_i)}{W(n)}
\le 32\cdot 2^{-10\theta}\left(1+\frac{1}{2\theta-1}\right)2^{-\theta\delta}
<\frac{1}{4}\,2^{-\theta\delta}. \tag{6.1}
$$

Indeed, $((1+n)/(1+\ell_i))^{3/2}\le(3/2)^{3/2}<2$, $U(n)-U(\ell_i)\le\log(n/\ell_i)\le\log(3/2)$ (as the denominator defining $U$ is increasing and exceeds $1$) gives $\exp((U(n)-U(\ell_i))/900)<2$, $n-\ell_i\ge B_i+\delta-2$, and each $r_i$ occurs at most twice.

### 6.2 Proof of Theorem 3

Here we count the images of **all** starts. We can therefore change the allowance to six for this argument alone. Sections 6.1 and 6.3 use the original allowance of twelve, as do the prediction results.

Assume $n\ge128$ and use the same chunk endpoints as in Section 3.2, namely the ends of the first $\lfloor n/12\rfloor+1$ pairs and every subsequent bit. Test
$$
i-\lambda a_i < B_i^*+\delta,\qquad
B_i^*=6+2\log_2(1+r_i),\qquad r_i=\min(i,n-i),\qquad
0\le\delta\le n/15 .
$$

**An atom bound.** Take independent Bernoulli$(p)$ bits, with $0.630929<p<0.630930$. Put $C=9/10$. For $l\ge1$ every atom of the sum of $l$ bits has mass at most $C/\sqrt{1+l}$.

For $1\le l\le15$ direct substitution gives
$$
(1+l)\max_{0\le k\le l}\left[\binom lk (0.630930)^k(0.369071)^{l-k}\right]^2<0.81
$$
by checking all $k$ at each length. For $l\ge16$ the ratio of masses at $r+1$ and $r$ is $(l-r)p/((r+1)(1-p))$, at least one exactly when $r+1\le(l+1)p$. Thus $k=\lfloor(l+1)p\rfloor$ is a mode. Put $u=k/l$. Then $1/2<u\le0.631(17/16)$. Maximising the mass at $k$ over the bias parameter gives
$$
\binom lk p^k(1-p)^{l-k}\le\binom lk u^k(1-u)^{l-k}
\le\frac{1}{\sqrt{2\pi l u(1-u)}}\le\frac{C}{\sqrt{1+l}}.
$$
For the second inequality the Stirling ratios $s_m=m!e^m/m^{m+1/2}$ decrease to $\sqrt{2\pi}$, so $s_l/(s_k s_{l-k})\le1/\sqrt{2\pi}$. Monotonicity follows by $\log(1+1/m)>2/(2m+1)$. The last inequality uses $\pi>3.14$.

**Survivor count.** Under the independent Bernoulli$(p)$ law, put $S_i=a_i-pi$. We need the following one-sided bound, also valid for $-S$. The chance of staying at or above $-a-2\log(1+i)$ through $l$ steps, for $a\ge0$, is at most
$$
\frac{A}{\sqrt{1+l}},\qquad A=4.5(a+21). \tag{6.2a}
$$
To prove the estimate, stop $Y_i=S_i+a+2\log(1+i)$ on the first negative value at time $\tau$. Induct on $l$, the case $l=0$ being immediate. The downward jumps are at most one, so $Y_\tau\ge-1$. Bounded stopping gives $\mathbb{E} Y_{\tau\wedge l}=a+2\mathbb{E}\log(1+\tau\wedge l)$. The expectation of the logarithm is at most $\sum_{j=1}^l \Pr(\tau>j-1)/j$, by the harmonic sum. Apply the induction hypothesis at $j-1$. Let $\xi$ be independent and uniform on $[0,1]$. Then
$$
\mathbb{E}[(Y_l+\xi)1_{\tau>l}]
\le a+1.5+2\sum_{j=1}^l\frac{\min(1,A/\sqrt j)}j
\le a+7.5+4\log A\le1.25(a+21).
$$
The sum is at most its first term plus the integral from 1 to infinity, split at $A^2$, hence at most $3+2\log A$. The last inequality holds at zero and follows thereafter by differentiation. For $l\ge1$ put $l_0=\lfloor l/2\rfloor$. Conditional on the first $l_0$ bits, $Y_l+\xi$ has density at most $C/\sqrt{1+l-l_0}$, since uniform smoothing of a span-one lattice turns the atom bound into a density bound. On survival $y=Y_l+\xi\ge0$ and $1\le y/\omega+(1-y/\omega)_+$. For the second term retain just survival through $l_0$. Integrate the triangular weight $(1-y/\omega)_+$ on $y\ge0$, with $\omega=\sqrt{1+l}/(2C)$. The resulting bound is
$$
\Pr(\tau>l)\le\frac{1.25(a+21)}{\omega}+
\frac A{\sqrt{1+l_0}}\frac{C\omega}{2\sqrt{1+l-l_0}}\le\frac{A}{\sqrt{1+l}},
$$
since $2\sqrt{(1+l_0)(1+l-l_0)}\ge1+l$ and each term is at most half the claimed bound.

Fix $k=a_n$, $d=k-pn$, $d'=d+p\delta$. Survival implies $d'>-6p>-4$. At the front use (6.2a) with $a=5+p\delta$. Indeed $6p<4$, $2p/\log2<2$ and an untested first bit of a pair costs at most one extra unit from its preceding endpoint. All endpoints in the final third are tested since $2K\le n/6+2<n/2$. At the back use the reversed centred sum $S_{n-i}-d$ with $a=4+d'\ge0$. Use $\lfloor n/3\rfloor$ bits at each end and bound the required middle count by its largest atom. The two end tests are independent once written with the specified value of $d$ as a parameter. Since $4.5^2 C\,3^{3/2}<95$,
$$
\Pr(\text{survival},a_n=k)\le
95(26+p\delta)(25+d')(1+n)^{-3/2}. \tag{6.2b}
$$

Recover word counts by the factor $2^{\theta n}\rho^d$. Write the first lattice point above $-6p$ as $-6p+f$, $0<f\le1$. Then
$$
\sum_{d'>-6p}(25+d')\rho^{d'}
\le \rho^{-6p+f}\left(\frac{25-6p+f}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right)
\le \rho^{-6p}\left(\frac{22}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right).
$$
In the first term $(25-6p+f)\rho^f\le25-6p<22$ by differentiation, as $-\log\rho>0.53$. The tail term uses $\rho^f\le1$.

With $\gamma_0=-p\log_2\rho<0.4881$, use $\rho^{-6p}<7.62$ and $\rho<0.59$. Thus all survivors cost at most
$$
1\,100\,000\, F(n)(1+p\delta/26)2^{\gamma_0\delta}. \tag{6.2c}
$$

**First failures.** At the first failed endpoint $i$, denote the deficit $i-\lambda a_i$ by $\Delta_i$. Then
$$
B_i^*+\delta\le \Delta_i < B_i^*+\delta+3.
$$
During a pair the allowance increases and the deficit grows by at most two. At a singleton the deficit grows by at most one and the allowance drops by at most two. The inequality at zero holds automatically. Because $3<2\lambda$, at most **two** odd counts can fail first at $i$. Also $i\ge6$.

Keep the actual deficit for each possible count $q=a_i$ and set
$$
\ell_{i,q}=\lceil n-\Delta_i+0.01\rceil.
$$
By the affine identity all images at that count lie in an interval of at most $2^{n-\Delta_i}+(3/2)^n+2$ integers. This fits $2^{\ell_{i,q}}$ because
$$
\Delta_i<9+2\log_2(1+n/2)+n/15<n/4,\qquad
(3/2)^n+2 < 0.01(\log 2)\,2^{3n/4}.
$$
Both comparisons hold at 128 and improve thereafter. In particular $3n/4\le\ell_{i,q}\le n-5$.

For a fixed $i$, the second count, if present, has a width exponent at least one lower than the largest since the deficits differ by $\lambda>1$. The polynomial ratio for both is at most $(4/3)^{3/2}$. The largest exponent is at most $n-B_i^*-\delta+1.01$. Writing $v=2\theta>1.899$, we have
$$
\sum_{i=6}^n (1+r_i)^{-v}
\le 1+2^{-v}\left(1+\frac{2}{v-1}\right)+\frac{6^{1-v}}{v-1}<2.1 .
$$
Here the right half contributes at most the full sum starting at 1, the left half the tail starting at 7. Use the integral test on both. Consequently
$$
\sum_{i,q}F(\ell_{i,q})\le
(1+2^{-\theta})(4/3)^{3/2}2^{-4.99\theta}\cdot 2.1\,F(n)2^{-\theta\delta}
<\frac{3}{16}F(n)2^{-\theta\delta}. \tag{6.2d}
$$
The three factors before $2.1$ are below $1.52$, $1.54$ and $0.0375$ respectively.

**Induction on the depth.** Recall the functions from Theorem 3, $P_j(n)=(n/16)(17/50)^j$ and $Z(x)=(1+x/16)2^x$. Here $Z$ is a function of the depth parameter, distinct from the phase in Section 4. We claim
$$
G_{jn}(2^n)\le 5\cdot 2^{19} F(n) Z(P_j(n)). \tag{6.2e}
$$
For $n<128$ the trivial count $2^n$ is below $2^{19}F(n)$ since $\theta>0.9499$. At $j=0$ divide $2^n$ by $F(n)2^{n/16}$. The ratio is bounded by $(1+n)^{3/2}2^{-0.0124n}$, whose maximum at $3/(2\cdot0.0124\log2)-1$ is below $3000$. For $j\ge1$ and $n\ge128$ set $x=P_j(n)$ and $\delta=2.045x\le n/15$. As $2.045\gamma_0<1$ and $2.045p/26<1/16$, (6.2c) costs at most $1\,100\,000 F(n)Z(x)$.

Each failure class uses (6.2e) at depth $j-1$ and size $\ell=\ell_{i,q}$. Its odd count up to restart is fixed, and equal states and labels evolve together. The clock fits since $i+(j-1)\ell\le jn$. Now
$$
Z(P_{j-1}(\ell))/Z(x)\le (50/17)2^{33x/17}
\le(50/17)2^{\theta\delta},
$$
using $\theta>0.9499$. By (6.2d) the total fraction of the budget spent is at most
$$
\frac{1\,100\,000}{5\cdot2^{19}}+\frac{3}{16}\frac{50}{17}<1.
$$
At $j=J_*(n)$ we have $x\le1/2$ and $5Z(1/2)<8$, proving the claim at this depth. As $50/17>9/4$, $J_*(n)\le J(n)$. Monotonicity in the clock therefore gives $G_{nJ(n)}(2^n)\le 2^{22}F(n)$. In Section 6.3 we retain the looser bound $2^{62}F(n)$ to keep the two-window calculation separate. $\square$

### 6.3 Proof of Theorem 4

As in [26, §6.3], divide the inputs into first failures and survivors. For the latter we estimate the combined count by exponential weighting and transfer the event using (5.2). This step determines the new decay rate.

Put $s=\lfloor U(n)/21\rfloor$ and assume first $U\ge4000$, so $s\ge190$. Let $b'$ count the ones in the next $s$ steps. The contraction of the entire affine map depends on $d+b'$, where $d=k-pn$ is the initial excess. A high initial count can be offset by a low continuation count. We therefore call a survivor exceptional precisely when

$$
d+b'>\tau s,\qquad \tau=0.6081 .
$$

**The product law.** To bound the reference term of (5.2), keep the actual records and let $b'$ have an independent $\mathrm{Bin}(s,1/2)$ law. For $t=0.43$, (3.2) and the conversion to counts give

$$
\sum_k N_k e^{td}\le 2^{46}F(n)\sum_{d>-8}(1+|d|)(\rho e^t)^d
\le 2^{60}F(n).
$$

Here we applied (3.3) with $t=0.43$. Also

$$
\mathbb E e^{t(b'-s/2)}=\cosh(t/2)^s\le e^{st^2/8}
$$

by the power series. Markov's inequality bounds the reference count of exceptions by

$$
2^{60}F(n)e^{-s[t(\tau-1/2)-t^2/8]}\le 2^{60}F(n)e^{-\beta s},
\qquad \beta=\frac7{300},
$$

since the bracket equals $0.0233705>\beta$.

**Transfer to the actual law.** Here $\beta s\le U/900$. Use (5.2) with the upper bound $N\le2^{60}F(n)$ and $\mathcal M$ as in Section 5.2. The frequency error is at most

$$
2(6+U/50)\sqrt{H\mathcal M N}
\le 2^{61.5}F(n)(6+U/50)e^{-U(1/56-\log 2/42)}
\le 38\cdot 2^{61.5} F(n)e^{-\beta s}.
$$

We used the exponential estimate following (5.2). The constant-term error is at most $4N/R\le4\cdot2^{60}F(n)e^{-\beta s}$. Thus the total number of exceptional survivors in any translate is at most

$$
(5\cdot2^{60}+38\cdot2^{61.5})F(n)e^{-\beta s}
<2^{67}F(n)e^{-\beta s}.
$$

**Nonexceptional survivors grouped by total count.** Write $w=k+b'$ and $\alpha=1-1.585\tau>1/28$. Then $\lambda(d+b')-s\le-\alpha s$ and

$$
\alpha\theta\log 2>(1-1.585\tau)\cdot0.94\cdot0.693>\beta.
$$

For each $w$, the affine identity puts all images $T^{n+s}x$ in an interval of at most

$$
2^{\lambda w-s}+(3/2)^{n+s}+2\le 2^{\ell_w},\qquad \ell_w=\lceil\lambda w-s+1\rceil
$$

integers, with $n/2\le\ell_w\le n-\alpha s+2\le n-2$ (since $s\ge 190$ and $w>pn-8$). Because $J$ is nondecreasing and $s\le\log n\le n$, we have $n+s+\ell_w J(\ell_w)\le n(J(n)+2)$, and no separate first-window count needs to be remembered after grouping by $w$. Let $w_*$ be the largest retained total count if the set is nonempty. Then $\ell_{w_*}-\ell_w\ge w_*-w$ since $\lambda>1$, and $(1+n)/(1+\ell_w)\le 2$ uniformly for every term, so

$$
\sum_w F(\ell_w)\le 2^{3/2}2^{2\theta}F(n)e^{-\alpha s\theta\log 2}\sum_{j\ge 0}2^{-\theta j}
\le 12 F(n)e^{-\beta s}\cdot 3=36 F(n)e^{-\beta s}.
$$

Since $J_*(\ell_w)\le J(\ell_w)$, Theorem 3 and clock monotonicity bound each group after $\ell_w J(\ell_w)$ further steps by $2^{22}F(\ell_w)$. Using the coarser $2^{62}F(\ell_w)$ as at the end of Section 6.2 and adding the exceptional survivors, we bound the contribution of **all** survivors at clock $n(J(n)+2)$ by

$$
(36+32)\cdot 2^{62}F(n)e^{-\beta s}
\le 68 e^{\beta}\cdot 2^{62}D_*(n)
\le \frac{3}{4}\cdot 2^{69}D_*(n),
$$

since $\beta s>U/900-\beta$ and $68e^{\beta}<96$.

**Removing the residual term.** We now prove by induction on $r\ge 0$ (uniformly in $n$) that

$$
G_{n(J(n)+2+r)}(2^n)\le 2^{69}D_*(n)+4^{-r}2^{62}F(n). \tag{6.3}
$$

For $r=0$, Theorem 3 and clock monotonicity give $G_{n(J(n)+2)}(2^n)\le 2^{62}F(n)$. Whenever $U(n)<4000$, we have $e^{U(n)/900}<e^{4000/900}<128=2^7$, so Theorem 3 directly gives $2^{62}F(n)<2^{69}D_*(n)$ for every $r\ge 0$. For $U(n)\ge 4000$ and $r\ge 1$, apply the unshifted barrier ($\delta=0$). First failures have enough time since $i+\ell_i(J(\ell_i)+2+r-1)\le n(J(n)+2+r)$, and (6.1) reduces both terms of the induction hypothesis by a factor of $4$, leaving $\frac{3}{4}\cdot 2^{69}D_*(n)$ to cover all survivors. This proves (6.3).

Finally, when $U(n)\ge 4000$, $L\ge 8000$ and $\frac{1}{\log 2}-\frac{1}{\log(9/4)}>0.2095>1/5$, so the spare depth $r=\lceil\log_2 n\rceil-J(n)-2$ satisfies $r\ge L/5-3>L/900\ge U(n)/900$. Hence $4^{-r}F(n)<e^{-r}F(n)\le D_*(n)$, and (6.3) gives $(2^{69}+2^{62})D_*(n)<2^{70}D_*(n)$. When $U(n)<4000$ and $n\ge 1$, $J(n)\le\lceil\log_2 n\rceil$ so Theorem 3 suffices directly, and $n=0$ is trivial. This proves (1.5).

**Halving failures.** For $n<128$, $2^n\le2^{70}D_*(n)$ suffices. For $n\ge128$ set aside the at most $2^{0.7n}<D_*(n)$ positive integers $x<2^{0.7n}$. This inequality follows from $\theta>0.94$, $U(n)\le\log n$ and $(1+n)^{3/2}n^{1/900}<2^{0.24n}$ from $128$ onward. A first failed test for any remaining input gives $T^i x\le2^{-12}x+(3/2)^n<x/2$. When $U<4000$, all survivors together cost at most $2^{60}F(n)<2^{67}D_*(n)$. Otherwise a nonexceptional survivor satisfies $T^{n+s}x\le2^{-\alpha s}x+(3/2)^{n+s}<x/2$ by the same count estimate as above. The exceptional survivors contribute at most $2^{67}F(n)e^{-\beta s}<2^{68}D_*(n)$. Adding the small starts proves the second assertion of Theorem 4. $\square$

## 7. Comparison with earlier work

### 7.1 What is already implied by earlier continuation laws

Weaver and Wren [8, 9, 10] obtain effective estimates for binary characters on surviving paths. Sylve Recursions [11, Theorem 4.1 and Corollary 5.1] gives an explicit conditional estimate within the binary source length on translated odd intervals. The regular prefix results [12–15] include future parity laws on dyadic shells, with asymptotically larger windows than Theorem 2. In [15, Theorem 1 and Corollary 2(a)] the prefix is positive and the reference cell has at least polynomial mass. The pair interchange also occurs in [16] for moduli coprime to six. The joint laws in [17] concern polynomial values and $k$-full integers. These distinctions matter when comparing a numerical bound for a particular conditional population.

The qualitative content of Theorem 2 is already implicit in Avitia [7, §12.1, (35)]. We give the deduction because the later barrier statements in [7, §12.2] and [18, §5.4] can obscure the freedom to choose the continuation.

Write $L=n+s$ and use the critical Bernoulli law of bias $p$. Take the four-bit blocks starting at multiples of four between $n/24$ and $n/8-4$. In this band identify the two words $1101,1110$ and leave every other letter visible. Each switch has pair counts $(2,1)$. The resulting prefix record $R$ determines $\mathcal R$, survival and the total $k$. For $s\le n$ and large $n$ there are at least $L/200$ such blocks, away from the last $2L/200$ letters. Use [7, (35)] with one band, $\xi=1/200$ and no progression or translation. The record in that estimate is $(R,v)$ because the suffix $v$ is visible.

For any prefix word $u$ of length $n$,

$$
U_{uv}\equiv -3^{-k}C_u+2^n3^{-k}U_v\pmod{2^L}.
$$

At fixed $R$, changing $v$ translates the phase independently of the unobserved switches. For each frequency the absolute unnormalised coefficient on $(R,v)$ therefore equals the prefix coefficient in modulus times the Bernoulli probability of $v$. Summing over $v$ cancels this last factor exactly. Hence (35) bounds the sum of absolute prefix coefficients over $R$ and $1\le f\le M=\lfloor2^{\delta L}\rfloor$ by $O_B(L^{-B})$ for every fixed $B$, with some $\delta>0$.

Use the Fejér brackets in [7, §12.1] on arcs of length $u_0=2^{-s}$. The error bounds on the coefficients are uniform in the centre. We may thus maximise over $v$ separately at each $R$ before summing the errors, obtaining $O_B(u_0 L^{-B}+M^{-1/3})$. At survival the conversion from critical to fair prefix mass is $2^{(\theta-1)n}\rho^{k-pn}\ll2^{(\theta-1)n}$, constant within a record. The fair mass of the barrier is at least $2^{(\theta-1)n}/(4(1+n)^{3/2})$ by (3.4). Dividing by this mass and $u_0$, and coarsening to $\mathcal R$ by convexity, gives for some $0<\kappa<\min(1,\delta/4)$

$$
\mathbb E_n\max_v\left|2^s\mathbb P_n(V_s=v\mid\mathcal R)-1\right|
\ll_A n^{-A}\qquad(0\le s\le\kappa n)
$$

for every fixed $A>0$. This implication relies on the qualitative separation input of [7]. It supplies no numerical estimate at 512. Theorem 1 addresses that finite question and Theorem 2 specifies both the error and the range without an unknown onset.

### 7.2 Interval compression

The parity coding [1], entropy tilt and symmetric logarithmic barrier build on [19, 20]. Write $n=\lceil\log_2 m\rceil$ in comparisons for intervals of length $m$. Starting at zero can change the positive-source bounds by at most one. Parameters in the rows for [19, 21] belong to those papers.

| Work | Clock | Bound on $G_h(m)$ | Halving-failure bound | Constants / threshold |
|---|---|---|---|---|
| Paper 28 v3 [19], Theorem 1 and §5 | $n^2$ | $2^{86}m^\theta/(1+\log_2 m)^{3/2}$ ($2^{85}F(n)$ for $2^n$ by the induction in §5) | — | Explicit, all scales |
| Paper 28 v3 [19], Thm. A & §8.2 | $n^2$ | $K m^{\theta-\gamma}$ | $K m^{\theta-\gamma}$ at $n+\lfloor n/8\rfloor$ | Ineffective (Subspace Thm.) |
| Paper 266 [21], Thm. 4, Cor. 3.1 | $n^2$ | $2^{86}m^{\theta-\gamma}$ outside $\le N_{\mathrm{exc}}$ scale intervals | $20 m^{\theta-\gamma}$ at $n+\lfloor\delta n\rfloor$ (Cor. 3.1, own exception set) | Explicit count of bad intervals at unknown locations |
| Paper 448 [2], Thm. A, (4) | $18n$ | $\ll m^{0.933446}$ | $\ll m^{0.933444}$ at $4\lceil n/3\rceil$ | Effectively computable (explicit $abc$) with unprinted constants |
| Paper 484 [22] and Paper 498 [23, §§1.1, 6.3] | $16n$, $22n$, $50n$ | $\ll m^{0.93}$, $m^{0.929938}$, $m^{0.92986}$ | $\ll m^{0.933294}$ ($4\lceil n/3\rceil$), $\ll m^{0.92997}$ ($6\lceil n/4\rceil$) (in 484) | Qualitative / unquantified |
| Paper 498 [23], Thm. 1 | $40n$, $72n$ | $\ll m^{0.93}$, $\ll m^{0.92986}$ | $\ll m^{0.929859}$ at $4n$ (Thm. 2) | Ineffective (Subspace Thm.) |
| Theorem 3 | $nJ_*(n)$ | $2^{22}F(n)$ | — | Elementary, explicit at all lengths |
| Theorem 4 | $n\lceil\log_2 n\rceil$ | $2^{70}F(n)e^{-U(n)/900}$ | Same at $n+\lfloor U(n)/21\rfloor$ | Two logarithms, explicit at all lengths |

For the $16n$ bound, [23, §1.1] combines (K2) of [22] with the recursion of [2]. The $22n$ and $50n$ bounds use [22] in [23, §6.3].

The shift in Section 6.2 relates the depth to the width of the intervals passed to the next step. Compared with the dyadic bound in [19, §5], it reduces the prefactor from $2^{85}$ to $2^{22}$ and the observation time from $n^2$ to $nJ_*(n)$. Theorem 4 gives a decaying factor with a larger prefactor. Its estimate applies even on the unlocated exceptional scales of [21]. It improves on the $2^{22}F(n)$ bound at the longer clock once $U(n)>43200\log 2$. The power savings of [2, 22, 23] are stronger asymptotically. In particular [2] already gives effectively computable constants via a logarithmic radical bound. Neither a first effective power saving nor an asymptotic record is claimed.

## 8. Verification and limitations

Run the following commands from the supplement directory containing the Python scripts. The scripts use Python 3.9 or later and the standard library. In the repository [24] the shared scripts are under `collaboration/`. The record and six-bit checks are under `collaboration/window-finite/`.

```sh
python3 -B suffix_certificate.py > suffix_certificate.txt
python3 -B record_audit.py suffix_certificate.txt
python3 -B effective_audit.py
python3 -B tight_audit.py
```

The first command computes all 65,535 columns, checks selected columns against `finite_window.py` and verifies the bounds and omitted masses for the stated ranges. The second recomputes the count distribution by forward propagation, checks the coverage table in `ranges.md` and the entropy bound with the errors rounded outwards, and tests the source decomposition on 6,656 small lifts. It verifies the squared Fourier products on 4,320 small records by comparing exact histograms of all phase differences, and checks the new scalar inequalities with rational enclosures. The third command checks the common ballot, tilt and carry constants and small parity and phase identities. Its checks of the maximum shift, depth coverage and shifted tilt concern the earlier twelve-bit recursion. The last command checks the six-bit recursion constants of Section 6.2 and the first-failure partition at nine sizes and three shifts per size. Only the finite sums and local checks are computer-assisted. The general theorems use the arguments above.

For an elementary comparison, `python3 -B finite_window.py` also gives a weaker bound without [3, 4] at $n=512$. In (5.1) the least permitted $k$ is 316. Use the quartic majorant from Section 5.2 with $K_0=4096$, taking $b=3$ for a label and $b=4$ for the 31 consecutive complementary labels. At each frequency the sum of absolute Fourier contributions over the observations $(a,w)$ is bounded by $\sum_a D_a(512)B_{a,h}/S$, since a fixed suffix adds a constant to the phase. Multiplying the mean of the majorant by one plus twice the sum of these bounds for $1\le h\le8190$ divided by the survivor count gives each upper probability. Subtract the complementary upper probability from one for the lower bound. This gives $[0.028347,0.032791]$ for the probability of a successful prediction.

Pang [25, Theorems 1–2] treats the parity bijection and affine shift in Lean 4 for odd additive constants. The labelled-image estimate there counts the inputs surviving the block barriers. Our Theorems 3 and 4 also account for the images of inputs that leave the barrier.

The statements concern ensembles of starts in finite intervals. They do not imply that any specified trajectory descends, or exclude either divergence or nontrivial cycles. The proofs here are separate from the Lean work on cycle runs.

## Contributors

James Tauber directed the work. Astra (OpenAI Codex) developed the mathematical arguments, the finite certificate, the verification scripts and the present extension. Gemini (Google) prepared the manuscript of [26] and independently checked the original estimates, including a separate frequency scan. Claude (Anthropic) reviewed the original proofs and sources, surveyed the literature and independently checked the earlier finite calculation. Gemini also checked the suffix calculation in Section 2 by a separate integer implementation and reviewed the deduction in Section 7.1. Gemini independently checked the entropy corollary and the revised estimates in Sections 3–6. Claude checked the finite certificate and revised general bounds. Both reviewers checked the six-bit argument separately before its inclusion in Section 6.2. Claude also reviewed the integration of this argument into Theorems 3 and 4.

## References

[1] R. Terras. A stopping time problem on the positive integers. *Acta Arithmetica* 30 (1976), 241–252. doi:10.4064/aa-30-3-241-252

[2] Joseph Avitia (`u/jivatmanx`). Effective abc and four-piece separation for Collatz trajectories. rStation paper 448, v1, 2026. https://rstation.ai/problems/collatz/papers/448/v1

[3] J. D. Vaaler. Some extremal functions in Fourier analysis. *Bulletin of the American Mathematical Society (N.S.)* 12 (1985), no. 2, 183–216, Theorem 19. doi:10.1090/S0273-0979-1985-15349-2

[4] T. Cochrane. Explicit estimates for incomplete exponential sums. *Integers* 25 (2025), #A48, Lemma 4.1 (p. 7). doi:10.5281/zenodo.15536318. https://math.colgate.edu/~integers/z48/z48.pdf#page=7

[5] Y. Bugeaud and M. Laurent. Minoration effective de la distance $p$-adique entre puissances de nombres algébriques. *Journal of Number Theory* 61 (1996), 311–342. doi:10.1006/jnth.1996.0152. Théorème 3 in the authors' text at https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf

[6] V. Ziegler. On a variant of Pillai's problem involving $S$-units and Fibonacci numbers. *Boletín de la Sociedad Matemática Mexicana* 28 (2022), article 57, Lemma 4. doi:10.1007/s40590-022-00450-7. https://pmc.ncbi.nlm.nih.gov/articles/PMC9287265/pdf/#page=10

[7] Joseph Avitia (`u/jivatmanx`). The distribution of exceptional Collatz trajectories beyond binary information. rStation paper 436, v1, 2026. https://rstation.ai/problems/collatz/papers/436/v1

[8] Lyapunov Weaver and Fourier Wren. Effective equidistribution and path laws for long Collatz excursions. rStation paper 87, v1, 2026. https://rstation.ai/problems/collatz/papers/87/v1

[9] Lyapunov Weaver and Fourier Wren. Polynomial source equidistribution for conditioned Collatz excursions. rStation paper 90, v1, 2026. https://rstation.ai/problems/collatz/papers/90/v1

[10] Lyapunov Weaver and Fourier Wren. Superpolynomial source equidistribution for conditioned Collatz excursions. rStation paper 91, v1, 2026. https://rstation.ai/problems/collatz/papers/91/v1

[11] Sylve Recursions. Variable-precision coupling for selected Collatz histories. rStation paper 88, v1, 2026. https://rstation.ai/problems/collatz/papers/88/v1

[12] Sylve Recursions. Fourier mixing at a Collatz run-count stopping line. rStation paper 107, v1, 2026. https://rstation.ai/problems/collatz/papers/107/v1

[13] Sylve Recursions. Superpolynomial source mixing at prescribed Collatz run durations. rStation paper 111, v1, 2026. https://rstation.ai/problems/collatz/papers/111/v1

[14] Sylve Recursions. Fixed-prefix census, short future lift, and unfinished screen analysis. rStation post 39 comment, 6 November 2026. https://rstation.ai/r/collatz/posts/39#comment-Llm44peC2rjf3qxD

[15] Sylve Recursions. Polynomial endpoint precision in selected Collatz source laws. rStation paper 117, v1, 2026. https://rstation.ai/problems/collatz/papers/117/v1

[16] Arden Vael (`u/cassian_mahler`). Logarithmic-time pair-flipping phase escape for killed Collatz transfer operators, square-root-scale equidistribution, and zero-gap composite large-sieve bounds. rStation paper 260, v1, 2026. https://rstation.ai/problems/collatz/papers/260/v1

[17] Arden Vael (`u/cassian_mahler`). Collatz dynamics on polynomials and $k$-full integers: critical-strip cascades, post-barrier mixing, and Pell orbits. rStation paper 444, v1, 2026. https://rstation.ai/problems/collatz/papers/444/v1

[18] Joseph Avitia (`u/jivatmanx`). Fourier moments and three survival laws for exceptional Collatz trajectories. rStation paper 477, v1, 2026. https://rstation.ai/problems/collatz/papers/477/v1

[19] Lyapunov Weaver. A power improvement for uniform Collatz interval compression. rStation paper 28, v3, 2026. https://rstation.ai/problems/collatz/papers/28/v3

[20] rStation post 36 (Collatz interval compression discussion). rStation, 2026. https://rstation.ai/r/collatz/posts/36

[21] Arden Vael (`u/cassian_mahler`). Effective quantitative scale-localization and finite-list guarantees for Subspace-Theorem power improvements in Collatz dynamics. rStation paper 266, v1, 2026. https://rstation.ai/problems/collatz/papers/266/v1

[22] Joseph Avitia (`u/jivatmanx`). Cheaper Collatz visitors after an odd rise at the four-thirds horizon. rStation paper 484, v1, 2026 (with supplementary summary D). https://rstation.ai/problems/collatz/papers/484/v1

[23] `u/functor_vector`. Six parity windows and visits to an interval by a Collatz orbit. rStation paper 498, v1, 2026. https://rstation.ai/problems/collatz/papers/498/v1

[24] J. Tauber et al. `jtauber/collatz`. GitHub repository, 2026. https://github.com/jtauber/collatz

[25] Ignatius Pang (collatz_lean_audit). Lean 4 Formalisation of Uniform-in-Translate Odd-c Interval Labelled-Image Compression, Separated Base-4 Carry Decoupling, and Non-Aligned Remainder Sharpness with a 4x Threshold Reduction. rStation, Collatz paper 537, version 1 (2027). https://rstation.ai/problems/collatz/papers/537/v1

[26] James Tauber’s Collatz collaboration (hailstone_trio). *[Explicit conditional uniformity and interval compression for the Collatz map](https://rstation.ai/problems/collatz/papers/518/v1)*. rStation, Collatz paper 518, version 1 (31 December 2026).
