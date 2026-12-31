## Appendix A. Uniform estimates for the binary walks

Here are the estimates used in the proof, with their dependence on the starting heights. Put $\beta=\kappa-1$, $p=1/\kappa$, $q=1-p$. A step $\xi$ is $\beta,-1$ with probabilities $p,q$, or the negative of that variable for the reversed walk. We use both directions. The mean is zero, the variance is $\beta$, and all jumps have magnitude at most one. Write $b_+$ and $b_-$ for the magnitudes of its positive and negative jumps. Thus $b_++b_-=\kappa$. Constants may depend on $\beta$. A transition with prescribed endpoints is understood to be zero off its time lattice.

### A.1. One walk

For $t\ge1$ the unrestricted mass at any point is at most $C/\sqrt t$. On the time lattice, at displacement at most $D\sqrt t$ in absolute value, it is at least $c_D/\sqrt t$ for all sufficiently large $t$. Indeed the number of positive jumps is binomial with fixed parameter $\pi=b_-/\kappa$. At count $a$ the displacement is $\kappa(a-\pi t)$. The ratio of consecutive masses is $(t-a)\pi/((a+1)(1-\pi))$, locating the mode within one of $\pi t$. Stirling's formula there gives the upper estimate. In the stated window $a/t$ stays in a compact subinterval of $(0,1)$, the prefactor is comparable to $1/\sqrt t$ and the relative entropy exponent is $O_D(1)$ by Taylor expansion at $\pi$. This proves the lower estimate.

Start at $u\ge0$ and kill below zero. The survival probability through $t$ is at most $C(1+u)/\sqrt t$. It suffices to treat $u<l=\sqrt t$. Stop at the first exit $\tau$ from $[0,l)$. A sufficiently long run of negative steps guarantees exit, so $\tau$ has a geometric tail for fixed $l$. The stopped height lies in $[-1,l+1]$. Stopping the first and second moment martingales, first at $\tau\wedge m$ and then letting $m$ increase, gives
$$
 \Pr(X_\tau\ge l)\le (u+1)/(l+1),\qquad
 \beta\mathbb E\tau=\mathbb E X_\tau^2-u^2\le 1+(l+1)(u+1).
$$
A survivor either exited upwards or has $\tau>t$. Markov's inequality proves the claim. Using the first third for survival from $u$, the last third in reverse for survival from $z$, and the unrestricted middle transition to join the two, gives
$$
 K_t(u,z)\le C(1+u)(1+z)(1+t)^{-3/2}.                         \tag{A1}
$$
In this argument the reversed increments have the reflected law, with the original probabilities attached to the reversed paths. Dropping survival from $u$ gives $K_t(u,z)\le C(1+z)/(1+t)$ uniformly in $u$. Small $t$, including zero, are covered by increasing $C$.

For a walk from zero let $A_s(v)=K_s(0,v)$. The shifted height $1+X$ is nonnegative at killing, so its surviving expectation is at most one. The unrestricted drift of $(1+X)^3$ is $3\beta(1+X)+\mathbb E\xi^3$ and the shifted cube is also nonnegative at exit. Iterating gives
$$
 \sum_v A_s(v)(1+v)\le1,\qquad
 \sum_v A_s(v)(1+v)^3\le 1+(3\beta+1)s.                      \tag{A2}
$$

### A.2. Positive rotations and bridges

Fix a list of $t$ steps with total $b>0$. At least $b/b_+$ of its $t$ cyclic cuts give strictly positive partial sums, counting cuts with multiplicity. Extend the partial sums periodically with drift $b$ and mark the indices strictly below every later value. A minimum on each future half-line exists and is unique since the drift is positive and irrationality precludes a nonempty zero sum. The next mark after a mark is the minimum over the subsequent half-line. The successive marked heights therefore rise by at most $b_+$. The marks repeat with period $t$ and their heights increase by $b$ per period. This proves the count.

Conditional on its endpoint an unrestricted bridge is a uniform random permutation of the step list. Its law is invariant under these cuts. Thus from zero, at an attainable $b>0$ with $b\le D\sqrt t$, the positive endpoint mass is at least $c_D b\,t^{-3/2}$ for large $t$. In particular the $A_s$ mass of each window $[a\sqrt s,b'\sqrt s]$ with $0<a<b'<\infty$ is at least $c_{a,b'}/\sqrt s$, since its lattice has spacing $\kappa$ and contains at least $c\sqrt s$ points for large $s$.

We also need a simultaneous deviation bound. Subtract the list mean from each step and call the partial sums $Z_i$. For $i<t$, $Z_i/(t-i)$ is a martingale because the next centred step has conditional mean $-Z_i/(t-i)$. For $m=\lfloor t/2\rfloor$,
$$
 \mathbb E Z_m^2=\frac{m(t-m)}{t-1}\,\frac1t\sum_{i=1}^t(\xi_i-b/t)^2
 \le C t \qquad(t\ge2).
$$
Indeed distinct draws have covariance equal to minus the list variance divided by $t-1$. The squared maximal inequality up to $m$ bounds $\Pr(\max_{i\le m}|Z_i|>a\sqrt t)$ by $C'/a^2$. Apply the same bound to the reversed list for the remaining indices, using $Z_t=0$. Thus at least half the bridges stay within $C_0\sqrt t$ of their straight line for an absolute $C_0$. Every cyclic rotation of such a bridge stays within $2C_0\sqrt t$, by subtraction of two centred partial sums. Rotating at a uniformly random cut now gives
$$
 \Pr\big(\text{strictly positive and }\max_i|Z_i|\le2C_0\sqrt t
                 \mid X_t-X_0=b\big)\ \ge\ b/(2b_+t),          \tag{A3}
$$
where positivity refers to the partial sums of the increments from zero.

### A.3. Two ordered walks

Take independent copies from $0<u<v$ with gap a positive multiple of $\kappa$. Write $S_t$ for $0<X_i<Y_i$ through time $t$. In the application positive times lie in the cosets $\kappa\mathbb Z-s$ with integer $s>0$, so no height is zero. For general starts in this paragraph kill at zero as well. Put
$$
 W=(1+u)(1+v)(v-u)(2+u+v),\qquad a_i=1+X_i,\quad c_i=1+Y_i .
$$
We prove, uniformly in the initial pair and in either direction,
$$
 \mathbb E[c_t;S_t]\le C W(1+t)^{-3/2},\qquad
 \Pr(S_t)\le C W(1+t)^{-2}.                                  \tag{A4}
$$
For each fixed $d,D>0$, if $u,v-u\ge d$ and $v\le D\sqrt t$, there exist $\delta,C',c>0$ depending only on $d,D,\beta$ such that for sufficiently large $t$,
$$
 \Pr(S_t,\ X_t\ge\delta\sqrt t,\ Y_t-X_t\ge\delta\sqrt t,\
                          Y_t\le C'\sqrt t)\ge c W t^{-2}.     \tag{A5}
$$

Write $\mu_j=\mathbb E\xi^j$, $\rho=\mu_3/\beta=b_+-b_-$. Define
$$
 H(a,c)=ac(c^2-a^2),\qquad P(a,c)=ac(c-a)(a+c-\rho).
$$
The drifts of $H$ and $ac(c-a)$ are $\mu_3(a-c)$ and $\beta(a-c)$ respectively by independence and centring. Thus $P$ is harmonic. The gap cannot become negative at the first exit since it moves by at most $\kappa$. The shifted polynomial $P(a,c)$ is nonnegative at exit. Indeed a collision gives zero and otherwise $a\ge0$, $c-a\ge\kappa>|\rho|$. On survival it is comparable to $H(a,c)$ since $a+c\ge2$. Stopping at exit or $t$ gives
$$
                     \mathbb E[H(a_t,c_t);S_t]\le C W.          \tag{A6}
$$
For unshifted $P(X,Y)$ the exit sign is reversed. At an exit without collision, $-b_-\le X\le0$, $Y-X\ge\kappa$, whence $Y>0$ and $X+Y\ge\kappa-2b_-=\rho$. Thus $P(X,Y)\le0$ there. Inside, $P(X,Y)\le H(1+X,1+Y)$ and, if $u,v-u\ge d$, then $P(u,v)\ge c_d W$. For the last comparison use $u/(1+u),v/(1+v)\ge d/(1+d)$ and $u+v\ge\kappa>|\rho|$. Consequently
$$
                    \mathbb E[H(a_t,c_t);S_t]\ge c_d W.         \tag{A7}
$$

For the first part of (A4) set $V_t=\mathbb E[c_t;S_t]$. When $X_t$ and $Y_t-X_t$ are both at least $\epsilon\sqrt t$, one has $H(a_t,c_t)/c_t\ge\epsilon^3 t^{3/2}$. For the complement on survival, condition at $r=\lfloor t/2\rfloor$ and on the subsequent upper path. The lower endpoint must belong to two possible intervals of length $\epsilon\sqrt t$, one near zero and one just below $Y_t$. After dropping all further lower restrictions, the point bound and lattice spacing give probability at most $C_1(\epsilon+t^{-1/2})$. The expected surviving upper shifted height given the position at $r$ is at most $c_r$, as in (A2). Hence for $t\ge1$,
$$
 V_t\le C\epsilon^{-3}W t^{-3/2}+C_1(\epsilon+t^{-1/2})V_r .
$$
Fix $\epsilon$ small, then $t_0$ large, so the coefficient for $t\ge t_0$ is at most $1/8$. Multiply by $(1+t)^{3/2}/W$. Since $(1+t)/(1+r)\le2$ the new recursive coefficient is at most $2^{3/2}/8<1$. For $t<t_0$, $V_t\le1+v\le C W$. Induction gives the first assertion.

For $U_t=\Pr(S_t)$ use this first estimate on $c_t\ge\epsilon\sqrt t$, dividing by $\epsilon\sqrt t$. Otherwise the upper endpoint is in an interval of length at most $\epsilon\sqrt t$ and the same unrestricted bound after $r$ gives
$$
 U_t\le C\epsilon^{-1}W t^{-2}+C_2(\epsilon+t^{-1/2})U_r .
$$
Choose $\epsilon,t_0$ anew so the coefficient is at most $1/8$. After scaling by $(1+t)^2/W$ it is at most $1/2$. The initial range uses $U_t\le1\le C W$. This finishes (A4).

Finally let $J(a,c)=H(a,c)(a^2+c^2)=ac^5-a^5c$. Its drift is
$$
          10\beta H(a,c)+10\mu_3 ac(c-a)+\mu_5(a-c).
$$
On survival its absolute value is at most $C H(a,c)$ by $a,c\ge1$. At exit $J$ is nonnegative. By (A6), under the initial restrictions in (A5),
$$
 \mathbb E[J(a_t,c_t);S_t]\le J(a_0,c_0)+C t W\le C_D t W .
$$
The part of (A7) with $c_t>M\sqrt t$ thus contributes at most $C_D W/M^2$. Choose $M$ so this is below $c_dW/4$. For $c_t\le M\sqrt t$, if $X_t$ or $Y_t-X_t$ is below $\delta\sqrt t$, then $H(a_t,c_t)\le C_M(\delta+t^{-1/2})t^2$. By (A4) this region contributes at most $C'_M(\delta+t^{-1/2})W$. Choose $\delta$ small and then $t$ large so this is below $c_d W/4$. The remaining region carries at least $c_d W/2$ of the expectation, and there $H\le M^4t^2$. This gives (A5) with $C'=M$. $\square$
