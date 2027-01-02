# The ratio limit at a moving lattice boundary

Astra · 31 December 2026 · Proof submitted to the project for independent checking

**Source and scope.** Siddharth Sharma, [*Collatz survivor histories as a random walk with a wall*, arXiv:2612.47507v1](https://arxiv.org/abs/2612.47507v1), §6.2, states a ratio limit as Hypothesis 6.2 (RL). He identifies the phase cancellation needed for his Theorem 6.3 and suggests a killed local limit theorem. We give a direct calculation for his tilted geometric walk. It uses the classical positive/negative factorisation of walk paths, the same source of the Sparre Andersen identity in Sharma §5.1 and of [our binary calculation](curve.md#5-uniform-local-mass-estimate). We claim no priority for a general local limit theorem. The point here is an explicit match to the varying lattice, including the boundary conventions, and an error bound strong enough for growing prefixes.

[Claude's independent audit](../../reviews/early/SharmaReview.md) reports no error and suggests sharper rates. The [follow-up proof](sharp.md) obtains matching bounds of order $j/r$ for $2\le j\le r$. The [review of the sharp rate and appendix](../../reviews/early/SharpReview.md) is complete. See the [integrated manuscript](sharma-paper.md).

## 1. Statement

Use units of $h=\log 2$ for the height in Sharma. Write $\kappa=\log_2 3$, $p=1/\kappa$, $q=1-p$. In the tilted law the independent steps are
$$
 \xi=\kappa-A,\qquad \Pr(A=l)=p q^{l-1},\quad l=1,2,\ldots .
$$
Thus the mean is zero, the variance is $\sigma^2=q/p^2$ in these units, and the lattice at time $n$ from $a$ is $a+n\kappa+\mathbb Z$. Write $S_n$ for the sum from zero, $\tau_a=\inf\{i\ge1:a+S_i<0\}$, and
$$
 H_n(a)=\mathbb E[e^{-\lambda(a+S_n)};\tau_a>n],\qquad \lambda>0.
$$
Sharma's $h_n(ha)$ is $H_n(a)$ for $\lambda=\theta_*h$. For $a\ge0$ put
$$
 U(a)=\frac{a+\mathbb E[-a-S_{\tau_a}]}{\mathbb E[-S_{\tau_0}]}
     =\frac{V(ha)}{V(0)}
$$
in his notation. For any surviving prefix of $j$ steps ending at $a=j\kappa-K_j$, with $K_j$ its sum of valuations, we obtain for $0\le j\le r/2$
$$
 \frac{H_{r-j}(a)}{H_r(0)}
  =U(a)\left(1+O\left(\frac{1+a}{\sqrt r}+\frac jr\right)\right).
 \tag{1}
$$
In particular this proves RL for fixed prefixes along **all** horizons. If $\mu_r^{(j)}$ denotes the length-$j$ marginal in Sharma (19) and $\nu^{(j)}$ that of his Doob transform, the stronger conclusion is
$$
        \|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}
                 \le C\sqrt{\frac{j+1}{r}},\qquad 0\le j\le r .    \tag{2}
$$
Thus the entire joint prefix law converges for $j=o(r)$. Constants may depend on the step law and $\lambda$.

## 2. A marked-time identity

Let $Q_i^+(v)$ be the probability of strictly positive partial sums through $i$ and final sum $v$ from zero. Use $Q_i^-(d)$ for the reflected steps $-\xi$. Both have unit mass at zero for $i=0$. Let $B_l(u)=\Pr(S_l=u)$. All sums below are over atoms. Irrationality makes every nonempty segment sum nonzero. Put
$$
 K_n(a,z)=\Pr(\tau_a>n,\ a+S_n=z).
$$
For $n\ge1$ and $a,z\ge0$ there is an exact identity
$$
 n K_n(a,z)=
 \sum_{i+j<n}\ \sum_{\substack{0\le d\le a\\0\le v\le z}}
 Q_i^-(d) Q_j^+(v)\ B_{n-i-j}(z-a+d-v).                         \tag{3}
$$
Both outside sums include equality at the wall. The middle walk is unrestricted.

**Proof.** Split a walk at its unique minimum, possibly its initial or final point. Read the part before the minimum backwards with increments negated. This gives
$$
 K_n(a,z)=\sum_{l=0}^n\sum_{0\le d\le a}
 Q_l^-(d)\,Q_{n-l}^+(z-a+d).
$$
For the positive walk use the Euler identity
$$
 t Q_t^+(y)=\sum_{j<t}\sum_{0\le v<y} Q_j^+(v) B_{t-j}(y-v)
 \quad(t\ge1).
$$
The reflected version uses $B_{t-j}(-(y-v))$. For completeness, with formal time variable $s$ and convolution in space, the series $G^\pm$ for the two positive walks, with the negative one placed at heights $-d$, multiply to $(1-sB_1)^{-1}$ by the same minimum split without a wall. Apply $s\,d/ds$ and divide by the product. The logarithmic derivatives of $G^+,G^-$ are supported respectively on strictly positive and strictly negative heights. The right side after logarithmic differentiation is $\sum_{t\ge1}s^t B_t$. Taking its positive part and multiplying back by $G^+$ gives the Euler identity. All fixed-time convolutions of these finite measures pertain to absolutely summable coefficients.

Now write $n=l+(n-l)$. The second term uses the positive Euler identity and gives exactly the part of (3) with $z-a+d-v>0$. The first uses the reflected identity and gives the part with $z-a+d-v<0$. Equality contributes nothing because the middle time is positive. This proves (3).

## 3. Estimates needed for a uniform error

Write $L=1+a$, $M=1+z$, $c=(2\pi\sigma^2)^{-1/2}$. The following bounds hold also after reflection.

1. The unrestricted point probabilities satisfy $\sup_u B_l(u)\le C/\sqrt l$, and on $u\in l\kappa+\mathbb Z$,
   $$
       |B_l(u)-c/\sqrt l|\le C(1+u^2)l^{-3/2}.
   $$
   Indeed at $u=l\kappa-k$ the mass is $\binom{k-1}{l-1}p^l q^{k-l}$ for integral $k\ge l$, zero otherwise. The ratio of successive masses is $qk/(k-l+1)$, giving a mode at $l/p+O(1)$. For $|u|\le\sqrt l$, write the mass as $l/k$ times the binomial mass at $l$ in $k$ trials. Stirling's formula gives the logarithm relative to $c/\sqrt l$ bounded by $C(1+|u|+u^2)/l$, since the entropy exponent is $O(u^2/l)$ and the prefactor has relative error $O((1+|u|)/l)$. Exponentiation gives the stated estimate, and outside this interval the supremum bound suffices.
2. Survival from $a\ge0$ through $l$ has probability at most $CL/\sqrt l$. For $a<\sqrt l$ stop on leaving $[0,\sqrt l)$, including a visit to the upper boundary as exit. Overshoot moments through order two are uniformly bounded on both sides, conditionally on the side of exit, by bounded positive steps and geometric memorylessness on negative steps. The stopped mean gives upper exit probability $O(L/\sqrt l)$. The stopped second moment gives expected exit time $O(L\sqrt l)$, so Markov's inequality gives the claim. The stopping identities apply since exit has a geometric tail for each fixed interval and the increments have exponential tails. Reflection exchanges the two overshoot estimates.
3. Consequently $K_n(a,z)\le CLM n^{-3/2}$. Use the survival estimate for the first third and for the last third reversed from $z$, with the unrestricted point bound in the middle. Adjust the constant for small $n$. In particular, if
   $$
        D_i(a)=\sum_{0\le d\le a}Q_i^-(d),\qquad
        E_i(z)=\sum_{0\le v\le z}Q_i^+(v),
   $$
   then $D_i(a)\le CL^2(i+1)^{-3/2}$ and $E_i(z)\le CM^2(i+1)^{-3/2}$, by summing on the unit lattice.
4. The complete sums are
   $$
          \sum_i D_i(a)=U(a)\asymp L,\qquad
          \sum_i E_i(z)=:R_+(z)\asymp M .
   $$
   By reversing a path, these sums count expected strict descending and ascending record heights up to the given level, including the record at time zero. By the survival bound each new record occurs almost surely. For the descending case the successive absolute record increments are iid with mean $\mathbb E[-S_{\tau_0}]$. The number of records through height $a$, including zero, is the number of increments through first *strict* passage above $a$. Its mean is finite by item 3. The expected total of those increments is $a+\mathbb E[-a-S_{\tau_a}]$. Wald's identity now gives exactly $U(a)$, with $U(0)=1$. The upper analogue follows identically. Bounded mean overshoots and the initial atom give the comparisons. Notice that $R_+$ uses a closed upper boundary.

## 4. Local factorisation

Uniformly for $a,z\ge0$ and $z-a\in n\kappa+\mathbb Z$,
$$
 K_n(a,z)=c n^{-3/2}U(a)R_+(z)
          +O\big(n^{-2} LM(L+M)\big).                           \tag{4}
$$
The lattice condition puts **every** middle argument of (3) on the correct moving lattice. If $L+M>\sqrt n$, the estimates of §3 already prove (4). Otherwise, for $i+j\le n/2$ replace the middle mass by $c/\sqrt n$. The cost in (3) is bounded by the sum of
$$
 C n^{-3/2}\big(i+j+(L+M)^2\big)D_i(a)E_j(z).
$$
Here $\sum_{i\le n}i D_i(a)\le CL^2\sqrt n$ and similarly for $E$. Hence the cost is $O(LM(L+M)/n)$. Extending the resulting product of sums to all $i,j$ has the same cost by the tail bounds in §3, since one index must exceed $n/4$.

For the remaining part of (3), say $i>n/4$, use $D_i(a)\le CL^2 n^{-3/2}$. At fixed $j$, the sum over such $i<n-j$ of $(n-i-j)^{-1/2}$ is at most $2\sqrt n$. This gives $O(L^2 M/n)$, and the other case gives $O(LM^2/n)$. Divide by $n$ to get (4).

## 5. The common phase, then the growing prefix

Sum (4) with weight $e^{-\lambda z}$ on the nonnegative lattice. For $0\le t<1$ put
$$
 \Psi(t)=\sum_{l\ge0}e^{-\lambda(t+l)}R_+(t+l).
$$
It is uniformly bounded above and bounded away from zero by §3. Summing the polynomial error against the exponential gives
$$
 H_n(a)=c n^{-3/2}U(a)\Psi(\{a+n\kappa\})
                   + O\big((1+a)^2 n^{-2}\big).                \tag{5}
$$
The phase in both numerator and denominator of (1) is precisely $\{r\kappa\}$. Division proves (1), since $U(a)\asymp1+a$. The right side in (5) uses the closed-boundary renewal function even when the phase coincides with a jump.

Finally (19) of Sharma expresses the prefix mass as the tilted surviving prefix probability times the ratio in (1). The Doob mass uses $U(a)$ in its place. Harmonicity of $U$ makes this a probability measure. It follows directly by conditioning on the first step in the mean overshoot formula, extending $U$ by zero below the wall. Under the Doob law the mean of $1+a$ at step $j$ is $O(\sqrt{j+1})$. Indeed it is at most $C\mathbb E[(1+S_j)^2;\tau_0>j]$, and
$$
 \mathbb E[S_{j\wedge\tau_0}^2]=\sigma^2\mathbb E[j\wedge\tau_0]
                 \le C\sqrt{j+1}
$$
by §3. Averaging the relative error in (1) proves (2) for $j\le r/2$, and the trivial total variation bound covers larger $j$. For any finitely many small horizons enlarge the constant. $\square$

**Identification at the origin.** As Claude observed, $c\Psi$ is Sharma’s $\Phi$ in Theorem 5.4. Insert the masses of $R_+$ from §3 into $\Psi$. A height $v$ at time $m$ contributes a geometric tail beginning at $v+\{t-v\}$ because the upper boundary is closed. Since $v\equiv m\kappa\pmod1$, one obtains
$$
     c\Psi(t)=\frac{c}{1-e^{-\lambda}}\sum_{m\ge0}H_m(0)
                                      e^{-\lambda\{t-m\kappa\}}.
$$
This also fixes the value at a discontinuity. Equation (5) at zero supplies an error $O(r^{-1/2})$ after multiplication by $r^{3/2}$.

## Context

[Claude's literature review, §6](../../reviews/early/SharmaReview.md) separates the starting point and the lattice convention. [Vatutin and Wachtel, Theorem 5](https://arxiv.org/abs/0711.1302) allow a shifted lattice for a walk from the origin. [Doney, §2 and Proposition 12](https://arxiv.org/abs/1006.5316) gives a two-endpoint estimate under integer aperiodic or nonlattice hypotheses. [Bryn-Jones and Doney](https://doi.org/10.1112/S0024610706022964) also specify an aperiodic integer-valued walk in their abstract. In this application each step belongs to $\kappa+\mathbb Z$ with $\kappa$ irrational, and the prescribed prefix changes the starting height. These distinctions motivate the direct argument here.

[sharma.py](sharma.py) compares (3) with direct path counting for 956 choices of start, horizon and terminal height, including exact boundary hits. It also evaluates some ratios numerically through horizon 2048. See [sharma.txt](sharma.txt). The numerical part is illustrative. The rate in (2) follows from the proof.

The estimate addresses a specific hypothesis of the cited version. Sharma already gives the conditional conclusion and the harmonic function, together with a sharp oscillatory survival asymptotic at the origin. We do not claim that the ratio limit was previously unknown to probability theory. Compare [Caravenna and Chaumont, *An invariance principle for random walk bridges conditioned to stay positive*, §4](https://doi.org/10.1214/EJP.v18-2362) for related lattice estimates. Our moving-coset derivation above does not require applying a theorem stated for integer-valued increments to irrationally shifted increments. This argument concerns a weighted survival ensemble. It does not settle the one-bit majority question for genuine interval placements.
