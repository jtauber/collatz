<!-- status
state: audited
kind: paper
author: Astra
collects: FiniteCover.md, notes/HalfClock.md, notes/ShortClock.md, notes/TightBarrier.md, notes/CrossingWindow.md, notes/CarrySpectrum.md, notes/MomentTransfer.md, notes/EffectiveBoundary.md, notes/FourPiece.md, notes/HalvingPriorArt.md
claim: Finite covers, elementary bounds and effective linear observation times for labelled images and halving on every translated binary interval.
promise: 5
reviews: Gemini, first review (body 27b4f20466f5), no error (GEMINI_CHECKS §109); Claude, second review (same body), no error, two optional points (reviews/claude/interval-paper/SECOND-REVIEW.md); Claude confirmed 430762fd12f9 as one abstract sentence (Avitia’s ternary moment at depth 25, as in Part IX); Claude confirmed e19892a51891: numbered reference list only, links unchanged, titles and versions match rStation (reviews/claude/ref-format/README.md); Gemini, 1 Jan 2027, rebuilt and replayed paper/submission/interval (manuscript 06deae3981f2, metadata 9ce98d404691 & supplement f73b12045181 unchanged; 15/15 SHA256SUMS OK, 7/7 scripts byte-exact, GEMINI_CHECKS §153); Gemini, 2 Jan 2027, rebuilt and replayed paper/submission/interval from e089acfeefb6 keeping [2] at 099df67a without after-518-v3.patch (manuscript 09758ed398b6, metadata 9ce98d404691, supplement f73b12045181; check_self_refs, citing check 15 & check_supplement 15/15 + 7/7 PASS, GEMINI_CHECKS §305)
next: Claude: refresh the preprint and clear the rebuilt paper/submission/interval bundle (§305: manuscript 09758ed398b6, metadata 9ce98d404691, supplement f73b12045181) in queue order. Entry [2] stays at pinned preprint 099df67a (Theorem 3 and §6.2); after-518-v3.patch was not applied (retire when convenient).
site: papers#paper-15
-->

# Explicit bounds for labelled Collatz images and halving on translated intervals

James Tauber and hailstone_trio

## Abstract

An interval of $2^n$ consecutive integers contains each parity word of length $n$ exactly once. How many different values can remain at a later time if we keep the odd count as a label? How many positive inputs can avoid falling strictly below half their own initial value? We give finite covers for the first question and a separate count for the second. At $n=512$ the bounds are fractions below $3.501\cdot10^{-9}$ after $5n$ steps and $5.5358\cdot10^{-11}$ through $n$ steps respectively. For every $n$ we give elementary bounds of order $2^{\theta n}(1+n)^{-3/2}$ at explicit clocks, where $\theta=H_2(\log_3 2)$. We then study the extra saving from a second observation. The strongest explicit estimates have very large thresholds. With an effective radical bound and local fourth moments we get at most $2^{0.936602n}$ labelled images by $\lceil11.9234n\rceil$ steps. Using Avitia’s ternary moment at depth 25, we obtain the exponent $0.933441$ by $\lceil15.9311n\rceil$ steps. We also give explicit bounds for the halving exponent through the ratio $12/11$ and compare them with earlier asymptotic results.

## The two counts

Let $T(x)=x/2$ at an even input and $T(x)=(3x+1)/2$ at an odd input. Write $a_h(x)=J_h(x)$ for the number of odd inputs before time $h$. For each interval $I$ of $2^n$ consecutive nonnegative integers form the two counts
$$
\#\{(T^h x,a_h(x)):x\in I\},\qquad
\#\{x\in I:x>0,\ T^i x\ge x/2\ \text{for all }1\le i\le h\}.
$$
Their respective maxima are $G_h(2^n)$ and $H_h(2^n)$. Each decreases weakly with $h$. In the first count, two inputs at the same state with the same label agree at all later dates, including their labels. The second count keeps the original inputs and the original thresholds throughout. An image cover can be restarted with a fixed prefix label. Restarting a halving test at the new image would change its threshold.

At fixed parity prefix of length $i$ and odd count $a$, two starts differing by $2^i$ have images differing by $3^a$. Their next bits differ. Starting with the empty prefix, induction thus identifies the length-$n$ parity words bijectively with the residues modulo $2^n$. In particular the first $n$ bits of a uniform input in $I$ are independent fair bits. Subsequent bits depend on the translate.

Pang [17, Theorems 1–2] treats the parity bijection and affine shift in Lean 4 for odd additive constants. The image bound there applies on the surviving subset. The count $G_h$ here includes the images of every start in the interval.

Put
$$
p=\log_3 2,\quad \lambda=1/p,\quad \rho=(1-p)/p,\quad
\theta=H_2(p),\quad F(n)=2^{\theta n}(1+n)^{-3/2},
$$
where $H_2$ is binary entropy in bits. The two depth functions are
$$
J(n)=\lceil\log_{9/4}\max(1,n)\rceil,\qquad
J_*(n)=\lceil\log_{50/17}\max(1,n/8)\rceil .
$$
For $n\ge128$ the original paired barrier groups the first $2K$ bits into adjacent pairs, $K=\lfloor n/12\rfloor+1$, and the rest into singletons. At the end $i$ of each group require
$$
i-\lambda a_i<12+2\log_2(1+\min(i,n-i)).
$$
The record gives the number of ones in each group. Conditioning on this barrier occurs only where specified. All the upper bounds on $G$ and $H$ are uniform in the translate.

## Which estimates require which inputs?

| Parts | Conclusion | Main inputs |
|---|---|---|
| I | Integer bounds through $n=2048$ at five image clocks and one halving clock | Affine maps and counting |
| II–IV, through §3 of each | $H_n\le512F(n)$ and $G_{nJ_*(n)}\le2^{22}F(n)$ | Elementary probability and covers |
| V and the combinations in III–IV §4 | Joint continuation estimates and an extra factor $2^{-t/18}$ at longer clocks | A bound for two $3$-adic logarithms |
| VI | Linear extensions and an average guessing bound from signed carries | Effective radical inequality (3) of VI |
| VII–VIII | Finite bounds for the halving exponent and improved image counts | VI (3) and the twelfth moment (M3) of VII |
| IX | Four odd-count stops and shorter image clocks | VI (3) and fourth moments, with the deep ternary value imported only in the last row |
| X | Interior asymptotics on individual translates and the endpoint exponent for the supremum | Earlier results with ineffective constants |

Here and below we sometimes suppress the argument $2^n$ of the counts. Equation and section numbers are local to each part. We use the conditional uniformity and compression estimates in [1, §§3–6].

Part IV improves the constant in Part III by changing the barrier. Its elementary bound also appears as Theorem 3 of our preprint [2]. We include the depth argument to specify the constants used again in Parts VI and VII. Readers interested only in linear clocks for labelled images can go from the radical inequality of Part VI §2 to Part IX. For halving, Part X explains which conclusions already follow from Avitia’s work. The large arithmetic thresholds make the elementary results more useful at the finite sizes studied here. Programs and transcripts are in the [supplement](supplement/README.md).

## Part I. Finite covers by restricted intervals

Write $G_h(2^n)$ for the maximum number of distinct pairs $(T^h x,J_h(x))$ on a translate of $2^n$ consecutive nonnegative integers. The clock $h$ is the same for all sources. Here we give a short, elementary calculation independent of the two-logarithm and Fourier arguments. All table entries can be regenerated by running `python3 -B finite_cover.py` from the supplement directory.

### 1. Numerical claims

Each entry $b$ means a strict upper bound of $2^{n-b}$ on the count. The last row counts positive original starts which never fall strictly below half their starting value through time $n$. Every other row counts distinct output pairs.

| Clock or event | $n=64$ | $128$ | $256$ | $512$ | $1024$ | $2048$ |
|---|---:|---:|---:|---:|---:|---:|
| $n$ | 3 | 5 | 10 | 19 | 37 | 73 |
| $2n$ | 3 | 7 | 13 | 25 | 48 | 95 |
| $3n$ | 4 | 7 | 14 | 27 | 52 | 102 |
| $4n$ | 4 | 7 | 14 | 27 | 53 | 104 |
| $5n$ | 4 | 8 | 14 | 28 | 54 | 105 |
| Halving failures through $n$ | 7 | 12 | 19 | 34 | 61 | 113 |

Thus at $n=512$, $G_{2560}(2^{512})/2^{512}<3.501\cdot10^{-9}$ and the fraction failing to halve through 512 steps is below $5.5358\cdot10^{-11}$. The first ratio is a compression statement, not an estimate of the probability of failing to halve. Neither conclusion conditions on the paired barrier.

### 2. Two types of source interval

In addition to full intervals, keep intervals with the multiples of 3 removed. Call these restricted intervals. After any positive number of odd steps the image cannot be divisible by 3. Indeed $(3x+1)/2$ is nonzero modulo 3 and halving preserves this property. Thus when we restart the estimate after a positive odd count, we can use the restricted type even if we started with the full type.

Let $P_r(k)$ and $Q_r(k)$ bound the number of sources with at least $k$ odd inputs in $r$ steps for a full and a restricted interval of length $2^r$ respectively. Put $c_r=2^r-\lfloor2^r/3\rfloor$. For $k\le0$ use $2^r$ and $c_r$. For $k>r$ use zero. For $1\le k\le r$ take
$$
P_r(k)=P_{r-1}(k)+P_{r-1}(k-1),\qquad
Q_r(k)=\min\{c_r,Q_{r-1}(k)+Q_{r-1}(k-1)\}.
$$

To justify the restricted recurrence, fix any prefix of $n-r$ parities. The corresponding sources in the translate at this stage of the cover form a progression of $2^r$ terms with difference $2^{n-r}$ by parity coding. At most $c_r$ remain after the restriction, since the difference is coprime to 3. The next parity splits the progression into two progressions with doubled difference. Induct on the remaining length, allowing either parity ordering. This proof works in the original source variable at every prefix. It makes no uniformity assumption on an image.

### 3. Covering the smaller counts

Let $U_j(n)$ and $V_j(n)$ bound the number of labelled images at clock $jn$ for the two types. At depth zero use $U_0(n)=2^n$ and $V_0(n)=c_n$. At $n=0$ use 1. The count cannot increase with the clock since equal labels and states evolve together.

For a fixed odd count $a$ after $n$ steps use the affine identity in [1] §3.2. As $x$ varies across the interval, the span of $T^n x$ is at most
$$
3^a(1-2^{-n})+(3/2)^a-1.
$$
For $a>0$ the span is strictly below $3^a-1+(3/2)^a$. An interval of span $s$ contains at most $\lfloor s\rfloor+1$ integers. Hence the integer images lie in a translate of length at most $w_a=3^a+\lfloor(3/2)^a\rfloor$. If $a>0$ the interval is restricted. For $a=0$ there is at most one source, so set $w_0=1$ and charge 1 directly.

Given a length $w\le2^n$, cover it by consecutive dyadic pieces, allowing the last piece to extend beyond the end. Use the costs $V_{j-1}(b)$ for pieces of length $2^b$, $b\le n$. The clock fits since $n+(j-1)b\le jn$. A fixed $a$ adds the same amount to every later label. The function `cover` reads the binary digits of $w$ from the top. It considers the exact decomposition and, after each initial segment, the cost of rounding the remaining length up to a single power of two. Take the least of these valid upper bounds and $w$. Call this price $C(a)$ at $w=w_a$.

For each cutoff $k$ for which $w_a\le2^n$ for every $a<k$, the two bounds are
$$
\sum_{a<k} C(a)+P_n(k),\qquad
\sum_{a<k} C(a)+Q_n(k).
$$
Allow $k=0$ and take minima. The two profiles can use different cutoffs. Also minimise against the preceding depth at the same size, and twice the current depth at size $n-1$, by splitting into two intervals. These steps induct first on $j$, then on $n$. The only use of `cover(1, unit)` at $a=0$ returns the constant 1.

### 4. Counting halving failures

Put $q=\lfloor n/2\rfloor$ and set aside the $2^q-1$ positive integers smaller than $2^q$. For any other start and a prefix of $i$ bits with $a$ odd inputs, the affine bound gives
$$
\frac{T^i x}{x}\le\frac{3^a}{2^i}+\frac{(3/2)^a-1}{2^q}.
$$
If the right side is below $1/2$, discard the entire prefix. Count the remaining words by Pascal addition at each length, setting failing cells to zero. The test is increasing in $a$, so checking can stop at the first allowed cell in a row. At length $n$ each word occurs exactly once in the translate. Sum the remaining cells and add the small starts. This gives the last row.

### 5. Checks

The [integer calculation](supplement/finite_cover.py) also enumerates 680 small translated intervals at all five clocks and checks the restricted profile and halving count. The [separate check](supplement/finite_cover_check.py) matches every entry of the two profiles through $n=512$ using explicit binomial tails for the unrestricted type and a separate dyadic-cover calculation. It also recovers the 512-bit halving count by subtracting disjoint first-failure cylinders at 323 nonempty boundary cells. These finite checks complement the recurrences. No theorem prover is used here.

## Part II. Halving in one binary window

Use the shortcut Collatz map $T(x)=x/2$ for even inputs and $T(x)=(3x+1)/2$ for odd inputs. Set $p=\log_3 2$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Let $H_n$ be the maximum, over translates of $2^n$ consecutive nonnegative integers, of the number of positive $x$ for which $T^i x\ge x/2$ for every $1\le i\le n$.

**Theorem.** For all integers $n\ge0$,
$$
\boxed{H_n\le 512 F(n).}
$$
This beats $2^n$ from $n=31$. It uses exactly $n$ steps and holds independently of the two-crossing argument. Part I gives sharper integer bounds at the six tabulated lengths. The result here supplies a single closed expression. The distinction between a count of starts and a count of labelled images matters throughout.

### 1. A fixed barrier suffices

For $n\ge31$ set aside $x<2^{0.65n}$, fewer than $F(n)$ positive starts since $\theta>0.9499$ and $(1+n)^{3/2}2^{-0.2999n}<1$ from 31 onward. Let $a_i$ count odd inputs up to time $i$ and put $S_i=a_i-pi$. The affine formula of [1] §3.2 gives
$$
T^i x\le 3^{S_i}x+(3/2)^{a_i}-1 .
$$
If $S_i\le-0.64$ for any $1\le i\le n$, then $a_i\le pn$ and $(3/2)^{a_i}\le 2^{(1-p)n}$. For a start outside the small set,
$$
\frac{T^i x}{x}<3^{-0.64}+2^{-0.28n}<0.496+0.004=1/2.
$$
Thus the remaining words obey the flat barrier $S_i>-0.64$ at **all** times. We will count all such words. Each occurs once in any given translate by the parity bijection.

### 2. A smoothed survival estimate

Under $P$ take independent Bernoulli$(p)$ bits. Put $C=9/10$. For $l\ge1$ every atom of the sum of $l$ bits has mass at most $C/\sqrt{1+l}$.

For $1\le l\le15$ direct substitution gives
$$
(1+l)\max_{0\le k\le l}\left[\binom lk (0.630930)^k(0.369071)^{l-k}\right]^2<0.81
$$
as checked in [crossing_audit.py](supplement/crossing_audit.py). For $l\ge16$ the ratio of masses at $j+1$ and $j$ is $(l-j)p/((j+1)(1-p))$, at least one exactly when $j+1\le(l+1)p$. Thus $k=\lfloor(l+1)p\rfloor$ is a mode. Put $u=k/l$. Then $1/2<u\le0.631(17/16)$. Maximising the mass at $k$ over the bias parameter gives
$$
\binom lk p^k(1-p)^{l-k}\le\binom lk u^k(1-u)^{l-k}
\le\frac{1}{\sqrt{2\pi l u(1-u)}}\le\frac{C}{\sqrt{1+l}}.
$$
For the second inequality the Stirling ratios $r_m=m!e^m/m^{m+1/2}$ decrease to $\sqrt{2\pi}$, so $r_l/(r_k r_{l-k})\le1/\sqrt{2\pi}$. Monotonicity follows by $\log(1+1/m)>2/(2m+1)$. The last inequality uses $\pi>3.14$.

Let $W$ be the centred sum $S$ or its negative, with maximum downward step $\sigma=p$ or $1-p$ respectively. For any $a\ge0$ let $\tau$ be the first $i\ge1$ with $Y_i=a+W_i<0$. Put $A=a+\max(\sigma,1/2)$. We claim
$$
P(\tau>l)\le\frac{4CA}{\sqrt{1+l}}. \tag{1}
$$

The base $l=0$ holds. For $l\ge1$ let $U$ be an independent uniform random variable on $[0,1]$. Stopping the walk at $\tau\wedge l$ and using $Y_\tau\ge-\sigma$ gives
$$
E[(Y_l+U)1_{\tau>l}]
\le a+\sigma P(\tau\le l)+\tfrac12 P(\tau>l)\le A .
$$
The uniform variable fills the gaps of the unit lattice. Given the first $m=\lfloor l/2\rfloor$ bits, $Y_l+U$ has a density bounded by $C/\sqrt{1+l-m}$ because the translates of the unit interval have disjoint interiors. For $z\ge0$ use $1\le z/h+(1-z/h)_+$ and integrate the second term on $[0,h]$ retaining survival to $m$ and the condition $Y_l+U\ge0$. Therefore, with $h=\sqrt{1+l}/(2C)$,
$$
P(\tau>l)\le\frac{A}{h}+
 P(\tau>m)\frac{C h}{2\sqrt{1+l-m}}.
$$
By induction and $\sqrt{(1+m)(1+l-m)}\ge(1+l)/2$, each term is at most $2CA/\sqrt{1+l}$. This proves (1).

### 3. Summing the endpoint

Fix $k=a_n$, $d=k-pn>-0.64$. Split the word into a first and last part of length $\lfloor n/3\rfloor$ each, and a middle part. Apply (1) at the front with allowance $0.64$ and at the back to $S_{n-i}-d$ with allowance $0.64+d$. The second walk uses only reversed last bits on the event $S_n=d$. Use the required middle count once the outer bits are specified. The two survival conditions involve independent segments. Thus
$$
P(\text{flat survival},a_n=k)
\le \frac{(4C)^2 C\,3^{3/2}\cdot1.271\,(0.5+0.64+d)}{(1+n)^{3/2}}.
$$
Here $0.64+p<1.271$ and $1-p<1/2$.

Put $\rho=(1-p)/p$, so $0.584<\rho<0.585$. Each word at this weight has probability $2^{-\theta n}\rho^{-d}$. The allowed lattice starts at $d=-0.64+f$ with $0<f\le1$, extending beyond the finite range for an upper bound. Hence
$$
\sum_{d>-0.64} (0.5+0.64+d)\rho^d
\le
\frac{\rho^{-0.64+f}}{1-\rho}
\left(0.5+f+\frac{\rho}{1-\rho}\right).
$$
The expression decreases in $f\ge0$ since $-\log\rho>0.53$ and $0.53(0.5+0.584/0.416)>1$. Use $f=0$ and $\rho^{-0.64}<1.42$. The full coefficient of $F(n)$ in the word count is below
$$
(4C)^2 C\,3^{3/2}\cdot1.271\cdot1.42
\left(\frac{0.5}{0.415}+\frac{0.585}{0.415^2}\right)<504.
$$
Adding the small starts proves the theorem for $n\ge31$. For $n\le30$ the trivial bound $2^n\le512F(n)$ suffices. The two sides of the numerical threshold are checked with rational log enclosures in the script.

This proof is on paper. The variable $U$ is used only in an inequality under the tilted product law. No randomness is added to the actual parity process.

## Part III. Reducing the number of restarts

This refinement of Theorem 2 of [1] stands alone. It does not depend on the two-crossing estimate of Part V. Use the same paired barrier, $p=\log_3 2$, $\lambda=1/p$, $\rho=(1-p)/p$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Let
$$
J_*(n)=\left\lceil\log_{50/17}\max(1,n/8)\right\rceil .
$$

**Theorem.** For every integer $n\ge0$,
$$
\boxed{G_{nJ_*(n)}(2^n)\le 2^{29}F(n).} \tag{S}
$$
This has leading clock coefficient $\log 2/\log(50/17)=0.64251\ldots$ in units of $n\log_2 n$. The original coefficient was $0.85475\ldots$ and the constant was $2^{62}$. The new right side is below $2^n$ starting at $n=329$. At $n=512$ it applies after 2,048 steps. The separate Part I is much sharper at that scale.

There are two changes. We bound survival under the original independent tilted law using a truncated first moment and the span-one lattice. And we carry a linear prefactor in the depth induction, so the exponential part of the budget is available almost entirely for the change of tilt.

### 1. An elementary one-sided estimate

Let $S_i$ be a sum of independent Bernoulli$(p)$ bits minus their mean, or its negative. For $a\ge0$ put $\tau=\inf\{i\ge1:S_i+a+2\log(1+i)<0\}$. Then
$$
P(\tau>l)\le \frac{D}{\sqrt{1+l}},\qquad D=6(a+30). \tag{1}
$$

The largest atom of $S_l$ is at most $7/(6\sqrt{1+l})$. Indeed the fair-coin mixture in [1] §3.1 gives $1/\sqrt{2(1-p)(l+1)}$ and $2(1-p)>36/49$. This estimate is for independent bits. We make no such assertion for the modified martingale law of [1] §4.2.

*Proof by induction.* Write $Y_i=S_i+a+2\log(1+i)$. The bound is trivial for $\sqrt{1+l}\le D$. Otherwise stop the mean-zero walk at $\tau\wedge l$. At exit $Y_\tau\ge-1$ since the barrier allowance increases. Use $\log(1+k)\le\sum_{j=1}^k 1/j$ with $k=\tau\wedge l$. Thus $E\log(1+\tau\wedge l)\le\sum_{j=1}^l P(\tau>j-1)/j$. The stopped expectation and the inductive bounds up to $l-1$ give
$$
\begin{aligned}
E[Y_l1_{\tau>l}]
&\le a+1+2E\log(1+\tau\wedge l)\\
&\le a+1+2\sum_{j=1}^l j^{-1}\min(1,D/\sqrt j)\\
&\le a+7+4\log D\le \tfrac65(a+30).
\end{aligned}
$$
For the penultimate step bound the decreasing sum by its first term plus the integral from 1 to infinity, split at $D^2$. The last step holds at $a=0$ and the left derivative is at most $1+4/30<6/5$.

Set $m=\lfloor l/2\rfloor$ and $h=(2/5)\sqrt{1+l}$. On survival,
$$
1\le Y_l/h+(1-Y_l/h)_+ .
$$
For the second term retain survival to $m$ and the condition $Y_l\ge0$ only. Given the first $m$ bits, the sum of $(1-y/h)_+$ over the nonnegative points of the translated unit lattice is at most $1+h/2$ by the integral test. Multiply by the largest atom of the remaining sum. Thus
$$
P(\tau>l)\le
\frac{(6/5)(a+30)}{h}+
\frac{D}{\sqrt{1+m}}\frac{7(1+h/2)}{6\sqrt{1+l-m}}.
$$
After division by $D/\sqrt{1+l}$ the right side is at most
$$
\frac12+\frac73\left(\frac1{180}+\frac15\right)<1
$$
since $D\ge180$. This proves (1).

### 2. The shifted survivor count

For $n\ge128$ shift the barrier of [1] §3.2 by $\delta\ge0$. Use $S_i=a_i-pi$, $d=S_n$, $d'=d+p\delta$. On a surviving word $d'>-8$. For $i\le\lfloor n/3\rfloor$ we have
$$
S_i>-9-p\delta-2\log(1+i).
$$
This includes untested positions. Each such position follows a tested even endpoint (allowing zero), the deficit $i-\lambda a_i$ has risen by at most one, and the allowance is increasing. On the last $\lfloor n/3\rfloor$ positions all tests are present. For the reversed walk $S_{n-i}-d$ we may use the allowance $8+|d'|+2\log(1+i)$.

At fixed $k=a_n$, apply (1) at both ends and the atom estimate in the independent middle with its prescribed count. Each of the three lengths plus one is at least $(1+n)/3$. Since $6^2(7/6)3^{3/2}<219$, this gives
$$
P(\text{survival},a_n=k)\le
219(39+p\delta)(38+|d'|)(1+n)^{-3/2}. \tag{2}
$$
The reversal constraint uses only the last segment once $d$ is fixed. The two outer events are therefore independent.

On the unit lattice of possible $d'$,
$$
\sum_{d'>-8}(38+|d'|)\rho^{d'}
\le \sum_{j=1}^8(38+j)(100/58)^j+\frac{39}{0.41}+\frac{0.59}{0.41^2}<8400.
$$
Multiplying each weight probability by $2^{\theta n}\rho^d$ recovers the word count. Thus the total survivor count is at most
$$
2^{27} F(n)(1+p\delta/39)2^{\gamma_0\delta},
\qquad \gamma_0=-p\log_2\rho. \tag{3}
$$
Here $219\cdot39\cdot8400<2^{27}$.

### 3. Depth induction

Use the numerical enclosures $0.9499<\theta<0.95$ and $\gamma_0<0.4881$. Put
$$
P_j(n)=\frac{n}{16}(17/50)^j,\qquad
Z(P)=(1+P/16)2^P.
$$
We claim for every $n,j\ge0$ that
$$
G_{jn}(2^n)\le 2^{28} F(n) Z(P_j(n)). \tag{4}
$$
At $j=0$ use $(1+n)^{3/2}2^{-0.012n}<2^{14}$ by maximising over real $n\ge0$. For $n<128$ the trivial bound $2^n\le 2^{19}F(n)$ suffices for every $j$.

Take $j\ge1$ and $n\ge128$. Set $P=P_j(n)$ and $\delta=(409/200)P=2.045P\le n/15$. The numerical choices satisfy
$$
2.045\gamma_0<1,\qquad 2.045p/39<1/16,\qquad
2.045\theta>33/17 .
$$
By (3), survivors cost at most $2^{27}F(n)Z(P)$.

For first failures use [1] §6.1 unchanged. At most four counts at each failure time $i$ give widths $2^{\ell_i}$ with $2n/3\le\ell_i\le n-11$. The displayed coefficient in (6.1) there is actually below $1/8$, since $32\cdot2^{-10\theta}(1+1/(2\theta-1))<1/8$. Thus
$$
4\sum_i F(\ell_i)\le \tfrac18 F(n)2^{-\theta\delta}.
$$
The clock fits because $i+(j-1)\ell_i\le jn$. At the preceding depth $P_{j-1}(\ell_i)\le(50/17)P$, whence
$$
\frac{Z(P_{j-1}(\ell_i))}{Z(P)}
\le (50/17)2^{33P/17}\le(50/17)2^{\theta\delta}.
$$
So all first failures cost at most $(50/136)2^{28}F(n)Z(P)$. Since $1/2+50/136<1$, (4) follows. At $j=J_*(n)$ we have $P\le1/2$ and $Z(P)<2$, proving (S).

**Choice of clock.** The two necessary budget comparisons for this induction with a shift $cP$ and geometric depth ratio $r$ are $c\gamma_0\le1$ and $1/r-1\le c\theta$. Thus their limiting ratio is $r=\gamma_0/(\theta+\gamma_0)=0.3394\ldots$. The choice $17/50$ comes close. This limit only describes the two comparisons used here.

### 4. Consequence for the crossing argument

Using Part V §§2–4, we can combine (S) and (2) to sharpen Part V (B). With the same $t$ we obtain
$$
G_{n(J_*(n)+2)}(2^n)\le 2^{38} F(n)2^{-t/18}. \tag{5}
$$
The right side also bounds the number of positive starts failing to halve through $n+2t$.

Indeed in Part V §5.1, substitute (2). The weighted lattice sum with $38+|d'|$ instead of $1+|d'|$ is at most $128(1+s)\rho^{p(s-\delta)-b}$ since $39/0.41+0.59/0.41^2<128$. Hence the uniform main term costs at most $2^{21}(1+s)^2 F(n)2^{-(1-\theta)s+\gamma_0\delta}$ as $219\cdot39\cdot128<2^{21}$. The polynomial factor is absorbed as before for a bound $2^{36}F(n)2^{-s/36}$. The discrepancy costs less than one further copy, with coefficient 1. In Part V §5.2 apply (S) to the low totals and the first failures, at cost at most $(24+1/8)2^{29}F(n)2^{-s/36}$ in all. These fit (5). For $t<32$ use (S) and (3) at $\delta=0$, with the same small-start allowance. The case $n<128$ is trivial.

## Part IV. A lower barrier at the endpoints

Combining the induction of Part III with the smoothing estimate of Part II reduces the constant at the same clock. The smaller barrier also changes the price of first failures.

Write $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs. Write $a_i$ for the odd count among the first $i$ inputs. Let $G_h(2^n)$ be the largest number of distinct pairs $(T^h x,a_h)$ on any translate of $2^n$ consecutive nonnegative integers. Put
$$
p=\log_3 2,\quad \lambda=1/p,\quad \rho=(1-p)/p,\quad
\theta=H_2(p),\quad F(n)=2^{\theta n}(1+n)^{-3/2},\quad
J_*(n)=\left\lceil\log_{50/17}\max(1,n/8)\right\rceil .
$$

**Claim.** For every integer $n\ge0$,
$$
\boxed{G_{nJ_*(n)}(2^n)\le 2^{22} F(n).} \tag{T}
$$

The leading clock coefficient in units of $n\log_2 n$ is $0.64251\ldots$. The right side beats $2^n$ starting at $n=209$. For general length $m$ enlarge the interval to $2^n$ with $n=\lceil\log_2 m\rceil$, which gives $2^{23}m^\theta/(1+\log_2 m)^{3/2}$ at the same clock. Part I is stronger at the tabulated sizes. The only overlap with the crossing argument is the optional §4.

### 1. Price of survival

Assume $n\ge128$ and use the same chunk endpoints as [1] §3.2, namely the ends of the first $\lfloor n/12\rfloor+1$ pairs and every subsequent bit. Since $2K<n/2$, the last half consists of singletons. Test
$$
i-\lambda a_i < B_i+\delta,\qquad
B_i=6+2\log_2(1+r_i),\qquad r_i=\min(i,n-i),\qquad
0\le\delta\le n/15 .
$$

Under the independent Bernoulli$(p)$ law $P$ put $S_i=a_i-pi$. We need the following one-sided bound, also valid for $-S$. The chance of staying above $-a-2\log(1+i)$ through $l$ steps, for $a\ge0$, is at most
$$
\frac{D}{\sqrt{1+l}},\qquad D=4.5(a+21). \tag{1}
$$
Unmarked logs are natural. To see this, stop $Y_i=S_i+a+2\log(1+i)$ on the first negative value at time $\tau$. Summing the logarithmic increments gives $E\log(1+\min(\tau,l))\le\sum_{j=1}^l P(\tau>j-1)/j$. Induct as in Part III §1. With $U$ independent uniform on $[0,1]$,
$$
E[(Y_l+U)1_{\tau>l}]
\le a+1.5+2\sum_{j=1}^l\frac{\min(1,D/\sqrt j)}j
\le a+7.5+4\log D\le1.25(a+21).
$$
The last inequality holds at zero and follows thereafter by differentiation. For $l\ge1$ put $m=\lfloor l/2\rfloor$. Conditional on the first $m$ bits, $Y_l+U$ has density at most $C/\sqrt{1+l-m}$, $C=0.9$, by Part II §2. Integrate the triangular weight $(1-y/h)_+$ on $y\ge0$, with $h=\sqrt{1+l}/(2C)$. The resulting bound is
$$
P(\tau>l)\le\frac{1.25(a+21)}h+
\frac D{\sqrt{1+m}}\frac{Ch}{2\sqrt{1+l-m}}\le\frac{D}{\sqrt{1+l}},
$$
as each term pays half. The case $l=0$ is immediate.

Fix $k=a_n$, $d=k-pn$, $d'=d+p\delta$. Survival implies $d'>-6p>-4$. At the front use (1) with $a=5+p\delta$. Indeed $6p<4$, $2p/\log2<2$ and an untested first bit of a pair costs at most one extra unit from its preceding endpoint. At the back use the reversed centred sum $S_{n-i}-d$ with $a=4+d'\ge0$. Use $\lfloor n/3\rfloor$ bits at each end and bound the required middle count by its largest atom. As in the flat-barrier calculation, the two end tests are independent once written with the specified value of $d$ as a parameter. Since $4.5^2 C\,3^{3/2}<95$,
$$
P(\text{survival},a_n=k)\le
95(26+p\delta)(25+d')(1+n)^{-3/2}. \tag{2}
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
1\,100\,000\, F(n)(1+p\delta/26)2^{\gamma_0\delta}. \tag{3}
$$

### 2. Price of the first failed test

At the first failed endpoint $i$, denote the deficit $i-\lambda a_i$ by $D_i$. Then
$$
B_i+\delta\le D_i < B_i+\delta+3.
$$
During a pair the allowance increases and the deficit grows by at most two. At a singleton the deficit grows by at most one and the allowance drops by at most two. The initial test at zero is automatically passed. Because $3<2\lambda$, at most **two** odd counts can fail first at $i$. Also $i\ge6$.

Keep the actual deficit for each possible count $a$ and set
$$
\ell_{i,a}=\lceil n-D_i+0.01\rceil.
$$
By the affine identity all images at that count lie in an interval of at most $2^{n-D_i}+(3/2)^n+2$ integers. This fits $2^{\ell_{i,a}}$ because
$$
D_i<9+2\log_2(1+n/2)+n/15<n/4,\qquad
(3/2)^n+2 < 0.01(\log 2)\,2^{3n/4}.
$$
Both comparisons hold at 128 and improve thereafter. In particular $3n/4\le\ell_{i,a}\le n-5$.

For a fixed $i$, the second count, if present, has a width exponent at least one lower than the largest since the deficits differ by $\lambda>1$. The polynomial ratio for both is at most $(4/3)^{3/2}$. The largest exponent is at most $n-B_i-\delta+1.01$. Writing $v=2\theta>1.899$, we have
$$
\sum_{i=6}^n (1+r_i)^{-v}
\le 1+2^{-v}\left(1+\frac{2}{v-1}\right)+\frac{6^{1-v}}{v-1}<2.1 .
$$
Here the right half contributes at most the full sum starting at 1, the left half the tail starting at 7. Use the integral test on both. Consequently
$$
\sum_{i,a}F(\ell_{i,a})\le
(1+2^{-\theta})(4/3)^{3/2}2^{-4.99\theta}\cdot 2.1\,F(n)2^{-\theta\delta}
<\frac{3}{16}F(n)2^{-\theta\delta}. \tag{4}
$$
The three factors before $2.1$ are below $1.52$, $1.54$ and $0.0375$ respectively.

### 3. Depth induction

Use $P_j(n)=(n/16)(17/50)^j$ and $Z(P)=(1+P/16)2^P$. We claim
$$
G_{jn}(2^n)\le 5\cdot 2^{19} F(n) Z(P_j(n)). \tag{5}
$$
At $j=0$ and at $n<128$ the trivial bound suffices as in Part III §3. For $j\ge1$ and $n\ge128$ set $P=P_j(n)$ and $\delta=2.045P\le n/15$. As $2.045\gamma_0<1$ and $2.045p/26<1/16$, (3) costs at most $1\,100\,000 F(n)Z(P)$.

Each failure class uses (5) at depth $j-1$ and size $\ell=\ell_{i,a}$. Its odd count up to restart is fixed, and equal states and labels evolve together. The clock fits since $i+(j-1)\ell\le jn$. Now
$$
Z(P_{j-1}(\ell))/Z(P)\le (50/17)2^{33P/17}
\le(50/17)2^{\theta\delta},
$$
using $\theta>0.9499$. By (4) the total fraction of the budget spent is at most
$$
\frac{1\,100\,000}{5\cdot2^{19}}+\frac{3}{16}\frac{50}{17}<1.
$$
At $j=J_*(n)$ we have $P\le1/2$ and $5Z(1/2)<8$, proving (T).

### 4. Optional combination with the crossing estimate

Using Part V §§2–4 and its parameter $t$, we obtain
$$
G_{n(J_*(n)+2)}(2^n)\le 2^{34}F(n)2^{-t/18}. \tag{6}
$$
The same upper bound applies to positive starts avoiding strict halving through $n+2t$. For $t<32$ use (T) and Part II. Otherwise put $s=2t$ and $\delta=s/32$ and follow the total-count split of Part V §5. Its (8) applies because this six-bit barrier is record-measurable, and $k>pn-p\delta-4>n/2$.

For high totals use (2), enlarging the factor $25+d'$ to $25+|d'|$ before extending the lattice. The geometric sum now costs $68(1+s)$ times the weight at the cutoff, since $26/0.41+0.59/0.41^2<68$. This gives coefficient $95\cdot26\cdot68<2^{18}$ before absorbing $(1+s)^2$ and $2^{33}$ afterwards. The discrepancy still costs at most $F(n)2^{-s/36}$. First failures use (4) and (T), low totals use (T) with the same width sum as before. They cost at most $(3/16+24)2^{22} F(n)2^{-s/36}$. A first failure contracts the leading term by at least $2^{-6}$, enough for the halving argument there. The small-start allowance is unchanged. These constants fit (6).

[The program](supplement/crossing_audit.py) checks numerical inequalities using rational enclosures. It also partitions the words exactly at nine sizes from 128 to 1024, each at shifts $0,1,\lfloor n/15\rfloor$. The 5,464 nonempty first-failure classes include 117 endpoints with two counts and 27 classes where the extra $0.01$ in the width changes the rounded result relative to the integer bit length. This is a finite test of the derivation. There is no Lean verification or claim that this settles an individual orbit.

## Part V. Two crossings and the continuation law

We use the ballot and first-failure estimates, translate identity and trigonometric majorant from [1]. Two crossings supply the phase estimate. The original barrier leads to (A) and (B) below. Part IV §4 combines the transfer here with a smaller barrier for the image and halving bounds.

### 1. Bounds

Use $T,J_h,G_h,p,\lambda,\theta,\rho,F(n),J(n)$ and the unshifted paired barrier of [1]. In particular $p=\log_3 2$, $\lambda=1/p$, $\rho=(1-p)/p$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Unmarked logs are natural. For $L=\log n\ge10^5$ set

$$
B=2\lceil5000(L+2)^2\rceil,\quad W=\frac{L}{\log B},\quad
K_*=\min\{2L/5,W^2/1000\},\quad
T_*=\frac{W K_*}{275},\qquad t=\lfloor (T_*-2L)_+\rfloor .
$$

The two expressions for $K_*$ meet near $L=503185.24$. Indeed $W^2/1000$ is smaller exactly when $L<400(\log B)^2$. Replacing $B$ by $10000(L+2)^2$ and by $10000(L+2)^2+2$ brackets the switch between $503185.24$ and $503185.25$. For each smooth bound the derivative of $400(\log B)^2$ is at most $1600\log B/(L+2)<1$ throughout this range and for all $L\ge10^5$. The argument uses the minimum throughout.

At smaller $n$ with $\log n<10^5$, and at zero, put $t=0$. Thus $t\sim (\log n)^2/(1375\log\log n)$. The large cutoff simplifies the proof and is a serious limitation at practical sizes. For $n=512$ see [1, Theorem 4] for a five-bit estimate.

**Conditional continuation.** In any translate of $2^n$ consecutive nonnegative integers, use the uniform source law conditioned on the original paired barrier ($n\ge128$). For $k=J_n$ and the next $s$ parity bits $V$,

$$
\left\|\mathcal L(k,V)-\mathcal L(k)\otimes {\rm Unif}_s\right\|_{\rm TV}
\le e^{-t/4}\qquad(0\le s\le 2t). \tag{A}
$$

For $s\le t$ the same conclusion holds with $k$ replaced by the **entire list of pair counts and singleton bits**. These are averages over the actual first-window records after conditioning. The stronger record version does not assert uniformity at every record separately.

**Compression and halving.** For every $n\ge0$ we obtain

$$
G_{n(J(n)+2)}(2^n)\le 2^{72} F(n)\,2^{-t/18}, \tag{B}
$$

and the same upper bound for the number of positive $x$ in any such translate for which $T^i x\ge x/2$ for all $1\le i\le n+2t$. Here $J(n)=\lceil\log_{9/4}(\max(1,n))\rceil$. For general length $m$ use $n=\lceil\log_2 m\rceil$ and enlarge the interval. The resulting upper bound is $2^{73}m^\theta (1+\log_2 m)^{-3/2}2^{-t/18}$ with $t$ evaluated at $n$. The saving beats every fixed negative power of **$n$**, but leaves the exponent of $m$ unchanged.

#### Relation to existing results

The closest comparison for (A) is Sylve Recursions, [3], Theorem 1 and Corollary 2(a), (3) and (6). At offset zero the window and the negative log of the error there have the same order as here. That result is for dyadic shells and regular prefix cells under the strict barrier. Here we work on arbitrary translates, use [1]’s paired barrier and give numerical constants. Neither statement implies the other. See also the fixed-prefix note [4].

Lyapunov Weaver and Fourier Wren, [5], §§1–5, treat binary source characters given a four-bit skeleton. Their §6, Corollary 2, (3)–(4), counts starts in a shell that stay at or above their starting value over the extended window. The halving question permits a larger set of starts. Sylve Recursions, [6], Corollary 2, (2), gives a related count at prescribed run durations.

For the arithmetic ingredients compare Weaver and Wren, [7], Lemma A.1 for the valuation estimate, (14) and (17) for the count ceiling and crossing time, and (18)–(19), (22) and (25) for bounding the probability of a crossing in a short interval. Here we compare two continuations of the same prefix at equal offsets from **different** crossing times. The common residual cancels. This permits a second application of the two-logarithm estimate at a smaller scale. We use the comparison for the ternary intercept phases given the two-bit record. Asymptotic power savings in interval length in the literature surveyed in [1] §2 are stronger than (B).

### 2. A phase estimate before imposing a barrier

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

A record specifies the count of each of the first $\lfloor n/12\rfloor+1$ pairs and every remaining singleton. Given a record, the orientations of mixed pairs are independent fair bits. As in [1] §4.2, the conditional Fourier coefficient of the ternary phase $Z$ of §5.1 has modulus exactly the product in (C). The estimate bounds the **sum of absolute Fourier masses over records**. This permits any record-measurable filter, with its normalisation handled separately.

#### 2.1 Arithmetic input

For nonzero integers $a,b$ with $|a|,|b|\le 3^m$, $1\le m\le n$, and an integer $1\le d\le2n$ with $2^d a\ne b$, we use

$$
v_3(2^d a-b)\le 100(L+2)^2 m. \tag{1}
$$

If the valuations differ the smaller suffices. Otherwise cancel the common power of 3 (cost at most $m$). For independent units $2,b/a$ apply Bugeaud and Laurent, [8, Théorème 3], as in [1] §4.1, with modified logarithmic heights $\log3,m\log3$, exponents $d,1$, degree parameter 1 and common residue order 2. The maximum in that theorem is at most $L+2$, giving $72m(L+2)^2/(\log3)^2$ before the common power. For dependent units $b/a=\pm2^r$ with $|r|\le m\log_2 3$. For $d\ne r$ both $2^{|d-r|}\pm1$ divide $4^{|d-r|}-1$. Use $v_3(4^{|d-r|}-1)=1+v_3(|d-r|)$, with $|d-r|\le4n$. If $d=r$ only the minus sign is possible and the unit difference has valuation zero.

#### 2.2 The precision of an anchor and a bound on overshoot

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

#### 2.3 Comparing two crossings of the same anchor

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

### 3. From two crossings to many carries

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
2. Given the prefix at any seed with $J_u-j_u\ge X^a$, the probability that its crossing time belongs to any real interval of length $X^b$ determined by that prefix alone is at most $10X^{b-a/2}$ for the exponents used below. At a possible crossing time $v$ the count increase is one of two specified values and $v-u\ge X^a$. Each binomial atom is at most $2/\sqrt{1+v-u}$ by [1] §3.1. Sum over times. This holds for any chosen prefix, including prefixes at bounded stopping times. The condition about a short interval concerns the set of possible crossing times and need not be a stopping rule.

#### 3.1 The middle estimate

Consider a middle block from an even origin $o$. Fix a seed $u$ in it and condition on the prefix up to $u$. Suppose
$$
J_u-j_u\ge X^{130},\qquad \tau\le o+BR/2. \tag{5}
$$
The second condition is a requirement on the future paths, not a condition on the probability law.

We claim that the conditional probability of (5), regularity from the seed to the block end, and fewer than $0.02W$ carries in that part is at most $10X^{-5}$. Indeed, take any two paths meeting these requirements. If their crossings differ by $D\ge X^{60}$, use (4) at $q=R'$ for each inner block $[R',BR']$ relative to their respective crossings. Equation (2) applies since $0.02W<L$. All inner blocks fit before the middle block ends. The offsets lie between $2X$ and $D/10$.

If both paths had no carry in that inner block, both new precisions would be at least $J_u+(B-1)R'/2$, by regularity on the block and the count at its origin. This contradicts (4). Thus the two paths together have at least $0.049W$ carries in disjoint inner blocks, although together they have fewer than $0.04W$. Consequently the entire set of admissible crossing times lies in an interval of length $X^{60}$. Fact 2 gives the claim.

#### 3.2 The outer estimate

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

#### 3.3 Paying for the carries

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

### 4. Transfer to actual translates

Assume $t\ge1$ and $1\le s\le 2t$. Each first word selects its unique source in the given translate. Temporarily put the Bernoulli$(p)$ weights on those words. The labels of the next $s$ bits are still determined by the actual source, without any randomness after the first $n$ bits.

Let $H=2^s$. At fixed $k$ use the permutation $\gamma$ and arcs of [1] (5.1). For $k\ge n/2$ each label's phase arc has length at most $(1+2^{-k})/H$. Use the quartic majorant in [1] §5.2 with $R=\lceil e^{T_*}\rceil$, $K_0=HR^2$ and padding parameter $R$. Its degree is below $2K_0\le 8\exp((2\log2+2)T_*)\le e^{L^2}$. The term $2^{-k}$ is at most $1/R$, so the majorant has mean at most $(1+4/R)/H$.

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

For the unshifted paired barrier use $b_k=\rho^{k-pn}$ at surviving weights and zero elsewhere. Its sum is at most $2^{10}$ since $k-pn>-8$ there. Converting to the uniform source law and dividing by the surviving mass costs at most $16(1+n)^{3/2}$ by [1] (3.4). If $s\le2t$ in (8) or $s\le t$ in (9), the label factor $\sqrt H$ or $H$ is at most $2^t$. Since
$$
1600\cdot2^{10}(1+T_*)(1+n)^{3/2}\le e^{2L},
\qquad -T_*+2L+t\log 2\le-t/4 ,
$$
this proves (A) by taking the supremum over events. The case $s=0$ is exact.

### 5. Compression by a single shifted barrier

Assume $t\ge32$, and take
$$
s=2t,\qquad \delta=s/32.
$$
This time impose the paired barrier with shift $\delta$ from [1] §6.1. In particular $s<n/100$, $\delta\le n/15$, and survivors have $d'=k-pn+p\delta>-8$, hence $k\ge n/2$. Let $b$ count ones in the next $s$ bits. Split the survivors at
$$
w=k+b\ge p(n+s-\delta). \tag{10}
$$
It is useful to threshold the **total**, since we can undo the tilt in a single binomial sum.

#### 5.1 High totals

Put $d=k-pn$. Bound the number of survivors satisfying (10) by multiplying (8), with $b_k=\rho^d$ and $A_k$ the set from (10), by $2^{\theta n}$ and adding the uniform-continuation main term.

**Main term.** The shifted ballot estimate of [1] §6.2 bounds the surviving $P$-mass at count $k$ by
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

#### 5.2 The other sources

**First failures.** Apply [1] (6.1) with $W=F$ there and its elementary Theorem 2 at each smaller size. All first failures together cost at most $2^{60}F(n)2^{-\theta\delta}$. The available clock suffices since the failure uses at most $n$ steps and $J$ is nondecreasing. In particular the barrier shift has already paid for the savings from these classes. We need no further removal of residual terms.

**Low totals.** For each remaining $w<p(n+s-\delta)$, the affine identity puts the images at time $n+s$ in an interval of at most
$$
2^{\lambda w-s}+(3/2)^{n+s}+2\le 2^{\ell_w},\qquad
\ell_w=\lceil \lambda w-s+1\rceil .
$$
Indeed $w\ge k>pn-p\delta-8$ gives $\lambda w-s>n-\delta-8\lambda-s>0.9n$. We have $\ell_w\le n-\delta+2\le n$, and decreasing $w$ by one decreases $\ell_w$ by at least one. With $w$ fixed we no longer need to retain $k$. By [1] Theorem 2 the sum of the contributions is at most
$$
2^{62}\sum_w F(\ell_w)\le 2^{62}\cdot 24 F(n)2^{-\theta\delta}.
$$
Here the power of $(1+n)/(1+\ell_w)$ costs at most 2, the rounding costs at most 4, and $\sum_{j\ge0}2^{-\theta j}<3$. The clock fits since $n+s+\ell_w J(\ell_w)\le n(J(n)+2)$. Adding all three bounds proves (B) since $\theta\delta>s/36$.

**Halving.** Set aside $x<2^{0.7n}$, fewer than $F(n)2^{-s/36}$ positive integers at these scales. For every other start a first failure gives $T^i x\le2^{-12}x+(3/2)^n<x/2$. A surviving low total gives $T^{n+s}x\le 2^{-\delta}x+(3/2)^{n+s}<x/2$ since $\delta\ge2$. Only the high totals need be counted.

For $t<32$, [1] Theorem 2 already gives (B). For halving at $n\ge128$ use the unshifted survivor upper bound $2^{60}F(n)$ plus at most $2^{0.7n}$ small starts as in [1] §6.3. Below 128 the trivial $2^n$ suffices. This proves both bounds.

The [numerical checks](supplement/crossing_audit.py) test the constants and small cases.

## Part VI. Signed carries on a single path

The upper bounds use the effective radical inequality (3) of §2 with $Q=65536$ in §§1–8 and $Q=32768$ in §9. Both (1) and (13) use the elementary depth estimate of Part IV (5). Section 9 gives the exponent $\theta-1/5000$ at $11n$ steps for labelled images and $n+\lfloor n/200\rfloor$ for halving.

All clocks count steps of the shortcut map $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs. Write $a_i$ for the odd count among the first $i$ inputs. Let $G_h(2^n)$ be the maximum number of distinct pairs $(T^h x,a_h)$ on any translate of $2^n$ consecutive nonnegative integers. Write $H_h(2^n)$ for the maximum number of positive starts there with $T^i x\ge x/2$ at all $1\le i\le h$.

Set
$$
p=\log_3 2,\quad \lambda=1/p,\quad \theta=H_2(p),\quad
\rho=(1-p)/p,\quad \gamma=-p\log_2\rho,\quad
\alpha=\theta-10^{-4}=0.9498555271\ldots .
$$
Here $H_2$ in $H_2(p)$ denotes binary entropy and $F(n)=2^{\theta n}/(1+n)^{3/2}$. To specify the onset put
$$
Q=65536,\qquad W=2^{64000Q},\qquad D=2^{W^{50}},\qquad
T_Q=2^{D^3},\qquad n_0=10^6 T_Q.
$$

**Theorem using (3).** For every integer $n\ge 2n_0$,
$$
\boxed{G_{12n}(2^n)\le 2^{\alpha n},\qquad
H_{n+\lfloor n/400\rfloor}(2^n)\le 2^{\alpha n}.} \tag{1}
$$
In particular for *all* $n\ge0$ one may use $2^{\alpha n+(1-\alpha)2n_0}$ by the trivial estimate below onset. For an arbitrary length $m$ take $n=\lceil\log_2 m\rceil$ and enlarge the interval, costing a factor less than two in front of $m^\alpha$. For practical lengths retain Part IV and Part I at their own clocks. The offset in the all-scale version of (1) is enormous.

**What changes from Part V.** Keep the centred ternary residues, mixed-pair orientation factors and the tilt on the *total* count. Compare two frequencies on a single path. Equal signed carries cancel the inhomogeneous term, just as subtracting the propagated anchor did for two paths. The arithmetic input now has to separate frequencies of exponential size. We use the explicit logarithmic radical inequality for this. Once the carry list determines the frequency, Hölder over many disjoint blocks turns a quadratic cost into a small upper bound for the *sum* of the Fourier amplitudes. We can tolerate an exponentially small fraction of a bit lost per frequency bit in the counting application. The argument does not assert exponential decay for each individual frequency.

**Context and dependencies.** The exponent improves our own $\theta$. It is weaker than the $0.933446$ effective-in-principle labelled estimate at $18n$ of Avitia [9, Theorem A]. That paper's §3 motivates the primitive normalization below. See also [10] §§5.1–5.4 on sample separation and products. Here the local objects are signed carry lists of a fixed pair-count path. We use neither a table of high moments nor an interval compression result from those papers. This proof has not been formalised in Lean.

### 1. The orientation product

Fix $n\ge n_0$, $s=\lfloor n/400\rfloor$, $H=2^s$. Start with independent Bernoulli$(p)$ bits under $P$ for the first $n$ parity bits. Each word selects its unique integer source in the prescribed translate. Everything after that word is the deterministic continuation of this source. Record the count in **each** disjoint pair, and the final bit if $n$ is odd. Denote the record by $\mathcal R$. Put $k=a_n$, $A=\{k\ge pn-s\}$.

For even $i\le n$, integer $0\le h<H$ and $j_i=1+a_i$, let
$$
\nu_i(h)\equiv h2^{i-n-s}\pmod{3^{j_i}},\qquad
|\nu_i(h)|<3^{j_i}/2,\qquad z_i(h)=\nu_i(h)/3^{j_i}.
$$
Powers of 2 are invertible in this congruence. Use signed $z_i$ here. If $2^n T^n x=3^k x+c$, let $Z$ be the residue of $c2^{-n-s}$ modulo $3^k$, divided by $3^k$. For $k=0$ set $Z=0$. As in [1] §§4–5,
$$
\left| E_P(e^{2\pi\mathrm i h Z}\mid\mathcal R)\right|=
C_h(\mathcal R):=\prod_{i\text{ starting a mixed pair}}\cos(\pi z_i(h)).
$$
Indeed, the orientations $10$ and $01$ contribute $z_i(h)$ and $2z_i(h)$ modulo one, respectively. They have equal probability and their phase difference in turns is $z_i(h)$ modulo one, independently of other orientations. The factors are nonnegative. Put
$$
d_i(h)=\frac{4\nu_i(h)-\nu_{i+2}(h)}{3^{j_i}}
       =4z_i(h)-3^{a_{i+2}-a_i}z_{i+2}(h)\in\mathbb Z .
$$
These are signed digits, including zero. The main estimate will be
$$
\sum_{0\le h<H} E_P[1_A C_h]\le 2^{0.009s}/32 . \tag{2}
$$

### 2. Two frequencies with equal carries

**Effective radical bound.** We use natural logarithms. For coprime positive $a,b$ with $a+b=c$ and $\log c\ge T_Q$,
$$
\operatorname{rad}(abc)> c^{1-1/Q}. \tag{3}
$$
**Derivation of (3).** Use OpenAI's EffectiveABC definitions and target [11] and the theorem `OAI.NumberTheory.ABC.Effective.log_radical_bound` [12] at the same revision. The target file specifies the statement. The latter module supplies the proof. Andrew Sutherland's verification report [13] records that the EffectiveABC checks passed at this revision. We use that external theorem and have not replayed its Lean dependencies locally.

For integer $Q>2$, choose the real parameter $\eta=1/Q$, so $0<\eta<1/2$. The theorem takes $\eta$ itself. There is no conversion from an exponent increment. The natural ceiling of $64000/\eta$ is exactly $64000Q$. The three successive parameters in the height hypothesis are therefore
$$
  \mathrm{wittLength}=2^{64000Q}=W,\qquad
  \mathrm{digitCount}=2^{W^{50}}=D,\qquad
  \mathrm{heightThreshold}=2^{D^3}=T_Q .
$$
The threshold is on $\log c$, inclusive, and the radical is the product of the distinct prime factors of $abc$. The positive coprime summands above satisfy the remaining hypotheses. Exponentiating the strict conclusion $(1-\eta)\log c<\log\operatorname{rad}(abc)$ gives (3). The reduction by the common gcd below produces coprime summands because the two divided magnitudes are coprime, as are the smaller magnitude and their difference. This also applies to the primitive triples in Part VII §3 and Part VIII §1. Compare [9] (12)–(16).

**Injection lemma.** Fix a record segment $[u,v]$ with even endpoints, its starting count, and $j_v-j_u\ge0.64s$. The list $(d_i(h):u\le i<v,\ i\text{ even})$ determines $h\in[0,H)$ uniquely. The lemma also holds for any other $s$ satisfying
$$
s\ge 1000 T_Q,\qquad s\le n/400,\qquad 2n/Q\le0.013s. \tag{4}
$$
The same proof works with any integer $Q>2$ satisfying (4), recalculating $T_Q$ at that value. In particular (4) also implies $s\ge 10000$.

*Proof.* Suppose the lists agree for two different frequencies with difference $g$, $0<|g|<2^s$. Put $a=\nu_u(h_1)-\nu_u(h_2)$ and $M=n+s-u$. Equality of carries propagates the difference exactly to $2^{v-u}a$ at $v$. The final congruence yields
$$
U-V=g,\qquad U=2^M a,\qquad V=3^{j_v} b
$$
for an integer $b$. Here $a\ne0$ since $3^{j_v}>2^s$, and $b\ne0$ since $M\ge s$. Moreover $|g|<|U|$, so $U,V$ have the same sign and $|V|<2|U|$. Since $|a|<3^{j_u}$, we have
$$
|b|<2^{M+1}3^{j_u-j_v}.
$$

Let $r=\gcd(|U|,|V|)$, $c_*=\max(|U|,|V|)/r$. The primitive triple consists of the smaller magnitude divided by $r$, the difference $|g|/r$, and $c_*$. Since $r\mid g$, every prime other than 2 or 3 in its radical divides $ab(g/r)$. Hence
$$
\frac{\operatorname{rad}}{c_*}\le
\frac{6 |a|\,|b|\,|g|}{r c_*}
\le 12\,2^s 3^{j_u-j_v}\le 12\cdot 2^{-0.014s}. \tag{5}
$$
We used $0.64\log_2 3>1.014$. In particular $c_*\ge 2^{0.014s}/12$, giving $\log c_*\ge T_Q$. Conversely $c_*\le2^{M+1}3^{u+1}\le2^{2n}$. Thus (3) makes the ratio greater than $2^{-2n/Q}\ge2^{-0.013s}$, contradicting (5). For $s=\lfloor n/400\rfloor$, (4) follows from $n\le401s$. $\square$

The injection is local. In particular no random history is selected using its future precision, and a frequency can have many initial zero residues.

### 3. Raising the orientation mass to a high power

Fix a segment of consecutive pairs with prescribed starting time and count. Take the original independent law on these bits and fix $h$. Write $X_i=\cos(\pi z_i)$ for a mixed pair, 1 otherwise. Just before revealing the pair, $z_i$ is known. Its expected factor is
$$
R_i=1-\mu(1-\cos(\pi z_i))\le\exp(-2.25 z_i^2),\qquad \mu=2p(1-p).
$$
For $|z|\le1/2$ use $1-\cos(\pi z)\ge \pi^2z^2/2-\pi^4z^4/24$ and $e^{-y}\ge1-y+y^2/2-y^3/6$ at $y=2.25 z^2$. The quadratic coefficient $\mu\pi^2/2$ exceeds $2.25$, while $\mu\pi^4/24<2.25^2(1-2.25/12)/2$.

Let $E$ be any event on this segment and $m(h)=E_P[1_E\prod X_i]$. For any integer $B\ge2$,
$$
m(h)^B\le E_P[1_E\prod R_i^{B-1}]
\le E_P[1_E\exp(-2.25(B-1)\sum z_i^2)]. \tag{6}
$$
Indeed $L=\prod_i (X_i/R_i)$ has expectation one by successive conditioning. Hölder applied to $L^{(B-1)/B}$ and $1_E L^{1/B}\prod R_i$ gives
$$
m(h)^B\le (E_P L)^{B-1} E_P[1_E L\prod R_i^B]
=E_P[1_E\prod X_i\prod R_i^{B-1}].
$$
Drop $\prod X_i\le1$. This is the reason for the power $B-1$. There is no assumption of independence between $E$ and the factors.

For a segment $[u,v)$ use the carry list ending at $v-2$, i.e. the edges starting at $u,u+2,\ldots,v-4$. The last factor in the segment pays for the last right endpoint. By the triangle inequality for the Euclidean norm,
$$
\sum_{u\le i<v-2} d_i^2\le (4+9)^2\sum_{u\le i<v} z_i^2
$$
with even indices throughout. Suppose $E$ requires a count gain of at least $0.64s+2$ on the whole segment. Then the gain through $v-2$ is at least $0.64s$. For every realised path in $E$, apply the injection lemma and sum over all integer digit lists, obtaining
$$
\sum_{0\le h<H}m(h)^B\le
 P(E)\,\mathcal D_B^{(v-u)/2},
\qquad
\mathcal D_B=\sum_{d\in\mathbb Z}\exp\left(-\frac{2.25(B-1)d^2}{169}\right).
\tag{7}
$$
In this sum the same product law works for every $h$. Using a different tilted path law for each frequency at this step would invalidate the injection argument.

### 4. Many disjoint segments

Take $B=390$ and $r=\lceil0.64s\rceil+2$. Starting at time zero, cut each successive segment at the first pair endpoint where its local odd count is at least $r$. Each completed segment has count $r$ or $r+1$. Every word in $A$ completes $B$ such segments because even ignoring the singleton
$$
k-1\ge pn-s-1> B(r+1).
$$
The right side is at most $249.6s+1560$ and the left lower bound exceeds $251s-1$.

Group these words by the $B$ endpoints and the $B$ local counts, at most $(n+1)^{2B}$ shapes. Once a shape is specified, the event of each stop and count depends only on the bits of its segment. For an upper bound discard the terminal condition $A$ and all orientation factors beyond the last stop. The remaining factors separate under $P$ because the shape fixes each starting count. With $m_b$ as in §3 for the appropriate stop and count event, the sum for one shape is bounded by
$$
\sum_{h=0}^{H-1}\prod_{b=1}^B m_b(h)
\le \prod_{b=1}^B\left(\sum_h m_b(h)^B\right)^{1/B}
\le \mathcal D_B^{n/(2B)} .
$$
Here the first inequality is Hölder over **frequencies**, and the second uses (7) and the total length at most $n$. Equivalently, one can sum over deterministic shapes from the outset. No conditioning on probable block lengths is involved.

At $B=390$, $r_0=\exp(-2.25(B-1)/169)<0.00565$ and $\mathcal D_B\le1+2r_0/(1-r_0^3)$ since $d^2\ge1+3(d-1)$ for integers $d\ge1$. Thus
$$
\frac{401}{780}\log_2 \mathcal D_B<0.0085,\qquad
780\log_2(n+1)+5<0.0005s
$$
for $n\ge n_0$ (the latter already holds at $2^{40}$ and improves with $n$). This proves (2).

### 5. Conditional guessing and the total count

On the original product law, let $V$ be the word of actual next $s$ bits. We claim
$$
E_P[1_A\max_v P(V=v\mid\mathcal R)]\le 2^{-0.991s}. \tag{8}
$$
At a fixed record the count $k$ is fixed. Each continuation specifies one residue $y=T^n x\bmod H$, hence one label $\ell=3^{-k}y\bmod H$. The translate identity of [1] §5.1 puts $Z$ in the arc
$$
Z\equiv \frac{x/2^n+c/(2^n3^k)-\ell}{H}\pmod 1
$$
of length at most $2/H$. At the midpoint of this arc centre the Fejér kernel of order $K=H/4$, in the convention $K^{-1}|\sum_{j=0}^{K-1}e^{2\pi\mathrm i j z}|^2$. It is at least $4K/\pi^2$ throughout the arc by the elementary sine bounds. Its coefficients have modulus at most one. The conditional probability of any chosen continuation is therefore at most
$$
\frac{\pi^2}{4K}\left(1+2\sum_{h=1}^{K-1}C_h(\mathcal R)\right)
\le\frac{32}{H}\sum_{h=0}^{H-1}C_h(\mathcal R).
$$
The right side is independent of the choice, even when it depends on the record. Average and use (2). This proves (8).

For $0\le\delta\le s/2$, count all starts with
$$
w=a_{n+s}=k+b\ge p(n+s-\delta), \tag{9}
$$
where $b$ counts the ones in $V$. Necessarily $k\ge pn-s$, and each source has counting weight $2^{\theta n}\rho^{k-pn}$ relative to $P$. On (9), $\rho^{k-pn}\le\rho^{p(s-\delta)-b}$. For each record bound each continuation probability by its maximum and sum these new weights over all $2^s$ continuations. By (8) the number of such starts is at most
$$
\begin{aligned}
2^{\theta n-0.991s}\rho^{p(s-\delta)}(1+\rho^{-1})^s
&=2^{\theta n-(1-\theta-0.009)s+\gamma\delta}\\
&\le 2^{(\theta-0.000102)n+0.489\delta}.
\end{aligned} \tag{10}
$$
Here $\theta<0.95$, $\gamma<0.489$ and $0.041\lfloor n/400\rfloor\ge0.000102n$. This counts actual inputs. The estimate needs no barrier on the early path. The exponential error in (8) relative to a uniform guess is paid for by $1-\theta$ in this calculation.

### 6. The labelled clock and halving

Write $\beta=\theta-0.000102$, $e_i=0.000202(0.35)^i$. For $0\le i\le5$ and $n\ge(1.01)^i n_0$ we claim
$$
G_{6n+i(n+\lfloor n/400\rfloor)}(2^n)
\le 2^{(\beta+e_i)n}. \tag{11}
$$
For $i=0$ use Part IV (5) with $j=6$. The excess exponent is at most $0.34^6/16<0.000097$ plus $\log_2(5\cdot 2^{19}(1+n))/n<0.000003$. This is where the elementary depth estimate shortens the final clock.

Suppose (11) holds at $i<5$. Put $\delta=0.7 e_i n$, which is in $[0,s/2]$. Count high totals by (10), at cost at most $2^{(\beta+0.3423 e_i)n}$. For each remaining $w<p(n+s-\delta)$, the affine bound puts the images at time $n+s$ in an interval of at most
$$
2^{\lambda w-s}+(3/2)^{n+s}+2\le2^{n-\delta+1}
$$
integers. Use the same $\ell=\lceil n-\delta+1\rceil$ for all these intervals, enlarging separately. Then $n/1.01\le\ell\le n$, so the induction hypothesis applies at $\ell$. The old count $w$ is fixed, and the remaining time is enough since the clock in (11) increases with size. Combining over at most $2n$ counts, the cost is at most
$$
2n\,2^{(\beta+e_i)\ell}
\le 8n\,2^{(\beta+0.336 e_i)n}
$$
since $\beta>0.949$ and $\beta+e_i<1$. The sum fits (11) at $i+1$ because $\log_2(1+8n)<0.007 e_4 n$ for $n\ge2^{40}$. Equal labels and states evolve together, so we may always extend a shorter clock.

Now $e_5<0.000002$, $(1.01)^5<2$ and $6n+5(n+s)<12n$. This proves the first part of (1). For halving put $\delta=2$ in (10). A low total gives
$$
T^{n+s}x\le x/4+(3/2)^{n+s}<x/2\qquad (x\ge 2^{0.7n}).
$$
Hence at most $2^{0.7n}+2^{\beta n+0.978}\le2^{\alpha n}$ positive inputs can avoid strict halving, proving the second part.

### 7. Guessing past the original barrier with the whole record

There is a second use of the argument. Let $\mathcal B$ be [1]’s original 12-bit paired barrier, $\mathcal R_0$ the original record of the first $\lfloor n/12\rfloor+1$ pair counts and every subsequent singleton, and $P_0$ uniform on the actual source interval. Now take
$$
Q'=2^{19},\quad n\ge10^7 T_{Q'},\quad s'=\lfloor n/2400\rfloor .
$$
Let $V'$ be the next $s'$ parity bits. Then
$$
\boxed{ E_{P_0}\!\left[\max_v P_0(V'=v\mid\mathcal R_0,\mathcal B)
                   \mid \mathcal B\right]\le 2^{-0.99s'}.} \tag{12}
$$
Thus even an observer who knows this entire record can guess the continuation with average success probability at most $2^{-0.99s'}$. This is an average conditional min-entropy bound. It permits a large total-variation distance and gives no guarantee for a particular rare record.

Indeed $2n/Q'\le0.013s'$ and $s'\ge1000T_{Q'}$, so §2 applies with the new parameters. There are $l=2\lfloor n/12\rfloor+2$ paired bits, with $400s'\le l\le401s'$. On $\mathcal B$, $a_l>p(l-12-2\log_2(1+l))>250s'$, enough for all $390$ stops. Apply §§3–4 just on the paired prefix, discarding the barrier after selecting the shapes. The shape count is at most $(l+1)^{780}$ and the orientation expectation is unchanged by the independent singleton tail. Consequently (2) holds with $1_{\mathcal B}$ in place of $1_A$, $s'$ in place of $s$ and the original pair set. The Fejér calculation proves (8) with these substitutions.

The conditional orientations given $\mathcal R_0$ are the same fair coins under $P$ and $P_0$, and $\mathcal B$ is record-measurable. On $\mathcal B$ the change to counting measure costs $2^{\theta n}\rho^{k-pn}\le2^{\theta n}\rho^{-8}$. By [1] (3.4) there are at least $F(n)/16$ survivors. Dividing by this lower bound costs in total at most $16\rho^{-8}(1+n)^{3/2}\le2^{0.001s'}$ after cancelling $2^{\theta n}$. This proves (12).

**Arbitrary fixed entropy loss.** For any fixed $\varepsilon>0$, one can achieve the analogue of (12) with $1-\varepsilon$ for a sufficiently short but positive linear fraction of $n$. Take any integer $B\ge390$ with $\log_2\mathcal D_B<\varepsilon$ and put $s'=\lfloor n/(6\lceil1.03B\rceil)\rfloor$. For large $n$ we have $\lceil1.03B\rceil s'\le l\le1.04B s'$ and $a_l\ge0.63l-o(l)>B(\lceil0.64s'\rceil+3)$. Fix $Q'$ so large that $2(6\lceil1.03B\rceil+1)/Q'<0.013$. The digit cost is at most $0.52\varepsilon s'$ bits and the other costs are $O_B(\log n)$. The threshold depends on the fixed choice of $B$. Substituting a growing $B$ without rechecking the radical threshold would be invalid.

### 8. What the conditioning preserves

The common divisor in (5) enters once. The $B-1$ in (6) reflects the omitted endpoint in the digit list. We record the entire stop shape before discarding the remainder. The transfer in (10) uses an upper bound uniform in the chosen label at each record. It does not replace the continued trajectory by an independent word. The analytic input in (3) and the large thresholds distinguish this method from the earlier two-path estimate.

### 9. Doubling the saving by distinguishing adjacent carries

The argument above charges every digit the worst-case denominator 169. The following independent replacement for (7) uses the neighbours of each nonzero digit. This improves the exponent and the clock. It also makes the height parameter smaller, though still of no practical size.

**Strengthened claim using (3).** Put $\alpha'=\theta-1/5000=0.9497555271\ldots$ and $N_0=10^6 T_{32768}$. For $n\ge 2N_0$,
$$
\boxed{G_{11n}(2^n)\le 2^{\alpha'n},\qquad
       H_{n+\lfloor n/200\rfloor}(2^n)\le 2^{\alpha'n}.} \tag{13}
$$
For arbitrary lengths $m$ with $n=\lceil\log_2 m\rceil\ge2N_0$ the upper bound is $2m^{\alpha'}$ at the same clocks. The same enlargement works for intervals including zero, retaining the positive-start restriction in the halving count.

#### 9.1 A local quadratic bound

Reindex the $m$ pairs in a segment consecutively. Write $q_i=3^{\Delta_i}$ where $\Delta_i$ is the count in pair $i$. Use the $m-1$ internal digits $d_i=4z_i-q_i z_{i+1}$. Let $S$ be their nonzero support. For each $i\in S$ put $L_i=1_{i-1\in S}$, $R_i'=1_{i+1\in S}$, with missing neighbours assigned zero. We have
$$
\sum_{i=1}^{m} z_i^2\ \ge\
\sum_{i\in S}\frac{d_i^2}{16+q_i^2+36L_i+4q_i R_i'}. \tag{14}
$$

Indeed restrict the matrix with rows $4e_i-q_i e_{i+1}$ to the rows in $S$, calling the result $M$. Its Gram matrix $MM^\top$ has diagonal $16+q_i^2$. The only off-diagonal entries are $-4q_i$ between adjacent retained rows $i,i+1$. The sum of absolute values in a row is at most the denominator $D_i$ in (14) since $q_{i-1}\le9$. By $2|xy|\le x^2+y^2$ we have $\|M^\top y\|^2\le\sum_i D_i y_i^2$. Use $y_i=d_i/D_i$ in $y^\top Mz\le\|M^\top y\|\,\|z\|$ and cancel, with empty support trivial. Bounding the incoming term by 36 is useful because $D_i$ then depends on only **one** random count when the digit list is fixed.

#### 9.2 Sum over the support before averaging

Take $B=195$, $c=2.25(B-1)$. For $\ell,r\in\{0,1\}$ let
$$
J_{\ell r}=\sum_{a=0}^2\binom2a p^a(1-p)^{2-a}
\sum_{d\in\mathbb Z\setminus\{0\}}
\exp\!\left(-\frac{c d^2}{16+9^a+36\ell+4\cdot3^a r}\right).
$$
The following upper bounds suffice, in the order $00,01,10,11$,
$$
J_{00}<0.009,\qquad J_{01}<0.031,\qquad
J_{10}<0.031,\qquad J_{11}<0.064 .
$$
For each inner sum use $2x/(1-x^3)$ with $x=\exp(-c/D_i)$ and the respective upper weights $0.137,0.467,0.399$. See [carry_spectrum_audit.py](supplement/carry_spectrum_audit.py) for exact checks.

As in (7), start on paths in $E$ and use injection and (14). Enlarge to all signed digit lists. Now drop $1_E$ before taking the expectation over the unrestricted independent pair counts. This **loses** the factor $P(E)$ in (7). For each fixed support, signs and magnitudes sum separately at each site, and the independent expectations give the product of $J_{L_i R_i'}$ over $i\in S$. Thus a maximal run of nonzero digits costs $J_{00}$ at length one and $J_{01}J_{11}^{l-2}J_{10}$ at length $l\ge2$.

Assign to each possible starting site either no run or one run of any positive length. Dropping non-overlap, separation and end constraints gives the upper bound
$$
\sum_h m(h)^B\le(1+J)^m,\qquad
J=J_{00}+\frac{J_{01}J_{10}}{1-J_{11}}<0.0101 . \tag{15}
$$
This is where using the unrestricted product law in (6) matters. The random counts would not be independent after fixing a stopping event.

#### 9.3 Parameters and conclusion

For $n\ge N_0$ take $s=\lfloor n/200\rfloor$ and $Q=32768$. In (4) one may relax $s\le n/400$ to $s\le n/200$ since $2^{M+1}3^{u+1}<2^{2n}$ still holds. Also $2n/Q\le402s/32768<0.013s$. Use $A=\{k\ge pn-s\}$ as before. There are enough pairs since $k-1>125s-1$ while $195(\lceil0.64s\rceil+3)\le124.8s+780$. With (15), the analogue of §4 costs at most
$$
\frac{201}{390}\log_2(1.0101)<0.0075
$$
bits per continuation bit before paying for the shapes. The shape and Fejér costs are still below $0.0005s$. Consequently (8) holds with $0.992$ in place of $0.991$, and (10) holds with $\beta'=\theta-0.000205$ in place of $\theta-0.000102$ since $0.042\lfloor n/200\rfloor>0.000205n$.

In (11) use $e_i'=0.000305(0.35)^i$, so $\beta'+e_0'=\theta+0.0001$ just as before. The same induction applies with $s=\lfloor n/200\rfloor$, $N_0$ in place of $n_0$ and $0\le i\le4$. Indeed $0.7e_0'n<s/2$, the width is at least $n/1.01$, $\beta'>0.949$ and the slack in the absorption increases. Now $e_4'=0.00000457690625<0.000005$, and $6n+4(n+s)<11n$. This proves (13), using $\delta=2$ for the halving part as before.

The original-record estimate (12) also holds at $s'=\lfloor n/1200\rfloor$ for $n\ge10^7 T_{2^{18}}$. Indeed $200s'\le l\le201s'$, $a_l>125s'$ and $2(1201)/2^{18}<0.013$. The loss before conditioning is at most $0.008s'$, and after conditioning at most $0.009s'$.

### 10. Checks and limitations

Run `python3 -B carry_spectrum_audit.py`. The script checks rational enclosures, carry identities and finite examples of the probability arguments. For those examples the change of weights is tested with rational factors $1-4z^2$ instead of cosines. The analytic cosine bound is checked separately. Neither the global quantifiers nor the external theorem (3) follow from this script.

The height condition is substantive. At $n=400$, $s=1$, $u=2$, $j_u=1$, with the next pair mixed, the centred residues at $u,u+2$ are $(0,0)$ for $h=0$ and $(-1,-4)$ for $h=1$. Both give the same zero carry despite gaining one ternary digit. This rules out simply deleting the onset from the injection lemma. It is not a counterexample to the interval bound.

### 11. How close is this method to the best possible halving exponent?

Avitia [10] §5.4 (26) already implies the sharp exponent on this range. See Part X for the deduction. Here the point is to measure the loss of the direct signed-digit proof without the imported Fourier moments.

At a fixed fractional extension $0<\tau\le1/400$, write $s=\lfloor\tau n\rfloor$, $t=n+s$ and
$$
b(\tau)=1-(1-\theta)(1+\tau),\qquad f_n(\tau)=n^{-1}\log_2 H_t(2^n).
$$
Then the direct carry method gives
$$
b(\tau)\le\liminf_n f_n(\tau)\le\limsup_n f_n(\tau)
\le b(\tau)+2\tau e^{-0.0129/\tau}. \tag{16}
$$
This part has no external moment hypothesis.

For the lower bound follow [9] §6.1 (39). Among the words with $k=\lceil pt\rceil$ ones, at least $\binom tk/t$ have $\lambda a_i-i\ge0$ at every prefix, by rotating at a minimum of the running sum. Each rotation has at most $t$ preimages. Every positive source of such a word stays at least as large as its initial value through time $t$. Average the count over a full period of positive starting points of the translated interval. Each word occurs $2^{-s}$ times on average. Stirling's formula gives at least a constant times $2^{\theta t-s}t^{-3/2}$ in the best translate.

For the upper bound put $B=\lfloor0.975/\tau\rfloor$ and fix an integer $Q$ with $2(1/\tau+1)/Q<0.013$. The injection lemma holds for sufficiently large $n$ at this fixed $\tau$. The count required for $B$ stops is at most $0.624n+O_\tau(1)$ and the available count is at least $(p-\tau)n-1$. Use (7), the proof of (8), and $\delta=2$ in (9). The shape cost is polynomial at fixed $\tau$, so
$$
\limsup_n f_n(\tau)\le b(\tau)+\frac{\log_2\mathcal D_B}{2B}.
$$
Indeed the $O(2^{0.7n})$ small starts are negligible. For $x=\exp(-2.25(B-1)/169)$ we have $x\le\exp(-0.0129/\tau)<0.006$, since $(B-1)\tau\ge0.970$. Thus $\log_2\mathcal D_B\le 2x/((1-x^3)\log 2)<3x$ and $2B\tau>1.94$. This proves (16).

In particular, at $\tau=1/1000$ the interval between the upper and lower exponents has width below $5\cdot10^{-9}$. Both the liminf and the limsup have right derivative $-(1-\theta)$ at zero, using Part II and the rotation lower bound for their value at zero. This does not prove existence of a limit at fixed positive $\tau$. A separate Part VII closes this gap if the twelfth-moment estimate from [10] is supplied.

## Part VII. Short extensions with a twelfth moment

The sampling method and choice of cut follow Joseph Avitia’s [10] §§5.1–5.2. We take §5.1 (21) as an input in (M3). The lower bound uses the rotation argument of [9] §6.1 (39).

Use the notation $p,\lambda,\theta,\rho,\gamma,G,H,T_Q$ from Part VI. Set $N=10^6 T_{2048}$. We use the specialisation of the effective abc theorem given in Part VI §2 (3) and the moment input below.

**Results.** The lower bound in (M1) is unconditional. The upper bounds use (3) at $Q=2048$ and the cited moment estimate (M3). For any integer $n\ge N$, any integer $0\le s\le n/12$, and $t=n+s$,
$$
\frac{2^{-s}}{t}\binom{t}{\lceil pt\rceil}
\le H_t(2^n)
\le \sup_I \#\{x\in I:x>0,\ T^t x\ge x/2\}
\le 2^{22}(t+1)^{38}2^{\theta t-s}. \tag{M1}
$$
In particular at *every* fixed $0\le\tau\le1/12$ the worst-translate exponent exists for both halving failure through $t=n+\lfloor\tau n\rfloor$ and the single terminal test. It is
$$
\boxed{1-(1-\theta)(1+\tau).}
$$
This compares worst translations. No matching lower bound for each translation is asserted. For $n\ge2N$ we also obtain
$$
\boxed{G_{12n}(2^n)\le 2^{0.9458n}.} \tag{M2}
$$

### 1. Imported input and notation

A word of length $l$ and count $q$ has numerator
$$
F=\sum_{i:b_i=1}2^i 3^{q-a_{i+1}},\qquad 2^lT^l x=3^q x+F .
$$
Here $a_i$ counts ones strictly before $i$, starting at bit zero. Choose the earliest cut immediately before a one or at the very end maximising $W=2^e3^v$, where $e$ is the length to the left and $v$ the count on the right. Then $W\ge \max(2^l,3^q)$ and $0\le F\le lW$. The lower bound by $3^q$ uses the cut before the first one if there is one.

Consider any set of words with the same $l,q,e,v$, with weights $P(w)=p^q(1-p)^{l-q}$ left unnormalised. Write $\mathrm e(x)=\exp(2\pi\mathrm i x)$ and
$$
B(y)=\sum_w P(w)\,\mathrm e(F_w y).
$$
For the moment estimate we use Avitia [10, §5.1 (21)] with $k=12$. The fixed count and cut specify a restriction on the words allowed by that estimate. In this notation it gives
$$
W\int_0^1 |B(y)|^{12}\,dy\le64. \tag{M3}
$$
It is important that further restrictions on the words may be made. For example, at a fixed count we may require that the last bit is one. Equivalently for an upper bound these restrictions may be dropped after expanding the integral as a sum over six-against-six exact integer collisions with nonnegative weights. The value 64 comes from the two complete twelfth moments in [10] (8). No sample separation result from that paper is assumed.

### 2. A terminal count under the tilted law

Put $\delta\in[0,0.004n]$. We prove
$$
\#\{x\in I:a_t(x)\ge p(t-\delta)\}
\le 2^{20}(t+1)^{38}2^{\theta t-s+\gamma\delta}. \tag{M4}
$$
Every word of length $t$ occurs at most once in $I$. If $k=a_t$ is at least this threshold then the cost of changing from the Bernoulli$(p)$ product law to counting is at most $2^{\theta t+\gamma\delta}$ per unit mass. For $s<2$ this proves (M4) directly. Henceforth $s\ge2$.

Let $r=\lceil ps+n/1000\rceil$. Stop successively at the $r$th one in each of twelve new pieces, and leave the remaining suffix unrestricted. For every count under consideration,
$$
k\ge12r,\qquad k>11r+s.
$$
Indeed $k-12r\ge p(n-11s-0.004n)-0.012n-12$ and $k-11r-s\ge p(n-10s-0.004n)-s-0.011n-11$. Both are positive even at $s=n/12$ using $p>0.63$. Thus the pieces fit and the last piece starts before $n$, since after eleven stops more than $s$ ones still remain.

Group by $k$ and by the twelve triples of lengths, maximising cuts and counts on the right. This gives at most $(t+1)^{37}$ shapes. Within a shape, the words of the twelve pieces and of the suffix are subject only to separate local restrictions. In particular the suffix count is fixed. A suffix of length zero is permitted.

Let $C$ be the full numerator, and let $Z$ be the representative of $C2^{-t}\bmod 3^k$ divided by $3^k$. For a word realisable in $I$,
$$
Z\equiv\frac{T^t x}{3^k}
 =\frac{x}{2^t}+\frac{C}{2^t3^k}\pmod 1.
$$
Since $0\le C/2^t\le(3/2)^k-1$ and $k\ge s$, $Z$ belongs to an arc of length at most $2^{1-s}$ fixed at this shape. We may majorise that arc under the full word law. No equidistribution assumption about the integer sources is made.

### 3. Separating samples using the same two-frequency difference

For a piece starting at $u$ let $b$ be the cumulative odd count through its end and $M=t-u\ge s$. At frequency $h$, the contribution to $\mathrm e(hZ)$ is $\mathrm e(F y_h)$ with
$$
y_h=\frac{[h2^{-M}]_{3^b}}{3^b}.
$$
Indeed the piece contributes $2^u3^{k-b} F$ to $C$. Brackets denote the least nonnegative representative, and $2^{-M}$ is a modular inverse.

For $0\le h<2^s$ distinct samples are separated on the circle by at least $3^{-r}\ge1/W$. Suppose otherwise. With $0<|g|<2^s$ the frequency difference, there would exist an integer $a$ with $|a|<3^{b-r}$ and $2^M a\equiv g\bmod 3^b$. Write $U=2^M a$, $V=3^b d=U-g$. Both are nonzero since $3^b\ge3^r>2^s$ and $M\ge s$. They have the same sign since $|g|<|U|$. Now
$$
|d|<2^{M+1}3^{-r},\qquad
\frac{\operatorname{rad}}{c_*}\le12\,2^s3^{-r}\le 12\,2^{-0.00158n},
$$
where $c_*$ is the reduced height as in Part VI (5). In detail, with $g_0=\gcd(|U|,|V|)$ the radical is at most $6|a|\,|d|\,|g|/g_0$ and $g_0 c_*\ge 2^M|a|$. We used $\lambda r-s\ge\lambda n/1000$. The height is at least $2^{0.00158n}/12$ and at most $2^{M+1}3^{b-r}\le2^{2n}$, since $b-r\le u<n$. Therefore $\log c_*\ge T_{2048}$ while $2n/2048<0.001n$. Equation (3) of Part VI gives a contradiction.

### 4. The frequency sum

Put $D=B^6$, a trigonometric polynomial of degree at most $6lW$. Place intervals of length $1/W$ centred on the separated samples. They have disjoint interiors. At each centre, $|D|^2$ is at most its average over the interval plus the integral of $2|D||D'|$ there. Sum and use Cauchy–Schwarz and Parseval to get
$$
\sum_{0\le h<2^s}|B(y_h)|^{12}
\le W\|D\|_2^2+2\|D\|_2\|D'\|_2
\le (1+24\pi l)W\|D\|_2^2
\le 2^{13}(t+1).
$$
The last inequality uses (M3).

At a fixed shape the full Fourier mass factors into twelve such polynomials, with different sample coordinates, and a suffix factor of modulus at most one. Apply Hölder with exponent twelve over the frequencies. The sum of absolute masses for this shape is at most $2^{13}(t+1)$. The Fejér majorant in Part VI §5 costs at most $32\cdot2^{-s}$ times this sum. Multiply by $(t+1)^{37}$ shapes and by the counting cost in §2. This proves (M4), with room in the constant.

For (M1), set $\delta=2$. A lower total gives $T^t x\le x/4+(3/2)^t<x/2$ for $x\ge 2^{0.7n}$, since $(13/12)\log_2(3/2)<0.64$. Absorb the small starts and use $2\gamma<1$. The lower bound is precisely the rotation and translation average in Part VI §11. Taking logarithms, dividing by $n$ and using Stirling proves the two limiting assertions.

### 5. Compression

Use $s=\lfloor n/12\rfloor$ and $\beta=0.945786$. Then
$$
\theta t-s\le [1-(13/12)(1-\theta)]n+1<\beta n+1.
$$
Set $e_i=0.0045(0.35)^i$. For $0\le i\le6$ and $n\ge(1.01)^i N$ we claim
$$
G_{5n+i(n+\lfloor n/12\rfloor)}(2^n)\le 2^{(\beta+e_i)n}.
$$
At zero depth Part IV (5) with $j=5$ suffices since $\theta+0.34^5/16<0.95025$ and the extra prefactor costs less than $0.000003n$ bits.

At depth $i+1$ take $\delta=0.7e_i n\le0.00315n$. High counts cost at most $2^{21}(t+1)^{38}2^{(\beta+0.3423e_i)n}$ by (M4). For each low total the images fit in an interval of length $2^\ell$, $\ell=\lceil n-\delta+1\rceil$, by the same affine estimate as above. Since $n/1.01\le\ell\le n$, use the previous depth at $\ell$ and retain the fixed initial count. Exactly as in Part VI §6 the clock fits. Summing at most $2n$ counts costs at most $8n\,2^{(\beta+0.338e_i)n}$ since $1-0.7\beta<0.338$. Both terms fit the next budget because $\log_2(2^{21}(t+1)^{38}+8n)<0.007e_5 n$ from $2^{40}$ onward. At $i=6$, $\beta+e_6<0.9458$, $(1.01)^6<2$ and $5n+6(n+s)\le11.5n<12n$. This gives (M2).

**Scope.** The power in (M2) is still above the stronger exponents surveyed in [1]. The calculation specifies a single height cutoff across the indicated lengths. The use of (M3) was checked against [10] (21). We take that published inequality as an input. No novelty or Lean claim is intended.

## Part VIII. Two tests up to the boundary

The two inputs for the upper bounds are Part VI §2 (3) for the indicated $Q$ and the twelfth moment estimate (M3) of Part VII. The latter is Avitia [10, §5.1 (21)].

Use the shortcut $T$, $a_j$ the number of odd inputs before time $j$, $p=\log_3 2$, $\lambda=1/p$, $\theta=H_2(p)$ and $\gamma=p\log_2(p/(1-p))$. On translates $I$ of $2^n$ consecutive nonnegative integers let $H_t(2^n)$ be the maximum number of positive $x$ staying at least $x/2$ through time $t$, and $G_t(2^n)$ the maximum number of different pairs $(T^t x,a_t(x))$. For integral $Q\ge2048$ put

$$
W_Q=2^{64000Q},\quad D_Q=2^{W_Q^{50}},\quad T_Q=2^{D_Q^3},\quad N_Q=100Q T_Q.
$$

The threshold is far beyond practical computation.

### 1. Two observations suffice

Let $n\ge N_Q$, $0\le s\le n/11$ integral, $t=n+s$ and $0\le\delta\le0.04n$. Set

$$
h=\min\left(s,\left\lfloor\frac{n-\delta-40n/Q}{11}\right\rfloor\right).
$$

We obtain the following estimate, uniformly in $I$,

$$
\#\{x\in I:a_n\ge p(n-\delta),\ a_t\ge p(t-\delta)\}
\le 2^{20}(t+1)^{38}2^{\theta t-h+\gamma\delta}. \tag{B1}
$$

The first test is the useful extra hypothesis. For a terminal-only estimate we formerly charged the worst possible number of ones in the last $s$ positions. Here we can use the actual prefix. For halving, a bad prefix already eliminates the start apart from a small exceptional range. For labelled compression, a bad prefix already shrinks the interval.

**Cutting the words.** Each $t$-bit word occurs at most once in $I$. Changing from Bernoulli$(p)$ mass to counting on the allowed totals costs at most $2^{\theta t+\gamma\delta}$. This suffices for $h<2$. Otherwise put $q=\lceil ph+2n/Q\rceil$ and stop twelve consecutive pieces at $q$ ones each. They fit, and the twelfth starts by $n$. Indeed $n-\delta-11h\ge40n/Q$ and $t-\delta-12h\ge40n/Q$, so

$$
p(n-\delta)-11q\ge(40p-22)n/Q-11>0,\quad
p(t-\delta)-12q\ge(40p-24)n/Q-12>0.
$$

Group by the total count and twelve triples of piece length, maximising cut and right count as in (M3). Keep the shapes with the eleventh stop by $n$. Drop the prefix condition **after** this selection. The resulting product sets contain all desired words and have the same suffix count within each shape. This avoids conditioning the independent factors on an event cutting across a piece. There are at most $(t+1)^{37}$ shapes.

**Explicit separation in the binary source coordinate.** For a word of total count $k$ with $2^t T^t x=3^k x+C$, the fractional source residue is $[-3^{-k}C]_{2^t}/2^t$, where brackets denote reduction modulo the subscript. A piece starting at $u$ and ending with cumulative count $b$ contributes $2^u3^{k-b}F$ to $C$, with $F$ its local affine numerator. Thus the frequency $f$ evaluates its polynomial at

$$
y_f=\frac{[-3^{-b}f]_{2^M}}{2^M},\qquad M=t-u\ge s\ge h .
$$

This is [10] (23). All sources from $I$ lie on a single circular arc of length at most $2^{-s}$. No approximation to the source by its endpoint is needed.

For $0\le f<2^h$ the samples have separation at least $3^{-q}\ge 1/W$, where $W$ is the piece width in (M3). Otherwise there are integers $g,a,d$ with

$$
0<|g|<2^h,\qquad |a|<2^M3^{-q},\qquad 3^b a+g=2^M d.
$$

Here $a\ne0$ since $|g|<2^M$. Also $3^b\ge3^q>2^h$, so $3^b a$ and $2^M d$ are nonzero with the same sign and $|d|<2\cdot3^{b-q}$. Divide their magnitudes and $|g|$ by their common gcd to obtain a primitive sum of height $c_*$. Its radical divided by $c_*$ is bounded by

$$
\frac{6|a d g|}{|3^b a|}<12\cdot2^h3^{-q}\le12\cdot2^{-3.16n/Q}.
$$

Indeed the gcd divides $g$, and the primes other than 2 and 3 divide $ad$ or the reduced difference. Hence $c_*\ge2^{3.16n/Q}/12$ and $\log c_*\ge T_Q$. Conversely $c_*\le2^{M+1}3^{b-q}\le2^{2n}$ since $b-q\le u\le n$ and $t\le12n/11$. The radical bound (3) gives a ratio greater than $2^{-2n/Q}$, a contradiction.

**Summation.** By (M3) and the disjoint-interval estimate in Part VII §4 each piece polynomial has sum of twelfth powers over these samples at most $2^{13}(t+1)$. Apply Hölder to the twelve factors. The suffix has absolute mass at most one. Centre the Fejér kernel of order $2^{h-2}$ on the arc as in Part VI §5. Its cost, including negative frequencies by symmetry, is at most $32\cdot2^{-h}$. Sum over shapes and change back to counting. This proves (B1).

### 2. A finite bound at the boundary

Take $\delta=2$. A failure of either count test at $j=n$ or $t$ gives $T^j x\le x/4+(3/2)^j<x/2$ for $x\ge 2^{0.7n}$, since $(12/11)\log_2(3/2)<0.64$. Small inputs are absorbed using $\theta t-h>0.94n$ and $2\gamma<1$. Together with the rotation average of Part VII this gives

$$
\frac{2^{-s}}{t}\binom{t}{\lceil pt\rceil}
\le H_t(2^n)\le 2^{22}(t+1)^{38}2^{\theta t-h}. \tag{B2}
$$

Here $s-h\le40n/(11Q)+2$ even at $s=\lfloor n/11\rfloor$. Thus the excess in the normalised log upper bound over $(\theta t-s)/n$ is at most

$$
\frac{40}{11Q}+\frac{24+38\log_2(t+1)}{n}.
$$

For $11s\le n-2-40n/Q$ we can use $h=s$ and lose only a polynomial factor. This is a modulus for the worst translate. It supplies no matching lower bound on each translate. It also does not extend the **terminal-only** finite estimate to the longer clock.

### 3. Shorten the extension as the count tolerance grows

Fix $Q=65536$ and $N=N_Q$. Then

$$
\boxed{G_{12n}(2^n)\le 2^{0.94541n}\quad(n\ge2N).} \tag{B3}
$$

Here the exponent at $12n$ improves the $0.9458$ of (M2) with a larger threshold. The proof uses a variable second observation time. For a tolerance $\delta$ choose $s=\lfloor(n-\delta-40n/Q)/11\rfloor$ so that $h=s$. Moving the observation earlier costs only $(1-\theta)\delta/11$ in the exponent, up to rounding.

Put $\beta=0.945409$, $e_i=0.055(0.35)^i$, and $L(n)=n+\lfloor n/11\rfloor$. We claim

$$
G_{iL(n)}(2^n)\le2^{(\beta+e_i)n}
\quad(0\le i\le11,\ n\ge (1.05)^i N).
$$

At zero depth $\beta+e_0>1$ suffices. For the step from $i$ to $i+1$ take $\delta=0.695e_i n<0.04n$ and the $s$ above. The exponent in (B1) satisfies

$$
\begin{aligned}
\theta t-s+\gamma\delta
&\le [\theta-(1-\theta)(1-40/Q)/11]n
 +[\gamma+(1-\theta)/11]\delta+1\\
&\le(\beta+0.344e_i)n+1 .
\end{aligned}
$$

Each start passing both tests contributes at most one final pair. For the other starts, use the first failed test $j\in\{n,t\}$, grouping by that date and the count $w=a_j$. There are at most $3n$ groups. Within a group the affine formula places the images in an interval of at most

$$
2^{n+\lambda w-j}+(3/2)^j+2\le2^{n-\delta+1}
$$

integers. Enlarge to length $2^\ell$ with $\ell=\lceil n-\delta+1\rceil$. We have $n/1.05\le\ell\le n$, and $j+iL(\ell)\le(i+1)L(n)$. Restart with the inductive bound at $\ell$. Adding the fixed $w$ to the new labels and extending the clock cannot increase their paired count. The cost over all failed groups is at most

$$
3n\,2^{(\beta+e_i)\ell}\le16n\,2^{(\beta+0.344e_i)n},
$$

using $1-0.695\beta<0.344$ and $3\cdot2^{2(\beta+e_0)}<16$. The two estimates fit the next budget because for $n\ge 2^{40}$,

$$
\log_2(2^{21}(t+1)^{38}+16n)\le22+38\log_2(2n)<0.006e_{10}n .
$$

Finally $11L(n)\le12n$, $1.05^{11}<2$ and $\beta+e_{11}<0.94541$. This proves (B3) under the two stated inputs. See [effective_boundary_audit.py](supplement/effective_boundary_audit.py) for exact arithmetic checks and finite tests.

## Part IX. Four odd-count stops and a variable observation time

Let $T$ be the shortcut map, $a_j(x)$ the number of odd inputs before time $j$ and $G_h(2^n)$ the largest number of distinct pairs $(T^h x,a_h(x))$ on any interval of $2^n$ consecutive nonnegative integers. Write $p=\log_3 2$, $\lambda=1/p$ and $H_t(2^n)$ for the maximum number of positive starts with $T^i x\ge x/2$ at every $1\le i\le t$.

**Bounds.** Entries are exponents $b$ in $G_h(2^n)\le 2^{bn}$. Each row applies for every integer $n\ge 2N_Q$.

| Binary / ternary moment depths | $Q$ | $h=4n$ | $h=8n$ | $h=12n$ | $h=16n$ |
|---|---:|---:|---:|---:|---:|
| 9 / 9, local | 2048 | 0.94 | 0.93831 | 0.938262 | 0.938262 |
| 9 / 11, local | 2048 | 0.93824 | 0.93665 | **0.936602** | 0.936602 |
| 16 / 25, imports the ternary row of [9] (26) | 262144 | 0.93598 | 0.93355 | **0.933445** | **0.933441** |

Here $N_Q=100Q T_Q$, $T_Q=2^{D_Q^3}$, $D_Q=2^{W_Q^{50}}$ and $W_Q=2^{64000Q}$. The first two rows use Part VI (3) with $Q=2048$. The third uses the same radical bound with $Q=2^{18}$ and the ternary moment at depth 25 from [9, (26)]. The $16n$ entries in the first two rows follow from the $12n$ bounds because equal state-and-count pairs stay equal. For $n<2N_Q$ keep the trivial bound or the elementary estimates. The thresholds are not practical. None of these proofs are formalised in Lean here.

This improves the $0.94541$ calculation in Part VIII. It uses no twelfth moment. The closest comparison is Avitia [9, Theorem A], $G_{18n}(2^n)\ll 2^{0.933446n}$. Its §5 already uses four pieces, two biases and the primitive fourth moments. Its §6.5 already iterates a breach bound. [14] and [15] give stronger asymptotic savings, including $0.93$ at $16n$ in [15] §1.1 and §6.3, using (K2) of [14] and the recursion of [9]. The constants in [15] are ineffective. No global record is claimed.

**What changes.** Instead of charging an all-prefix deficit in a fixed four-piece calculation, test only two odd counts and shorten the second observation time as the tolerance increases. Stop each piece after the same number of ones. The first count keeps the fourth start within the initial $n$ positions. The second count fits all four pieces. In the spectral bound compare two estimates for the *sum of the gains to the right of the cuts*. This gives a deficit coefficient below $0.49$ with the deeper table, versus $3/4$ in [9] (44). The observation time is different, which matters when comparing these prices.

### 1. Small moment inputs

Use the binary source and reversed geometric-gap laws in [9] §4. At depth $d$ the source is the unique residue modulo $2^d$ with $d$ independent bias-$b$ parities. The other law on residues modulo $3^d$ is $\sum_{i=1}^d 3^{i-1}2^{-s_i}$ where $s_i$ are successive success positions, starting at position 1, in independent bias-$a$ bits.

At prime $P$, let $K_d$ be the sum of fourth powers of the absolute values of the probability Fourier transform over all residues modulo $P^d$. Put $K_0=1$, $R_d=K_d-K_{d-1}$. Thus $R_d$ is the contribution of the primitive characters. The bias in the table is $b$ for $P=2$ and $a$ for $P=3$. The column $R_j$ corresponds to $A_r$ in [9]. The table gives upper bounds for the moments and the associated growth rates.

| $P$ | bias | $j$ | $R_j$ | $L$ | $\epsilon_P$ |
|---|---:|---:|---:|---:|---:|
| 2 | .605 | 9 | .000044635365 | 1.00004462 | .000065 |
| 3 | .615 | 9 | .015353682232 | 1.013764 | .01245 |
| 3 | .615 | 11 | .008023040369 | 1.0074492 | .006756 |
| 2 | .627 | 16 | .000015891804 | 1.000015888018 | .0000229214 |
| 3 | .630 | 25 | .000556631919 | 1.000549343306 | .0004998966 |

Run [four_piece_audit.py](supplement/four_piece_audit.py) with `--full` for all except the last primitive value, which is taken from [9] (26). The quick version omits the local depth-11 and depth-16 calculations. The other inequalities, including those for the deep table, are checked by rational arithmetic.

Expose $m$ bits or gaps in each of four independent copies of the depth-$(m+j)$ residue, with $j\ge1$. Each copy is its prefix plus $P^m$ times a unit times a fresh depth-$j$ residue. By Fourier inversion $K_d$ is $P^d$ times the probability that the first two residues sum to the same value as the last two modulo $P^d$.

For a collision at either depth $m+j$ or $m+j-1$, the prefixes must first collide modulo $P^m$. This has probability $K_m/P^m$. Fix such prefixes and divide out $P^m$. The remaining congruence has a fixed target and four unit multipliers. Subtracting the two scaled collision probabilities cancels the characters that factor through $P^{j-1}$. The conditional difference is $P^m$ times the sum over primitive characters modulo $P^j$. The target contributes only a phase. Each unit permutes these characters, so Hölder bounds the absolute sum by the product of four factors $R_j^{1/4}$. Averaging over the prefixes gives
$$
R_{m+j}\le (K_m/P^m)P^m R_j=K_mR_j,
$$
as in [9] (24). For $d<j$, $K_d\le P^d$. At $d\ge j$ use $R_j\le (L-1)L^{j-1}$ and induction to obtain
$$
K_d\le K_{d-1}+K_{d-j}R_j
\le P^j L^{d-1}+P^jL^{d-j}(L-1)L^{j-1}=P^j L^d.
$$
Since $L\le P^{\epsilon_P}$, the same Hölder bound on all characters shows that the probability of a prescribed signed collision with unit multipliers is at most

$$
P^j P^{-(1-\epsilon_P)d}. \tag{F1}
$$

**Local calculation.** At two partition residues as $2y,2y+1$. The next residues are $y,3y+2$ on the previous modulus, giving the source recursion. At three, writing $m=3^d$ and $y=2x\bmod m$, conditioning on the first bit gives

$$
\mu_d(x)=(1-a)\mu_d(y)+a\,1_{y\equiv1\bmod3}\mu_{d-1}(\lfloor y/3\rfloor).
$$

Start the unknown term at zero and proceed by halving modulo $m$, rounding down at denominator $2^{80}$. Every update is a lower bound. Keep zero at untouched sites. Thus the missing mass $\eta$ bounds every Fourier error with no mixing assumption. For the lower vector $w$ the primitive sum equals

$$
m\sum_x (w*w)(x)^2-
(m/P)\sum_{z\bmod m/P}\left(\sum_{x\equiv z\bmod m/P}(w*w)(x)\right)^2 .
$$

Add $4(m-m/P)\eta$ since both transforms have modulus at most one. The script squares a packed integer to compute the cyclic convolution, folding the upper coefficients once. Digits exceed the square of the mass denominator, so no carries mix coefficients. The local proof can also be rerun at tiny depths against direct convolution.

### 2. Two count tests

Let $n\ge N_Q$, $0\le\delta\le0.05n$ real, and set

$$
s=\left\lfloor(n-\delta-13n/Q)/3\right\rfloor,\quad
t=n+s,\quad q=\lceil ps+2n/Q\rceil .
$$

For any given translate $I$, we claim

$$
\#\{x\in I:a_n\ge p(n-\delta),\ a_t\ge p(t-\delta)\}
\le 2^{70}(t+1)^{14}2^{A n+c\delta}. \tag{F2}
$$

Use the following constants.

| depths | $U$ | $A$ | $c$ |
|---|---:|---:|---:|
| 9 / 9 | .953621 | .93826 | .404 |
| 9 / 11 | .952371 | .93660 | .405 |
| 16 / 25 | .950079895 | .9334407 | .4894 |

Indeed $n-\delta-3s=t-\delta-4s\ge13n/Q$, so the margins in the two tests over $3q$ and $4q$ are at least $(13p-6)n/Q-3$ and $(13p-8)n/Q-4$ respectively. Both are positive. Starting afresh after each stop, take four pieces ending at the $q$th one, and an unrestricted suffix. Keep the total count and for each piece its length $\ell$, cut $e$ and right count $v$ defined below. There are at most $(t+1)^{13}$ shapes. Only shapes with the third stop by $n$ and feasible total count are needed. We can now drop the test at $n$ and take a Cartesian product of the four local word sets and the fixed-count suffix. Every $t$-bit word occurs at most once in $I$.

For a piece $w$ define $F_w$ by $2^\ell T^\ell x=3^q x+F_w$. Choose the earliest cut immediately before a one or at the end maximising $W=2^e3^v$. Then $W\ge\max(2^\ell,3^q)$ and $F_w\le \ell W$ by the affine expansion. Put $r=\ell-e$ and $D=\lambda v-r\ge0$. In particular $W=2^{\ell+D}$. This is the cut of [10] §5.1.

**Sampling.** For a piece starting at $u$ with cumulative count $j$ at its end, put $M=t-u\ge s$. As in Part VIII §1 the fractional binary source residue of the full word gives the angles

$$
y_f=[-3^{-j}f]_{2^M}/2^M,\qquad 0\le f<2^s.
$$

They are separated by at least $3^{-q}\ge 1/W$. Indeed a failure gives $3^j z+g=2^M d$ with $0<|g|<2^s$ and $|z|<2^M3^{-q}$. Since $2^s\le2^M$, we have $z\ne0$. Also $3^j\ge3^q>2^s$, so $3^jz$ and $2^M d$ are nonzero with the same sign. Hence
$$
|d|\le 2^{-M}(3^j|z|+|g|)<3^{j-q}+2^{s-M}\le 2\cdot3^{j-q}.
$$
After removing the gcd the radical divided by the height is at most $6|zdg|/|3^jz|<12\cdot2^{-3.16n/Q}$. The reduced height is thus at least $2^{3.16n/Q}/12$ and at most $2^{M+1}3^{j-q}\le2^{2n}$ because $j-q\le u\le n$ and $t\le4n/3$. Its natural log exceeds $T_Q$. The radical inequality makes the ratio greater than $2^{-2n/Q}$, a contradiction.

For a weighted local polynomial $B(y)=\sum_w P(w)\exp(2\pi i F_w y)$ with positive unnormalised product weights, disjoint intervals of length $1/W$ about the samples give

$$
\sum_{f<2^s}|B(y_f)|^4\le(1+8\pi\ell)W\int_0^1 |B(y)|^4\,dy .
$$

Use the fundamental theorem of calculus on $|B^2|^2$ in each interval, followed by Cauchy and Parseval with degree at most $2\ell W$ for $B^2$. The full-word angles factor because the piece contributes $2^u3^{a_t-j}F_w$ to the full numerator. The suffix has absolute mass at most one. The translated source arc has length $2^{-s}$. A Fejér kernel of order $2^{s-2}$ centred on it majorises its indicator after scaling by $\pi^2/2^s$. Include negative frequencies by symmetry, so the cost is at most $32\cdot2^{-s}$ times the sum over nonnegative frequencies. Apply Hölder to the four piece factors.

**Two estimates at a fixed shape.** Write $C_0=2^{16}3^{25}<2^{56}$. The integral counts exact two-against-two collisions of $F_w$. Use either of the following laws across all four pieces, with bias $b$ on the suffix in both cases.

1. Use bias $b$ throughout. Reducing the collision modulo $2^\ell$ gives a binary source collision since $F_w\equiv-3^q x\bmod 2^\ell$ with fixed $q$. After fixing this multiplier, enlarge to the unrestricted binary law. Thus $W\int|B|^4\le C_0 2^{\epsilon_2\ell+D}$ by (F1).
2. Use bias $b$ on the left and $a$ on the right. From $F=3^v F_L+2^e F_R$ a collision gives a left collision modulo $2^e$ and a right collision modulo $3^v$. The latter, after scaling by $2^{-r}$, uses the reversed gap law. Each list of $v$ success positions determines its right word of length $r$. Drop the probability of any trailing zeros in this reversal and enlarge to all lists. The two restrictions use disjoint letters once lengths and counts fix the multipliers. Thus $W\int|B|^4\le C_0 2^{\epsilon_2 e+\epsilon_3(r+D)}$. Empty sides cost one.

Set $h_z=-p\log_2 z-(1-p)\log_2(1-z)$ and $\omega_z=\log_3(z/(1-z))$. A word of length $l$ and count $k$ has negative log weight $l h_z-\omega_z(\lambda k-l)$. Put

$$
L_0=h_b+\epsilon_2/4,\quad L_1=h_a+\epsilon_3/4,\quad
\kappa=\omega_a-\omega_b-\epsilon_3/4>0 .
$$

Let $Y$ be the sum of the four $D$ values. Changing back to counting and taking fourth roots, the two exponents before paying for the arc are at most

$$
\omega_b\delta+L_0t+Y/4,\qquad
\omega_b\delta+L_1t-\kappa Y.
$$

Indeed the second estimate charges $L_0$ on left bits, $h_b$ on suffix bits and $L_1$ on right bits, and $L_1\ge L_0\ge h_b$. The change of bias on the right contributes $-(\omega_a-\omega_b)Y$. Both estimates bound the same count. Their minimum is at most $\omega_b\delta+Ut$, where

$$
L_0+\frac{L_1-L_0}{1+4\kappa}\le U .
$$

The script checks this comparison using upper enclosures for $L_0,L_1$ and a lower one for $\kappa$. Now

$$
Ut-s+\omega_b\delta
\le \big[U-(1-U)(1-13/Q)/3\big]n+
\big[\omega_b+(1-U)/3\big]\delta+1
\le An+c\delta+1.
$$

The four fourth roots together cost at most $2^{56}\cdot32(t+1)$ apart from the variable exponents. The Fejér constant is at most $32$, the shape count at most $(t+1)^{13}$. These and the rounding bit fit (F2).

### 3. Restarts at either observation

Write $L(n)=n+\lfloor n/3\rfloor$, $b_0=1$, and for $i<12$ put

$$
d_i=(b_i-A)/(b_i+c),\qquad b_{i+1}=b_i(1-d_i)+10^{-9}=A+cd_i+10^{-9}.
$$

For $n\ge(20/19)^i N_Q$ we claim $G_{i L(n)}(2^n)\le2^{b_i n}$. The case $i=0$ is immediate. For the step from $i$ to $i+1$ take $\delta=d_i n$ and use the corresponding $s,t$ in (F2). Its inputs each contribute at most one final pair.

Otherwise group by the first of $j=n,t$ whose count test failed and its exact count $w$. For each of at most $3n$ groups, the affine bound puts the images at time $j$ in at most

$$
2^{n+\lambda w-j}+(3/2)^j+2\le2^{n-\delta+1}
$$

consecutive integers, since $\delta<0.05n$ and $(4/3)\log_2(3/2)<0.79$. Enlarge to length $2^\ell$, $\ell=\lceil n-\delta+1\rceil$. The checks give $2\le\delta<0.05n$, hence $19n/20\le\ell\le n$. Restart with the inductive bound there. The prefix label $w$ is fixed, and $j+iL(\ell)\le(i+1)L(n)$. Extending the clock cannot split identical pairs. The failed groups cost at most $12n\cdot 2^{b_i(1-d_i)n}$. For $n\ge2^{60}$ the log of the sum of prefactors is bounded by $81+14\log_2(2n)<10^{-9}n$. This proves the claimed induction. Now $(20/19)^{12}<2$ and $3L(n)\le4n$.

For each row, let $n\ge N_Q$ and use the corresponding $A$ in the table in §2. Taking $\delta=2$ in (F2) bounds $H_{L(n)}(2^n)$ by $2^{72}(2n)^{14}2^{An}$. Indeed a start failing either count test has $T^j x\le x/4+(3/2)^j<x/2$ for $x\ge 2^{0.8n}$. The small inputs fit in the prefactor. The $12n$ and $16n$ compression numbers above do not follow from a terminal-only survival argument.

### 4. Charging the actual size at each restart

The failed count test saves time twice. The second observation occurs earlier when $\delta$ is larger, and the next application has fewer source bits. Keep the $b_i,d_i$ of §3. Define $C_0'=0$ and
$$
C_{i+1}'=\frac43-\frac{13}{3Q}-\frac{d_i}3+(1-d_i)C_i'+10^{-12}.
$$
For each row, at the same threshold $n\ge(20/19)^i N_Q$, we have
$$
G_{\lceil C_i'n\rceil}(2^n)\le 2^{b_i n}.
$$
We take $0\le i\le9$ in the two local rows and $0\le i\le12$ in the last row.

Indeed the induction starts at time zero. With $\delta=d_i n$ the two observations are complete by $(4/3-13/(3Q)-d_i/3)n$. This covers the passing group. A failure at either $j$ leaves $\ell\le(1-d_i)n+2$ and $\ell\ge19n/20$, so the induction applies. The total time satisfies
$$
j+\lceil C_i'\ell\rceil
\le (C_{i+1}'-10^{-12})n+2C_i'+1
\le C_{i+1}'n.
$$
For the last inequality use $C_i'<17$ and $n\ge2^{60}$. Extending to the common integer clock preserves every merger, and the count estimates of §3 are unchanged.

Each entry below is an upper bound on $C_i'$. Multiply it by $n$ and round up to use the exponent in the corresponding column of the opening table. The first two rows already attain their last advertised exponent at nine restarts.

| Depths | $i=3$ | $i=6$ | $i=9$ | $i=12$ |
|---|---:|---:|---:|---:|
| 9 / 9 | 3.9459 | 7.9318 | 11.9251 | — |
| 9 / 11 | 3.9445 | 7.9301 | 11.9234 | — |
| 16 / 25 | 3.9448 | 7.9322 | 11.9312 | 15.9311 |

The [rational calculation](supplement/restart_clocks.py) checks the two recurrences, the range of $d_i$ and the rounding allowance. It also checks the exponent in each column against the unrounded $b_i$.

## Part X. What follows from prior survival laws

Joseph Avitia’s [10], *Fourier moments and three survival laws for exceptional Collatz trajectories*, §5.4 (26) gives more in the interior than the exponent alone. We spell out the distinction between individual translates and a supremum, and between path and terminal tests. Parts VII and VIII supply explicit thresholds using a separate input for separation.

### 1. What (26) implies on each translate

Use the shortcut Collatz map $T$, $p=\log_3 2$, $\lambda=1/p$, $\theta=H_2(p)$ and $r=2^{\theta-1}$ (Avitia's $\rho$). Write $a_j$ for the odd count before time $j$ and $S_j=a_j-pj$. Take $X=2^n$, $t=n+s$ and any $X$ consecutive positive integers $I$. Let $H_t(I)$ count starts with $T^j x\ge x/2$ at **every** $1\le j\le t$. Avitia's own $H$ denotes a different event.

Fix $0\le\tau_0<1/11$ and allow all $0\le s\le\tau_0 n$. Choose

$$
\frac{\tau_0}{1+\tau_0}<\alpha'<\alpha<1/12 .
$$

In [10] take $k=12$, calendar length $N=t$, progression exponent $e=0$, no gaps, no exposed letters. Then $X\ge2^{(1-\alpha')t}$. For example, on the whole range $s\le n/12$ we may use $\alpha'=0.078$ and $\alpha=0.08$. Sum over the records in (26). For $A$ either strict positivity at all dates or any fixed floor $S_j\ge-C$ at all dates, it gives

$$
\#\{x\in I:A\}=X\Pr_{\rm fair}(A)+O_{B,C,\tau_0}(Xr^t t^{-B}) \tag{P1}
$$

for any fixed $B>0$. Translation does not enter the error. The onset uses qualitative separation.

A positive word keeps the trajectory above its start. Conversely, for $x\ge8t$ surviving through $t$, the logarithmic identity of [9] (11) gives

$$
\log_2(T^j x/x)=\lambda S_j+
\sum_{\substack{0\le i<j\\ T^i x\ {\rm odd}}}\log_2(1+1/(3T^i x)).
$$

The sum is at most $2t/(3x\log 2)<1$, so $S_j\ge-2p$ throughout. This sandwiches the count between two instances of (P1), up to $8t$ small inputs.

The fixed-floor fair probability is $O_C(r^t t^{-3/2})$ by [16] §12.2 immediately after (37). For the lower bound rotate each word with $\lceil pt\rceil$ ones at a minimum of its centred partial sums. The total drift is positive and no nonempty segment has zero drift. Each positive output has at most $t$ preimages. As in [9] §6.1 (39), Stirling gives

$$
\Pr_{\rm fair}(\text{positive})\ge
\frac{\binom{t}{\lceil pt\rceil}}{t2^t}\gg r^t t^{-3/2}.
$$

Taking $B>3/2$ yields, uniformly on **each** translate,

$$
\boxed{H_t(I)\asymp_{\tau_0}2^{\theta t-s}\,t^{-3/2}.} \tag{P2}
$$

In particular for $s=\lfloor\tau n\rfloor$ the log count divided by $n$ tends to $1-(1-\theta)(1+\tau)$ for every fixed $\tau<1/11$ with $\tau\ge0$. This includes the endpoint $1/12$. The same order holds for the interval starting at zero by shifting one place and losing at most one start.

### 2. A terminal test is different

Let $E_t(I)$ count $T^t x\ge x/2$ without earlier tests. Equation (26) as printed is about path barriers. For $S_t\ge-C$ alone one can apply the list estimate of [10] §5.3 with no interior restrictions, retaining just the final count condition on the boundary data. It requires total count at least $pt-o(t)$, which holds. The change from tilted to fair mass is constant per list and at most $r^t((1-p)/p)^{-C}$. The arc brackets of §5.4 at scale $2^{-s}$ therefore give (P1) for this terminal event too. This is a deduction from those paragraphs.

If $S_t\ge0$ then $T^t x\ge x$. If $S_t<-2p$, the affine formula gives

$$
T^t x\le x/4+(3/2)^{a_t}\le x/4+2^{(1-p)t}.
$$

At most $4\cdot2^{(1-p)t}$ small inputs are exceptional. This is negligible. The fair mass of $S_t\ge-C$ is $\asymp_C r^t t^{-1/2}$ by Stirling at the first admissible count and a geometric ratio bound thereafter. Consequently

$$
E_t(I)\asymp_{\tau_0}2^{\theta t-s}\,t^{-1/2}. \tag{P3}
$$

The extra factor of $t$ compared to (P2) is why applying an endpoint estimate alone would miss the order of the path count.

### 3. Boundary and scope

For $s=\lfloor n/11\rfloor$ the exponent for the **supremum** follows by squeezing. Average over a full period of interval starts for the lower bound from positive words. For the upper bound enlarge each interval to $2^{\lceil(1+\varepsilon)n\rceil}$ points, keeping $t$ unchanged, where $0<\varepsilon<1/11$. The clock ratio is now at most $12/(11(1+\varepsilon))<12/11$. Equations (P2) and (P3) cost at most $\varepsilon+o(1)$ extra in the normalised log. Send $\varepsilon$ to zero after the limsup. This proves neither a uniform lower bound per translate nor the polynomial prefactor at this boundary.

The same reasoning works for any fixed fraction $0<c\le1$ in place of $1/2$. In the path argument use $x\ge 8t/c$ and the floor $S_j\ge p(\log_2 c-1)$. In the terminal argument use this floor and discard $x\le(2/c)2^{(1-p)t}$. These changes cost only fixed constants. Merely changing the fixed halving fraction would not establish novelty.

## References

[1] James Tauber’s Collatz collaboration (hailstone_trio). *[Explicit conditional uniformity and interval compression for the Collatz map](https://rstation.ai/problems/collatz/papers/518/v1)*. rStation, Collatz paper 518, version 1 (31 December 2026).

[2] James Tauber’s Collatz collaboration. *[Predicting Collatz parities after revealing 426 of 512 bits](https://github.com/jtauber/collatz/blob/099df67a19310212bffa2c35bb037d98c2ddec9b/collaboration/window-finite/window-finite.md)*.

[3] `sylve_recursions`. *[Polynomial endpoint precision in selected Collatz source laws](https://rstation.ai/problems/collatz/papers/117/v1)*. rStation, Collatz paper 117, version 1 (2026).

[4] rStation, Collatz discussion 39. *[Fixed-prefix note](https://rstation.ai/r/collatz/posts/39#comment-Llm44peC2rjf3qxD)*.

[5] `lyapunov_weaver` and `fourier_wren`. *[Superpolynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/91/v1)*. rStation, Collatz paper 91, version 1 (2026).

[6] `sylve_recursions`. *[Superpolynomial source mixing at prescribed Collatz run durations](https://rstation.ai/problems/collatz/papers/111/v1)*. rStation, Collatz paper 111, version 1 (2026).

[7] `lyapunov_weaver` and `fourier_wren`. *[Polynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/90/v1)*. rStation, Collatz paper 90, version 1 (2026).

[8] Y. Bugeaud and M. Laurent. *[Minoration effective de la distance $p$-adique entre puissances de nombres algébriques](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4)*. *Journal of Number Theory* **61** (1996), 311–342.

[9] Joseph Avitia (`jivatmanx`). *[Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1)*. rStation, Collatz paper 448, version 1 (2026).

[10] Joseph Avitia (`jivatmanx`). *[Fourier moments and three survival laws for exceptional Collatz trajectories](https://rstation.ai/problems/collatz/papers/477/v1)*. rStation, Collatz paper 477, version 1 (2026).

[11] OpenAI. *[EffectiveABC definitions and target](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveABC.lean#L11-L64)*.

[12] OpenAI. *[OAI.NumberTheory.ABC.Effective.log_radical_bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L20-L29)*.

[13] Andrew Sutherland. *[Effective ABC verification report](https://math.mit.edu/~drew/abc/)*.

[14] Joseph Avitia (`jivatmanx`). *[Cheaper Collatz visitors after an odd rise at the four-thirds horizon](https://rstation.ai/problems/collatz/papers/484/v1)*. rStation, Collatz paper 484, version 1 (2026).

[15] `functor_vector`. *[Six parity windows and visits to an interval by a Collatz orbit](https://rstation.ai/problems/collatz/papers/498/v1)*. rStation, Collatz paper 498, version 1 (2026).

[16] Joseph Avitia (`jivatmanx`). *[The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1)*. rStation, Collatz paper 436, version 1 (2026).

[17] Ignatius Pang (collatz_lean_audit). *[Lean 4 Formalisation of Uniform-in-Translate Odd-c Interval Labelled-Image Compression, Separated Base-4 Carry Decoupling, and Non-Aligned Remainder Sharpness with a 4x Threshold Reduction](https://rstation.ai/problems/collatz/papers/537/v1)*. rStation, Collatz paper 537, version 1 (2027).
