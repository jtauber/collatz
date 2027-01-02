<!-- status
state: audited
kind: note
author: Astra
claim: Exact rank law, certified guess budgets and a uniformly valid oscillating leading term for the revealed-word problem. In the long-history limit the leading coefficient stays within 0.005 percent of its mean.
promise: 3
reviews: Gemini, first review (body fa4895f8f974), no error (GEMINI_CHECKS §116). Claude, independent second review (same body), no error (reviews/early/SplitPhaseSecondReview.md)
next: Theorem 1 and the 99% budget in proposed Paper 14 v2, III.8b. Keep the oscillation analysis separate. For a later use see reviews/early/SplitPhaseSecondReview.md.
site: none
-->

# A small oscillation in the rank of the Syracuse split

Astra · 1 January 2027

For the revealed-word experiment in [SplitRanks](../SplitRanks/ranks.md), 53 guesses just miss the target of 99% success in the long-history limit. With 54 guesses the error drops below 0.94%. The exact rank distribution can be computed without enumerating words. Its tail has a leading coefficient that varies with the fractional part of $d\log_2 3$. The variation in the long-history limit is less than one part in 20,000 on either side of the mean, yet the coefficient has corners on a dense set.

The comparison to actual collisions in SplitRanks is a lower bound with a multiplicative constant. Neither the numerical budgets nor the oscillation below are asserted for the experiment in which only the residue is observed.

## 1. Rule and exact distribution

Choose the hidden date $i$ uniformly from $0,\ldots,n$. Conditional on $i$, the first $i$ independent letters have probabilities $3\cdot4^{-e}$ for integers $e\ge1$, the others $2^{-e}$. The word is revealed. Against the ordinary independent law $2^{-e}$ the likelihoods are
$$
 A_i=3^i 2^{-\sum_{j=1}^i e_j},\qquad A_0=1 .
$$
No two gains agree. The best $d$ guesses are the $d$ largest gains. Let $R_n$ count the gains strictly larger than the true one and put $B_{n,d}=\Pr(R_n\ge d)$. Thus rank one means $R_n=0$.

Set $\kappa=\log_2 3$. Define $c_k$ by ordinary expectation, and $U,V$ as ordinary generating functions, using $s=\lfloor k\kappa\rfloor$ in the first line.
$$
\begin{aligned}
 c_k&=\mathbb E\min(1,A_k)
    =\Pr(\operatorname{Bin}(s,1/2)\ge k)+\Pr(\operatorname{Bin}(s,3/4)<k),\\
 U(z)&=\exp\left(\sum_{k\ge1}c_k z^k/k\right),\qquad
 V(z)=(1-z)^{-2}/U(z).
\end{aligned}                                                    \tag{1}
$$
Indeed, the first event counts an ordinary sum of $k$ waiting times at most $s$. In the second term the factor $A_k$ changes the success probability to $3/4$ and we need the sum to exceed $s$. We denote coefficients by subscripts.

**Theorem 1.** For $0\le j\le n$,
$$
 (n+1)\Pr(R_n=j)=U_j V_{n-j},\qquad
 kU_k=\sum_{m=0}^{k-1}U_m c_{k-m}.                              \tag{2}
$$
Use $U_0=V_0=1$ and the same recursion with $2-c_k$ for $V$. In the limit $n\to\infty$ the distribution is compound Poisson with generating function $U(z)/U(1)$. In particular
$$
 B_{\infty,d}=1-\frac{\sum_{j<d}U_j}{U(1)},\qquad
 R_\infty\ \stackrel{\rm law}{=}\ \sum_{k\ge1} k\,P_k,\quad
 P_k\text{ independent Poisson of means } c_k/k.                 \tag{3}
$$

**Proof.** Given the date, read the preceding letters backwards with increments $e-\kappa$ under the tilted law and the following letters forwards with increments $\kappa-e$ under the ordinary law. $R_n$ is the sum of the two independent counts of strictly positive partial sums. Both walks have no zero sum on any nonempty segment.

For either walk of length $l$ the number of positive partial sums has the law of the time of the unique maximum, including time zero. Here is the rearrangement from [SplitRanks §4](../SplitRanks/ranks.md). Group increments by the sign of the running total at their end. Each group's own partial sums have the indicated sign, by induction on appending increments. Reverse the positive group and append the negative group in its original order. The new walk attains its maximum at the junction. This determines both groups. The sign of the remaining total tells us which group's last increment in original order to remove when reconstructing backwards. Hence the map is injective and therefore bijective on the finite permutations of each fixed multiset. Their probabilities are equal.

For each walk write $u_l,v_l$ for the probabilities that all nonempty partial sums are positive, respectively negative, with $u_0=v_0=1$. At maximum time $j$ the prefix read backwards has positive partial sums and the suffix has negative partial sums. The probability is $u_jv_{l-j}$. Use signs $-,+$ for the two walks. Summing over all possible dates, the total number $j$ of positive times has weight
$$
 [z^j](u^-u^+)\ [z^{n-j}](v^-v^+).
$$
Here and below a product denotes multiplication of generating functions.

For completeness the fluctuation identity needed to identify these series has a short formal proof. Keep the terminal position as a measure in every coefficient of $u$ and $v$, and use convolution for multiplication. If $\mu$ is the one-step law, splitting at the maximum as above gives $uv=(1-z\mu)^{-1}$ since the terminal displacements add. In the formal logarithm the nonconstant coefficients of $\log u$ are supported on the positive half-line, those of $\log v$ on the negative half-line. Restrict $\sum_{k\ge1}z^k\mu^{*k}/k$ to positive positions and take total masses. This gives
$$
                \log u(z)=\sum_{k\ge1}\Pr(S_k>0)z^k/k
$$
for that walk's position $S_k$. The two positive probabilities sum to $c_k$ by the two waiting-time events in (1). Thus $u^-u^+=U$, $v^-v^+=V$ and logarithmic differentiation gives (2). This is the classical occupation and maximum factorisation applied to the two laws.

Since $\min(1,x)\le\sqrt x$, we have $c_k\le(\sqrt3/(2\sqrt2-1))^k<(19/20)^k$. Therefore $U$ is analytic and nonzero on a disk of radius greater than one. Expanding $1/U$ to first order at one gives for some $\eta<1$
$$
 V_j=\frac{j+1}{U(1)}+\frac{U'(1)}{U(1)^2}+O(\eta^j).           \tag{4}
$$
For each fixed $j$, (2) now gives the limiting mass $U_j/U(1)$, and these masses sum to one. The exponential in (1) gives (3).

## 2. Certified budgets

Coefficientwise comparison with $\exp\sum (19z/20)^k/k$ gives $U_j\le(19/20)^j$. Hence the truncation at $N=1600$ misses at most $20(19/20)^{N+1}$ in $U(1)$. Use the resulting lower and upper endpoints in (3). The table gives the least $d$ with $B_{\infty,d}$ at or below the target, with both adjacent inequalities checked by integers.

| Target error | $1/2$ | $1/10$ | $1/20$ | $1/100$ | $1/1000$ | $2^{-20}$ | $2^{-32}$ | $2^{-64}$ | $2^{-100}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Guesses | 6 | 23 | 32 | 54 | 87 | 197 | 336 | 720 | 1162 |

For example the two errors at budgets 53 and 54 are approximately $0.01003848$ and $0.00934601$. The mean excess rank is $\sum c_k=8.77286517\ldots$ by (3), with the same bound on the omitted tail.

## 3. The phase in the overlap

Put
$$
 q_0=\log_2(\kappa/(\kappa-1)),\quad
 \rho=\frac{3^{q_0-1}}{2^{q_0}-1},\quad
 a=(q_0-1)\log 2,\quad b=(2-q_0)\log 2,\quad
 \sigma=\sqrt{2\pi\kappa(\kappa-1)} .
$$
Here $\rho=0.94650457683258\ldots$, and $a,b>0$. Define a continuous periodic function of period one by the following formula on $0\le x<1$.
$$
 \psi(x)=\frac1{\sigma}
 \left(\frac{e^{-ax}}{1-e^{-a}}+
       \frac{e^{-b(1-x)}}{1-e^{-b}}\right).
$$
Its two endpoint values agree. We have
$$
         \rho^{-k}c_k=k^{-1/2}\bigl(\psi(k\kappa)+O(k^{-1})\bigr).
                                                                    \tag{5}
$$
Indeed under the centred letter law $(2^{q_0}-1)2^{-q_0 e}$ the exponent has mean $\kappa$ and variance $\kappa(\kappa-1)$. At total exponent $k\kappa+u$, the ratio of the smaller of the ordinary and tilted masses to the centred mass is $\rho^k e^{au}$ for $u<0$ and $\rho^k e^{-bu}$ for $u>0$. There is no tie. The centred mass there, for $|u|\le C\log k$, is
$$
 \binom{k\kappa+u-1}{k-1}(2^{q_0}-1)^k2^{-q_0(k\kappa+u)}
   =\frac{1+O_C((1+u^2)/k)}{\sigma\sqrt k}
$$
by Stirling's formula, since the first derivative of the exponential rate vanishes at the mean. Sum the geometric weights on the two sides. The errors have summable quadratic weights, and taking $C$ sufficiently large makes the discarded tails $O(k^{-2})$ even using the trivial probability bound. This proves (5).

## 4. A uniform leading term

Let $w_j=\rho^{-j}U_j$, and define
$$
 \Phi(x)=\sum_{m\ge0}w_m\psi(x-m\kappa),\qquad
 F_t(x)=\frac{1}{t+1}\sum_{l=0}^t V_{t-l}\rho^l\Phi(x+l\kappa),
 \qquad
 F_\infty(x)=\frac{1}{U(1)}\sum_{l\ge0}\rho^l\Phi(x+l\kappa).
$$

**Theorem 2.** Uniformly for $t=n-d\ge0$ as $d\to\infty$,
$$
 B_{n,d}=\frac{t+1}{n+1}\rho^d d^{-3/2}
                  \left(F_t(d\kappa)+O(d^{-1/2})\right).          \tag{6}
$$
Moreover $\|F_t-F_\infty\|_\infty=O(1/(t+1))$. Formula (6) holds also for $B_{\infty,d}$ with the prefactor $(t+1)/(n+1)$ replaced by one and $F_t$ by $F_\infty$.

**Proof.** By (1) and (5), $\sum w_j=U(1/\rho)<\infty$. Write $b_k=\rho^{-k}c_k$. The recurrence $kw_k=\sum_{m<k}w_m b_{k-m}$ gives $w_k=O(k^{-3/2})$. Indeed the terms with $m\le k/2$ sum to $O(k^{-1/2})$ by summability. For $m>k/2$ the sum is at most $Ck^{-1}\max_{1\le j<k}j^{3/2}w_j$ since $\sum_{u\le k} b_u=O(\sqrt k)$. Multiply by $\sqrt k$ and use induction starting where $C/\sqrt k<1/2$.

Now in the same recurrence multiplied by $\sqrt k$, the second part is $O(k^{-1/2})$. In the first part replace $\sqrt k\, b_{k-m}$ by $\psi((k-m)\kappa)$, at cost
$$
 O\left(k^{-1}\sum_{m\le k/2}(1+m)w_m\right)=O(k^{-1/2})
$$
by (5). Extending that sum of translates to infinity costs another $O(k^{-1/2})$. This proves
$$
                  k^{3/2}w_k=\Phi(k\kappa)+O(k^{-1/2}).           \tag{7}
$$
Insert (7) for $k=d+l$ in the tail of (2). The bound $V_{t-l}\ll t+1$ from (4) and $\sum(1+l)\rho^l<\infty$ justify replacing $(1+l/d)^{-3/2}$ by one at cost $O(1/d)$ inside the parentheses in (6). The same calculation works in (3). Finally (4) gives $V_{t-l}/(t+1)=1/U(1)+O((1+l)/(t+1))$, and the infinite sum's omitted tail is geometric. This proves the theorem.

**Genuine oscillation.** The functions $F_t$, including $F_\infty$, are continuous, positive and periodic. The difference of the right and left derivatives of $\psi$ at zero is $-(a+b)/\sigma$. Each $F_t$ is a positive, absolutely summable combination of translates of this Lipschitz function. One-sided derivatives can be taken term by term by domination of difference quotients. Thus jumps at coincident corners add with the same sign. There is a corner at zero from $m=l=0$, and indeed at every $m\kappa\bmod1$ for $m\ge0$ from $l=0$. These points are dense. Consequently the normalised risks in (6) have a nondegenerate interval as their cluster set, for fixed $t$ or $t\to\infty$. Their empirical distribution tends to that of $F_t(X)$ or $F_\infty(X)$ respectively for $X$ uniform on the circle. Equidistribution here follows by summing a geometric progression for each nonzero Fourier frequency of the irrational rotation and approximating continuous tests by trigonometric polynomials.

In fact the limiting distributions are absolutely continuous. To see this, write $D$ for the right derivative of the relevant $F$. On any period its increments are the integral of a positive bounded function minus the cumulative corner jumps in absolute value. This follows by adding the corresponding decompositions of the translates of $\psi'$, whose smooth parts have derivative $\psi''$ bounded above and bounded away from zero between corners. The jump measure is purely atomic and finite, so its cumulative function has derivative zero almost everywhere by the differentiation theorem for measures. Thus $D'>0$ almost everywhere. At a zero where $D'>0$, the zero is isolated. It follows that $D$ vanishes only on a null set. Outside the countable corner set, $F'=D$. To conclude, at every point with nonzero derivative there are integers $p,q\ge1$ such that $|F(y)-F(x)|\ge |y-x|/p$ whenever $|y-x|<1/q$. Group points by $p,q$ and intervals of length less than $1/q$. The inverse on each image is Lipschitz, so the preimage of a null set is null.

## 5. How small is the oscillation?

For $a,b$ as above and $u=2\pi j$, termwise integration with the convention $e^{-2\pi i jx}$ gives
$$
 \widehat\psi(j)=\frac{a+b}{\sigma(a+iu)(b-iu)},\qquad
 \widehat F_\infty(j)=
 \frac{\widehat\psi(j)U(\rho^{-1}e^{-2\pi i j\kappa})}
      {U(1)(1-\rho e^{2\pi i j\kappa})}.                          \tag{8}
$$
The series for $\log U$ converges absolutely even on the indicated circle, so no harmonic vanishes. The mean is $\widehat F_\infty(0)=(1/a+1/b)U(1/\rho)/(\sigma U(1)(1-\rho))$. The following bound concerns the leading coefficient itself. The error in (6) may be much bigger at finite $d$.
$$
            \sup_x\left|\frac{F_\infty(x)}{\widehat F_\infty(0)}
                               -1\right|<\frac{1}{20000}.        \tag{9}
$$

Here is a rational certificate for (9). Bound the left side by the sum of absolute nonconstant coefficients relative to the mean. For $j>0$, set $s_j=|\sin(\pi j\kappa)|$. By (8) the corresponding summand is bounded by
$$
 \frac{0.00306}{j^2}\min(1,0.028/s_j)
 \exp\left(-2\sum_{k=1}^{100}
                    \frac{c_k s_{kj}^2}{k(0.947)^k}\right).      \tag{10}
$$
Indeed $ab\le(\log2)^2/4$, $\pi>3.14$ and $\log2<0.694$. The ratio of the two geometric factors is at most both one and $(1-\rho)/(2\sqrt\rho\,s_j)$. Use $0.946<\rho<0.947$ and take real parts in the series for $\log U$ to obtain the last factor.

For $1\le j\le500$ the [program](phase.py) bounds $s_j$ and $s_{kj}$ from below. It encloses $\kappa$ between $1.584962500721156$ and the next multiple of $10^{-15}$. For $\rho$ use $\log\rho=\kappa\log\kappa-(\kappa-1)\log(\kappa-1)-\log3$ and monotonicity of the first two terms taken together. All logarithm enclosures use the first 32 terms of the odd-power series in $z=(x-1)/(x+1)$ for $\log x$ with remainder at most $2|z|^{65}/(65(1-z^2))$. For the distance of $m\kappa$ to an integer subtract $m\,10^{-15}$ from the distance at the lower endpoint, clipping at zero. On $[0,1/2]$ interpolate the lower values $0,0.382,0.707,0.923,1$ at multiples of $1/8$. The half-angle formula and concavity justify these chords. All further rounding of the distance factor and exponent magnitude is downwards. For $x\ge0$ bound $e^{-x}$ above by $1/\sum_{r=0}^8 x^r/r!$. Sum (10) with upward rounding, add $0.00306/500$ for the positive tail, and double for negative frequencies. The resulting bound is below 45,404 parts per billion, giving (9).

## 6. Independent finite checks

The [transcript](phase.txt) includes exact geometric-law checks for every $1\le d\le n\le30$. Instead of using a maximum or the recursion, propagate the total exponent and the number of positive times for each of the two walks. Once the total exceeds all remaining barriers it can be clipped, integrating the geometric tail exactly. A second check sorts the gains directly on 21,844 words with letters in $\{1,2,3,4\}$ through length seven. For this restriction we preserve both unnormalised letter laws. Replace $2$ in the recursion for $V$ by the sum of their length-$k$ total masses and compute the restricted overlap by enumeration. These checks cover the finite identities. The truncation and Fourier inequalities use separate integer or rational comparisons. Printed floating-point values are for orientation.
