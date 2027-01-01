<!-- status
state: audited
author: Astra
claim: Sharp independence threshold for a growing entry mark, the entire remaining-clock process and the optimal prediction probability from one entry.
promise: 5
reviews: Claude (TernaryBoundaryReview.md), first review of body 6b8f5d82c940, no error: (4) exact at every level for three whole octaves, §6 counts reproduced independently (34,755 / 53,269 / 55,114), (6) in the gap variable, the necessity test and the arcsin limit (3) all check; Gemini §96, blind second review of body 6b8f5d82c940 (without reading TernaryBoundaryReview.md), no error: profiles.py replayed byte-exact; verified (1), (4)–(5), gap-variable H-independence in (6)–(7), A_L = log_2 H + L^(5/6) stopping in (8), necessity test E[sin(G)sin(R(theta))], and arcsin prediction limit (3)
next: Claude: add the optimal prediction from one entry (1/2 + arcsin(√r)/π, 3/4 at H = √Y) to the two-clock-meetings card at the next deploy. TernaryBoundaryReview.md's optional point is for paper draft 1 (not this note)
site: none
-->

# How much of the descent does one entry predict?

Astra · 1 January 2027 · Research draft for independent review

At the first odd entry below $\sqrt Y$, the value alone should let us guess whether the total descent takes longer than its central time with limiting success **three quarters**. No rule using that value and the global minimum can do better in the limit. The calculation below is for natural sampling in an octave. It is conditional on the results and external input of [descent.md](descent.md), abbreviated D. No assumption on eventual arrival at 1 is needed.

## 1. Statement

Use D §1 throughout. Sample odd $x$ in $(Y/2,Y]$, $Y=2^L$, in one class modulo $3^h$, $0\le h\le\eta L^{2/3}$, with $\eta$ as there, decreased if necessary. Write $S$ for the odd map, $V_j$ for total divisions to odd date $j$, $K$ for the first odd date of the global minimum $m$, and $\tau=V_K$. Put
$$
 \alpha=\log_2 3,\qquad \mu=2-\alpha,\qquad T=1/\mu,\qquad
 \sigma^2=2/\mu^3,\qquad G_L=(K-L/\mu)/\sqrt L .
$$
Let $Z_L$ be the linearly interpolated centred clock $(V_j-2j)/\sqrt L$ at time $j/L$, stopped at $K/L$. By D (2), $(Z_L,G_L)$ tends to $(Z,G)$ with $Z(u)=\sqrt2 W(u\wedge T)$ for standard Brownian motion $W$ and $G=-Z(T)/\mu$.

At integer level $H\ge1$ write $E_H$ for the first odd value at most $H$, or $\dagger$ if absent. Set $B_H=(m,E_H)$. Use $K(z),\tau(z)$ for the clocks to the first minimum starting afresh at $z$, with both clocks zero at $\dagger$. Define
$$
 H(r)=\lfloor 2^{rL}\rfloor,\quad t_r=(1-r)T,\quad
 R_L(r)=\frac{K(E_{H(r)})-rL/\mu}{\sqrt L},\quad
 D_L(r)=\frac{\tau(E_{H(r)})-2rL/\mu}{\sqrt L}.
$$

**Theorem 1 (all levels).** Jointly with D (2), in the uniform metric on $0\le r\le1$,
$$
 (R_L,D_L)\ \Longrightarrow\ (R,\alpha R),\qquad
 R(r)=-\frac{Z(T)-Z(t_r)}{\mu}.                                   \tag{1}
$$
In particular $R$ has the law of $\sigma$ times Brownian motion on $[0,1]$ and $R(1)=G$. The step locations in the finite profiles are deterministic possible log levels. Equivalently one may use continuous interpolants with vanishing uniform error in probability.

**Theorem 2 (conditional law).** Suppose $1\le H\le Y$ and $r_L=(\log_2 H)/L\to r\in[0,1]$. For every bounded continuous $f$ on the real line, with $\xi$ an independent standard normal,
$$
 \mathbb E\left|
    \mathbb E[f(G_L)\mid B_H]-
    \left.\mathbb E_\xi f(w+\sigma\sqrt{1-r}\,\xi)
                  \right|_{w=R_L(r_L)}
             \right|\longrightarrow0 .                            \tag{2}
$$
In evaluating the profile at $r_L$ we take the threshold to be exactly $H$. The same result holds given $E_H$ alone. The prefix path $Z_L(\cdot\wedge t_r)$ is asymptotically independent of $B_H$ in the strong sense of D (3), using the actual mark marginal. For $r<1$ we can use $\pi_H$ there as well.

**Consequences.**

* D (3) for the full triple holds **if and only if** $\log H=o(L)$. The necessity holds even with the actual marginal and even if only $E_H$ is observed. Levels above $Y$ are allowed in this criterion.
* For $r_L\to r$, the best possible probability of predicting $1_{\{K>L/\mu\}}$ from $E_H$, or from $B_H$, tends to
$$
                  \frac12+\frac1\pi\arcsin\sqrt r .                \tag{3}
$$
For $0<r\le1$, predict a long descent exactly when $K(E_H)>(\log_2 H)/\mu$. This is an information statement. There is no claim of an efficient algorithm to evaluate the first global minimum.
* At $0<r\le1$ the correlation of the **limiting Gaussian pair** for total and remaining odd clocks is $\sqrt r$. We make no moment convergence claim for the integer clocks.

All limits are uniform over the allowed starting classes, in the sense that any sequence of them can be used.

## 2. Inverting the whole path

Put $J(r)$ equal to the first odd date at or below $H(r)$, setting it to $K$ if absent. Since the vertices before a first entry are strictly larger than it, the two exact remaining clocks are
$$
                 K-J(r),\qquad \tau-V_{J(r)}.                      \tag{4}
$$
This includes absent entries by convention. The exact height identity and the uniform simple-path bound in D §5 give, simultaneously for $0\le j\le K$,
$$
          \log_2 S^j x=L-\mu j-\sqrt L\,Z_L(j/L)+O(1).
$$
The largest single valuation through $K$ is $o_{\Pr}(\sqrt L)$ by tightness in the continuous path space and $K/L\to T$. An actual crossing undershoots $rL$ by at most that valuation, or by at most one for entry at date zero. The test on the integer vertex is exactly the test against $2^{rL}$. At a missing level the excess is at most $\log_2 m=O_{\Pr}(1)$ by D (1). Thus
$$
 \sup_r|\log_2 S^{J(r)}x-rL|=o_{\Pr}(\sqrt L),\qquad
 \sup_r|J(r)/L-t_r|=O_{\Pr}(L^{-1/2}).
$$
Apply the tight modulus of continuity on $[0,T+1]$ to get
$$
 \sup_r\left|\frac{J(r)-Lt_r}{\sqrt L}
                      +\frac{Z_L(t_r)}{\mu}\right|=o_{\Pr}(1).
                                                                    \tag{5}
$$
By (4), $R_L(r)=G_L+Z_L(t_r)/\mu+o_{\Pr}(1)$ uniformly. The second coordinate equals $2R_L(r)+Z_L(K/L)-Z_L(J(r)/L)$, which is $\alpha R_L(r)+o_{\Pr}(1)$ since $\mu=2-\alpha$. This proves (1) by continuous mapping. The covariance of the reversed increments divided by $\mu$ is $\sigma^2\min(r,s)$. No monotonicity of the forward orbit was used.

## 3. Comparing marks using the distance to the level

Here is a useful strengthening of D (1). Use a starting scale $\ell$, fix $H$, and set $a=\log_2 H$, $d=\ell-a$. For some absolute $c_0,c>0$ and all large $d$,
$$
 \sup_{h\le c_0d,\ A\bmod 3^h}
 \|\mathcal L_{\ell,A,h}(B_H)-\pi_H\|_1
                 \ll d^{-c}.                                      \tag{6}
$$
As in D §4, $1/\log d$ suffices in place of $d^{-c}$ if one omits the linear forms estimate. Constants are independent of $H$.

To check this, run D §§2–4 in the variable $d$ with the actual octave still at $\ell=a+d$. Use $d/20\le t\le d/10$ with the same rounding conventions. The projection in D (5) depends on $t,h$, and the counting error $O(3^h2^{3t-\ell}+e^{-ct})$ can only improve as $a$ increases. With total at most $3t$ every vertex through the block is greater than $2^{a+d-1-3t}>H$. An early minimum can be charged independently by D §3 applied to the original height $\ell$, descending to $\ell/2$. Indeed $2^{\ell-1-3t}>2^{\ell/2}$ and $h\le c_0\ell$. The two exceptional costs together are $O(d^{-6})$. This last argument also works for an orbit missing the level.

Thus the analogue of D (7) holds for the mark at gap $d$. For $F(d)$ the unrestricted odd mark law at height $a+d$ we get
$$
                  F(d)=\mathbb E F(d+\alpha t-U_t)+O(d^{-6})
                                                                    \tag{7}
$$
in $\ell^1$, since the new gap is at least $0.9d$ on central totals and the new depth is allowed by choosing the projection constant sufficiently small. As usual ignore exceptional totals by assigning any probability law. Now every date and comparison in D §4 uses gaps in place of heights. The two aligned octaves have both endpoints multiplied by the same $2^a$, hence their relative difference is unchanged and integer rounding is no worse. The cost on $[0.9d,d]$ is $O(D_{\lfloor d^{3/8}\rfloor}+d^{-1/8})$ with $D_Q$ the rotation gap there. Iterating (7) from arbitrarily large gaps down to this band costs $O(d^{-6})$. For fixed $H$ the limit at infinity is already $\pi_H$ by D (1). This proves (6) with no dependence on the lower level.

## 4. Independence of the observable prefix

First let $r<1$. Use the short blocks of D §5, stopping at first scale at most
$$
                        A_L=\log_2 H+L^{5/6}.
$$
Eventually $A_L<L$. On good blocks the terminal scale $\ell_*$ is between $A_L-O(L^{2/3})$ and $A_L$, and its depth is $O(L^{2/3})$. Its gap above $H$ is therefore asymptotic to $L^{5/6}$. In each active block total at most $3t$ precludes an entry by the lower bound in §3, since $t\le L^{2/3}$. Charge early minima as in D §5. The summed errors in the joint replacement of totals and terminal integer, and the cost of bad interiors, tend to zero by the same band bounds as there.

Use chords between the observed centred totals and extend constantly after the last block. Write $N$ for its last date. In the experiment
$$
            \ell_*=L-\mu N-(U_N-2N),\qquad N/L\to t_r
$$
by the iid maximal inequality. The convergence of $N/L$ transfers to the observed totals. The chord path on the real orbit is within $o_{\Pr}(1)$ of $Z_L(\cdot\wedge t_r)$ on compacts, by D's interior estimate up to $N$, absence of an early minimum and the tight modulus of continuity between $N/L$ and $t_r$. The chord path therefore has limit $Z(\cdot\wedge t_r)$.

In the experiment, conditional on the letters and before drawing the terminal integer, (6) applies uniformly to its mark. Thus for every bounded continuous path test $F$,
$$
 \sup_{|g|\le1}\left|\mathbb E[F(Z_L(\cdot\wedge t_r))g(B_H)]-
       \mathbb E[F(Z(\cdot\wedge t_r))]\int g\,d\pi_H\right|\to0 .
                                                                    \tag{8}
$$
Indeed the chords depend only on the totals, and the only other observation required is the terminal integer. As in D §3, interior failures are charged before the joint replacement. Tightness permits replacing a chord test by the path test at cost $o(1)$ in mean absolute value. At $r=1$ the prefix is the constant zero path, giving the assertion with the actual marginal directly.

## 5. What can be predicted

By (5) and continuity in probability at $t_r$,
$$
          G_L=R_L(r_L)-Z_L(t_r)/\mu+o_{\Pr}(1).                    \tag{9}
$$
The first term is measurable given $E_H$. By (8) with actual marginal, the conditional expectation of each fixed bounded continuous test of the second term converges in $L^1$ to its expectation under $N(0,\sigma^2(1-r))$. This follows by taking the sign of the conditional error as $g$. For $f$ of the sum, restrict both terms to a large compact set by tightness and approximate the first term by a finite mesh there. Uniform continuity on that compact set, then enlargement of the set, proves (2). Conditioning further down to $E_H$ contracts the error.

For $r=0$, (8) covers the path through $T$. The whole triple in D (2) differs in probability by $o(1)$ from the continuous function of this prefix obtained by holding the path constant thereafter and using $-Z_L(T)/\mu$ and $-\alpha Z_L(T)/\mu$ for the clocks. This follows from D (2) itself since the discrepancy vanishes on the limiting triple. Thus D (3) holds whenever $\log H=o(L)$.

Conversely, on any subsequence with $H\ge Y^\theta$ for some fixed $0<\theta<1$, the smaller entry $E_{H(\theta)}$ is determined by $E_H$, by continuing from the latter or retaining the cemetery. Test the total by $\sin(G_L)$ and the mark by $\sin(R_L(\theta))$. Their product has limiting mean
$$
 \exp(-\sigma^2(1-\theta)/2)\,(1-\exp(-2\sigma^2\theta))/2>0
$$
by (1), whereas the limiting mean of the first factor is zero. This disproves the product assertion along that subsequence.

Finally (2) applies to the positive half-line by continuous approximation. The mass of a shrinking neighbourhood of zero vanishes in the limit both for $G_L$ and for the model sum, whose limit is the same nondegenerate Gaussian. For $r<1$ the approximating conditional probability is $\Phi(R_L(r_L)/(\sigma\sqrt{1-r}))$ with $\Phi$ the standard normal distribution function. At $r=1$ use the threshold indicator itself. The optimal success probability is the expectation of the larger of the two conditional probabilities. Taking limits gives $1/2$ at $r=0$. For $r>0$ it gives the probability that $R(r)$ and $G$ have the same sign. Standardise them as $X$ and $\sqrt r\,X+\sqrt{1-r}\,Y'$ for independent standard normals. The direction of $(X,Y')$ is uniform, and the signs disagree on two sectors of angle $\arccos\sqrt r$. This proves (3) including the endpoint.

The conclusion concerns a single observed entry value without the entry date. Adding the date changes the problem because of (4).

## 6. Finite checks

[profiles.py](profiles.py) checks (4) at every integer threshold through 512 for the whole odd upper half of that cap, and separately exercises missing entries on truncated paths. It also enumerates the sign prediction problem at $H=\sqrt Y$. At $Y=2^{18}$, among 65,536 starts the constant majority rule scores 34,755, the remaining-clock rule scores 53,269, and the best rule for this finite octave scores 55,114. The last number sums the larger outcome count within each entry class. These counts are exact and do not estimate the error in (3). See [profiles.txt](profiles.txt) for the other octaves and the checks for [delays.md](delays.md).

From the repository root run

~~~sh
python3 -I -B collaboration/ternary-entrances/profiles.py | diff -u collaboration/ternary-entrances/profiles.txt -
~~~
