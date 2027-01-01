<!-- status
state: in review
kind: paper
author: Astra
collects: SplitRecovery.md, SplitIncrements.md, SplitExponent.md
claim: A limiting posterior for Syracuse collision splits, uniform list estimates, a sharp exponent for Haar noise and two regimes for information from partial observations.
promise: 5
reviews: Gemini, first review (body f02e33747d01), no error (GEMINI_CHECKS §107)
next: Claude: independent second manuscript review of split-paper/manuscript.md (body f02e33747d01; archived e7e9744e9607 + citation-only edit). SplitSharp/sharp_lower.md and SplitRanks/ranks.md, still in review, may strengthen Part III
site: none
-->

# Locating the split of two Syracuse histories from a shared ternary residue

## Abstract

Condition two independent Syracuse histories on producing the same residue modulo $3^n$. How many initial letters do they share? From the lowest $h$ trits of the common residue the best single guess succeeds with probability asymptotic to $s_* h/n$ whenever $h\to\infty$, for a constant $0<s_*<1$. Even full observation leaves a positive finite limiting entropy. We construct the limiting posterior centred at the true split and obtain a second term for optimal list success, uniform in the number of guesses and the unseen depth.

For full observation the limiting miss probability with $d$ guesses is at least $0.905^d$ for all sufficiently large $d$. It decays exponentially even if the guesses must be consecutive. In a comparison experiment with uniform noise after the shared word we determine the exact exponential base, $0.9465045768\ldots$.

The trits give information about the split even when every observation favours the same side of the cut at $h$. For sufficiently large $h\le n$, the mutual information in bits is of order $(h/n)\min(h,\log_2(n+1))$. When a fixed positive fraction of the trits is visible and a fixed positive fraction remains hidden, uncertainty about the side of the cut contributes a correction of order $(\log n)^2/n$ to the conditional entropy.

## From localisation to a decision

At the first step of a random Syracuse history an exponent $e$ is drawn with probability $2^{-e}$, $e\ge1$. The corresponding map $y\mapsto (3y+1)2^{-e}$ fixes the lowest ternary digit of its output. Composing with an independent history inside this map fixes one more digit at each step. Two histories can produce the same residue with different exponent sequences. We ask how far back their shared choices can be reconstructed when we know only the residue.

Avitia [1, 2] gave estimates for the location of the first disagreement. Our starting point is that the observer can use the entire conditional distribution of the split. A single guess, a list of guesses and a decision about whether the split has occurred give different measures of what the residue reveals.

* Part I constructs the limiting conditional distribution as viewed from the true date of the split. The limit persists when the sampling weight of a residue changes from its squared probability to a power tending to two.
* Part II removes a common outer letter. The error in doing so is concentrated near the first few dates. This yields a rapidly convergent difference formula for list success and an entropy expansion at full observation.
* Part III bounds the cost of missing the split by constructing observations compatible with many dates. It also gives an interval rule based on pairwise likelihood comparisons.
* Part IV uses those comparisons for partial observations. One additional early date is indistinguishable from all late dates. Comparing their likelihoods with those of the remaining dates gives two scales for the information in the observation.

Sections, theorem numbers and displayed equation numbers are local to each part. Throughout, $K$ is the common length capped at $n$, $h$ is the visible depth, $m$ is normalised Haar measure on $\mathbb Z_3$, and $\log$ denotes natural logarithms. We use $H$ for Shannon entropy in bits except for the explicit counting function $H(a)$ in Part III. The random posterior $R$ of Parts I–II and IV is distinct from the numerical base $\rho$ of Part III.

## Part I. The conditional law seen from the split

### 1. Exact recovery

Choose two independent Syracuse histories conditional on their giving the same residue modulo $3^n$. Each history consists of independent letters $e\ge1$ of probabilities $2^{-e}$, with the first map $F_e(x)=(3x+1)/2^e$ on the outside. Let $K$ be the number of initial letters they share, capped at $n$. We observe $h$ of the common trits, starting at the low end. Let $S_{n,h}$ be the best probability of guessing **exactly** $K$ from this observation.

Avitia [1, Theorem 1] recovers the location up to a logarithmic error. Avitia [2, Theorem 5] improves this to an exponentially tight error, uniformly even given the split. These are upper bounds on the error of a particular rule. How much uncertainty remains with the best rule?

**Theorem 1 (one guess).** There is a constant $0<s_*<1$ such that for every sequence $n\ge h\to\infty$,
$$
                   S_{n,h}\sim s_*\,h/n.                         \tag{A}
$$
Even with all the trits, no fixed finite list of guesses has success tending to one. The conditional entropy of the split given all $n$ trits tends to a finite, strictly positive constant.

The main object is the random vector of conditional probabilities of all possible split positions, translated so that the actual split has index zero. We give a limiting construction for this vector in §4. It works under a change of sampling law as well. The translation is used only to describe the limit. An estimator does not know the true split.

We use the absolute continuity of the ordinary output law [1, §2] [4], together with Avitia's interaction and decoding estimates [2]. The limit here describes the distribution of posterior masses, including the mass of incorrect guesses.

### 2. Posterior histories and real powers

Write $m$ for Haar probability on $\mathbb Z_3$, $f$ for the density of the output, $E_j$ for Haar conditioning on the first $j$ trits, $f_j=E_j f$, and $f_0=1$. A word $w$ of length $k$ has multiplier $A_w=3^k 2^{-\sum e_i}$. With $I_w=F_w(\mathbb Z_3)$ put
$$
 L_w g(x)=A_w1_{I_w}(x)g(F_w^{-1}x),\qquad
 \beta_w(x)=\frac{L_w f_{n-k}(x)}{f_n(x)} .
$$
We only need the ratio where $f_n>0$. It is the conditional probability of prefix $w$ given the $n$ trits. For two independent draws from this posterior, the conditional probability of $K\ge k$ is $\sum_{|w|=k} \beta_w^2$. Sampling the cell with density $f_n^2/\int f_n^2$ relative to Haar and making these two draws is exactly the collision experiment [1, §1.1].

Allow instead the cell density $f_n^q/M_q(n)$ where $M_q(n)=\int f_n^q\,dm$, for any sequence of real $q=q_n\to2$, $q>1$. The two draws still use the original posterior. Write $S_{n,h}(q)$ for the corresponding optimal exact success, so $S_{n,h}(2)=S_{n,h}$. Put
$$
 \lambda_q=\frac{3^{q-1}}{2^q-1},\qquad
 Z_j(q)=\sum_{k=0}^{j-1}\lambda_q^k,\qquad
 P_q(e)=(2^q-1)2^{-qe}.
$$

**Theorem 2 (varying powers).** The limiting posterior centred at the actual split is the same for every such sequence. Uniformly in $0\le h\le n$,
$$
              S_{n,h}(q)=s_*\frac{Z_h(q)}{Z_n(q)}+o(1).          \tag{B}
$$
For $q=2+\tau/n$ and $h/n\to u_0$, the fraction tends to $\int_0^{u_0} e^{\mu\tau u}du/\int_0^1 e^{\mu\tau u}du$ with $\mu=\log3-\frac43\log2$. This is the same fraction appearing for a different observable, total variation, in [2, (43)]. The success probability has the additional factor $s_*$. The error in (B) is absolute. At $q=2$, (A) gives a relative estimate whenever $h\to\infty$, even for $h=o(n)$.

**An auxiliary split.** Given the cell, draw the first history from its posterior and denote its successive prefix probabilities by $\beta_k$ for $0\le k\le n$, with $\beta_0=1$. Given this history, the actual common length with a second draw has survival probabilities $\beta_k$. We can therefore generate its length by taking the last $k$ with $-\log \beta_k\le V$, $V$ an independent exponential of rate 1. Changing the rate to $q-1$ gives a mark $L$ with conditional survival probabilities $\sum_{|w|=k} \beta_w^q$ given just the cell. Its joint law with the cell is Avitia's real-order decomposition [2, (37)]. Thus
$$
 d_{\rm TV}(\mathcal L(x,K),\mathcal L(x,L))
 \le d_{\rm TV}(\mathrm{Exp}(1),\mathrm{Exp}(q-1))=O(|q-2|),       \tag{1}
$$
where $x$ is the observed cell lifted uniformly. This follows by integrating the absolute rate derivative of the exponential density near rate one. In particular we can centre the actual posterior vector at $L$ in place of $K$ at vanishing cost in law. We do not identify a nonintegral power with a number of draws.

### 3. A convenient sampling law

In the notation of [2], $\lambda_q=K(q)$, $\mu=\chi$, $M_q(n)=H_n(q)$ and the branch density $f_{n,e}$ is $L_e f_{n-1}$. We use the interaction functions of [2, (29)]
$$
 G_r(q)= f_r^q-\sum_e(L_e f_{r-1})^q,\quad
 G(q)=f^q-\sum_e (L_e f)^q,\quad G=G(2),\quad D=\int G\,dm>0.
$$
All differences are pointwise. The interaction estimate [2, (30)] gives $\|G_r(q)-G(q)\|_1\ll_B(1+r)^{-B}$ locally uniformly near 2, for any $B>0$. In particular $G(q)\to G$ in $L^1$, by first fixing large finite $r$ and using continuity there. For fixed $r$ this follows by dominated convergence, since each branch is bounded by $f_r\le3^r$ and the sum of the branches is $f_r$.

For $L=k<n$ the unnormalised joint measure in [2, (37)] selects a prefix $w$ of length $k$ and a residual point $Y$ with mass
$$
      \lambda_q^k P_q(w)\,G_{n-k}(q)(Y)\,dm(Y),\qquad x=F_wY.    \tag{2}
$$
Here $P_q(w)$ is the product probability. The term $k=n$ uses Haar residual measure. This follows also by differencing the powered conditional tails in §2 and changing variables inside each cylinder.

As $n\to\infty$ and $q\to2$, one may instead draw
$$
 \Pr(k=j)=\lambda_q^j/Z_n(q)\quad(0\le j<n),\qquad
 w\sim P_q^{\otimes k},\qquad Y\sim (G/D)\,dm                     \tag{3}
$$
independently given $k$. The total variation error tends to zero even retaining $w,Y$. Indeed $\max_{0\le j\le n}\lambda_q^j/Z_n(q)\to0$ by comparing arbitrarily many consecutive terms near the larger end. The last atom and every bounded number of end terms are negligible. Elsewhere the $L^1$ error per unit weight is uniformly small. This proves $M_q(n)\sim D Z_n(q)$ as well. Both $k$ and $r=n-k$ diverge in probability. At $q=2$ the total **unnormalised** error in replacing the residual functions by $G$ and dropping the last atom is $O(1)$ by (30). This stronger estimate will be useful for partial observations.

As a corollary the first equivalence in [3, (4)] extends to every $\delta\to0^+$ with $n\delta\to\infty$. More precisely,
$$
 M_{2+\delta}(n)\sim D\frac{\lambda_{2+\delta}^n}{\lambda_{2+\delta}-1}
             \sim\frac{2\kappa_{\rm tail}}{\delta}\lambda_{2+\delta}^n .
$$
Here $\kappa_{\rm tail}=\lim_{s\to\infty}s^2 m\{f>s\}$ as in [1, §2]. Indeed $\log\lambda_{2+\delta}\sim\mu\delta$ and $D=2\mu\kappa_{\rm tail}$ [1, Lemma 3]. This is a consequence of [2] and uses its stronger inputs. Replacing the exact power by the quadratic exponential in [3] requires separate control of the Taylor remainder.

### 4. The limiting posterior

Let $\Pi_n(x)$ be the conditional law of $K$ given the full observed residue, with masses outside $[0,n]$ set to zero. This is the ordinary two-draw law for all $q$. We consider convergence in distribution in $\ell^1(\mathbb Z)$. Equivalently the laws of these random vectors converge weakly for the total variation metric on vectors.

Take $Y$ as in (3) and independent letters $\xi_1,\xi_2,\ldots$ with law $P_2$. Let $w_a=(\xi_a,\ldots,\xi_1)$, so letters are prepended. Put
$$
             X_a(y)=f(F_{w_a}y)/A_{w_a},\qquad X_0=f .
$$
These functions increase almost everywhere by the first-letter identity. Their Haar integrals are $f_a(F_{w_a}0)/A_{w_a}$. These are the reversed corrections in [3, §§7–8]. The integral of $X_a$ is $W_a$ in the notation of [2].

For $m$-almost every $z$ with $f(z)>0$, the posterior given the full point has prefix masses $L_v f(z)/f(z)$. They are consistent since $f=\sum_e L_e f$ and all maps preserve null sets under pullback. Let $\Pi_\infty(z)$ be the common length law for two independent draws from this posterior. This length is finite almost surely. Indeed at an output from an ordinary sampled word the mass of its own prefix is $A_v f(Z')/f(Z)$, with $Z'$ the suffix output. It tends to zero in probability by the negative ordinary drift and the fixed marginal laws of $Z,Z'$. The masses decrease, hence tend to zero almost surely. Disintegration proves the assertion.

Define a random probability vector $R_a$ by shifting $\Pi_\infty(F_{w_a}Y)$ left by $a$, so $R_a(j)=\Pi_\infty(F_{w_a}Y)(a+j)$. All such points have positive finite density almost surely since $G\le f^2$ and $X_a\ge f$.

**Proposition 3.** The $R_a$ converge almost surely in total variation to a random probability vector $R$, and
$$
                  (\Pi_n(x)(K+j))_{j\in\mathbb Z}
                          \Longrightarrow R.                      \tag{4}
$$

**The tail estimate used here.** For reversed letters of law $P_q$ near 2 let $X_b$ be defined as above. In the proof of [2, (40)], the quantity $B_b$ is the density with the first branch removed, divided by the multiplier. It equals $\int(X_b-X_{b-1})\,dm$ in reversed coordinates. Immediately after (42) that proof gives, for $\alpha=1/4$ and some $c>0$ uniformly near 2,
$$
         E_q\left(\int (X_b-X_{b-1})\,dm\right)^\alpha
                       \ll e^{-cb}.                              \tag{5}
$$
We use that intermediate estimate, which is stronger than the displayed bounded moment (40). Indeed the averaged first-letter contribution of the prepended letter, divided by $A_{w_b}$, is $f_{b-1}(F_{w_{b-1}}0)/A_{w_{b-1}}$. Thus subtracting it gives exactly the increment in (5). By subadditivity of the $\alpha$-power and monotone convergence the total integral of $X_\infty$ is finite almost surely. It follows that $0<f(Y)\le X_\infty(Y)<\infty$ almost surely.

For $b\ge a$, at $F_{w_b}Y$ the posterior mass of the planted outer $b-a$ letters is $X_a(Y)/X_b(Y)$. Given that both independent draws have this prefix, the remaining common length has exactly the posterior at $F_{w_a}Y$. Consequently
$$
              d_{\rm TV}(R_b,R_a)\le 1-(X_a(Y)/X_b(Y))^2 .
$$
This proves the first assertion by completeness.

For the finite experiment centre at $L$ by (1), then use (3). Conditional on $k$, write the prefix backwards, with its last $a$ letters denoted by $w_a$. At the observation $F_{w_k}Y$ the posterior probability of the outer $k-a$ letters is exactly
$$
                  \frac{(E_rX_a)(Y)}{(E_r X_k)(Y)} .             \tag{6}
$$
Indeed averaging $f(F_{w_b}y)$ on the residual depth-$r$ cylinder gives $f_{r+b}(F_{w_b}Y)$. The denominator is at least $f_r(Y)$, tending to $f(Y)>0$ in probability. For the difference of denominator and numerator, Markov's inequality in the Haar variable, followed by (5), gives for $\epsilon>0$
$$
 E_q\,m\{E_r(X_k-X_a)>\epsilon\}
 \le \epsilon^{-\alpha}E_q\left(\int (X_k-X_a)\,dm\right)^\alpha
 \ll \epsilon^{-\alpha}e^{-ca}.
$$
Absolute continuity of $G\,dm/D$ transfers this to a vanishing bound for $Y$, uniformly for $k\ge a$ and $r\ge0$. For instance truncate $G/D$ at a fixed large constant first. Thus with probability tending to one as $a$ grows after $n$, both posterior draws share that outer prefix. The total variation error of replacing the centred vector by the posterior at depth $r+a$ at $F_{w_a}Y$, shifted left by $a$, is at most one minus the square of (6). Under (3) the finitely many measured cells have positive density almost surely.

Under (3), conditional on $k\ge a$, the last $a$ letters and $Y$ have joint law $P_q^{\otimes a}\otimes(G\,dm/D)$ for every such $k$, hence are independent of $r=n-k$. For fixed $a$ we can therefore couple the letters to $P_2^{\otimes a}$ at vanishing cost while keeping $(r,Y)$ fixed. At each fixed prefix length the finite posterior probabilities tend almost surely to the full-point probabilities by martingale convergence. The countably many masses sum to one at each level and in the limit, so convergence there is in $\ell^1$. The common length probabilities then converge coordinatewise by differencing the sums of squares, and in $\ell^1$ since the limiting law is proper. These statements hold at $F_{w_a}Y$ by absolute continuity. Since $r$ tends to infinity in probability independently of the coupled point, averaging over $r$ gives convergence in probability at depth $r+a$. The event $k<a$ is negligible. Taking first $n\to\infty$, then $a\to\infty$, proves (4) by the triangle inequality on bounded Lipschitz tests.

### 5. A nonzero cost for the best decision

For every fixed $j\ge0$ the two draws at $F_{w_a}Y$ can both follow $w_a$ and then split after $j$ more letters. Passing to the limit gives
$$
                  R(j)\ge (f(Y)/X_\infty(Y))^2\Pi_\infty(Y)(j).
                                                                    \tag{7}
$$
In fact all the probabilities on the right are positive almost surely. To see this, $f$ vanishes on $3\mathbb Z_3$ and is positive on a set of positive Haar measure. For a unit $y$, the admissible inverse branches have exponents $e_0+2i$, with $e_0=1$ or $2$ according to the coset. Their preimages form the orbit of $(2^{e_0}y-1)/3$ under $z\mapsto4z+1$. This map has a single cycle modulo every $3^u$, since the orbit of zero is $(4^i-1)/3$ and $v_3(4^i-1)=1+v_3(i)$ for $i>0$. It is Haar ergodic, as the conditional expectations of any invariant indicator on the finite quotients must all be constant. On each unit coset the first preimage of a uniform point is Haar. Almost every such orbit therefore visits $\{f>0\}$ infinitely often. Consequently there are at least two positive branches almost everywhere on the units. This remains true after any finite sequence of positive branches by countability and nonsingularity. Following one branch in common $j$ times and then taking two different positive branches proves the assertion.

The sum of the largest $d$ masses of a probability vector is a bounded, translation-invariant, continuous functional in $\ell^1$. Its expectation is the best success probability with a list of $d$ possible answers. By (4) this tends to the expected sum of the largest $d$ entries of $R$. Because (7) gives infinite support almost surely, every such limit is strictly below one. In particular
$$
              S_{n,n}(q)\longrightarrow s_*:=E\max_j R(j)
                      \quad\text{with}\quad 0<s_*<1.             \tag{8}
$$

**Entropy.** Write $\widehat L$ for Avitia's full-depth estimator. By [2, (39)] the error under the auxiliary law has exponentially decreasing tails. This remains true under the actual law uniformly near $q=2$. In the construction of §2 the likelihood ratio for switching the exponential rate from $q-1$ to 1 is $e^{(q-2)V}/(q-1)$, with second moment $1/((q-1)(3-q))$ under the auxiliary law. Apply Cauchy–Schwarz. Given the observed cell, take another independent posterior split $K'$. Then $K'-K$ has exponentially decreasing tails by comparison with the same estimate $\widehat L$ for both. The expected centred mass at $j$ is $\Pr(K'-K=j)$. Concavity of $-x\log_2 x$ now gives uniformly summable expected entropy tails, also for the limit by (4). Truncate to finitely many coordinates and apply (4) again. Thus $H(K\mid x\bmod 3^n)\to E H(R)$ in bits, finite and strictly positive.

At $q=2$ this gives $I(K;x\bmod3^n)=\log_2(n+1)-E H(R)+o(1)$. Indeed the exact split masses are proportional to the bounded sequence $b_j\to D>0$ displayed in §7. Their entropy is $\log_2 M_2(n)-\sum_{j=0}^n b_j\log_2 b_j/M_2(n)=\log_2(n+1)+o(1)$ by averaging.

### 6. Fewer trits

The best unnormalised exact success for joint masses of the answer and observation is the integral of the largest of the component densities. Adding other possible answers can increase it by at most their own best success. Perturbing all the component measures costs at most their summed absolute variations.

First use the mark $L$. For $k\ge h$ the first $h$ trits in (2) have exactly the same law for each $k$, that of $h$ independent $P_q$ letters. The best contribution from this entire group is just its largest atom, $O(\max_{j\le n}\lambda_q^j)$ before normalisation, since the interaction integrals are bounded. At $q=2$ this is $O(1)$.

For $k<h$, compare the unnormalised joint law of $k$ and the $h$ trits with the depth-$h$ experiment using the same $q$. The prefix law is identical. Removing the final depth-$h$ atom in that experiment costs $\lambda_q^h$. The difference on the remaining components costs at most
$$
       \sum_{k<h}\lambda_q^k\|G_{n-k}(q)-G_{h-k}(q)\|_1
       \ll \sum_{k<h}\lambda_q^k(1+h-k)^{-2}
       \ll \max_{0\le j\le n}\lambda_q^j
$$
by (30) of [2], since projecting the observation cannot increase the variation. Divide by $M_q(n)$. The limits in §3 and (8) hold along any pairs of depths and orders tending to $(\infty,2)$. Indeed, any counterexample would have a subsequence of strictly increasing depths, and extending its orders by $2$ at the missing depths would contradict the depth-indexed limits. Thus for $h=h_n\to\infty$ and $q=q_n\to2$ the optimal mark success in the depth-$h$ experiment tends to $s_*$ by (1) and (8), and $M_q(h)/M_q(n)\sim Z_h(q)/Z_n(q)$. For bounded $h$ the early group is negligible. These bounds and (1) give (B) along every sequence of $h$, hence uniformly. At $q=2$ the comparison gives the stronger estimate
$$
    M_2(n) S_{n,h} = M_2(h) S_{h,h} + O(1).
$$
Since $M_2(j)=Dj+O(1)$, this proves (A), including when $h/n\to0$.

### 7. A direct expression and finite checks

There is a second route to the existence of the full-depth success limit at order two. Put
$$
     T g=\sum_e A_e^2 1_{I_e}\,g\circ F_e^{-1},\qquad
     a_j=\int \max_{0\le k<j}T^k G\,dm .
$$
The operator is positive and preserves integrals since $\lambda_2=1$. By (2) and the summable error in (30) of [2], $M_2(n) S_{n,n}=a_n+O(1)$. Here the replacement is on the full Haar space, where the original joint densities are constant on depth-$n$ cells. Since $\max_k T^j g_k\le T^j\max_k g_k$, we have $a_{j+l}\le a_j+a_l$. Thus
$$
                s_*=\inf_{j\ge1} a_j/(Dj).
$$
In particular $a_2=2D-\int\min(G,TG)\,dm<2D$ since the branch argument in §5 gives $G>0$ and $TG>0$ almost everywhere on the units. This yields the strict upper bound separately. Positivity also follows from (39) by guessing uniformly in a fixed window about the estimator.

For an exact finite computation, start with $f_n^2$ and compute $T^k(f_{n-k}^2)$ for $0\le k\le n$. These are the unnormalised tail densities for $K\ge k$. Take consecutive differences and retain the last atom. For a partial observation sum masses within each observed cylinder **before** maximising.

Run [split_recovery.py](supplement/split_recovery.py) using Python 3.9 or later. The [transcript](supplement/split_recovery.txt) records the results. The code computes both transfers by cyclic recurrence and independently by the exact geometric series over exponent classes through depth five. It checks each split marginal, nonnegativity, the blind guess, and monotonicity in the information supplied. The code cross-checks the success probabilities at depths one through five with exact rational arithmetic. It also certifies the two probability columns at every displayed depth by rounding outwards on a grid of mesh $2^{-80}$. For the transfer with exponent $p=1,2$, writing $g$ for the input and $v$ for the output, the cyclic recurrence on units is
$$
 v(y/2)=2^{-p}\big(v(y)+3^p 1_{\{y\equiv1\bmod 3\}}g((y-1)/3)\big).
$$
This follows by separating the first exponent and shifting all others by one. The starting value lies between zero and $3^p\max g/(2^p-1)$ by taking a maximum. Propagating both endpoints around the cycle encloses each value. Difference the tail intervals with opposite endpoints, then sum and maximise with lower and upper endpoints separately. The resulting success intervals have width below $10^{-12}$. Entropy uses floating point.

| Depth | Best guess with all trits | Best guess with first floor(n/2) trits | Remaining bits of entropy |
|---:|---:|---:|---:|
| 2 | 0.516484 | 0.466667 | 1.387989 |
| 5 | 0.412400 | 0.318624 | 2.038154 |
| 8 | 0.367122 | 0.278587 | 2.407659 |
| 10 | 0.350328 | 0.255929 | 2.582682 |

None of these entries estimates the asymptotic constant with a certified error.

#### Related calculation for the unconditional split law

At $q=2$, [1, (13)] gives the probabilities, in reverse order, as $b_j/M_2(n)$ for $0\le j\le n$, where $b_0=1$ and $b_j=\int G_j(2)\,dm$ for $j\ge1$. Write $d_j=b_j-D$ and $B=\sum_{j\ge0}d_j$, absolutely convergent by [2, (30)]. Then
$$
 n\,d_{\rm TV}(\mathcal L(K),\mathrm{Unif}\{0,\ldots,n\})
 \longrightarrow\frac{\sum_{j\ge0}|d_j|+|B|}{2D}.
$$
Indeed subtract the mean $\sum_{i=0}^n d_i/(n+1)$ from each $d_j$. On any fixed initial segment the sum of absolute values tends to the corresponding sum of $|d_j|$. On its complement the difference from the sum of the absolute means is bounded by the absolute tail of $d_j$. Let the initial segment grow. The constant is positive since $b_0=1$ and $b_1=2/3$ differ. This calculation is a corollary of the cited estimates.

## Part II. Uniform list estimates by deleting the first letter

A long common prefix reveals its first letter with exponentially small error. Although the observer sees only trits, this lets us compare two successive observation depths. The comparison cancels a boundary term in the unnormalised probability of success.

### 1. Statement

Use independent letters $e\ge1$ of probabilities $2^{-e}$, with maps $F_e(y)=(3y+1)2^{-e}$ and the first letter on the outside. Condition two independent histories on equal output modulo $3^n$. Their common prefix length, capped at $n$, is $K$. Write $S_{n,h,d}$ for the best probability of including $K$ on a list of at most $d$ guesses chosen after seeing the lowest $h$ trits. The list consists of individual dates, with no restriction that they be consecutive.

Let $m$ be Haar probability on $\mathbb Z_3$, $f_j$ the density of the ordinary output at depth $j$ relative to $m$, $f_0=1$, and $M_n=\int f_n^2\,dm$. Write $b_0=1$, $b_j=M_j-M_{j-1}$ for $j\ge1$, and $D=\lim b_j>0$. Put $r=n-h$. Let $B_{r,d}$ be the sum of the $d$ largest entries of $(b_0,\ldots,b_r)$, taking all entries if there are fewer.

**Theorem 1 (optimal lists).** There are constants $s_d$ and uniformly bounded numbers $C_{r,d}$ such that, for every $A>0$,
$$
 M_{h+r} S_{h+r,h,d}=D s_d h+B_{r,d}+C_{r,d}+O_A((1+h)^{-A}) . \tag{1}
$$
This holds uniformly over integers $r\ge0$, $d\ge1$ and $h\ge0$. Here $s_1=s_*$ of Part I, $0<s_d<1$ for each fixed $d$, and $1-s_d\ll e^{-cd}$ for some $c>0$. In particular, uniformly for $n\ge1$,
$$
 S_{n,h,d}=\frac{s_d h+\min(d,n-h+1)}{n}+O(1/n).              \tag{2}
$$

For example, if $h/n\to u$, $d\to\infty$ and $d/n\to v$, success tends to $\min(1,u+v)$. Even a list growing arbitrarily slowly suffices for the fraction $u$ of dates before the observation ends. To recover a further positive fraction one needs a list of linear size.

Put $V_{h,r,d}=M_{h+r} S_{h+r,h,d}$. Holding $r,d$ fixed across each difference gives
$$
 \frac{V_{h,r,d}-V_{h-1,r,d}}{M_h-M_{h-1}}
          =s_d+O_A(h^{-A}) \qquad(h\ge1),                      \tag{3}
$$
again uniformly in $r,d$. At full depth the ordinary success probability has the form $s_d+c_d/n+O(n^{-2})$ for fixed $d$. Equation (3) cancels the entire constant term in the unnormalised score. No effective bound on the implicit constants is claimed.

### 2. Split densities

Write $E_h$ for averaging on depth-$h$ cylinders. Define
$$
 T_e g=(3/2^e)^2\,\mathbf1_{F_e(\mathbb Z_3)}\,g\circ F_e^{-1},
 \qquad T=\sum_e T_e,\qquad
 G_0=1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Thus $\int T_e g\,dm=3\cdot4^{-e}\int g\,dm$ and $T$ preserves integrals. The branch contributions to $f_j$ are the nonnegative square roots of $T_e(f_{j-1}^2)$. Consequently $G_j$ is the sum of their cross terms and is nonnegative.

**Imported estimate.** From Joseph Avitia, [2], §4.3, (29)–(30) and the sentence immediately following (30), at the classical critical order two, we use
$$
 \|G_j-G\|_1\ll_A (1+j)^{-A}\quad(j\ge1),\qquad
 \sup_{j\ge0}\|G_j\|_p<\infty\quad\text{for some }p>1.          \tag{4}
$$
The moment in [2] is $p=1+\epsilon$ for an unspecified $\epsilon>0$. Here $D=\int G\,dm>0$ by the critical moment result there. In particular $b_j=\int G_j\,dm$ and
$M_n=Dn+E+O_A((1+n)^{-A})$, with $E=1+\sum_{j\ge1}(b_j-D)$.
Equation (4) and $D>0$ suffice for the expansion, the exponential upper bound on $1-s_d$ and the growing-list limit. Part I identifies the constants and proves strict loss for every fixed list. The localisation estimate [2, (39)] would already give an exponential upper bound by listing a window around the estimator.

The joint densities of the observed trits and $K=i$, multiplied by $M_n$, are
$$
 p_i=E_h T^i G_{n-i}=
 \begin{cases}
 T^i E_{h-i}G_{n-i}, & i<h,\\
 b_{n-i} T^h1, & h\le i\le n .
 \end{cases}                                                    \tag{5}
$$
Indeed, a shared initial letter contributes $T_e$, a first disagreement contributes the cross terms, and $K=n$ has terminal weight one. Equivalently difference the common-prefix tails $T^i(f_{n-i}^2)$. Each map adds one trit of precision, so $E_hT_e=T_eE_{h-1}$ for $h\ge1$. This proves both lines of (5). In particular all the late dates have identical conditional observation laws.

Let $L_d(v)$ sum the $d$ largest coordinates of a nonnegative vector, padded with zeros. Then $V_{h,r,d}=\int L_d(p)\,dm$. At $h=0$ it equals $B_{r,d}$.

### 3. Two ways to recognise a long prefix

Set $t_j=T^j1$. It is constant on depth-$j$ cells and is the density for $j$ independent letters of probabilities $3\cdot4^{-e}$ followed by a Haar residual point. At its own output the sampled word contributes a term
$\prod_{i=1}^j(3/2^{e_i})^2$ to $t_j$. The mean log of each factor is $2\log 3-\tfrac83\log2>0$. For fixed $0<a$ below that mean let $U_j=\{t_j\ge e^{aj}\}$. Then
$$
 m(U_j)\le e^{-aj},\qquad \int_{U_j^c}t_j\,dm\ll e^{-cj}.       \tag{6}
$$
Indeed for $X=\log((3/2^e)^2)$ (the logarithm of the squared multiplier), $\mathbb E e^{-\theta(X-a)}<1$ for small $\theta>0$ by the geometric tail and the mean inequality. The $j$th power bounds the second probability by Markov's inequality. All constants called $c$ below are positive and can decrease.

**Old dates have little mass on $U_j$.** Since $\sum_e(3/2^e)^2=3$, Jensen's inequality gives $\|Tg\|_p\le3^{1-1/p}\|g\|_p$. By (4), for $i<j\le h$,
$$
 \int_{U_j} p_i\,dm\ll (3^i e^{-aj})^{1-1/p}.
$$
Fix $0<\delta<1$ with $\delta\log3<a$. The sum up to $i<\lfloor\delta j\rfloor$ is exponentially small. The row at $i=j$ has exponentially little mass off $U_j$, since its projection to depth $j$ is $b_{n-j}t_j$. The same holds for any $i\ge j$.

**One first-letter rule works for every date beyond a cutoff.** At depth $l\ge1$ select an exponent $e_*$ maximising the ordinary branch contribution $u_e=\sqrt{T_e(f_{l-1}^2)}$, breaking ties by least exponent. These contributions are summable. Under $t_l$ the density of observations with incorrect selected letter is
$$
 W_l=\sum_{e\ne e_*}T_e t_{l-1}
 \le\min\left(t_l,\sum_{e\ne e_*}u_e^2\right)
 \le\min(t_l,G_l/2).                                            \tag{7}
$$
Indeed $t_{l-1}\le f_{l-1}^2$ by iteration, and each losing square is at most its product with the largest contribution. Integrating on $U_l$ uses (4) and Hölder, and off $U_l$ uses (6). Hence $\int W_l\,dm\ll e^{-cl}$.

For $1\le i\le n$ let $p_{i,e}=E_h T_eT^{i-1}G_{n-i}$. For **every** $l\le i$ and $l\le h$ the depth-$l$ projection of this row is $b_{n-i}T_e t_{l-1}$. Thus the same rule based only on the first $l$ trits satisfies
$$
 \int\sum_{e\ne e_*}p_{i,e}\,dm\ll e^{-cl}                       \tag{8}
$$
uniformly in $n,h,i$. Since the positive $b_j$ tend to $D>0$, dividing by them gives an exponential bound conditional on any such date. This common rule will control a maximum over many possible split dates.

### 4. Remove the first letter

Fix $h\ge1$. For a score $\Phi$ on finite nonnegative sequences define a pointwise difference
$$
 J_\Phi=\Phi((p_i)_{i=0}^n)
                -\sum_e\Phi((0,p_{1,e},\ldots,p_{n,e})).
$$
Suppose $\Phi$ is positively homogeneous, invariant under translation of indices and unchanged by zero padding. Write $V^\Phi_{h,r}=\int\Phi(p)\,dm$. Each branch vector after its leading zero is $T_e$ applied coordinate by coordinate to the rows for $(n-1,h-1)$. Therefore
$$
 \int J_\Phi\,dm=V^\Phi_{h,r}-V^\Phi_{h-1,r}.                  \tag{9}
$$
This uses the factor $3\cdot4^{-e}$ after integration and its sum one. For a list score the first term includes date zero. The argument below uses absolute values and requires no sign assumption on this difference.

Write $J_{\Phi,j}$ for the expression keeping only indices $0,\ldots,j$. For now take $\Phi=L_d$, which is 1-Lipschitz in the sum norm independently of $d$.

**Localisation.** For $1\le j<h$,
$$
 \int |J_{\Phi,j}-J_{\Phi,j-1}|\,dm\ll e^{-cj}.                 \tag{10}
$$
On $U_j^c$ adding the new row costs at most $2p_j$, so (6) suffices. On $U_j$ take $l=\lfloor\delta j\rfloor$. For $l\ge1$, delete all rows before $l$ and every contribution with letter other than the single $e_*$ selected at depth $l$. Make the same deletions in the summed vector as in the separate branches. Each truncated difference is now zero pointwise, because its two terms coincide. For either truncation the cost of the deletions on $U_j$ is at most twice
$$
 \int_{U_j}\sum_{i<l}p_i\,dm+
 \sum_{i=l}^{j}\int\sum_{e\ne e_*}p_{i,e}\,dm .
$$
This is exponentially small by §3. The two truncations together cost at most four times the displayed sum. For $j<1/\delta$, the trivial cost $2\int p_j\,dm$ is bounded. This proves (10).

**The whole terminal block.** We also have
$$
 \int |J_\Phi-J_{\Phi,h-1}|\,dm\ll e^{-ch}                     \tag{11}
$$
with no dependence on $r$ or $d$. A separate application of (8) to arbitrarily many late dates would lose uniformity. Instead, order dates $h,\ldots,n$ by decreasing $b_{n-i}$, breaking ties by index. In the summed vector and in every branch these dates have the same ordering, by (5) and the projection preceding (8) with $l=h$.

Replace $d$ by $\min(d,n+1)$, which does not change either score. Dates beyond rank $d$ in the late block can be dropped. Its first $a_0=\max(0,d-h)$ dates can always be included, since there are only $h$ earlier dates. The same choice works in every branch, including ties and zero entries. Their linear contributions cancel between the two terms in $J_\Phi$. Delete them and use budget $d-a_0$. This budget leaves $J_{\Phi,h-1}$ unchanged because either $a_0=0$ or the remaining budget is $h$. At most $h$ late rows remain. Repeat the proof of (10) at $j=h$ adding all these rows together. The extra factor $h$ is absorbed in the exponential. This proves (11) with constants independent of both $r$ and $d$.

### 5. The common slope

For $j$ fixed define $a_{j,d}$ as the integral of $J_{L_d,j}$ formed with the infinite-depth inputs
$$
 p_0^\infty=G,\qquad
 p_i^\infty=T^i G,\qquad p_{i,e}^\infty=T_eT^{i-1}G\quad(1\le i\le j).
$$
Only finitely many dates enter this definition. For $i\le j<h$, the $L^1$ error in the row, also summed over its branch errors for $i>0$, is $O_A((1+h-j)^{-A})$. Indeed $E_{h-i}$ fixes $G_{h-i}$, so
$$
 \|E_{h-i}G_{n-i}-G\|_1
 \le \|G_{n-i}-G_{h-i}\|_1+\|G_{h-i}-G\|_1 .
$$
Use (4) and positivity and integral preservation of $T$. Thus
$$
 \left|\int J_{L_d,j}\,dm-a_{j,d}\right|
       \ll_A (j+1)(1+h-j)^{-A}.                                \tag{12}
$$
Taking $h\to\infty$ in (10) gives $|a_{j,d}-a_{j-1,d}|\ll e^{-cj}$ uniformly in $d$. Put $D s_d=\lim_j a_{j,d}$. Taking $j=\lfloor h/2\rfloor$ in (12), then using (10)–(11) and increasing $A$ as necessary, gives
$$
 \Delta_{h,r,d}:=V_{h,r,d}-V_{h-1,r,d}
                  =D s_d+O_A((1+h)^{-A}).                     \tag{13}
$$
Nothing on the right depends on the number of unobserved trits except the error itself. Summing from zero proves (1), with
$$
 C_{r,d}=\sum_{h\ge1}(\Delta_{h,r,d}-Ds_d).
$$
The series is uniformly absolutely convergent and the tail has the required order. Equation (3) follows from (4) and $b_h>0$ (distinct first letters congruent modulo $2\cdot3^{h-1}$ give the same map modulo $3^h$). Since $|B_{r,d}-D\min(d,r+1)|\le\sum_{j\ge0}|b_j-D|$, division gives (2).

At full depth (1) identifies $s_d$ with the expected sum of the $d$ largest coordinates of the random posterior in Part I §§4–5. This gives $0<s_d<1$ and identifies $s_1$. Also $a_{d-1,d}=D$ since the score on at most $d$ coordinates is linear. The exponential bound on its distance from the limit gives $1-s_d\ll e^{-cd}$.

**A second boundary limit.** For fixed $d$ the constant $B_{r,d}+C_{r,d}$ has a limit as $r\to\infty$, with error $O_{A,d}((1+r)^{-A})$. To see this, replace the first $h$ residual inputs $G_{n-i}$ by $G$ in (5), and for the remaining rows use the $d$ largest values of $(b_0,\ldots,b_r)$ in decreasing order. Each of these order statistics converges faster than any power. Indeed for $r\ge2d$ there are already $d$ entries with indices at least $\lfloor r/2\rfloor$, and every subsequent entry differs from these by $O_A(r^{-A})$. So for fixed $h$ the score $V_{h,r,d}$ has a limit with error $O_A((h+d)r^{-A})$ by (4) and the list Lipschitz bound. Apply this to differences up to $h=r$ in the series and bound the rest uniformly by (13). This proves the assertion. It distinguishes full disclosure ($r=0$) from observing a growing prefix with a growing unseen remainder.

### 6. The whole posterior at full depth

The same argument gives a second term for more than list success. Let $P_n$ be the random posterior vector of $K$ with all trits observed, shifted to put the **actual** $K$ at zero. Let $R$ be its distributional limit in Part I. For every real test $F$ bounded by one and 1-Lipschitz in the sum norm on probability vectors on $\mathbb Z$,
$$
 M_n\,\mathbb E F(P_n)=D n\,\mathbb E F(R)+c_F+O_A((1+n)^{-A}), \tag{14}
$$
uniformly in $F$, with bounded $c_F$. Taking the supremum of the absolute expectation difference over this class defines the bounded Lipschitz distance. It is $O(1/n)$. The same expansion holds for the expected Shannon entropy in bits, with its own constant.

For (14) use the homogeneous score
$$
 \Phi(v)=\sum_i v_i F\left((v_{i+j}/|v|)_{j\in\mathbb Z}\right),
 \qquad |v|=\sum_i v_i,\qquad \Phi(0)=0.
$$
This score is invariant under translation and has Lipschitz constant at most three. Changing the weights costs at most $\|v-w\|_1$ and $|w|\cdot\|v/|v|-w/|w|\|_1\le 2\|v-w\|_1$ for positive masses. Its integrated value is the left side of (14), by conditioning on the observation. At full depth the terminal block has only one entry, so (10) holds through $j=h$ without any list argument. Equations (12)–(13) then give the expansion. Weak convergence from Part I identifies the slope.

For entropy put $\Phi(v)=|v| H(v/|v|)$, with the same zero convention. On at most $N$ coordinates one has, for $\epsilon=\|v-w\|_1$ and $L=|v|+|w|$,
$$
 |\Phi(v)-\Phi(w)|\le C(1+\log N)\sqrt{\epsilon L}.             \tag{15}
$$
Indeed, remove the coordinatewise minimum from each vector. Adding a remainder of mass $u$ to the common part contributes at most $u\log_2 N$ plus the entropy of the binary choice times the combined mass, by recording that choice as well. The contribution is nonnegative by concavity. Binary entropy at $x$ is $O(\sqrt x)$, giving (15). For an integral and a sum over branches the same bound holds with $\epsilon,L$ replaced by their respective totals, by Cauchy–Schwarz.

In (10) use (15) on the two regions separately, with $N=j+1$. The compared sequences have total integrated mass $O(j+1)$ even after summing over the branches, and the deleted mass is exponentially small. The result remains exponential. In (12) the square root and polynomial factors still give arbitrary inverse powers when $j=\lfloor h/2\rfloor$. This proves the asserted entropy expansion since Part I §5 gives convergence of the means. Thus (14) for entropy refers to the conditional entropy of $K$ given the full observation. Part IV returns to entropy with only some trits visible.

### 7. Finite tests

Run `python3 -B split_increments.py` from the supplement directory. The [script](supplement/split_increments.py) uses the [earlier transfer routines](supplement/split_recovery.py) and the standard library. See the [transcript](supplement/split_increments.txt).

At depths 1 through 5 exact arithmetic checks (7) separately on each output cell and tests the score enclosures for every observation depth and list size up to $n+1$. The tests of (9) cover all 70 triples $1\le h\le n\le5$, $1\le d\le n+1$. They compare forward exponent sums with the cyclic transfer, check the last group in (5), reconstruct the individual branches of each projected row and test (9) and the terminal cancellation pointwise or after integration as appropriate. For a fixed output depth $h$, first letters in one residue class modulo $2\cdot3^{h-1}$ induce proportional branch vectors. Summing that class before scoring is exact by homogeneity.

The larger computation uses integer lower approximations at scale $2^{84}$. Here are finite values rounded to eight decimals. The last three columns use the quotient in (3) at full depth.

| $h$ | One guess, ordinary probability | Difference, $d=1$ | Difference, $d=2$ | Difference, $d=3$ |
|---:|---:|---:|---:|---:|
| 5 | 0.41239981 | 0.25062395 | 0.38923633 | 0.56199133 |
| 8 | 0.36712205 | 0.25654517 | 0.39261752 | 0.51839356 |
| 10 | 0.35032845 | 0.26306014 | 0.39938871 | 0.50870264 |
| 11 | 0.34402376 | 0.26503083 | 0.40203070 | 0.50684525 |

At depth 11 with only the lowest five trits, the optimal one-guess probability is 0.23773509. The best two guesses give 0.38890622. The difference column for one guess is already nonmonotone between depths 4 and 7. Neither the theorem nor this table gives a numerical error bar for $s_1$.

**Rounding proof.** In units of the grid the transfer of power $p'=1,2$ follows the circuit of units modulo $3^j$ by $y\mapsto y/2$, using
$$
 v(y/2)=2^{-p'}(v(y)+3^{p'}\mathbf1_{y\equiv1\bmod3}g((y-1)/3)).
$$
The circuit length is $2\cdot3^{j-1}$ by $v_3(4^i-1)=1+v_3(i)$. Values on nonunits are zero. With a fixed nonnegative integer input, round down at every update. Repeated circuits starting at zero increase weakly and are bounded by the exact solution, so an integer fixed point is reached. The maximum error on the circuit satisfies $e_{\max}<1+2^{-p'}e_{\max}$. Thus it is less than two grid units.

Both transfers preserve the integral of a nonnegative input. The first-power density therefore has mean absolute error at most $2j$ grid units and is bounded in ordinary units by $2^j$ (the larger sum over one parity of exponents is two). Squaring and rounding down costs at most $j2^{j+2}+1$ grid units in mean. Applying $i$ more second-power transfers adds at most $2i$. Thus each unnormalised tail at depth $n$ has mean error at most $n2^{n+2}+1+2n$ grid units. Taking differences, clipping at zero, projecting and scoring cost at most twice the sum of the tail errors. The code checks all 650 unnormalised scores through $n=11$, including depth zero. For quotients it takes all four interval corners, allowing a negative lower endpoint in a difference.

## Part III. The cost of a long list

How many dates must we put on the list to make the probability of missing the split smaller than $2^{-m_1}$? Part I shows that every fixed list size has positive limiting error. Part II gives an exponential upper bound. For a lower bound we use one history to keep track of multiplicity and the other to make many different dates plausible at once.

### 1. Statements

The letters $e=1,2,\ldots$ have probabilities $2^{-e}$. Compose $F_e(y)=(3y+1)2^{-e}$ with the first letter outermost. After $n$ letters the residue modulo $3^n$ is independent of the starting point in $\mathbb Z_3$. Condition two independent words on equal residues. Let $K$ be their common initial length, including $K=n$ for identical words. Write $E_{n,d}$ for the smallest probability of missing $K$ with a list of $d$ dates chosen from $0,\ldots,n$ after observing the residue. Thus $E_{n,d}=1-S_{n,n,d}$ in the notation of Part II.

**Theorem 1 (collision).** Put
$$
 H(a)=a\log a-(a-1)\log(a-1),\qquad
 a=113/67,\quad b=3\,2^{-a},\quad B=b^2 e^{H(a)}/3.
$$
Then
$$
 \liminf_{d\to\infty}\ \inf_{n\ge d} E_{n,d}^{1/d}
 \ \ge B=0.90508965\ldots >0.905.                                      \tag{1}
$$
In particular $1-s_d\ge0.905^d$ for all sufficiently large $d$, where $s_d$ is the limiting success with $d$ guesses. A target miss probability $2^{-m_1}$ requires at least $(\log 2/(-\log B)-o(1))m_1$ guesses in the limiting experiment, about 6.95 per bit. This is a lower bound on the total budget divided by $m_1$. It gives no threshold for small $d$. For finite $n$, guessing all $n+1$ dates succeeds trivially.

An exponential upper bound holds uniformly in $n$ even with a list of **consecutive** dates. Section 6 gives a rate in terms of an interaction moment. Thus the number of guesses in the limiting experiment grows linearly in the number of bits of confidence. The sharp base in (1) is open.

**Theorem 2 (uniform noise after the common word).** Choose a date $i$ uniformly in $\{0,\ldots,n\}$. Draw $i$ shared letters independently with probabilities $3\cdot4^{-e}$ and apply their composition to an independent Haar point. Observe the first $n$ trits. Let $E^0_{n,d}$ be the optimal miss probability and $W^0_{n,d}$ the optimum for a single interval of $d$ dates. With $\kappa=\log_2 3$,
$$
 \rho=e^{H(\kappa)}/3=0.9465045768\ldots,\qquad
 \rho^d e^{-C d^{1/3}}\le E^0_{n,d}\le W^0_{n,d}
       \le C d^{-1/2}\rho^d\qquad (n\ge d\ge1).                         \tag{2}
$$
In particular both $d$th roots tend to $\rho$ uniformly. The exponent $-\log \rho$ is $(1-H_2(1/\kappa))\log 3$, where $H_2$ is binary entropy in bits. The same entropy occurs in [5]. Here it measures the cost of making a whole interval of dates hard to distinguish.

Given $K=i$ in the actual experiment, the first $i$ trits have exactly the law in Theorem 2. Subsequent trits in Theorem 1 carry information from the disagreement of the two histories. For the collision experiment the prior masses lie between $c/(n+1)$ and $C/(n+1)$ by Part II §2. Replacing just that prior by the uniform law can therefore change the optimal risk only by bounded factors. Replacing the trits after the common word by uniform noise changes the conditional laws themselves. Neither theorem orders the two risks.

### 2. Rows of the experiment

Let $m$ denote Haar probability on $\mathbb Z_3$. Write $I_w=F_w(\mathbb Z_3)$ for the cylinder of a word of length $j$, $s_i$ for its first $i$ letters' sum, and $A_i=3^i2^{-s_i}$, with $A_0=1$, $A_w=A_j$. Define
$$
 L_e g=A_e\,1_{I_e}\,g\circ F_e^{-1},\qquad
 T_e g=A_e^2\,1_{I_e}\,g\circ F_e^{-1},\qquad L=\sum_e L_e,\quad T=\sum_e T_e
$$
where $A_e=3/2^e$ for a single letter. The products $L_w,T_w$ follow word order. Both sums preserve integrals, since the image of Haar has density $3^j1_{I_w}$ on a word. Put
$$
 f_j=L^j1,\quad t_j=T^j1,\quad M_j=\int f_j^2\,dm,\qquad
 G_0=1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Here $G_j$ is the sum of **ordered** products of contributions with distinct first letters. For Theorem 1 the joint densities of the observation (lifted uniformly within its depth-$n$ cell) and the date, multiplied by $M_n$, are
$$
 p_i=T^i G_{n-i},\quad 0\le i\le n.                                  \tag{3}
$$
Indeed, the first $i$ common letters contribute their squared weights and the remaining words must disagree immediately unless $i=n$. Summing telescopes to $f_n^2$. The row $p_i$ has integral $b_{n-i}=\int G_{n-i}\,dm$ and its projection through trit $i$ is $b_{n-i}t_i$. Theorem 2 instead uses the rows $t_i$, of total mass $n+1$ together.

For a vector $v$ of nonnegative rows evaluated at one point let $D_d(v)$ be the sum left after deleting the $d$ largest coordinates. The risk is $\int D_d$ divided by the total mass. Two useful facts are
$$
 D_d(v+w)\ge D_d(v)+D_d(w),\qquad
 \int D_d((T^k v_i)_i)\,dm\ge\int D_d(v)\,dm.                         \tag{4}
$$
The first holds because any fixed choice of dates incurs at least the two separate minima. For the second, apply this to the branches $T_w$ and use homogeneity, or take the minimum after applying the positive operator. Disjoint blocks of dates also give a lower bound by adding the losses with a fresh budget $d$ in each block.

**Analytic inputs for the collision experiment.** We need $M_n\asymp n+1$, and that $f_j$ tends almost everywhere to a function positive almost everywhere on the two unit cosets. These are the energy and density facts used in Part I §§2–5. For positivity, the inverse branches over a unit give successive points of the orbit $z\mapsto 4z+1$ starting from a Haar point on varying the unit in its coset. This map cycles modulo every $3^r$ since $v_3(4^i-1)=1+v_3(i)$. Hence it is Haar ergodic by projection to the finite quotients. The orbit visits the positive set of the limiting probability density, and the first-letter identity gives positivity on units. Every finite $f_j$ is positive on units too, by induction using the availability of a unit preimage. Consequently, for either unit coset $U$,
$$
 \lim_{\tau\downarrow0}\sup_{r\ge0} m(f_r<\tau\mid U)=0 .              \tag{5}
$$
Indeed the pointwise infimum over $r$ is positive almost everywhere there. The upper bound in §6 also uses $\sup_r\|G_r\|_p<\infty$ for some $p>1$. The numerical lower bound needs no such exponent. Theorem 2 needs none of these analytic inputs.

### 3. A supply of alternative histories

**Finite lemma.** There is an integer function $h$ modulo $3^{14}$, positive on units and zero elsewhere, such that pointwise on $\mathbb Z_3$
$$
                         Lh\ge (233/250)h .                          \tag{6}
$$
The certificate below uses only integer comparisons. Here is why the inequality matters. For a unit $y$ and a forbidden letter $e$, sum over words $v$ of length $l\ge1$ with $y\in I_v$, $v_1\ne e$, and $F_v^{-1}y$ a unit. Then
$$
                         \sum_v A_v\ge c_0 b^l                         \tag{7}
$$
for an absolute $c_0>0$. Indeed $L^{l-1}1_{\rm units}\ge b^{l-1}h/\max h$ by (6), since $b<233/250$. Of the first three admissible exponents at $y$, two give unit preimages, by the cycle modulo 3 above. Both exponents are at most 6. Keep one different from $e$ and apply the last inequality at its preimage. This proves (7) with $c_0=(3/64)\min_{\rm units}h/\max h$. The set of words summed in (7) depends only on $y\bmod 3^{l+1}$.

**Verification of (6).** See [split_exponent.py](supplement/split_exponent.py) and the [transcript](supplement/split_exponent.txt). The search and the final check are separate. The whole function is specified by the deterministic recipe in `indices`, `lower` and `certificate`. Set $m_0=3^{14}$ and $N=m_0/3$. Start with $N$ copies of $2^{60}$, apply the integer update `lower` 55 times to get $v$, and assign
$$
 h(2^{-1-2i})=2v_i,\qquad h(2^{-2-2i})=v_i\qquad (0\le i<N)
$$
modulo $m_0$, with zero off the units. The update searches for a vector whose three lifts all work, by taking the smallest of three lower estimates on each output in the first coset. Its success is certified independently of the search algorithm.

Only the final check `direct_check` is needed to validate the witness. It uses the exact identity
$$
 (Lh)(y/2)=\big((Lh)(y)+3\,1_{y\equiv1\bmod3} h((y-1)/3)\big)/2,
$$
obtained by shifting the exponent sum. The output is constant modulo $3m_0$. Start with $y=1$ and a lower estimate zero for $(Lh)(1)$. Follow $y\mapsto y/2$ modulo $3m_0$ twice around the unit orbit, updating the estimate by the formula with division rounded down. Induction gives a lower bound at every visit. The orbit has length $2m_0$ by the valuation identity in §2. On the second circuit compare the lower estimate $t$ with $h$ at the **new** residue. All 9,565,938 comparisons give
$$
                  250t-233h\ \ge\ 83\,165\,583\,778\,737>0.
$$
The nonunit case is automatic. This proves (6) on all lifts. The comparison $b<233/250$ has a margin of about $4.21\cdot10^{-6}$. The integer test avoids rounding at this margin. For $u=113,v_0=67$, the exact comparisons for $b<233/250$ and $B>181/200$ are
$$
 750^{v_0}<233^{v_0}2^u,\qquad
 3^{v_0}u^u200^{v_0}>181^{v_0}2^{2u}v_0^{v_0}(u-v_0)^{u-v_0}.
$$

### 4. A single word can pay for many dates

Fix a block length $l$ and $r\ge0$. First work at depth $l+r$ with the first $l$ dates $0,\ldots,l-1$. Call $w$ good if
$$
      |w|=l,\qquad s_l=\lfloor al\rfloor,\qquad s_i\le ai\quad(1\le i\le l).
$$
Hence $A_i\ge b^i$. There are at least $\binom{\lfloor al\rfloor-1}{l-1}/l$ such words. Rotate each positive composition of the required total to start just after a maximum of $s_i-ai$ over $0\le i<l$. The rotated partial sums satisfy the barrier since the full excess is nonpositive. Each good word accounts for at most $l$ originals. By Stirling's formula,
$$
       b^l\sum_{w\ {\rm good}}3^{-l}A_w
             \ \gg l^{-3/2} B^l.                                   \tag{8}
$$

Plant $w$ as the first $l$ letters of the **first** history. Here $z$ is the output of the last $r$ letters of the planted history, lifted uniformly on its cell, with density $f_r$. Write $x=F_w z$ and $y_i=F_{w_{i+1}\cdots w_l}z$. In the row for date $i<l$ keep only second histories which follow $w$ up to $i$, differ at the next letter, and are at a unit after undoing their first $l$ maps. Their contribution together with the planted history is
$$
 q_{i,w}(x)=1_{I_w}(x)\, A_i A_w f_r(z)
             \sum_{v\in\mathcal V_i} A_v f_r(F_v^{-1} y_i),           \tag{9}
$$
where $\mathcal V_i$ is the family in (7) for $y_i$, length $l-i$, forbidden letter $w_{i+1}$. The factor $A_i A_w$ is the product of the second history's shared multiplier and the first history's entire multiplier to time $l$. Formula (9) is a sub-sum of the ordered expansion in (3). In particular,
$$
                     p_i\ge\sum_{w\ {\rm good}} q_{i,w}.
$$
Even when cylinders coincide, different $w$ specify disjoint first-history events. For example, the partial sums $(1,2,3,4,5,9,11)$ and $(1,2,3,4,7,10,11)$ give good words in the very same cylinder $1700\bmod 2187$. We can charge both in (9). Equation (4) lets us take a separate best list for every planted word when proving a lower bound.

**A short block ending at the observation boundary.** If $r=0$, (7) and (9) give $q_{i,w}\ge c_0 A_w b^l$ everywhere on $I_w$ for all $i<l$. Include date $l$ too, with $q_{l,w}=1_{I_w}A_w^2$ from $t_l$. Any $d\le l$ misses at least one of these $l+1$ entries. Equation (8) and $M_l\ll l+1$ give
$$
                         E_{l,d}\gg l^{-5/2} B^l .                   \tag{10}
$$

**A block with an arbitrary number of remaining trits.** The extra observation might distinguish the planted histories. We now show why the cost of protecting against it can be made arbitrarily small on the exponential scale.

Fix $0<\eta<1$. Restrict $z$ to $1+3\mathbb Z_3$, costing a factor $1/3$. With this restriction each family $\mathcal V_i$ is fixed, because $y_i\bmod 3^{l-i+1}$ is fixed. For every $v$ in that family the map
$$
                 z\longmapsto F_v^{-1}F_{w_{i+1}\cdots w_l}z
$$
is affine with unit slope in $\mathbb Z_3$ (the two word lengths agree). The translation also belongs to $\mathbb Z_3$, since the map takes at least one point of the coset into $\mathbb Z_3$. Thus it sends uniform measure on the chosen coset to uniform measure on a unit coset. By (5) take $\tau>0$ so that on either coset the probability of $f_r<\tau$ is at most $\eta/3$, simultaneously for all $r$.

For each $i$, the expected fraction by weight $A_v$ of alternatives with $f_r(F_v^{-1}y_i)<\tau$ is at most $\eta/3$. By Markov's inequality at least half the weight survives except with probability at most $2\eta/3$. Also $f_r(z)\ge\tau$ except with probability at most $\eta/3$. Thus each date satisfies
$$
                  q_{i,w}(F_w z)\ge (c_0\tau^2/2)A_w b^l
$$
with probability at least $1-\eta$. No independence between the dates is needed. The expected number left above this threshold after **any** $d$ deletions is at least $(1-\eta)l-d$. Integrating, using $dm(x)=3^{-l}dm(z)$ on a branch and (4), (8), gives
$$
 \int D_d((p_i)_{0\le i<l})\,dm
            \gg_\eta ((1-\eta)l-d)_+\,l^{-3/2}B^l .                 \tag{11}
$$
Here $x_+=\max(x,0)$. A union bound over all dates would cost a factor $l$ in the small-value estimate (5). Allowing a small fraction of dates to fail avoids this loss.

**Uniformity in $n$.** Fix $0<\delta<1$ and put $l=\lceil(1+\delta)d\rceil$, $\eta=\delta/4$. For $d\le n<l$ use (10) with $l$ there replaced by $n$. For $n\ge l$, split $0,\ldots,n-1$ into $\lfloor n/l\rfloor$ whole blocks and a remainder. A block starting at $k$ has rows $T^k$ applied to those in (11) with $r=n-k-l$. By (4) it pays at least the same loss. Since $(1-\eta)l-d\gg_\delta l$, summing the blocks and dividing by $M_n$ gives $E_{n,d}\gg_\delta l^{-3/2} B^l$. Both ranges give a uniform lower limit of at least $B^{1+\delta}$ for the $d$th roots. Let $\delta$ decrease to zero. This proves (1).

The limiting assertion needs only the convergence for fixed lists in Part I §5. Even the finite upper bound in §6 and (1) can be used without constructing a limiting posterior.

### 5. How well can we compare two dates?

Here we prove a uniform estimate for the experiment with Haar noise. Its main difficulty is that the shared word itself is hidden. In the following argument $i$ is arbitrary and $j=i+l$ with $l\ge1$. All tests use at most $j$ trits.

**Multiplicity of an observed word.** Sample $i$ letters with law $P_*(e)=3\cdot4^{-e}$ and let $x$ be any point of their cylinder. Then, for $0<s<1/2$,
$$
             \sup_{i\ge0}\ \mathbb E_*
              \left(\frac{t_i(x)}{A_i^2}\right)^s <\infty.           \tag{12}
$$
This can also be deduced from the reversed correction in [3, §8], using $t_i\le f_i^2$. Here is an elementary finite proof.

In each depth-$i$ cell let $N_g$ count the words of length $i$ with that cylinder and multiplier $g$. Their real offsets are $c_w=F_w(0)=\sum_{k=1}^i A_k/3$. For fixed $g$, the offsets are spaced by at least $g$. Indeed at fixed total $s_i$ the integer $2^{s_i}c_w=\sum_{k=1}^i 3^{k-1}2^{s_i-s_k}$ determines the word. Subtract the last term and take the 2-adic valuation, then repeat. Congruent offsets give numerators congruent modulo $3^i$. This is the spacing argument in [5].

Choose $s/(1-s)<\gamma<1$. Put $U=\sum_g g^2 N_g^{1+\gamma}$. By spacing, within one group $N_g^{1+\gamma}\ll\sum_w(1+c_w/g)^\gamma$. Thus
$$
 \int U\,dm\ll \mathbb E_* (1+c_w/A_i)^\gamma\ll1.
$$
For the last bound, reverse the word in $c_w/A_i$ and sum the fractional moments of the reciprocals of the successive gains. Indeed $c_w/A_i$ is one third of the sum of those reciprocals for lengths $0$ through $i-1$, and the $\gamma$th power is subadditive. The expectations form a geometric series with ratio
$\lambda_{2-\gamma}<1$, where $\lambda_q=3^{q-1}/(2^q-1)$. Indeed $\mathbb E_* A_1^{-\gamma}=\lambda_{2-\gamma}$, and $\log\lambda_q$ is strictly convex with zeros at 1 and 2.

Whenever $N_g>0$ we have $g\le\sqrt U$ and $N_g\le (U/g^2)^{1/(1+\gamma)}$. Since the gains form a subset of a dyadic progression and $2-2s-2/(1+\gamma)>0$,
$$
          \sum_g g^{2-2s}N_g\ll U^{1-s}.
$$
Multiply by $t_i^s\le U^s$ and integrate. The result on the left is precisely the expectation in (12), since a word has probability $3^{-i}g^2$. This includes $i=0$ directly.

**A family of tests.** Let $q_0=\log_2(\kappa/(\kappa-1))$, the unique minimiser of $\lambda_q$. For $q_0\le q<2$ define
$$
 u=(\log\lambda_q)'=\log 3-\frac{\log 2}{1-2^{-q}},
 \quad s=(2-q)/2,\qquad
 I(u)=-\log\lambda_q-(2-q)u .
$$
Here $0\le u<\mu=\log3-\frac43\log2$, $0<s<1/2$ and $I(u)>0$ by strict convexity. At $q=q_0$, $u=0$ and $\lambda_{q_0}=e^{H(\kappa)}/3=\rho$.

Choose $j$ over $i$ when $t_j>e^{2ul}t_i$, otherwise choose $i$. Denote probability with density $t_k$ by $\mathbb P_k^0$. Uniformly in $i,l$, for fixed $q$,
$$
 \begin{aligned}
 \mathbb P_j^0(\text{choose }i)&\ll_q l^{-1/2}e^{-l I(u)},\\
 \mathbb P_i^0(\text{choose }j)&\ll_q l^{-1/2}e^{-l (I(u)+2u)} .
 \end{aligned}                                                       \tag{13}
$$

To see this, sample $j$ letters under $P_*$. Put $Z=t_i/A_i^2$ and let $S$ be the log gain of the last $l$ letters. Under this sampling $t_j$ and $t_i$ are positive. The ratio $V=t_j/t_i$ is at least $e^{2S}/Z$, since the actual word alone contributes its squared gain. The first $i$ trits determine $t_i$, so $Z$ is independent of the last $l$ letters. With $P_q(e)=(2^q-1)2^{-qe}$, the density of $P_*^{\otimes l}$ relative to $P_q^{\otimes l}$ is $\lambda_q^l e^{(2-q)S}$. Under $P_q$ each atom of $S$ has mass $O_q(l^{-1/2})$. For instance the sum of letters has mass
$\binom{k-1}{l-1}(1-2^{-q})^l 2^{-q(k-l)}$ at $k\ge l$. Consecutive ratios put a mode at $l/(1-2^{-q})+O_q(1)$ and Stirling gives the bound.

For any real $z$, sum the geometric weights on the lattice of spacing $\log2$ through $S\le ul+(z+\log Z)/2$. Averaging by (12) gives
$$
     \mathbb P_j^0(V\le e^{2ul+z})
          \ll_q l^{-1/2} e^{-lI(u)}e^{s z}.                         \tag{14}
$$
This proves the first inequality of (13). On the event $t_j>e^{2ul}t_i$, the earlier law has density $1/V$ relative to the later law. Partition $\log V-2ul$ into intervals $(k,k+1]$ for integers $k\ge0$. Use (14) at $z=k+1$ and multiply by $e^{-2ul-k}$. The resulting series converges. This proves (13).

### 6. One interval works, even conditional on the true date

Start with $[0,n]$. Compare the two endpoints by the test in §5 and delete the losing endpoint. Repeat until $d$ dates remain. When the true date $i$ is deleted it must have lost a comparison against some date at distance at least $d$. For each distance there are at most two such opponents. All the pair tests are defined on the original observation, so a union bound suffices even though the pairs are selected adaptively.

For Theorem 2 take $u=0$. Summing (13) gives the upper bound in (2), **conditional on any true date**. The rule uses only the known likelihoods $t_k$, with no posterior computation involving $G_r$.

For Theorem 1 put $\theta=1-1/p$ with $p$ from §2. The row masses $b_r$ are bounded above and bounded away from zero. Indeed $b_r\to D>0$ by the interaction estimate and each finite mass is positive (different first letters congruent modulo $2\cdot3^{r-1}$ give identical maps at depth $r\ge1$). The late-date error in (13) is unchanged because that test uses only the first $j$ trits. For the early date draw the same first $i$ letters and change the Haar residual distribution to density $G_{n-i}/b_{n-i}$. Hölder raises the second bound in (13) to the power $\theta$ at a cost of at most $\sup_r\|G_r\|_p/\inf_r b_r$. This ratio enters the implied constant below. Consequently for every true date the conditional miss probability of this interval rule is
$$
 \ll_{p,q} d^{-\theta/2}
 \exp\{-d\min(I(u),\theta(I(u)+2u))\}.                              \tag{15}
$$
The best of these exponents occurs at the unique $0<u<\mu$ with $I(u)=2(p-1)u$. Indeed $I'(u)=q-2<0$, $(I(u)+2u)'=q>0$ and $I(\mu)=0$ by continuous extension. No numerical value of $p$ is assumed.

Taking $q=q_0$ gives a rule that requires no knowledge of $p$. In particular for the collision experiment the lower bound (1) also applies to the minimax miss probability (worst true date), since a maximum dominates the prior average. For the uniform-noise experiment (2) gives the **same sharp base for average and worst-date risk**, with arbitrary lists or consecutive intervals.

### 7. A whole interval of plausible dates with Haar noise

It suffices first to bound $\int\min_{0\le i\le d} t_i\,dm$. Use the law $P_{q_0}$ from §5. Under it the increments of $S_i=\log A_i$ are centred, with positive finite variance. Put $w=d^{1/3}$. Then
$$
     P_{q_0}\{\max_{i\le d}|S_i|\le w\}\ \ge\ e^{-C w} .            \tag{16}
$$
Here are details to control both sides of the strip. Take blocks of length $\lfloor c w^2\rfloor$ with small fixed $c>0$. Starting in $[-w/4,w/4]$, demand a displacement in $[-w/4,0]$ for a nonnegative start and $[0,w/4]$ otherwise. By the central limit theorem this costs a probability bounded below by $1/3$ for sufficiently small $c$ and large $w$. The probability of moving more than $w/2$ from the starting point anywhere in the block is below $1/6$ by the second-moment maximal inequality. Thus with probability at least $1/6$ the walk stays in the strip and returns to the central interval. Repeat for $O(w)$ blocks, extending the last block to full length. This proves (16) for large $d$. For smaller $d$ one can follow the integer partial sums $\lfloor i\kappa\rfloor$, which give $0\le S_i<\log 2$.

Each word in this event has probability
$$
          3^{-d}\rho^{-d} A_d^{q_0}\le 3^{-d}\rho^{-d}e^{q_0 w}.
$$
Hence there are at least $3^d \rho^d e^{-Cw}$ such words. The total exponent has $O(1+w)$ choices. Within one cylinder and one total the offsets are spaced by at least $e^{-w}$, and all lie in $[0,de^w/3]$. Thus at most $O((1+w)(1+de^{2w}))$ selected words occupy a cell. The union of the cells has Haar measure at least $\rho^d e^{-C'w}$. On it **every** $t_i$, $0\le i\le d$, is at least $e^{-2w}$ from the corresponding prefix of a single witness. It follows that
$$
                   \int\min_{0\le i\le d} t_i\,dm
                         \ge \rho^d e^{-C'' d^{1/3}}.                   \tag{17}
$$

Now take disjoint blocks of $d+1$ dates. On the first such block the best list must pay the minimum in (17). On each later block it pays at least the same integral by (4). Dividing by $n+1$ loses a factor of at most $2(d+1)$, absorbed by increasing the constant. This proves (2).

The upper bound tests only two dates at a time. The lower bound forces all $d+1$ dates to be plausible at one observation, which is essential when a list may skip arbitrary dates.

### 8. Checks, dependencies and remaining question

Run `python3 -B split_exponent.py` from the supplement directory. The script uses the standard library and [split_recovery.py](supplement/split_recovery.py). It checks the integer powers in §3 and the two words in §4. With exact rationals through depth 5 it verifies row sums, the projections onto the shared trits, the rotation count, and that the planted-word contributions at the terminal boundary are bounded pointwise by the full rows. For that last test it even allows all competing suffixes with a different first letter, with no unit restriction at the end. On each cell in each experiment it also compares the optimal list loss, best interval loss and sum of pairwise minima at separations at least $d$. The final computation checks (6) on the full finite quotient. Only this last certificate and the two integer power inequalities enter the proofs.

For comparison, when $d=n=5$ the two exact miss probabilities rounded to ten decimals are $0.0260305487$ for collisions and $0.0264282264$ with uniform noise. These finite values do not approximate the limiting bases.

**What would close the gap?** For the lower bound a sufficient condition for reaching $\rho$ is a family of inequalities (6) with constants tending to one, allowing the depth and the ratio $\max h/\min_{\rm units}h$ to vary. Indeed the proof works for every fixed $a>\kappa$ sufficiently close to $\kappa$ if the certificate gives at least $3\,2^{-a}$. Take the large-list limit first. For the upper bound the missing estimate concerns the early-date error under the disagreement density. The Hölder loss in §6 persists for fixed $p$. Nothing here shows that the collision base is $\rho$, or even that its $d$th-root limit exists.

## Part IV. How much does a partial observation tell us?

### 1. Two questions about the cut

Return to the collision law at order two. Write $X_h$ for the lowest $h$ trits of the common residue, $n=h+r$ and $Z=\mathbf1_{\{K<h\}}$. The event $Z=1$ means that the disagreement has occurred among the first $h$ letters. One might try to decide $Z$ first and locate the split only if it occurred early. Can the trits help locate the split even when they never change the best decision about $Z$?

Yes. At $n=5$, $h=2$, the best decision is always to guess late. Its error probability is $0.263069308$ to nine decimals, the prior probability of an early split. Yet $X_2$ gives $0.110324049$ bits about $K$. With just one trit the information is exactly zero at every depth.

Use the notation of Part II. Write $\mathcal E_{h,r}$ for the minimum probability of guessing $Z$ incorrectly from $X_h$, $J_{h,r}=M_n H(Z\mid X_h)$, $H_*=\mathbb E H(R)$ for the limiting entropy in Part I, and
$$
 L=\log_2(r+2),\qquad U_r=M_r H((b_j/M_r)_{0\le j\le r}).
$$
All information quantities are in bits. Constants in $\asymp$ are positive and absolute.

**Theorem 1 (the early or late decision).** Uniformly for $h\ge1$ and $r\ge0$,
$$
 M_n\mathcal E_{h,r}\asymp \min(h,L),\qquad
 J_{h,r}\asymp L\min(h,L).                                      \tag{1}
$$
If $\sum_{l=1}^h b_{r+l}(273/4)^{l-1}\le M_r$, always guessing late is optimal. In particular this holds eventually when $h=o(\log(r+2))$ and $r\to\infty$.

**Theorem 2 (remaining uncertainty).** For bounded constants $c_r$, uniformly over the same range and for every $N>0$,
$$
 M_n H(K\mid X_h)=U_r+D h H_*+c_r+J_{h,r}+O_N((1+h)^{-N}).       \tag{2}
$$
For each $r$ the limit $J_{\infty,r}=\lim_{h\to\infty}J_{h,r}$ exists. For some absolute $\gamma>0$,
$$
 |J_{h,r}-J_{\infty,r}|\ll(1+r+h)e^{-\gamma h},\qquad
 J_{\infty,r}\asymp \log_2^2(r+2).                               \tag{3}
$$
In particular, for $h/n$ in a fixed closed subinterval of $(0,1)$, as $n\to\infty$,
$$
 H(K\mid X_h)-\frac r n\log_2(r+1)-\frac h n H_*
             \asymp \frac{\log_2^2 n}{n}.                        \tag{4}
$$
The positive correction comes from uncertainty about which side of the cut contains the split. The early dates alone give only a bounded correction before normalisation.

**Theorem 3 (information supplied by the trits).** For some absolute $h_0$, uniformly for $n\ge h\ge h_0$,
$$
 I(K;X_h)\asymp\frac{h}{n}\min\{h,\log_2(n+1)\}.                 \tag{5}
$$
If $\log n=o(h)$, then $I(K;X_h)\sim (h/n)\log_2 n$. For each fixed $h$ we give a limit for $n I(K;X_h)$ in §5. At $h=0$ the observation is empty, the binary decision is certain and the remaining entropy is $U_n$.

### 2. An extra indistinguishable date

Use the joint rows $p_i$ in Part II (5), and put
$$
 Q_i=p_i/b_{n-i},\quad
 A=\sum_{i<h}p_i,\quad B=\sum_{i\ge h}p_i=M_r t_h,\quad
 P=(A+B)/M_n.
$$
Here $Q_i$ is the observation density conditional on $K=i$, and $P$ is the unconditional observation density in the collision experiment. Densities on a finite quotient are lifted uniformly as before. Write $b_-=\inf_j b_j>0$, $b_+=\sup_j b_j<\infty$. Part II shows $Q_i=t_h$ for $i\ge h$. In fact
$$
 Q_{h-1}=t_h,\qquad
 Q_{h-l}\le (273/4)^{l-1}t_h\qquad(1\le l\le h).                \tag{6}
$$

To see the equality, take $y\equiv2\bmod3$. For $s\ge1$ the exponent shift in Part I §7 gives $f_s(y/2)=f_s(y)/2$ and $Tg(y/2)=Tg(y)/4$. Thus $G_s(y/2)=G_s(y)/4$. The two unit cosets have the same Haar measure, and $G_s$ vanishes on nonunits. Consequently
$$
 E_1G_s=b_s t_1,\qquad (t_1(0),t_1(1),t_1(2))=(0,3/5,12/5).
$$
Apply $T^{h-1}$ with $s=r+1$. In particular the experiment can only distinguish dates through $\min(K,h-1)$, so $I(K;X_1)=0$.

For the inequality, a depth-$l$ cell occupies $3^{1-l}$ of its first-trit cell, so $E_lG_s\le 3^{l-1} b_s t_1$. On the six unit residues $1,2,4,5,7,8$ modulo nine the ratios $t_2/t_1$ are respectively
$$
                    (64,64,205,4,4,205)/91.
$$
These follow by summing $T_e t_1$ by exponents modulo six, with geometric ratio $4^{-6}$. Applying $T$ repeatedly to $t_2\ge(4/91)t_1$ yields $t_l\ge(4/91)^{l-1}t_1$. Compare the two bounds and apply $T^{h-l}$ to get (6). In particular $A\le B$ under the sufficient condition in Theorem 1, proving the decision claim.

We also need separation in probability. There is a function $\widehat i$ of $X_h$ with values in $[0,h]$ such that
$$
 Q_i\{|\widehat i-\min(i,h)|\ge u\}\ll e^{-c u}
                   \qquad(u\ge1,\ 0\le i\le n).                  \tag{7}
$$
Here and below a density also denotes its law. Use the endpoint comparisons of Part III §§5–6 at threshold parameter zero, starting from $[0,h]$ and stopping at one date. For a pair $i<j\le h$, the later law through depth $j$ is $t_j$. Under the earlier law the residual density before projection is $G_{n-i}/b_{n-i}$. Thus the two error bounds of Part III (13), with Hölder for the earlier law as in (15) there, are $O(e^{-c(j-i)})$. If the last survivor is at distance at least $u$ from the true capped date, the true date lost a comparison at distance at least $u$. Summing over such opponents proves (7). Only the first $j$ trits enter each comparison.

In particular, using the closer of $i,h$ to $\widehat i$ to distinguish $Q_i$ and $t_h$,
$$
 \int\min(Q_i,t_h)\,dm\ll e^{-c(h-i)},\qquad
 \int\sqrt{Q_i t_h}\,dm\ll e^{-c(h-i)/2}\quad(i<h).              \tag{8}
$$
The first integral is the minimum sum of the two error probabilities. For the second use Cauchy–Schwarz on the square roots of the minimum and maximum. The integral of the maximum is at most two.

### 3. Proof of Theorem 1

Put $\phi(a,b)=a\log_2(1+b/a)+b\log_2(1+a/b)$, extended by continuity on the axes. Then
$$
 M_n\mathcal E_{h,r}=\int\min(A,B)\,dm,\qquad
 J_{h,r}=\int\phi(A,B)\,dm.                                     \tag{9}
$$
Both integrands are increasing in each argument, homogeneous, concave and subadditive in the first argument with the second fixed. For $\phi$ these facts follow from the homogeneous binary entropy and vanishing at $a=0$. Also $\phi(a,b)\ll\sqrt{ab}$ by the boundedness of binary entropy divided by $\sqrt{x(1-x)}$.

For $1\le k\le h$ put $A_k=\sum_{l=1}^k p_{h-l}$. Then
$$
 b_- k\le\int A_k\,dm\le b_+ k,\qquad
 A_k\le b_+\sum_{l=1}^k(273/4)^{l-1}t_h.                        \tag{10}
$$
For large $r$ choose $k=\min(h,\lfloor\tfrac12\log_{273/4}(r+2)\rfloor)$. Then $k\asymp\min(h,L)$ and $A_k\ll\sqrt{r+2}\,t_h$. Since $M_r\asymp r+1$, this gives $A_k\le B$ and $\log_2(1+B/A_k)\gg L$ wherever $A_k>0$. Insert $A_k$ in (9) for both lower bounds. For bounded $r$ take $k=1$ and use $A_1=b_{r+1}t_h$ directly.

For the upper bounds take $k=\min(h,\lceil C L\rceil)$ with a sufficiently large absolute $C$. The first $k$ terms cost $O(k)$ for the minimum and at most $\phi(\int A_k\,dm,M_r)\ll k L$ for entropy, by concavity. Bound each remaining row separately by subadditivity. Both functions are bounded by a constant times the geometric mean. By (8) the combined tail is at most
$$
              O\left(\sqrt{r+1}\sum_{l>k}e^{-cl/2}\right)
$$
when $k<h$, and zero otherwise. This is bounded, proving (1).

### 4. Proof of Theorem 2

Let $\Phi(v)=|v|H(v/|v|)$ as in Part II §6, and define $W_{h,r}=\int\Phi((p_i)_{i<h})\,dm$, with $W_{0,r}=0$. For every observation with positive late mass the conditional proportions within the late block are the fixed list $b_r,\ldots,b_0$ divided by $M_r$. The entropy chain rule therefore gives the exact identity
$$
             M_n H(K\mid X_h)=W_{h,r}+U_r+J_{h,r}.              \tag{11}
$$

Apply Part II (9) to the early rows only. After deleting a common first letter the early indices become $0,\ldots,h-2$, exactly the early rows for $(h-1,r)$. Thus $W_{h,r}-W_{h-1,r}$ is the integral of the difference truncated at $h-1$. The proof of Part II (10) with its entropy modulus (15) applies up to that index. Truncating instead at $j=\lfloor h/2\rfloor$ costs $O(e^{-c h})$. By Part II (12) and (15), replacing these rows by the infinite-depth inputs costs $O_N((1+h)^{-N})$ for each $N$, uniformly in $r$. More explicitly, the integrated mass of both sets of rows and their branches is $O(j+1)$, and their integrated discrepancy is $O_{N'}((j+1)(1+h-j)^{-N'})$ for arbitrary $N'$. The same truncation and replacement apply to the full entropy difference at depths $h,h-1$ with $r=0$, including the last row in that case. The infinite-depth expressions agree. By Part II §6,
$$
            W_{h,r}-W_{h-1,r}=D H_*+O_N((1+h)^{-N}).
$$
Summing gives (2) with the uniformly bounded $c_r=\sum_{h\ge1}(W_{h,r}-W_{h-1,r}-D H_*)$. Increase the exponent before summing the remainder.

For (3) group the rows by side of the cut. In the first-letter decomposition put $A_e'=\sum_{1\le i<h}p_{i,e}$, $B_e'=\sum_{i\ge h}p_{i,e}$. The cut also moves back by one, so
$$
 J_{h,r}-J_{h-1,r}
     =\int\left(\phi(A,B)-\sum_e\phi(A_e',B_e')\right)\,dm.    \tag{12}
$$
Off $U_h$ of Part II (6), delete the late mass in both terms. This removes $O(M_r e^{-ch})$ in the integral of the masses and leaves zero discrepancy. On $U_h$ delete dates before $l=\lfloor\delta h\rfloor$ and all branches except the common selected letter of Part II §3, using the same deletions in the summed rows. For $l\ge1$ this again leaves zero discrepancy. The integrated mass removed is $O((1+h+r)e^{-ch})$ by Part II (6)–(8), summing over at most $h+r+1$ rows. The entropy modulus in Part II (15) now uses only two coordinates, with total integrated mass $O(1+h+r)$. This bounds the absolute difference in (12) by $O((1+h+r)e^{-\gamma h})$ for some $\gamma>0$, increasing the constant for the finitely many smaller $h$. Summation and (1) prove (3).

Finally, $\sum_{j\ge0}|b_j-D|<\infty$ and $0<b_-\le b_j\le b_+$. Thus
$$
 U_r=M_r\log_2 M_r-\sum_{j=0}^r b_j\log_2 b_j
      =M_r\log_2(r+1)+O(1).
$$
Indeed $x\log_2 x$ has bounded derivative on $[b_-,b_+]$, and $M_r=D(r+1)+O(1)$. Substitution in (2) costs $O(\log(n+1)/n)$ after replacing $M_r/M_n$ and $Dh/M_n$ by $r/n$ and $h/n$. In the range of (4), $J_{h,r}/M_n\asymp(\log_2 n)^2/n$ dominates this error.

### 5. Proof of Theorem 3

Use the relative entropy $\mathcal D(Q\Vert P)=\int Q\log_2(Q/P)\,dm$. Since all the late laws agree, the information identity with reference density $t_h$ reads
$$
 \begin{aligned}
 M_n I(K;X_h)
 &=\sum_{i=0}^n b_{n-i}\mathcal D(Q_i\Vert P)\\
 &=\sum_{i<h} b_{n-i}\mathcal D(Q_i\Vert t_h)
                     -M_n\mathcal D(P\Vert t_h).
 \end{aligned}                                                    \tag{13}
$$
This follows by adding and subtracting $\log_2 t_h$ under the first sum. The second line and (6) give $O(h^2)$ as an upper bound. Also $I(K;X_h)=I(\min(K,h);X_h)\le H(\min(K,h))$. Multiplying this entropy by $M_n$ costs $O(h\log_2(n+1))$ from the early masses. The last mass costs $M_r\log_2(M_n/M_r)=O(h)$. This proves both upper bounds.

Choose a fixed integer $s$ so that $F_i=\{|\widehat i-i|\le s\}$ has $Q_i$-probability at least $3/4$ for each $i<h$, by (7). The unconditional probability satisfies
$$
                 P(F_i)\ll (n+1)^{-1}+e^{-c(h-i)}.              \tag{14}
$$
Indeed the early weights are $O(1/(n+1))$ each, and their probabilities for this event sum to a bounded quantity by (7) and a geometric series in the distance from $i$. Use (7) once more for the whole late block. Passing to the binary observation $\mathbf1_{F_i}$ and using binary entropy at most one gives
$$
 \mathcal D(Q_i\Vert P)
 \ge \tfrac34\log_2(1/P(F_i))-1
 \ge c'\min\{\log_2(n+1),h-i\}-C'.
$$
In the first line of (13) retain $0\le i<h/2$. For sufficiently large $h$ the additive constant is absorbed uniformly in $n\ge h$. This proves (5).

For the equivalent when $\log n=o(h)$, use $H(K)=U_n/M_n$ and (2) to write
$$
 I(K;X_h)=
 \frac h n\log_2(n+1)+\frac r n\log_2\frac{n+1}{r+1}
 -\frac h n H_*-\frac{J_{h,r}}{M_n}
 +O\left(\frac{\log_2(n+1)}n\right).
$$
The second term is $O(h/n)$ and the fourth is $O(\log_2^2(n+1)/n)$ by (1).

**Fixed observation depth.** Put $Q_i^\infty=T^i E_{h-i}(G/D)$ for $i<h$. For each fixed $h\ge1$,
$$
 n I(K;X_h)=\sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)+O_h(1/n).
                                                                    \tag{15}
$$
Indeed (4) of Part II gives convergence of each early $Q_i$ to $Q_i^\infty$ faster than any power in the finite quotient. The same holds for the relative entropies since $x\log x$ is Hölder of any order below one on a bounded interval and $t_h$ is positive on the units. By (6), $P/t_h=1+O_h(1/n)$ on those units. Taylor expansion with the linear term integrating to zero gives $\mathcal D(P\Vert t_h)=O_h(n^{-2})$. Now use (13) and $M_n=Dn+O(1)$. By (5) the sum in (15) grows on the order of $h^2$ as $h\to\infty$.

### 6. Finite tests

The [program](supplement/split_information.py) forms the common-prefix tails by exact geometric sums over exponent classes, differences them and projects the resulting rows onto every observation depth for $1\le n\le5$. It computes $t_h$ separately by cyclic recurrence. Through depth three it also reconstructs every full row directly from pairs of words. At position $i$ (counting from one) the exponent class modulo $a=2\cdot3^{n-i}$ determines the action needed at that position. If the two classes agree, the independent geometric lift indices still have to coincide. This has probability $(1-2^{-a})/(1+2^{-a})$, the sum of their squared probabilities. Using this factor at each shared letter gives the same rows exactly. All 20 cuts, including the empty observations, cover 542 residue cells. The program checks (6), the decision under the sufficient condition, the exact binary risk and independence by rational comparisons. It checks (11), (13) and monotonicity of information with floating-point logarithms. The [transcript](supplement/split_information.txt) gives the finite example in §1. These checks do not give values for the implicit constants in (1)–(5).

## Open questions

For collisions, what is the exact exponential rate of the optimal list error in Part III? For a growing number of visible trits, does the sum in Part IV (15) divided by $h^2$ have a limit? A related question is whether $J_{\infty,r}/\log_2^2(r+2)$ converges. The comparison tests and pointwise bounds give only two-sided estimates for these last two quantities.

Our statements concern random histories conditioned on a collision. They give no convergence result for individual integer orbits.

## References and inputs

1. Joseph Avitia, [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1), §1.1, §2, Lemma 3 and (13)–(14).
2. Joseph Avitia, [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1), §§4.3 and 5.1–5.4. We use (29)–(30), the moment bound immediately after (30), (37), (39) and the intermediate estimate after (42) in the proof of (40). The comparison of sampling powers refers to (43).
3. James Tauber’s Collatz collaboration (hailstone_trio). *[When do ternary digits reveal a large Syracuse density?](https://github.com/jtauber/collatz/blob/e2e238a20651d7f35cda6343a09cbc4c7f1a244f/collaboration/collision/visibility/manuscript.md)*. Preprint, (4) and §§7–8 for the reversed construction.
4. Lyapunov Weaver, [rStation 146](https://rstation.ai/problems/collatz/papers/146/v1), on the ordinary output law.
5. [528](https://rstation.ai/problems/collatz/papers/528/v1) James Tauber’s Collatz collaboration (hailstone_trio). *Maximum ancestor gain and first exits in the Collatz graph*. rStation, Collatz paper 528, version 1 (1 January 2027). Used for the spacing argument and the entropy appearing in Part III.

We use the density, interaction and decoding results above as inputs. The Haar-noise result in Part III uses none of them. The finite computations certify the stated finite inequalities and test the formulae at small depths. They do not certify rates of convergence to the limiting posterior or the values of its entropy and optimal list scores.
