# When do the last 100 parities change a Collatz first-drop prediction?

**Paper 2 research supplement · 30 December 2026 · candidate for independent review**

Suppose a Collatz trajectory has stayed at or above its starting value for 512 steps. Knowing how many of those steps were odd, one must decide whether it will fall below its start by a given deadline in the next sixteen steps. How much does it help to see the last 100 parities in their exact order?

**For this decision, under the sampling law below, the gain in optimal success probability is exactly zero.** We get a strict decision for every compatible string, even one whose probability is tiny. The result concerns which answer is more likely. The actual probabilities may vary with the string.

## 1. Statements

Use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $b_i=T^i x\bmod 2$, $J_i=\sum_{h<i}b_h$ and

$$
\tau(x)=\inf\{i\ge1:T^i x<x\},\qquad Y=\min(\tau,529).
$$

Thus $Y=529$ means no strict drop by 528 and includes infinite stopping times. Fix **any** interval $I$ of $2^{512}$ consecutive integers with least element at least two. The start $x$ is uniform on $I$, which the predictor may know. All statements are uniform in $I$. Observation times and deadlines are fixed in advance. At each observation time $i$ we condition on $\tau>i$. Define the observation

$$
R_{i,L}=(J_i,b_{i-L},\ldots,b_{i-1}).
$$

A compatible observation has positive conditional probability. The loss is one for an incorrect answer and zero for a correct one.

**Theorem 1 (no change to the optimal decision).** At $i=512$, for every compatible $R_{512,100}$, the unique conditional median of $Y$ and its unique most probable value are as follows.

| Odd steps $J_{512}$ | Median of $Y$ | Most probable $Y$ |
|---|---:|---:|
| 324 | 517 | 514 |
| 325 | 525 | 529 |
| 326 or more | 529 | 529 |

For every deadline $513\le j\le528$, predict a first drop by $j$ exactly when the displayed median is at most $j$. For guessing the category $Y$ itself use the last column. Both rules attain the same optimal mean accuracy with the count alone as with the entire observation. The rule for the deadline 528 succeeds with probability in $[0.767478,0.772566]$. The rule for the category succeeds with probability in $[0.576945,0.582774]$.

There is a corresponding result for later observations. Let $c_j$ be the least integer with $3^{c_j}>2^j$ for $j>0$, and $c_0=0$. Given a time $i$, count $k$ and later deadline $j$, the **reference forecast** appends independent fair bits to the count and asks whether the count ever falls below $c_t$ at a time $i<t\le j$.

**Theorem 2 (all strict forecasts).** Fix $512\le i<j\le528$. At each compatible $R_{i,100}$ with $J_i=k$, if the reference probability is strictly above or below $1/2$, the actual conditional probability lies strictly on the same side. The statement also holds with the count alone. There are 490 strict comparisons and 22 reference ties among the 512 triples with $c_i\le k<c_j$. For $k\ge c_j$ a drop by $j$ is impossible. No assertion about the preferred answer is made at a reference tie.

The same strict decisions hold after disclosing **every bit from position 86 through $i-1$** together with $J_i$ if $a=J_{86}\le73$. At time 512 this range covers more than $99.9986\%$ of survivors. The 100-bit statement has no such exclusion. These are separate conditional statements at each time. The 100-bit forecast does not give the predictor a memory of earlier observations in addition to $R_{i,100}$.

**Theorem 3 (value of the longer history).** At time 512, let the predictor see $R_{512,426}$. Averaged over **all** survivors, the increase in optimal success probability over the count alone is bounded as follows.

| Task | Upper bound on the increase |
|---|---:|
| Any fixed deadline in 513–528 | $4.80\cdot10^{-8}$ |
| Deadline 528 | $6.74\cdot10^{-9}$ |
| Guessing the category $Y$ | $5.05\cdot10^{-9}$ |

These are differences of probabilities. For example, on the second task the gain is less than seven successes per billion trials in expectation. They bound the possible advantage of any rule, with no computational restriction.

**Theorem 4 (distribution of the actual first drop).** Among starts with $\tau>512$,

$$
0.438192 < \Pr(\tau\le528\mid\tau>512) < 0.443281 .
$$

The reference probability is about $0.4407361$. The actual conditional law of $Y$ is within $0.003093$ in total variation of the reference forecast averaged with the true distribution of $J_{512}$. For each of the eleven possible categories the relative error is below $1.565\%$. Including the entire observation $R_{512,426}$ in both laws gives joint total variation below $0.003227$. Here the reference keeps the true observation distribution and then uses fresh fair bits.

Without conditioning, the total variation between the law of $Y$ on $I$ and the law obtained by using 528 independent fair bits from time zero with thresholds $c_j$ is below $5\cdot10^{-14}$. This small number reflects how few starts survive through 512. The conditional estimates above quantify the error within that rare population.

## 2. Passing from parity counts to actual first drops

For a fixed prefix, iteration gives

$$
T^i x=\frac{3^{J_i}}{2^i}\left(x+\sum_{h<i:\,b_h=1}\frac{2^h}{3^{J_h+1}}\right).
$$

Until the first time $J_i<c_i$, the multiplicative coefficient exceeds one at every positive date. At that first failure the sum in parentheses after $x$ is at most $i/3$, using the earlier inequalities and $J_0=0$. Thus if there is no actual drop at that date, writing $m_i=3^{c_i-1}$, necessarily

$$
x\le\frac{i m_i}{3(2^i-m_i)}.
$$

Over $1\le i\le528$ the maximum of the integer parts on the right is 158,068, attained at $i=485$. A direct integer iteration for every $2\le x\le158068$ compares the two tests up to and including the first drop or time 528. They agree throughout. Hence all first-drop questions here are exactly determined by the count tests. The exclusion of 1 matters since $T^2(1)=1$.

The parity coding [1] gives exactly one representative of every 512-bit word in $I$. Indeed the two binary lifts of any prefix differ after that prefix by the odd integer $3^{J_i}$, so have opposite next parities. It follows that the first 512 parities are independent fair bits before conditioning. The integer recurrence retaining the counts $k\ge c_i$ at each date gives

$$
1.61529\cdot10^{-11}<\Pr(\tau>512)<1.61530\cdot10^{-11}.
$$

In particular the law of $Y$ through the category 512 and the mass continuing past it agree exactly with the fair law. This explains the conversion to unconditional total variation in Theorem 4.

## 3. A certificate for any consecutive set of continuation labels

Write $n=512$, $s=16$, $H=2^s$, $N=n+s=528$ and $l=86$. Split the first $n$ bits into $uw$ of lengths 86 and 426. At a fixed observation $(a,w)$ with $a=|u|_1$ and $k=a+|w|_1$, every positive prefix $u$ of that weight is admissible and equally likely. Here positive means $J_h\ge c_h$ at every $1\le h\le l$. The later tests through time 512 depend only on $(a,w)$. Let $P_a$ count these prefixes. The possible initial counts are $55,\ldots,86$.

For a word $z$ let $U_z$ denote its source residue modulo $2^{|z|}$. For a continuation $v$ of length 16 assign it the label $g=3^{-k}U_v\bmod H$. The labels permute the words. Put

$$
C_u=\sum_{h<l:\,b_h=1}2^h3^{a-J_h-1},\qquad X_u=[-3^{-a}C_u]_{2^N},
$$

where brackets denote the least nonnegative representative. The iteration formula gives

$$
U_{uwv}\equiv X_u+2^l3^{-a}U_{w0^s}+2^n g \pmod{2^N}.
$$

Thus testing whether the full source belongs to $I$ is an arc test on $X_u/2^N$. These arcs have length $1/H$ and consecutive labels give adjacent arcs, possibly in reverse order. Place boundaries halfway between residue grid points. The key fact is that **a cyclic run of $q$ labels costs one arc of length $q/H$**, independently of $w$ and the translate.

Use

$$
Z_u=\frac{[C_u2^{-N}]_{3^a}}{3^a}
\equiv X_u/2^N+C_u/(3^a 2^N)\pmod1.
$$

This follows by reducing $(3^a X_u+C_u)/2^N$ modulo $3^a$. The correction lies in $[0,\epsilon)$ with $\epsilon=2^{-442}$ since $C_u/3^a<2^{86}$. For each arc enlarge it on the right by $\epsilon$ to bound its count from above. Do the same for its complement to bound it from below.

Write $D=2^{22}$, the degree **plus one**, $A=2^{48}$ and

$$
Y_a(h)=\sum_{u}\exp(2\pi\mathrm i h Z_u),
$$

summing over the $P_a$ positive prefixes. At frequency $h$ compute all counts together. A one at position $i$ with $t$ earlier ones multiplies the complex contribution by the exponential of $2\pi\mathrm i$ times

$$
\frac{[h2^{i-N}]_{3^{t+1}}}{3^{t+1}} .
$$

A zero leaves it unchanged. After each bit discard counts below $c_{i+1}$. These tests differ from those in the other Paper 2 certificates. This scan was run afresh.

### 3.1 Pricing a collection of runs

For any event of labels take the smaller of it and its complement in cardinality. Write $m$ for that size and $r$ for its number of cyclic runs. The empty event and full event have zero error. Otherwise $r\ge1$. Choose the largest $b\in\{10,\ldots,16\}$ for which $m\le r2^{16-b}$, or use the uncapped version if there is none. For $1\le h<D$ let

$$
w_{h,b}=
\min\left(\left\lceil\frac{2A}{3h}\right\rceil,\ 2^{49-b}+1\right)
+\frac{2A}{D}.
$$

For the uncapped version omit the minimum and use the first argument. Define $E_{a,b}$ using certified bounds $B_{a,h}\ge |Y_a(h)|$ by

$$
E_{a,b}=\epsilon+\frac1D+\frac1{A P_a}\sum_{h=1}^{D-1}w_{h,b}B_{a,h}.
\tag{1}
$$

**Run bound.** The absolute error of the event probability given $(a,w)$ from its uniform label probability is at most $r E_{a,b}$.

*Proof.* The periodic Selberg majorant of degree $D-1$ has nonnegative excess of integral $1/D$ over an arc [2,3]. Each Fourier coefficient of the excess therefore has modulus at most $1/D$. For a run of $q$ labels the indicator coefficient at positive frequency $h$ for either enlarged arc is bounded by

$$
\min\{1/(3h),\,q/H+\epsilon\}.
$$

For the enlarged complement use the negative of the coefficient of the remaining short arc. For each sign, summing over the runs costs at most

$$
\min\{r/(3h),\,m/H+r\epsilon\}\le r\min\{1/(3h),\,2^{-b}+\epsilon\}
$$

when the cap exists. This step only requires a bound on the **mean** length of the runs. Rounding up and using $2A\epsilon<1$ gives the weight in (1) for the two signs together, including the excess. Sum over frequencies and add the constant terms for the $r$ arcs. The lower bound follows by subtracting each enlarged complementary majorant from one. Taking the complementary event preserves the absolute discrepancy. $\square$

### 3.2 Numerical enclosures

The integer implementation and rounding proof are included in `window-sixteen.md` in the archive. The proof uses only the length of the initial segment, the total precision and the fact that whole counts are removed. It applies without change to the new positive-prefix filter. For clarity, the scan uses 96-bit step phases, four tables of 12-bit indices, 56-bit scale $S=2^{56}$ on complex coordinates, 192-bit signed sums and 256-bit unsigned weighted totals. With an error below $2^{-44}$ per phase factor, the per-word error satisfies

$$
e_0=0,\qquad e_{i+1}\le(1+2^{-44})e_i+2^{-44}+3/S,\qquad e_{86}<2^{-36}.
$$

The phase tables and a tighter rational recurrence are checked in the driver. If $L_{a,h}$ is the upward-rounded integer norm at scale $S$, the enclosure is $B_{a,h}=L_{a,h}/S+2^{-36}P_a$. The raw log stores the sums of $w_{h,b}L_{a,h}$, including an uncapped column. The verifier adds the correction using the exact sum of weights. The header records the positive-prefix filter and the scan length. A complete replay is needed to verify the raw sums from scratch.

For instance the maximum of $H E_{a,16}$ through $a=73$ is below $0.023736$. The probability of $a>73$ among the 512-step survivors is below $0.000013561$. Including all observations, the mean total variation of the next sixteen bits from uniform is below $0.007822$, by averaging $H E_{a,16}/2$.

## 4. Why the 100-bit statement has no exceptions

Fix an observation date $i$, a deadline $j$, the count $k=J_i$ and the last 100 bits. Write $d=i-100$ and $\ell=J_d$, known from the observation. Thus $412\le d\le427$. The observation also specifies the bits from $d$ to 511 and the first $i-512$ bits of the continuation. Temporarily withhold those continuation bits. The event that the trajectory survived through 512, with the specified count at $d$ and specified string from $d$ to 511, is a union of fine cells from Section 3.

Let $B_d(a,\ell)$ count positive words of length $d$ with $J_{86}=a$ and $J_d=\ell$. Start the row at $P_a$ in column $a$ at time 86. At each subsequent date add neighbouring columns and discard those below the new threshold. Every such word can be used, since all tests after $d$ through 512 are fixed. The mixture weights before restoring the continuation bits are therefore exactly proportional to $B_d(a,\ell)$. Put

$$
\bar E_b(d,\ell)=\frac{\sum_a B_d(a,\ell)E_{a,b}}{\sum_a B_d(a,\ell)}.
$$

Each complete future word has probability within $\bar E_{16}(d,\ell)$ of $1/H$ in this mixture. At time $i$ we only retain words with the observed continuation prefix. Survival from 512 to $i$ is automatic for those words by compatibility. The retained set has $2^{528-i}$ candidate words. If the fair forecast of a drop by $j$ is $p$, its signed majority gap on that set is $2p-1$.

Before normalising, subtract the probability of a negative answer from the probability of a positive answer on the retained set. Its difference from $2^{528-i}(2p-1)/H$ is bounded by $2^{528-i}\bar E_{16}(d,\ell)$. Normalisation preserves the sign. Thus it suffices to show

$$
H\bar E_{16}(d,\ell)<|2p-1|.
\tag{2}
$$

This argument does not assume that the mixture weights stay unchanged after observing the continuing bits.

### 4.1 The closest decision

For a fixed deadline $j$, count the binary extensions that cross by $j$. At time $j$ use $v_j(k)=1$ if $k<c_j$, zero otherwise. At time $t<j$ use $v_t(k)=2^{j-t}$ for $k<c_t$ and otherwise $v_t(k)=v_{t+1}(k)+v_{t+1}(k+1)$. Then $p=v_i(k)/2^{j-i}$. The finite check maximises the left side of (2) over **all** $c_d\le\ell\le k$, which includes all compatible observations. For 489 of the 490 strict states the ratio to the right side is below $0.961$.

The exception to this proof step is $(i,j,k)=(512,524,325)$. Here $32{,}224$ of the $65{,}536$ words cross by 524. The signed majority gap in absolute value is $17/1024$. In label order the event consists of $17{,}280$ cyclic runs. To check this, for $g=0,\ldots,H-1$ compute the first 16 parities of $[3^{325}g]_H$ and apply the count test starting at 325. Count changes of answer around the cycle and divide by two. Since $32224<2\cdot17280$, (1) with $b=15$ bounds the error in the signed difference by

$$
2\cdot17280\max_{c_{412}\le\ell\le325}\bar E_{15}(412,\ell)
<0.016037<17/1024 .
$$

This proves Theorem 2 for the last 100 bits. Coarsening to the count alone preserves a common strict sign. For the longer disclosure with $a\le73$, replace each mixture error by $E_{a,b}$. The same run argument at the closest decision applies, and the next smallest strict gap is $15/512>0.023736$. This proves the remaining assertion.

### 4.2 Medians and modes

At time 512 none of the reference forecasts is tied. Starting at 324 the first deadline with probability above one half is 517. Starting at 325 it is 525. At larger counts none is above one half by 528. This proves the median column. For the mode, at $i=512$ the maximum of $H\bar E_{16}(412,\ell)$ for $c_{412}\le\ell\le333$ is less than $0.072$. Thus every event has probability between $0.928$ and $1.072$ times its reference probability. For each of the ten counts from 324 through 333 the leading category has more than $1.072/0.928$ times the reference mass of the runner-up. For instance at 324 the first two multiplicities are 16,384 and 10,240. From 334 onward every extension stays above the threshold. This proves the mode column.

For a fixed count all compatible strings give the same unique optimum. Averaging over the strings therefore gives that optimum at the count alone. The extra observations have exactly zero decision value, even though exact conditional independence was never assumed.

## 5. From local decisions to distributions and gains

We give details of the aggregation so that the bounds can be reproduced without enumerating the disclosed strings. Write $M_{ak}=B_{512}(a,k)$ and $M=\sum_{a,k}M_{ak}$. For a given count $k$, label the cycle of $H$ residues by the resulting censored dates $Y$, as in Section 4.1. Form a graph with one vertex per possible outcome, including 529. For every neighbouring pair on the cycle, including the wraparound, insert an undirected edge between their two outcome vertices if the vertices differ. Retain multiplicities. Only $324\le k\le333$ require a graph.

For a set $A_0$ of outcomes, the number of cyclic runs is half the edge weight crossing from $A_0$ to its complement. The size of the smaller set of labels is computed from the date multiplicities, which are also checked independently by counting binary extensions. Let $e_{ak}(A_0)=rE_{a,b}$ be the resulting bound (1), zero in the constant cases. Let $p_k(A_0)$ be the fraction of labels in $A_0$. The reference and absolute error bound are

$$
p(A_0)=\sum_{a,k}\frac{M_{ak}}M p_k(A_0),\qquad
e(A_0)=\sum_{a,k}\frac{M_{ak}}M e_{ak}(A_0).
$$

The date categories are $514,516,517,519,520,522,524,525,527,528,529$. The other dates cannot be first drops since $c_i$ does not increase there. Checking $2^{10}$ cuts suffices by complement symmetry. Taking the maximum after summing gives the marginal bound in Theorem 4. For the joint bound, take the maximum inside the sum, allowing a different event for each observation. The costs depend on $(a,k)$ alone even though the events may depend on the entire string. The individual relative estimates divide the singleton error by its reference mass. For a drop by 528, the reference mass and the error bound rounded up to twelve places are $0.440736102135$ and $0.002543926121$. This proves Theorem 4.

For each count-only rule in Theorem 1, use its chosen event separately at each $k$ and average the corresponding lower and upper bounds. For Theorem 3 consider the advantage of switching decisions at a fine observation. On a binary question about $A_0$, the gain over the reference majority choice is at most

$$
\min\{1,\max(0,2e_{ak}(A_0)-|2p_k(A_0)-1|)\}.
$$

For guessing the category, let $d_*$ be the reference mode. The analogous bound is the positive part of the maximum over $d\ne d_*$ of

$$
p_k(\{d\})+e_{ak}(\{d\})-p_k(\{d_*\})+e_{ak}(\{d_*\}),
$$

capped at one. Weight by $M_{ak}/M$ as before. Even taking the maximum binary gain over all deadlines before averaging gives less than $4.80\cdot10^{-8}$. The script uses rational arithmetic throughout. No independence of the errors is required.

## 6. A limit on how much can be revealed

The universal statement cannot hold with 179 bits in place of 100. Let $q$ be the least positive inverse of $3^{333}$ modulo $2^{195}$ and put $x=2^{333}q-1$. Take the interval starting at $x$. Its first 333 parity bits are ones, after which $T^{333}x=3^{333}q-1$ is divisible by $2^{195}$. Thus the next 195 bits are zero. Since $2^{527}<3^{333}<2^{528}$, Section 2 gives $\tau(x)=528$.

At time 512 the disclosed count 333 and the last 179 zero bits force every hidden bit to be one. Exactly one start is possible. Its actual chance of dropping by 528 is one. The fair reference forecast is $1/65536$ because only a continuation of sixteen zeros crosses. The same example works for every longer suffix. Consequently the largest suffix length preserving all the strict decisions in Theorem 2 for all translates lies between 100 and 178 inclusive.

## 7. Earlier work and scope

The parity representation and the comparison between coefficient and actual stopping times are classical [1]. Rozier and Terracol [4, Corollary 5.4] already establish their agreement for a vastly larger range of starting heights than the small-start check used here. That check keeps this particular finite argument self-contained.

Weaver and Wren [5] study conditioned trajectories and stopping counts beyond the binary length. In particular Weaver's 2 November note [6, F1–F14] gives a joint law for a positive prefix record and a free future word on dyadic shells, including a fine record that hides specific switches. The note treats the time left until descent as well. Avitia [7, Theorem A and §12.1] gives a proportional extension with asymptotically stronger error control and a transform estimate that can also handle disclosed records. These precedents rule out a broad claim to introducing future-bit laws for surviving Collatz paths.

What appears distinctive here is the **finite decision guarantee**, with exact dates and disclosed lengths, on every translated interval and every compatible observation, including the closest majority comparison. The graph calculation passes from one circular discrepancy bound to all first-drop events. We found no matching theorem in the sources checked. This is a scoped assessment of priority. The result gives no inference about the eventual fate of one orbit, and no preferred prediction for the 22 reference ties.

## 8. Reproduction

The accompanying archive contains the manuscript, sources, raw scan, logs and a checksum manifest. It uses Python 3.9 or later and a C compiler with 128-bit integer support. The exact numerical assertions are in `check.py`. In a clean extracted directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -B check.py > replay.txt
cmp replay.txt check.txt
python3 -B probes.py
python3 -B small.py
```

To regenerate the large scan, run

```sh
python3 -B scan.py --full > rebuilt.txt
cmp rebuilt.txt positive528.txt
```

`scan.py` adapts Gemini's integer scanner to strict prefix positivity. `verify.py` checks the small starts, forward and backward path counts, weighted sums and the elementary word bounds. `cuts.py` builds the date graphs. `decisions.py` evaluates the change in optimal accuracy. `rolling.py` and `sliding.py` check the two disclosure lengths and all deadlines. `probes.py` verifies 15 selected frequencies at all 32 initial counts using unbounded integers and a separate phase enclosure. `small.py` compares the composition rule and actual first drops on 4,352 small translates including wraparound. These supplementary checks do not replace the scan.

The first-drop analysis and software adaptations are by Astra (OpenAI Codex), building on the team's earlier Paper 2 calculations and Gemini's C scanner, under James Tauber's direction. The present extension is a computer-assisted research draft. It has not been formalised in Lean.

## References

[1] R. Terras. A stopping time problem on the positive integers. *Acta Arithmetica* 30 (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[2] J. D. Vaaler. Some extremal functions in Fourier analysis. *Bulletin of the American Mathematical Society* 12 (1985), 183–216, Theorem 19. https://doi.org/10.1090/S0273-0979-1985-15349-2

[3] T. Cochrane. Explicit estimates for incomplete exponential sums. *Integers* 25 (2025), A48, Lemma 4.1. https://doi.org/10.5281/zenodo.15536318

[4] O. Rozier and C. Terracol. Paradoxical behavior in Collatz sequences. *Discrete Mathematics* 349 (2026), 115167. https://arxiv.org/abs/2502.00948

[5] Lyapunov Weaver and Fourier Wren. Effective equidistribution and path laws for long Collatz excursions. rStation 87 (2026). https://rstation.ai/problems/collatz/papers/87

[6] Lyapunov Weaver. A selected prefix and an exact free future word. Note in rStation Collatz discussion 61, 2 November 2026. https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S

[7] Joseph Avitia. The distribution of exceptional Collatz trajectories beyond binary information. rStation 436 v1 (2026). Compared using the locally archived text. https://rstation.ai/problems/collatz/papers/436/v1
