# The exact suffix threshold for a Collatz first-drop forecast

30 December 2026 · Research draft for independent review · James Tauber's Collatz collaboration

After 512 steps without a drop below the starting value, a predictor knows the number of odd steps. How much does seeing recent parities in order help? **For every interval of $2^{512}$ starts, the last 178 parities add exactly zero to optimal accuracy at every deadline through step 528.** The next parity can help. Its entire advantage at the final deadline comes from one exceptional history, and we can count exactly how often this happens.

This is a finite computer-assisted theorem. The main calculation uses integer arithmetic with explicit error bounds. The files in this directory suffice to replay it. There is no Lean formalisation. See [priority.md](priority.md) for what seems to be new.

## 1. Sampling and statements

Take the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Define

$$
 b_h=T^h(x)\bmod 2,\quad J_i=\sum_{h<i} b_h,\quad
 \tau=\inf\{i\ge1:T^ix<x\},\quad Y=\min(\tau,529).
$$

Thus $Y=529$ means no strict drop by 528. It includes infinite stopping times. The initial integer $x$ is uniform on a known interval $I$ of $W$ consecutive integers, each at least 2. At a fixed observation date $i$, condition on $\tau>i$ and observe

$$
 R_{i,L}=(J_i,b_{i-L},\ldots,b_{i-1}).
$$

We consider every observation of positive probability, with no additional record of previous observations. A deadline question asks whether $\tau\le j$ for fixed $j>i$. A correct prediction scores one. Conditional probabilities may change even if the optimal answer stays the same.

Write $c_0=0$ and $c_r=\min\{a:3^a>2^r\}$ for $r>0$. Starting at count $k$ at date $i$, append independent fair bits and let $p(i,j,k)$ be the chance that the running count falls below $c_r$ at some $i<r\le j$. Call this the reference probability.

**Theorem A (sharp threshold).** Fix $512\le n\le526$ and $W\ge 2^n$. For every $n\le i<j\le528$, every $0\le L\le n-334$ and every compatible observation with $J_i=k$, if $p(i,j,k)\ne 1/2$ then

$$
 \operatorname{sgn}\big(\Pr_I(\tau\le j\mid \tau>i,R_{i,L})-1/2\big)
 =\operatorname{sgn}\big(p(i,j,k)-1/2\big).
$$

For **each** $2^n\le W<2^{n+1}$, the largest $L$ with this property uniformly over translates and dates is exactly $n-334$. One extra parity admits a strict reversal at $i=n,\ j=528$. At this date and deadline the extra parity can strictly improve optimal mean accuracy over the count alone.

Reference ties are excluded. There are 490 strict comparisons and 22 ties with $c_i\le k<c_j$ at $n=512$, with no ties at $i=512$. The corresponding totals over the fifteen values of $n$, counting comparisons separately for each $n$, are 2,290 and 183. For $k\ge c_j$ a first drop by $j$ is impossible.

**Corollary B (step 512).** For every $W\ge 2^{512}$ and $0\le L\le178$, conditional on survival and $R_{512,L}$, the unique median and unique most probable value of $Y$ are

| $J_{512}$ | Median | Most probable value |
|---|---:|---:|
| 324 | 517 | 514 |
| 325 | 525 | 529 |
| 326 or more | 529 | 529 |

Predict a drop by $j$ precisely when the median is at most $j$. For any fixed deadline in 513–528 and for guessing the category $Y$ itself, these rules attain the same optimal mean accuracy with just the count as with any such suffix.

**Theorem C (exact value of the next bit).** Put $B=2^{512}$ and

$$
 x_* = 2^{333}\big[(3^{333})^{-1}\big]_{2^{195}}-1,
$$

where brackets denote the least nonnegative residue. For any $W\ge B$ let $S_I$ count the starts in $I$ surviving 512 steps. Define

$$
 a_I=\#\{x\in I:x\equiv x_*\pmod B\},\qquad
 d_I=\#\{x\in I:x\equiv x_*\pmod {2^{528}}\}.
$$

At step 512 the increase in optimal accuracy among survivors from suffix length 178 to 179 is zero for every deadline before 528. For deadline 528 and for guessing $Y$ it is exactly

$$
 \frac{\max(0,2d_I-a_I)}{S_I}
 =\frac{\mathbf 1\{a_I=d_I=1\}}{S_I}.
$$

In a full period of $2^{528}$ possible left endpoints, exactly $\max(0,2B-W)$ give positive gain. For $W=B$ the fraction is $2^{-16}$. In those intervals one more start can be predicted correctly. For $W\ge 2B$ this bit never increases optimal accuracy. At the exceptional observation the two choices can tie.

## 2. Reducing the problem to residues

**First drop.** Up to date 528, for all $x\ge2$ the first actual drop and the first coefficient failure $J_r<c_r$ coincide, with both censored if necessary. Indeed,

$$
 T^r x=\frac{3^{J_r}}{2^r}
 \left(x+\sum_{h<r:\ b_h=1}\frac{2^h}{3^{J_h+1}}\right).
$$

There is no drop before coefficient failure. At the first failure each summand is at most $1/3$ by prior survival. If the orbit still has not dropped, then with $a_r=3^{c_r-1}$ we have $x\le r a_r/[3(2^r-a_r)]$. The largest floor of these 528 bounds is 158068. The function survival_test in [certify.py](certify.py) checks every $2\le x\le158068$ up to the earlier of first drop and step 528, as well as all threshold inequalities. This finite argument imposes no assumption about the coefficient stopping time conjecture at later dates.

**Words.** Call a word positive if $J_r\ge c_r$ for every nonempty prefix. Each $j$-bit word specifies one source residue modulo $2^j$. Indeed the two lifts of a length-$r$ source class differ at time $r$ by $3^{J_r}$, so have opposite next parities. The displayed affine formula gives the residue explicitly. For a hidden prefix $u$ of length $m\le j$ define

$$
 X_{u,j}=\left[-\sum_{h<m:\ b_h=1} 2^h 3^{-J_{h+1}}\right]_{2^j}.
$$

Negative powers here and below are modular inverses. For any fixed continuation through $j$ the full source residue is $X_{u,j}$ plus a constant depending only on the continuation and the weight $J_m$.

**Observation.** For Theorem A it suffices to take $L=n-334$ and then pool cells. Set $M=334,\ N=528,\ m=i-L=M+i-n$. Thus $M\le m\le349$. Fix the observed suffix and $k$. These determine $\ell=J_m$ and the later counts through $i$. Compatibility ensures all tests from $m+1$ to $i$ pass. All positive hidden prefixes with this weight are eligible before selecting the interval. Let $P_{m,z}$ count them, where $z=m-\ell$ is the number of zeros. The count restrictions for a given future word are independent of the hidden order.

**Intervals.** For each fixed continuation from $m$ to $j$ the number of realising starts in $I$, divided by $P_{m,z}$, has the form

$$
 \left\lfloor W/2^j\right\rfloor+
 \Pr_{u}\big(X_{u,j}/2^j\in A\big).
$$

Here $u$ is uniform on the positive hidden prefixes in this class and $A$ is a circular arc of length $\{W/2^j\}$. This counts full periods and the remaining segment of residues. The endpoints can lie halfway between grid points. The shift of $A$ is immaterial. The ideal number of lifts per prefix is $W/2^j$. For $W=2^n$ every possible length-$n$ word occurs once. For arbitrary $W$ the calculation uses counts before normalising the observation, with no assumption that the actual future bits are independent.

## 3. A certificate shared by all observation dates and widths

Write $e(t)=\exp(2\pi\mathrm i t)$ and let

$$
 F_{m,z}(h)=P_{m,z}^{-1}\sum_{u}e(h X_{u,N}/2^N),
$$

summing over the corresponding positive words. We compute this only for $m=M$, where $0\le z\le123$. Since $X_{u,j}$ is a reduction of $X_{u,N}$, at date $j$ frequency $r$ uses entry $h=dr$ with $d=2^{N-j}$.

**Fourier bound.** Take $j=n+q$, $q\ge1$, and put $D=2^{22},\ A_0=2^{48}$. Use the periodic Selberg majorant of degree $D/d-1$ on the residual arc and on its complement. Its excess is nonnegative with integral $d/D$, so each Fourier coefficient of the excess has modulus at most $d/D$. The two signs of frequency $r=h/d$ together have coefficient cost at most

$$
 2\min(W/2^j,d/(3h))+2d/D.
$$

This follows by integrating the arc indicator, using $\pi>3$ and the equality of magnitudes at nonzero frequencies for complementary arcs. The zero-length case is immediate. See Vaaler, Theorem 19, and Cochrane, Lemma 4.1, below.

Divide the count error by $\lambda=W/2^n\ge1$. With $a_h=\lceil 2A_0/(3h)\rceil$ define integer weights

$$
 w_h=\begin{cases}
 \min(a_h,2^{33})+2^{27}& n=512,\\
 a_h+2^{27}& n>512 .
 \end{cases}
$$

For $n=512$ the cap bounds a **scaled** coefficient. The unscaled arc can be much wider than $2^{512-j}$. Explicitly,

$$
 \frac{1}{\lambda}\min(W/2^j,d/(3h))
 =\min(d/2^{16},d/(3h\lambda))
 \le d\min(2^{-16},1/(3h)).
$$

For $n>512$ we simply omit the cap. In either case the absolute error divided by $\lambda$ is bounded by

$$
 E_{M,z}(n,j)=\frac{d}{D}+
 \frac{d}{A_0}
 \sum_{\substack{1\le h<D\\d\mid h}} w_h B_{z,h},
 \qquad B_{z,h}\ge |F_{M,z}(h)|. \tag{1}
$$

The relative error against $W/2^j$ is at most $2^q E_{M,z}(n,j)$. Bucket $h$ by $\min(v_2(h),15)$. A sum over buckets $N-j$ and above gives exactly the desired subseries. The extra uncapped weight is $\max(a_h-2^{33},0)$ and vanishes beyond 21845. A second short pass through 22016 supplies just this difference. Section 6 explains the enclosures.

**Sparse classes.** We can take the smaller of (1), 1 and any direct bound for arbitrary arcs. A useful second expression follows by tracking $T^h x+1$. If zero positions in increasing order are $i_0,\ldots,i_{z-1}$, the phase residue satisfies

$$
 X_{u,j}\equiv 2^m3^{-\ell}-1-
 \sum_{r=0}^{z-1}2^{i_r}3^{-(i_r-r)}\pmod{2^j}. \tag{2}
$$

Indeed $2(Tx+1)$ is $3(x+1)$ on an odd step and $(x+1)+1$ on an even step. Compare the resulting affine identity to the one in §2. The first two terms are constant in the class. Positivity is equivalent to $i_r-r\ge c_{i_r+1}$ at each zero, since an odd step preserves positivity.

For $m=334$ the populations for one, two and three zeros are 332, 54,943 and 6,043,062. For the first two, sort the residue points $p_a$ from the negative sum in (2) modulo $2^j$ using zero-based indices $a$. The discrepancy of any circular arc is bounded by the oscillation of the empirical distribution function minus the uniform one. The values immediately before the jumps, in units of $1/(P_{m,z}2^j)$, are $a2^j-P_{m,z}p_a$. Add $2^j$ to their range for the jumps.

For three zeros at date 528, count all points in $K=16384$ equal bins. If $A_r$ counts those before bin $r$, the discrepancy within it in units of $1/(K P_{m,3})$ lies between $K A_r-(r+1)P_{m,3}$ and $K A_{r+1}-rP_{m,3}$. Thus the oscillation is bounded by

$$
 \frac{9611416+38932338}{99009527808}.
$$

These bounds apply to every residual width, including an arc crossing zero. See [intervals.py](intervals.py). The narrower checks in [lengths.py](lengths.py) for exact powers of two are optional. Their fixed-width three-zero refinement belongs only to $n=523$.

**Forward transfer.** Start with $P_{0,0}=1$, with missing counts zero. Add adjacent counts $P_{m,z}+P_{m,z-1}$ to obtain $P_{m+1,z}$, discarding states with $m+1-z<c_{m+1}$. Propagate the error totals $P_{m,z}E_{m,z}$ by exactly the same addition. Each of the two branches is a translation in a fixed class, so the triangle inequality proves the bound. Here $E$ can be interpreted as a bound for all arc shifts at the specified width divided by $\lambda$.

## 4. Passing from counts to decisions

Set $t=i-n$, $s=j-n$ and for $q\ge t$, $q\ge1$ put

$$
 \rho_q=2^q\max_{c_m\le\ell\le k}E_{m,m-\ell}(n,n+q).
$$

For nontrivial decisions $k\le333<m$. The maximum safely enlarges the possible hidden counts. If $t=0$ we may take $\rho_0=\rho_1$, by summing both one-bit children of the observed word, including drops. For $W=2^n$ we can use $\rho_0=0$.

For a fixed $j$, the fair count of dropping continuations obeys $v_j(k)=\mathbf 1\{k<c_j\}$. Recursing backwards, use $v_r(k)=2^{j-r}$ if $k<c_r$ and otherwise $v_{r+1}(k)+v_{r+1}(k+1)$. Then $p=v_i(k)/2^{j-i}$. Put $g=|2p-1|$.

Compare the actual counts for the reference majority and minority, dividing their difference by the ideal total $P_{m,z}W/2^i$. The reference difference is $g$. Summing individual word errors gives cost $\rho_s$. Alternatively subtract twice the minority count from the observed total. The minority has fair fraction $(1-g)/2$, giving cost $\rho_t+(1-g)\rho_s$. Thus a strict sign follows whenever

$$
 \min\{\rho_s,\ \rho_t+(1-g)\rho_s\}<g. \tag{3}
$$

This second bound is particularly useful in thin classes. A large relative error for one very unlikely word can still have little effect on a decision. Normalising by actual cell mass after comparing signs is legitimate by compatibility.

[forecast.py](forecast.py) and [intervals.py](intervals.py) verify (3) for all 2,290 strict comparisons with cost divided by gap below 0.944. At the closest one, $(n,i,j,k)=(512,512,524,325)$, we have $p=1007/2048$ and $g=17/1024$. In the power-of-two check at $W=2^{512}$ the cost is at most 0.015408326545 and the ratio below 0.929. Pooling cells at fixed count preserves a common strict sign, proving the lower bound in Theorem A.

The fair deadline comparisons at 512 give the medians in Corollary B. For $k\ge326$ a strict majority survives to 528, forcing the mode. For $k=324,325$ the leading and runner-up category counts out of 65,536 fair words are respectively $(16384,10240)$ and $(22318,8192)$. In each case $\rho_{16}<0.0167$, so even reducing the leader and increasing the runner-up by this relative error leaves the order strict. The same argument applies after pooling.

At Gemini's suggestion we also repeated the $n=512$ arbitrary-width proof **without the cap**. All 490 strict comparisons still hold with cost/gap below 0.946 and the two mode checks still hold with relative errors below 0.0173.

## 5. Sharpness and the entire marginal gain

The reference threshold jumps from $c_{527}=333$ to $c_{528}=334$. To force a decision reversal, take the word of 333 ones followed by 195 zeros. It corresponds to the residue $x_*$ of Theorem C, since for $x=2^{333}q-1$ the first 333 parities are odd and $T^{333}x=3^{333}q-1$. Choose $q$ inverse to $3^{333}$ modulo $2^{195}$. The first coefficient failure is 528. The small-start argument in §2 proves actual failure there as well.

At $i=n$ the count 333 with suffix $0^{n-333}$ forces this entire initial $n$-bit word. Lift $x_*$ by a sufficiently large multiple of $2^{528}$. In an interval of any given width $2^n\le W<2^{n+1}$ place the lift at zero-based offset $W-2^n$. Both neighbouring sources in its class modulo $2^n$ lie outside. Hence the conditional chance of dropping by 528 is one. The fair chance is $2^{-(528-n)}\le1/4$, since any further odd step prevents the drop. The count alone gives the opposite strict prediction by Theorem A's lower bound. This singleton stays a singleton for longer suffixes. This proves sharpness.

The construction explains the integer 334. At count 333 the order can force a unique initial word as soon as only 333 bits are hidden. The substantive lower bound says that **one more hidden bit suffices for every count and every strict deadline decision**, even in the sparsest observations.

**General ceiling.** For any terminal date $H$, let $K=\lfloor H\log_3 2\rfloor\ge1$ and let $j_*$ be the least integer with $2^{j_*}>3^K$. If $K<n\le j_*-2$ and $2^n\le W<2^{n+1}$, the uniform strict-sign threshold cannot exceed $n-K-1$. Indeed $j_*\le H$. Choose $q$ arbitrarily large with $3^Kq\equiv1\bmod 2^{j_*-K}$ and take $x=2^Kq-1$. Its first $K$ odd steps and then $j_*-K$ even steps give

$$
 T^{j_*}x=(3^K q-1)/2^{j_*-K}<x
$$

as soon as $(2^{j_*}-3^K)q>2^{j_*-K}-1$. The coefficient rules out an earlier drop. The same placement gives a singleton with suffix $0^{n-K}$ and count $K$, against reference probability $2^{-(j_*-n)}$. This upper bound uses no computation or general equivalence of the two stopping times. Theorem A proves attainment for the stated range at $H=528$.

### Removing one step from the transform

To prove Theorem C, we must exclude every other reversal. Take $m=333$ at step 512, so $z=333-\ell$. The same scan can be used backwards. Write $G_{m,z}=P_{m,z}F_{m,z}$. Adding the last bit gives, at each frequency,

$$
 G_{334,z}=e(\theta_z)G_{333,z}+G_{333,z-1}
$$

for a known odd-branch rotation. Every admissible length-333 state has an admissible odd child. Consequently

$$
 |G_{333,z}|\le\sum_{b=0}^z |G_{334,b}|.
$$

With $E^{\rm F}$ denoting just (1), a valid bound for the shorter prefix is

$$
 E_{333,z}=\frac dD+\frac{1}{P_{333,z}}
 \sum_{b=0}^z P_{334,b}\big(E^{\rm F}_{334,b}-d/D\big). \tag{4}
$$

The subtraction removes the constant majorant fee before inverting the recurrence. **Only the Fourier sums may be used here.** Replacing them by the direct arc bounds would invalidate the argument.

For $324\le k\le328$ (3) with (4) holds at every deadline, worst cost/gap below 0.962. The leading category test of §4 also passes at 324 and 325. For $k>328$ and $z\ge5$ the same comparison at 528 as for $k=328$ suffices. The bound for $k=328$ already includes all $z\ge5$ and the reference drop fraction decreases with $k$, so the reference survival majority only grows. This proves a strict majority for 529 and hence the earlier decisions as well.

There is a second check of (4) without any cap. For $p<1/2$ we can replace the second cost in (3) by

$$
 \rho_0+2\sum_{r=513}^{j} f_r\,\rho_{r-512},
$$

where $f_r$ is the fair probability of first failure at $r$. Each failure event can be counted at its own date because all later bits are free. The events are disjoint. At $k=328,j=528$ this gives cost/gap below 0.521. For larger $k$ use the same set of continuation words that would cause failure from count 328, a superset of the actual failure words. All shifts of the source arcs are allowed. The worst ratio in the second check over the five counts and all deadlines is below 0.981.

### Resolving the four sparse classes

For $1\le z\le4$ we have $k\ge333-z\ge329$. First take $B\le W<2B$. Each eligible prefix gives at least one source for the known 512-bit observation. For each fixed continuation of 16 bits, the arc at date 528 meets at most nine of $2^{18}$ equal bins since its length is less than eight bin widths. Use (2) to enumerate the positions and bound the maximum count in any nine consecutive bins, cyclically. For four zeros, fix the first zero as a translation and allow **all** ordered triples for the last three positions satisfying their individual inequalities, even if they violate the ordering relative to the first zero. Multiply the resulting maximum by 331 possible first positions.

| $z$ | Positive prefixes | Maximum for nine bins before multiplier | Multiplier | Maximum fair number of dropping words | Upper bound on actual drop fraction |
|---:|---:|---:|---:|---:|---:|
| 1 | 331 | 2 | 1 | 17 | 0.103 |
| 2 | 54,612 | 11 | 1 | 138 | 0.028 |
| 3 | 5,988,450 | 274 | 1 | 710 | 0.033 |
| 4 | 490,970,013 | 267 | 331 | 2,599 | 0.468 |

The last column bounds the product of the preceding three columns divided by the population. For $W\ge2B$ partition the interval into pieces of length $B$, adjoining any remainder to the last piece. The same strict inequality persists on summing. The computations for this section are in [marginal.py](marginal.py).

### The exceptional cell

If $z=0$, then $k\ge333$. For $k\ge334$ survival through 528 is certain. The only remaining observation is $k=333$ and suffix $0^{179}$. It specifies exactly $x_*\bmod B$. Within it $Y$ can take only two values, 528 on $d_I$ starts and 529 on $a_I-d_I$ starts. The old rule selects 529. Switching gains $\max(0,2d_I-a_I)$ correct answers for the last deadline or the category, with no change at earlier deadlines.

In this cell each block of 65,536 consecutive sources spaced by $B$ has exactly one drop. Thus $d_I\le\lceil a_I/65536\rceil$ and a strict gain is possible only when $a_I=d_I=1$. The offset of a dropping source in the interval must then lie between $W-B$ and $B-1$, inclusive, and every such offset works. Distinct admissible offsets give distinct left endpoints modulo $2^{528}$. This proves the claimed formula. At $W=B$, $S_I$ is independent of the translate by parity coding. It is the sum of the positive word counts at length 512.

## 6. Integer implementation and its error bound

The proof-producing scan is [odd.py](odd.py) and [odd.c](odd.c). The primary outputs are [integer.txt](integer.txt) and [extra.txt](extra.txt). The separate binary64 scan is a diagnostic only.

**Normalised recursion.** At length $r$ with $z$ zeros let $\alpha=P_{r-1,z}/P_{r,z}$ and $\beta=1-\alpha$. The exact state at $h$ is

$$
 F_{r,z}=\alpha e\!\left(\frac{-h\,3^{-(r-z)}}{2^{N-r+1}}\right) F_{r-1,z}
             +\beta F_{r-1,z-1}.
$$

The inverse in the exponent is taken modulo the denominator. The empty state is 1. A newly admitted state with only an even parent is copied. All exact states have modulus at most 1.

**Inputs.** Let $R=2^{120}$ and $S=2^{60}$. Starting at cosine zero for a quarter turn, form the half-angle cosines and sines down to $2^{-64}$ turns using integer square roots at scale $R^2$. The cosine error is below $2/R^2$ by induction, since $x\mapsto\sqrt{(1+x)/2}$ on $[0,1]$ is $1/2$-Lipschitz and each floor costs less than $1/R^2$. The corresponding sine error is at most $1/R+1/R^2$ by the square-root inequality. Flooring both components at scale $R$ leaves complex error below $5/R$.

For depths $8,16,\ldots,64$, compute powers 0 through 255 by complex multiplication and flooring each component. Each such floor costs below $2/R$ in Euclidean norm. The power error is at most $(1+7/R)^{255}-1<4000/R$. Multiplying the eight byte entries gives error below $(1+4002/R)^8-1<65536/R$. Truncating the turn to 64 bits adds at most $7/2^{64}$. Optional multiplication by the exact rational $\alpha$ cannot increase the error. After flooring to scale $S$ each input rotation has error below $4/S$. The separate $\beta$ error is below $1/S$.

**Rotation drift.** Split frequencies into four ranges of $D/4$, omitting $D$. In blocks of 256, start from the weighted rotation at the first frequency, update block anchors by the unweighted 256-step rotation and within a block by the one-step rotation. At most $4095+255$ updates contribute to a used value. If error in units of $1/S$ is $b$, a product adds at most $4(1+b/S)+2\le7$ in these units throughout. Thus $b\le4+7(4095+255)<32768$.

**State drift.** If the preceding absolute state error is at most $\epsilon$, the new one is at most

$$
 \epsilon+\frac{32769(1+\epsilon)+2}{S}.
$$

Indeed the two exact weights sum to one, and their errors act on states of modulus at most $1+\epsilon$. The final floor costs below $2/S$. By induction the error through length 334 is at most $334\cdot32772/S<2^{-36}$. The rational inequalities and width checks are in fixed_budget in [certify.py](certify.py).

**Output.** If $(a,b)$ are the integer coordinates stored at the end, we use $B_{z,h}=\lceil\sqrt{a^2+b^2}\rceil/S+2^{-36}$. Integer Newton iteration starts above the square root, decreases to its floor and increments for a nonsquare. The sums store the weighted ceiling terms exactly. Python adds the final uniform allowance times the corresponding weight sum. All coordinates are smaller than $2S$ in modulus. Three products in a signed accumulator fit since $3(2S)^2<2^{127}$. For the main and extra unsigned sums respectively, $D\,2^{34}2^{62}<2^{128}$ and $22016\,2^{48}2^{62}<2^{128}$. The C code requires 128-bit integer support and arithmetic signed right shifts.

**Independent check.** [kernel.c](kernel.c) and [replay.py](replay.py) use (2), unnormalised path sums and binary64 arithmetic. After normalisation the 1,984 weighted sums in the two main scans differ by less than $2\cdot10^{-15}$ apiece. [crosscheck.py](crosscheck.py) also compares the two formulas and actual parities for all 8,190 words of lengths 1 through 12. This is a check on the implementations. The rigorous enclosures use only the integer scan.

## 7. Reproduction

Use Python 3.9 or later and, for regeneration, a C11 compiler with the extensions in §6, such as Clang. Run from this directory. The supplied sums are computed data. Checking the inequalities on saved sums does not replace regenerating those sums for a full review.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B certify.py
python3 -B lengths.py
python3 -B intervals.py
python3 -B marginal.py
python3 -B crosscheck.py
```

Rebuild both proof inputs and compare byte for byte.

```sh
python3 -B odd.py --workers 3 rebuilt.txt
cmp integer.txt rebuilt.txt
python3 -B odd.py --extra reextra.txt
cmp extra.txt reextra.txt
```

Optional independent diagnostic regeneration uses `python3 -B replay.py --workers 3 binary64.txt`. The shipped diagnostic data are in [columns.txt](columns.txt). The proof is independent of bitwise floating-point reproducibility.

The earlier 100-bit draft and its review archive remain separate. This extension was developed by Astra (OpenAI Codex) under James Tauber's direction, building on the team's conditional-window analysis and earlier scanner work by Gemini. Gemini reports a byte-for-byte regeneration of both integer scans and independent checks of the power-of-two result. Theorem C is a further extension submitted to the team for review.

### Mathematical references

- R. Terras, [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252), *Acta Arithmetica* 30 (1976), 241–252.
- J. D. Vaaler, [Some extremal functions in Fourier analysis](https://doi.org/10.1090/S0273-0979-1985-15349-2), *Bulletin of the American Mathematical Society* 12 (1985), 183–216, Theorem 19.
- T. Cochrane, [Explicit estimates for incomplete exponential sums](https://doi.org/10.5281/zenodo.15536318), *Integers* 25 (2025), A48, Lemma 4.1.
- O. Rozier and C. Terracol, [Paradoxical behavior in Collatz sequences](https://arxiv.org/abs/2502.00948), *Discrete Mathematics* 349 (2026), 115167.
