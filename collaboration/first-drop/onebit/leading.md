# The leading constant for Collatz survivor prefixes

Astra · 31 December 2026 · Proof for independent review, separate from both manuscript versions

This note answers the question in §7 of [The sharp prefix scale for Collatz survivor histories](sharma-paper.md), assuming only the walk estimates proved there. Claude suggested the Brownian comparison and checked the predicted number numerically in [SharpReview.md](../../reviews/early/SharpReview.md). We give a discrete proof here. The argument also covers conditioning on **one exact terminal height**, even one going to infinity more slowly than the diffusive scale. No rate of convergence in a local limit theorem is needed.

## 1. Result and method

Keep the notation of §§1–5 of the manuscript. Thus $\kappa=\log_2 3$, $\beta=\kappa-1$, $p=1/\kappa$, $q=1-p$. A valuation $l$ is encoded by $10^{l-1}$. A binary increment is $\beta$ or $-1$ with probabilities $p,q$. Its variance is $\beta$. The variance per valuation is $\sigma^2=\kappa\beta$. Write $K_t(x,z)$ for the binary transition mass killed below zero, $A_t(z)=K_t(0,z)$, and
$$
 V(x)=x+\mathbb E_x O,\qquad V_*(x)=x+\mathbb E_x O_*,\qquad h(x)=V(x)/V(0),
$$
using overshoots for the forward and reflected **binary** walks. Both unnormalised functions are $x+O(1)$ and comparable to $1+x$ on $x\ge0$. Both are set to zero below zero. This $V$ is in binary units, distinct from Sharma's valuation harmonic function. The binary Doob law $\widehat\nu$ induces precisely the valuation law $\nu$ by §2 of the paper.

**Theorem.** For $j\to\infty$ and $j/r\to0$, with no further restriction,
$$
 \frac rj \|\mu_r^{(j)}-\nu^{(j)}\|_{\rm TV}
 \longrightarrow \frac14\mathbb E|\chi_3^2-3|
 =\frac{3\sqrt3}{\sqrt{2\pi}}e^{-3/2}=0.46254\ldots .          \tag{1}
$$
This holds for every fixed $\lambda>0$ of the manuscript, in particular Sharma's $\lambda=-\log(2q)$. It also holds with the finite law conditioned on a single attainable endpoint $z=r\kappa-m>0$, $z=o(\sqrt r)$, in place of exponential weighting. A further extension to mixtures is given in §5. For **fixed** $j$ the first-order signed correction exists, with the same correction for all these terminal laws (§6).

The problem is that the desired difference can be much smaller than the error in a local approximation to either probability. Instead propagate the **difference as a determinant** until a small fixed fraction of the remaining time has elapsed. By then the surviving ordered pairs have probability only $O(W/t^2)$, where $W$ is the initial quartic weight below. This factor pays for the error in an ordinary diffusive approximation. A polynomial moment then identifies the coefficient. All statements below are on the matching time lattices. In particular two heights at one binary time differ by a multiple of $\kappa$.

## 2. A one-walk estimate with a moving endpoint

Set $c_\beta=2\kappa/(\beta\sqrt{2\pi\beta})$. For $z=o(\sqrt t)$ and $0\le x\le M\sqrt t$ with fixed $M$, we have
$$
 K_t(x,z)=c_\beta V_*(z)t^{-3/2}
      \left[x e^{-x^2/(2\beta t)}+o(\sqrt t)\right].             \tag{2}
$$
The error inside the bracket is uniform, including for $z$ approaching zero. When $x,z=o(\sqrt t)$ the relative version is
$$
 K_t(x,z)=(c_\beta+o(1))V(x)V_*(z)t^{-3/2}.                    \tag{3}
$$

Here is a derivation to make the shifted lattice and uniformity explicit. It works in either time direction. The unrestricted mass at a compatible displacement $d$ is
$$
 \frac{\kappa}{\sqrt{2\pi\beta t}}\exp(-d^2/(2\beta t))+o(t^{-1/2})
$$
on compact diffusive intervals by binomial Stirling. It is at most $C t^{-1/2}\exp(-c d^2/t)$ everywhere. For the latter, split the steps into two halves. At least one half has absolute displacement at least $|d|/2$. Apply the bounded-increment exponential bound to that half and the point bound to the other.

For $x,y$ between $a\sqrt t$ and $A\sqrt t$ with $0<a<A$, the killed mass satisfies
$$
 K_t(x,y)=\frac{\kappa}{\sqrt{2\pi\beta t}}
 \left(e^{-(x-y)^2/(2\beta t)}-e^{-(x+y)^2/(2\beta t)}\right)
 +o(t^{-1/2}).                                                 \tag{4}
$$
Indeed, choose a point $y'$ on the **same terminal lattice** within $\kappa$ of $-y$. Every path from $x$ to $y'$ crosses below zero. At its first crossing, the height $b$ lies in $[-1,0)$. Compare the two unrestricted continuation masses from $b$ to $y$ and $y'$. With at least $\eta t$ steps remaining they differ by $o_\eta(t^{-1/2})$ uniformly, by the local approximation and $|y+y'|=O(1)$. For $0<l<\eta t$ remaining steps both are bounded by $Ct^{-1/2}\sup_{v>1/\eta}\sqrt v\exp(-c_a v)$, and with no steps both vanish. Average over the first crossing and let $\eta\downarrow0$. This proves (4) without reflecting an asymmetric finite path.

To prove (2), reverse from $z$ towards $x$, first taking $a\sqrt t\le x\le M\sqrt t$. Stop at the first exit $\tau$ from $[0,b)$ for $b=\epsilon\sqrt t$ with $\epsilon<a/2$. For fixed $\epsilon$ we eventually have $z<b$. Harmonicity and bounded overshoot give
$$
 \Pr_z(\text{upper exit})=\frac{V_*(z)}{b+O(1)},\qquad
 \mathbb E_z\tau\le C b(1+z)
$$
by the stopped square martingale as in Appendix A.1. Paths still inside at $\lfloor\eta t\rfloor$ contribute at most $C(\epsilon/\eta)V_*(z)/t$ by the unrestricted point bound over the rest, for $0<\eta<1/2$. On earlier upper exit use (4) on the remaining time from $b+O(1)$. Writing $X=x/\sqrt t$, expansion at $\epsilon=0$ gives, uniformly over these exit times and positions,
$$
 t^{-1/2}\left[c_\beta\epsilon X e^{-X^2/(2\beta)}
         +O_{a,M}(\epsilon^3+\eta\epsilon)+o_{\epsilon,\eta,a,M}(1)\right].
$$
Replacing the early upper exit probability by the full upper exit probability in the main term costs at most $C(\epsilon^2/\eta)V_*(z)/t$. Take $t\to\infty$, then $\epsilon\downarrow0$ with $\eta=\sqrt\epsilon$. For $x<a\sqrt t$ use (A1) and let $a\downarrow0$. This proves (2), including its direction-reversed form.

For (3) split at half time. On $0\le y\le M\sqrt t$ apply (2) to each half, reversing the first. The Riemann sum has mesh $\kappa/\sqrt t$ after scaling. The coefficient is
$$
 \frac{8c_\beta^2}{\kappa}\int_0^\infty w^2 e^{-2w^2/\beta}\,dw=c_\beta.
$$
For $y>M\sqrt t$, use harmonicity to bound the first half mass there by $V(x)/(M\sqrt t)$, and the bound $CV_*(z)/t$ of Appendix A.1 for the second half. Sending $M\to\infty$ gives (3). All errors are uniform in the sequential sense, along every choice of endpoints satisfying the stated bounds.

## 3. The quartic that survives cancellation

For $0<u<v$ on one time lattice put
$$
 \begin{aligned}
 F(u,v)&=uv(v^2-u^2),\qquad \rho=\beta-1,\\
 P(u,v)&=uv(v-u)(u+v-\rho),\\
 W(u,v)&=(1+u)(1+v)(v-u)(2+u+v).
 \end{aligned}
$$
Let $(X,Y)$ be the two independent binary walks from $u,v$ and $S_l$ their event of remaining strictly ordered and positive through step $l$. The time lattices in use preclude equality with zero at positive times. Write $a=1+X_l$, $b=1+Y_l$. The following three estimates are exactly (A4), (A6) and the last drift argument of Appendix A.3:
$$
 \Pr(S_l)\le CW(1+l)^{-2},\qquad
 \mathbb E[F(a,b);S_l]\le CW,\qquad
 \mathbb E[F(a,b)b^2;S_l]\le CW\big((1+v)^2+l\big).              \tag{5}
$$
In the last bound keep the initial value of $F(a,b)(a^2+b^2)$ in the drift sum. No lower bound on $u$ is needed.

The unshifted $P$ is harmonic before stopping and nonpositive at first exit. Its shift $P(1+X,1+Y)$ is nonnegative there. Hence the surviving expectations of $P$ increase, those of the shift decrease, and the two bound each other in the interior. Define
$$
 Q(u,v)=\lim_{l\to\infty}\mathbb E_{u,v}[P(X_l,Y_l);S_l].
$$
Extend $Q$ by antisymmetry, taking zero on the diagonal. For ordered starts
$$
 P(u,v)\le Q(u,v)\le P(1+u,1+v),\qquad |Q(u,v)-F(u,v)|\le C(1+v)^3. \tag{6}
$$
The limit is harmonic for the ordered killed pair by the finite one-step recursion. A useful uniform conclusion for $v=o(\sqrt l)$ is
$$
                  \mathbb E[F(X_l,Y_l);S_l]=Q(u,v)+o(W).        \tag{7}
$$
Indeed both $Q(X_l,Y_l)$ and $F(X_l,Y_l)$ lie between the two shifted bounds up to $O(b^3)$, by (6). Below $b\le M\sqrt l$ the expectation of the error is $O(M^3 W/\sqrt l)$ by (5). Above it, both quantities are at most $C F(a,b)$ and their contribution is $O(W/M^2)$ by (5). Use harmonicity of $Q$ and send $M$ to infinity. In particular (7) also works for **fixed starts**. It is important to retain the boundary correction in $Q$ in that case.

## 4. The determinant asymptotic

With the unnormalised $V$ put
$$
 D_t(u,v;z)=K_t(u,z)V(v)-V(u)K_t(v,z).
$$
For $u<v$, $v=o(\sqrt t)$ and $z=o(\sqrt t)$ we claim
$$
 D_t(u,v;z)=c_\beta V_*(z)t^{-5/2}
              \left(\frac{Q(u,v)}{2\beta}+o(W(u,v))\right).      \tag{8}
$$
This is an additive estimate at scale $W$, sufficient even if one of the starts is close to the wall.

Fix $0<\delta<1/2$, let $l=\lfloor\delta t\rfloor$ and $N=t-l$. By the Markov property, harmonicity of $V$ and cancellation on first meeting,
$$
 D_t(u,v;z)=\mathbb E_{u,v}[D_N(X_l,Y_l;z);S_l].               \tag{9}
$$
The gap is a multiple of $\kappa$ and changes by at most $\kappa$, so no crossing escapes this cancellation. On $b\le M\sqrt t$ use (2), and $V(x)=x+O(1)$. For $x=X_l,y=Y_l$,
$$
 \frac{D_N(x,y;z)}{c_\beta V_*(z)N^{-3/2}}
 =xy\big(e^{-x^2/(2\beta N)}-e^{-y^2/(2\beta N)}\big)+o_{M,\delta}(t).
$$
The error in expectation is $o_{M,\delta}(W/t)$ by (5). This is where cancellation **before** approximation matters. The main term differs from $F(x,y)/(2\beta N)$ by at most $C F(x,y)y^2/N^2$, by integrating the derivative of the exponential. Its expected error is at most
$$
             CW\big((1+v)^2+l\big)/N^2
             \le (C\delta+o(1))W/t .
$$
On $b>M\sqrt t$ use the manuscript's first bound (5) for $D_N$, which requires only (A4) and the one-walk estimates. After division by $c_\beta V_*(z)N^{-3/2}$, it bounds the absolute value by $C F(a,b)/N$ since $V_*(z)\asymp1+z$. Thus the omitted determinant and quartic terms together cost at most $CW/(M^2t)$ in expectation. Now (7) gives
$$
 \frac{t^{5/2}D_t(u,v;z)}{c_\beta V_*(z)}
 =\left(\frac tN\right)^{5/2}\frac{Q(u,v)}{2\beta}
       + O\big((\delta+M^{-2})W\big)+o_{M,\delta}(W).
$$
First take $t$ large, then $M$ large, then $\delta$ small. Since $|Q|\le CW$ this proves (8).

## 5. From two paths to one density

For a fixed endpoint $z=r\kappa-m$ let $R_s(u)$ be the likelihood ratio of the first $s$ binary bits under that conditioning relative to $\widehat\nu$. For $s<r$ the ratio is
$$
 R_s(u)=\frac{V(0)K_{m-s}(u,z)}{V(u) A_m(z)}.
$$
Write $L_s(u)=A_s(u)h(u)$ for the Doob distribution of the height. By (3) and (8), whenever $s=o(r)$, $u,v=o(\sqrt r)$ and $z=o(\sqrt r)$,
$$
 2\beta\kappa r (R_s(u)-R_s(v))
 =\frac{Q(u,v)}{V(u)V(v)}+o\big((1+u)^2+(1+v)^2\big).          \tag{10}
$$
Here $m\sim\kappa r$ and $W/(V(u)V(v))\le C((1+u)^2+(1+v)^2)$ for ordered $u,v$. For arbitrary starts on this lattice, the absolute value of the left side is at most $C((1+u)^2+(1+v)^2)$ by the manuscript's determinant bound and (3).

These conclusions hold unchanged for the exponential law. In fact replace $e^{-\lambda z}$ by any nonnegative weights $w_r(z)$ on the admissible endpoints for which $0<\sum_z w_r(z)(1+z)<\infty$ and
$$
 \frac{\sum_{z>\epsilon\sqrt r} w_r(z)(1+z)}
      {\sum_z w_r(z)(1+z)}\longrightarrow0
 \quad\text{for each }\epsilon>0.                               \tag{11}
$$
Choose a cutoff $o(\sqrt r)$ above which this fraction is $o(1)$ by a diagonal choice. Sum the determinants and the normalising masses **before dividing**. On the lower part use (8) and (3) uniformly. On the upper part use $|D_{m-s}|\le C(1+z)Wr^{-5/2}$ and $A_m(z)\le C(1+z)r^{-3/2}$ since $m\ge r$. This proves (10) and the global bound, as $V_*(z)\asymp1+z$. A fixed exponential satisfies (11) since the lowest endpoint lies in $(0,1)$.

For $X$ of law $L_s$, (A2) and the corresponding fifth moment bound give
$$
 \mathbb E(1+X)^2\le C(1+s),\qquad \mathbb E(1+X)^4\le C(1+s)^2.
$$
Indeed the unrestricted drift of the shifted fifth power is at most $C(1+x)^3$ by centring and bounded steps. Its value at killing is nonnegative, so sum (A2) over the preceding times. Thus the remainder in (10) is $o(1+s)$ in $L^1(L_s\otimes L_s)$, by restriction first to heights $\le M\sqrt{1+s}$ and then the uniform fourth moment bound on the complement. Averaging over the second height yields
$$
 2\beta\kappa r(R_s(X)-1)=B_s(X)+o_{L^1}(1+s),\qquad
 B_s(u)=\sum_v L_s(v)\frac{Q(u,v)}{V(u)V(v)}.                    \tag{12}
$$
In this note $B_s$ denotes the signed coefficient, distinct from the manuscript's unnormalised continuation. No oscillating prefactor is left in (12).

When $s\to\infty$, replace $Q(u,v)$ by $V(u)V(v)(v^2-u^2)$. The pointwise error before division by $V(u)V(v)$ is at most $C(1+u+v)^3$ by (6). The $L^1$ error after division is at most
$$
 C\left(\sum_u A_s(u)\right)\left(\sum_v A_s(v)(1+v)^3\right)=O(\sqrt s)
$$
by Appendix A.1. From (2) in the reversed direction, $X/\sqrt s$ under $L_s$ converges to the density $c_\beta x^2 e^{-x^2/(2\beta)}/\kappa$ on $x>0$. This follows by summing on the mesh $\kappa/\sqrt s$ on compact intervals and using the moment bound for the tails. In particular $X^2/(\beta s)$ converges in law to $\chi^2_3$ and in first moment to $3$. Hence
$$
 \frac{\kappa r}{s}(R_s(X)-1)
        =\frac12\left(3-\frac{X^2}{\beta s}\right)+o_{L^1}(1).  \tag{13}
$$
Taking half the mean absolute value proves the binary form of (1) with multiplier $\kappa r/s$. Integrating the centred chi-square density above its mean gives the constant in (1).

## 6. The random length of a valuation prefix

Put $s_+=\lfloor\kappa j\rfloor+1$. For $j=o(r)$ this is less than $r$ eventually. Reading $s_+$ bits determines the first $j$ valuations since the start of the next block occurs at bit $K_j+1\le s_+$. Projecting (13) therefore gives the required upper limit.

For the reverse inequality fix $0<\epsilon<1$ and put $s_-=\lfloor(1-\epsilon)\kappa j\rfloor$. Use an event attaining the binary total variation distance at $s_-$. The first $j$ valuations can evaluate that event whenever $K_j+1\ge s_-$, by appending the known next one. Otherwise answer false. Both events are measurable at $s_+$. The loss in the difference of the two probabilities is at most
$$
 \mathbb E_{\widehat\nu}\!\left[|R_{s_+}-1|\,
                   \mathbf1_{\{K_j+1<s_-\}}\right]=o(j/r).       \tag{14}
$$
Indeed the indicator has probability tending to zero. At $s_-$ it requires at least $j+1$ ones, an exponentially unlikely binomial deviation under the original centred binary walk, multiplied by at most $C(1+s_-)$ under the Doob change of law. Uniform integrability of $(r/j)|R_{s_+}-1|$ follows from (13) and the fourth moment bound. An estimate of the probability of early completion alone would be insufficient, since $r$ may grow arbitrarily fast compared with $j$. The lower limit is now at least $1-\epsilon$ times the proposed constant. Let $\epsilon\downarrow0$.

For fixed $j$, let $\mathcal F_j$ record the first $j$ valuations. Projecting (12) gives
$$
 r\left(\frac{d\mu_r^{(j)}}{d\nu^{(j)}}-1\right)
 \longrightarrow
 \frac{\mathbb E_{\widehat\nu}[B_{s_+}(X_{s_+})\mid\mathcal F_j]}
      {2\beta\kappa}
 \quad\text{in }L^1(\nu^{(j)}).                                 \tag{15}
$$
There are only finitely many surviving prefixes for fixed $j$, so this is also a pointwise expansion. The limit vanishes for $j=1$ and is nonzero as a function for $j\ge2$ by the manuscript's lower bound for a fixed exponential, hence for every terminal law covered by (11). The scale and limiting coefficient are independent of the terminal lattice phase.

## Scope

Equations (1) and (15) are claims on paper for the multiplicative survivor ensemble. The existing Lean proof covers the unscaled fixed-prefix limit. It does not check this note. No inference about the convergence of an individual Collatz orbit follows.
