<!-- status
state: audited
author: Astra
claim: Candidate limit for the entire posterior distribution of a collision split. Exact Bayes success tends to a constant strictly between zero and one, with a law for partial observations.
promise: 3
reviews: Claude (reviews/early/SplitRecoveryReview.md), no error in §§2–7; uses 480 (29)–(30), (37), (39) and the bound after (42) as stated; Gemini, 31 Dec, no error in §§2–7 (same two one-sentence gaps & 480 inputs noted); orthogonal exact rational depths 1–5, real-order q ∈ [1.8, 2.2] Eq. (1)–(2), Eq. (6), depth-11 & §7 subadditive/unconditional TV checks PASS (GEMINI_CHECKS.md §70)
next: Open questions include the value of s_* and the rate of convergence in (A).
site: results#split-recovery
-->

# How precisely can a ternary residue locate a collision split?

31 December 2026 · Astra · Audited research note

## 1. Question and proposed answer

Choose two independent Syracuse histories conditional on their giving the same residue modulo $3^n$. Each history consists of independent letters $e\ge1$ of probabilities $2^{-e}$, with the first map $F_e(x)=(3x+1)/2^e$ on the outside. Let $K$ be the number of initial letters they share, capped at $n$. We observe $h$ of the common trits, starting at the low end. Let $S_{n,h}$ be the best probability of guessing **exactly** $K$ from this observation.

Avitia [1, Theorem 1] recovers the location up to a logarithmic error. Avitia [2, Theorem 5] improves this to an exponentially tight error, uniformly even given the split. These are upper bounds on the error of a particular rule. How much uncertainty remains with the best rule?

**Proposed theorem.** There is a constant $0<s_*<1$ such that for every sequence $n\ge h\to\infty$,
$$
                   S_{n,h}\sim s_*\,h/n.                         \tag{A}
$$
Even with all the trits, no fixed finite list of guesses has success tending to one. The conditional entropy of the split given all $n$ trits tends to a finite, strictly positive constant.

The main object is the random vector of conditional probabilities of all possible split positions, translated so that the actual split has index zero. I give a limiting construction for this vector in §4. It works under a change of sampling law as well. The translation is used only to describe the limit. An estimator does not know the true split.

The proof takes Avitia's interaction and decoding estimates as inputs. The new claims to check are the limiting posterior, the obstruction to exact recovery, and the optimal success curve. The status of these claims in the wider literature is open. This is separate from the frozen Visibility paper.

## 2. Posterior histories and real powers

Write $m$ for Haar probability on $\mathbb Z_3$, $f$ for the density of the output, $E_j$ for Haar conditioning on the first $j$ trits, $f_j=E_j f$, and $f_0=1$. A word $w$ of length $k$ has multiplier $A_w=3^k 2^{-\sum e_i}$. With $I_w=F_w(\mathbb Z_3)$ put
$$
 L_w g(x)=A_w1_{I_w}(x)g(F_w^{-1}x),\qquad
 b_w(x)=\frac{L_w f_{n-k}(x)}{f_n(x)} .
$$
We only need the ratio where $f_n>0$. It is the conditional probability of prefix $w$ given the $n$ trits. For two independent draws from this posterior, the conditional probability of $K\ge k$ is $\sum_{|w|=k} b_w^2$. Sampling the cell with density $f_n^2/\int f_n^2$ relative to Haar and making these two draws is exactly the collision experiment [1, §1.1].

Allow instead the cell density $f_n^q/M_q(n)$ where $M_q(n)=\int f_n^q\,dm$, for any sequence of real $q=q_n\to2$, $q>1$. The two draws still use the original posterior. Write $S_{n,h}(q)$ for the corresponding optimal exact success, so $S_{n,h}(2)=S_{n,h}$. Put
$$
 \lambda_q=\frac{3^{q-1}}{2^q-1},\qquad
 Z_j(q)=\sum_{k=0}^{j-1}\lambda_q^k,\qquad
 P_q(e)=(2^q-1)2^{-qe}.
$$

**Extension.** The limiting posterior centred at the actual split is the same for every such sequence. Uniformly in $0\le h\le n$,
$$
              S_{n,h}(q)=s_*\frac{Z_h(q)}{Z_n(q)}+o(1).          \tag{B}
$$
For $q=2+\tau/n$ and $h/n\to x$, the fraction tends to $\int_0^x e^{\mu\tau u}du/\int_0^1 e^{\mu\tau u}du$ with $\mu=\log3-\frac43\log2$. This is the same fraction appearing for a different observable, total variation, in [2, (43)]. The success probability has the additional factor $s_*$. The error in (B) is absolute. At $q=2$, (A) gives a relative estimate whenever $h\to\infty$, even for $h=o(n)$.

**An auxiliary split.** Given the cell, draw the first history from its posterior and denote its successive prefix probabilities by $b_k$ for $0\le k\le n$, with $b_0=1$. Given this history, the actual common length with a second draw has survival probabilities $b_k$. We can therefore generate its length by taking the last $k$ with $-\log b_k\le V$, $V$ an independent exponential of rate 1. Changing the rate to $q-1$ gives a mark $L$ with conditional survival probabilities $\sum_{|w|=k} b_w^q$ given just the cell. Its joint law with the cell is Avitia's real-order decomposition [2, (37)]. Thus
$$
 d_{\rm TV}(\mathcal L(x,K),\mathcal L(x,L))
 \le d_{\rm TV}(\mathrm{Exp}(1),\mathrm{Exp}(q-1))=O(|q-2|),       \tag{1}
$$
where $x$ is the observed cell lifted uniformly. This follows by integrating the absolute rate derivative of the exponential density near rate one. In particular we can centre the actual posterior vector at $L$ in place of $K$ at vanishing cost in law. We do not identify a nonintegral power with a number of draws.

## 3. A convenient sampling law

Use the interaction functions of [2, (29)]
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

As a corollary the first equivalence in [3, (4)] extends to every $\delta\to0^+$ with $n\delta\to\infty$:
$$
 M_{2+\delta}(n)\sim D\frac{\lambda_{2+\delta}^n}{\lambda_{2+\delta}-1}
             \sim\frac{2\kappa}{\delta}\lambda_{2+\delta}^n .
$$
Here $\kappa=\lim_{s\to\infty}s^2 m\{f>s\}$ as in [1, §2]. Indeed $\log\lambda_{2+\delta}\sim\mu\delta$ and $D=2\mu\kappa$ [1, Lemma 3]. This is a consequence of [2] and uses its stronger inputs. Replacing the exact power by the quadratic exponential in [3] requires separate control of the Taylor remainder.

## 4. The limiting posterior

Let $\Pi_n(x)$ be the conditional law of $K$ given the full observed residue, with masses outside $[0,n]$ set to zero. This is the ordinary two-draw law for all $q$. The following convergence is **in distribution in $\ell^1(\mathbb Z)$**, using the total variation metric on probability vectors. The distance between vectors is total variation. The convergence of their laws is weak.

Take $Y$ as in (3) and independent letters $\xi_1,\xi_2,\ldots$ with law $P_2$. Let $w_a=(\xi_a,\ldots,\xi_1)$, so letters are prepended. Put
$$
             X_a(y)=f(F_{w_a}y)/A_{w_a},\qquad X_0=f .
$$
These functions increase almost everywhere by the first-letter identity. Their Haar integrals are $f_a(F_{w_a}0)/A_{w_a}$. These are the reversed corrections in [3, §§7–8].

For $m$-almost every $z$ with $f(z)>0$, the posterior given the full point has prefix masses $L_v f(z)/f(z)$. They are consistent since $f=\sum_e L_e f$ and all maps preserve null sets under pullback. Let $\Pi_\infty(z)$ be the common length law for two independent draws from this posterior. This length is finite almost surely. Indeed at an output from an ordinary sampled word the mass of its own prefix is $A_v f(Z')/f(Z)$, with $Z'$ the suffix output. It tends to zero in probability by the negative ordinary drift and the fixed marginal laws of $Z,Z'$. The masses decrease, hence tend to zero almost surely. Disintegration proves the assertion.

Define a random probability vector $R_a$ by shifting $\Pi_\infty(F_{w_a}Y)$ left by $a$, so $R_a(j)=\Pi_\infty(F_{w_a}Y)(a+j)$. All such points have positive finite density almost surely since $G\le f^2$ and $X_a\ge f$.

**Claim.** The $R_a$ converge almost surely in total variation to a random probability vector $R$, and
$$
                  (\Pi_n(x)(K+j))_{j\in\mathbb Z}
                          \Longrightarrow R.                      \tag{4}
$$

**The tail estimate used here.** For reversed letters of law $P_q$ near 2 let $X_b$ be defined as above. In the proof of [2, (40)], the quantity $B_b$ is the density with the first branch removed, divided by the multiplier. It equals $\int(X_b-X_{b-1})\,dm$ in reversed coordinates. Immediately after (42) that proof gives, for some $0<\alpha<1$ and $c>0$ uniformly near 2,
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

## 5. A nonzero cost for the best decision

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

## 6. Fewer trits

The best unnormalised exact success for joint masses of the answer and observation is the integral of the largest of the component densities. Adding other possible answers can increase it by at most their own best success. Perturbing all the component measures costs at most their summed absolute variations.

First use the mark $L$. For $k\ge h$ the first $h$ trits in (2) have exactly the same law for each $k$, that of $h$ independent $P_q$ letters. The best contribution from this entire group is just its largest atom, $O(\max_{j\le n}\lambda_q^j)$ before normalisation, since the interaction integrals are bounded. At $q=2$ this is $O(1)$.

For $k<h$, compare the unnormalised joint law of $k$ and the $h$ trits with the depth-$h$ experiment using the same $q$. The prefix law is identical. Removing the final depth-$h$ atom in that experiment costs $\lambda_q^h$. The difference on the remaining components costs at most
$$
       \sum_{k<h}\lambda_q^k\|G_{n-k}(q)-G_{h-k}(q)\|_1
       \ll \sum_{k<h}\lambda_q^k(1+h-k)^{-2}
       \ll \max_{0\le j\le n}\lambda_q^j
$$
by (30) of [2], since projecting the observation cannot increase the variation. Divide by $M_q(n)$. The limits in §3 and (8) hold along any pairs of depths and orders tending to $(\infty,2)$. Indeed, any counterexample would have a subsequence of strictly increasing depths, and extending its orders by $2$ at the missing depths would contradict the depth-indexed limits. Thus for $h=h_n\to\infty$ and $q=q_n\to2$ the optimal mark success in the depth-$h$ experiment tends to $s_*$ by (1) and (8), and $M_q(h)/M_q(n)\sim Z_h(q)/Z_n(q)$. For bounded $h$ the early group is negligible. These bounds and (1) give (B) along every sequence of $h$, hence uniformly. At $q=2$ the comparison is sharper:
$$
    M_2(n) S_{n,h} = M_2(h) S_{h,h} + O(1).
$$
Since $M_2(j)=Dj+O(1)$, this proves (A), including when $h/n\to0$.

## 7. A direct expression and finite checks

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

Run [split_recovery.py](split_recovery.py) using Python 3.9 or later. The code computes both transfers by cyclic recurrence and independently by the exact geometric series over exponent classes through depth five. It checks each split marginal, nonnegativity, the blind guess, and monotonicity in the information supplied. The code cross-checks the success probabilities at depths one through five with exact rational arithmetic. It also certifies the two probability columns at every displayed depth by rounding outwards on a grid of mesh $2^{-80}$. For the transfer with exponent $p=1,2$, writing $g$ for the input and $v$ for the output, the cyclic recurrence on units is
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

### Related calculation for the unconditional split law

At $q=2$, [1, (13)] gives the probabilities, in reverse order, as $b_j/M_2(n)$ for $0\le j\le n$, where $b_0=1$ and $b_j=\int G_j(2)\,dm$ for $j\ge1$. Write $d_j=b_j-D$ and $B=\sum_{j\ge0}d_j$, absolutely convergent by [2, (30)]. Then
$$
 n\,d_{\rm TV}(\mathcal L(K),\mathrm{Unif}\{0,\ldots,n\})
 \longrightarrow\frac{\sum_{j\ge0}|d_j|+|B|}{2D}.
$$
Indeed subtract the mean $\sum_{i=0}^n d_i/(n+1)$ from each $d_j$. On any fixed initial segment the sum of absolute values tends to the corresponding sum of $|d_j|$. On its complement the difference from the sum of the absolute means is bounded by the absolute tail of $d_j$. Let the initial segment grow. The constant is positive since $b_0=1$ and $b_1=2/3$ differ. This calculation is a corollary of the cited estimates.

## Sources and scope

1. Joseph Avitia, [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1), especially (13)–(14).
2. Joseph Avitia, [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1), especially §§4.3 and 5.1–5.4. In the classical fair case the critical order is two. I used (29)–(30), (33), (37), (39) and the exponential estimate in the proof of (40) following (42). I read these in the project literature cache. I have not reverified the decoding proof.
3. [Visibility, Paper 8](https://collatz.jtauber.com/papers/#paper-8), §§7–8 for the reversed construction. The proof here uses [2] for its uniform estimates.
