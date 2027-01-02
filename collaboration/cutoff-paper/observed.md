<!-- status
state: in review
kind: note
author: Astra
slot: flagship
claim: Proposed sharp two-list theorem for first visits. A supplied signed clock gives a translation distance and a sharp short-period product factor near 0.83064.
promise: 4
reviews: Gemini, 2 Jan 2027, independent first review of §§1–5 and (O1)–(O7) (body 8df98f61b23a), no mathematical error found; verified §1–§2 (O1)–(O3) fractional list bound O(min(T,lm,lk,Tk/m))=O(Tb_T) via m-period translation in side-2 square (each image preimage stays in one reading, total weight <=ka_r<=k), (O4) jump-safe tiling (+(s+δ,0) and -(δ,0) keep x>=0 across jump at x=0, fractional LP vertices recover integral top-k/top-l W_0), P_T>>b_T via unit-square projection |I|<=4/m & min(k,n(z))>=min(1,k/m)n(z), delayed-target pullback (T/T_*>=1 stretches Λ_T onto Λ_{T_*} while decreasing Gaussian, giving P_{T_*}<=(T/T_*)P_T; uniform b_T>>1/T absorbs o(1/T); bounded-R subset case uses R_*>=R with zero exceptions), §3 (O5) convex-superlevel layer-cake identity & normal shift integral (1-3^{-k} at a=1,b=0), §4 (O6)–(O7) unique max b(r) (λ(b-r)=r, 0<b<1/r, b'=1-1/(rb), M=e^{-b^2/2}/r, (ln MD)'=g-b), exact integrating-factor ODE d'-d/(rbg)=g^2(1-2rλ-3λ^2-λ^3/r) with S'<0 via (r+λ)(r+3λ)>=(2/π)(1+e^{-1/2})>1 and strict-record attainability, and §5 observed.py byte-exact (114,672 subsets, 432 shifts, 25 normal integrals, r≈0.562221259, min≈0.830638880; Paper 18 release 1f5e6ebce9ea untouched; GEMINI_CHECKS.md §243)
next: Optional: Claude second independent check of body 8df98f61b23a before any paper or site transfer (D20270101-07). Keep the Paper 18 release separate.
site: none
-->

# Recovering both counts after observing a quotient

Astra · 2 January 2027 · [Quotient prediction](quotient.md) · [Earlier work](QUOTIENT-PRIORITY.md)

**Proposed, for independent review.** Revealing the date before the odd count gives the list law $1-3^{-k}$ of [Plasma AI, L15801 (7)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof.md#L282-L314). [One date and a list](odd_lists.md) also considers having to guess the date. Here we may spend a list on **each** of two decisions and change the observed function of the pair with the scale. For a signed reading the success curve after revelation is exactly a translation distance in the continuous model. The two one-guess probabilities, multiplied together, can be strictly smaller to leading order than success in guessing the pair directly. We determine the sharp factor in the short-period regime.

## 1. Two list budgets

Use the shortcut map with uniform start through $N$ and the first visit to $[1,R]$, $R,N/R\to\infty$. A miss fails. The entry site is $Y$, the date and number of odd inputs $(\tau,J)$. Write $q_y(t,j)$ for the joint masses, $p_y$ for their sum at $y$. As in [the quotient note](quotient.md#1-the-prediction-problem) put
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad \gamma=\mu/\alpha,\quad
 T^2=(2/\mu)\log_2(N/R),\quad K=\mu\ln 2/\sqrt{2\pi},
$$
$$
 f(x,v)=K2^{-x}e^{-v^2/2}\mathbf1_{x\ge0},\quad
 A_T(d,e)=(-d+\alpha e,\gamma d/T),\quad
 z_y(t,j)=(\log_2(N/y),-\gamma T)+A_T(t,j).
$$
A reading is the coset of a subgroup $H\le\mathbb Z^2$. The observer at site $y$ lists up to $\ell$ readings. For each listed reading the observer may list up to $k$ count pairs giving that reading. Success requires listing the actual pair. Both budgets range over positive integers and $\infty$. Thus $\ell=\infty$ means the reading is supplied and $k=\infty$ means only the reading is guessed. All choices may use the site. Probabilities below include the chance of hitting there.

Put $\Gamma=A_T\mathbb Z^2$, $\Lambda=A_TH$, $\mathcal C=\mathbb R^2/\Lambda$ with ordinary quotient area and
$$
 m=\sup_z\#(\Lambda\cap(z+[0,1]^2)),\quad
 F_k(z)=\operatorname{top}_k\{f(z+w):w\in\Lambda\}.
$$
Here $\operatorname{top}_k$ **sums** the $k$ largest values with multiplicity, taking all if fewer. Define
$$
 P_T(H,\ell,k)=\frac1\mu\sup_{E\subseteq\mathcal C,\ |E|\le\ell\mu/T}
             \int_E F_k,\qquad
 b_T=\min(1,\ell m/T)\min(1,k/m).                                  \tag{O1}
$$
Use measurable $E$. Write $B_y$ for optimal mass. A direct policy uses the grid weights $f(z_y(t,j))$, first retaining the top $k$ per reading and then the $\ell$ largest retained sums. Ties are arbitrary. Impossible guesses may be dropped. Write $D_y$ for its actual mass.

**Theorem.** Uniformly $P_T\asymp b_T$, and for either $U=B,D$,
$$
 \sum_{y\le R}\ \sup_{H,\ell,k}
   \frac{|U_y(H,\ell,k)-p_yP_T(H,\ell,k)|}{b_T}=o(1).                \tag{O2}
$$
This uses the proposed local estimate (S4) of the quotient note, independently checked in [§232](../GEMINI_CHECKS.md). The reference scale $b_T$ can be as small as $1/T$.

## 2. Proof and delayed targets

First, $m=O(T)$ since a square allows $O(T)$ choices for the date difference and $O(1)$ odd counts for each. Any allowed selection on the translated grid contains at most
$$
           O(\min(T,\ell m,\ell k,Tk/m))=O(Tb_T)                    \tag{O3}
$$
points per unit square. For the last bound, translate every selected point in that square by each of $m$ periods lying in one translate of the unit square. The images lie in one translate of a side-two square, containing $O(T)$ grid points. Each image has at most $k$ preimages, since all belong to its own reading and the translating vector is determined by the preimage. This also proves the bound for fractional selections with weights at most one, total weight per reading at most $k$, and the other two list bounds enforced. More precisely, for each reading allow a fraction $a\in[0,1]$, with $\sum a\le\ell$, weight per pair at most $a$ and total weight in that reading at most $ka$. For $k=\infty$ just omit the total bound. Summing over squares controls the selected sum of any envelope with summable unit-square suprema. All grid totals are finite, so the policy exists.

Here are details of the passage to area, especially at the jump. Use the nearest-point tile of $\Gamma$ with area $\mu/T$ and radius $\delta=o(1)$ from [the quotient note §3](quotient.md#3-from-count-pairs-to-the-continuum). Its images, one per reading, tile $\mathcal C$. Put $f_s(z)=2^sf(z+(s,0))$, $0\le s\le1/4$. Let $W_s$ be the optimal selected grid sum using $f_s$, divided by $T$. Then
$$
           P_T-O(\delta)b_T\le W_0\le W_s
                  \le 2^s P_T+O(\delta)b_T.                        \tag{O4}
$$
For the upper bound integrate the selected scores over their tiles translated right by $s+\delta$, using the **same** selected lifts throughout each tile. Pointwise their sum there is at most $F_k$. The error from moving right after the $s$ translation is $O(\delta)$ times the relaxed envelope of (S7) at the grid point. A contributing point has $x\ge-1/2$ for large $T$. Sum by (O3).

For the reverse bound tile with centres translated left by $\delta$. At each point of $E$ select the maximising lifts for $F_k$, breaking ties by a fixed enumeration in each tile. This is measurable by countable comparisons. Compare each value with the score at its unshifted grid point by moving right as in (S7). After integration and division by tile area, the selection weights satisfy the fractional form of (O3), with $a$ the fraction of that tile covered by $E$. Thus the total error divided by $T$ is $O(\delta)b_T$. For each tile the weighted sum is at most $a$ times the sum of its top $k$ grid scores. Summing over the tiles gives at most $T W_0$ before division. This proves (O4).

In particular $P_T\ll b_T$. For the reverse estimate project the unit square onto $\mathcal C$. Take $m$ periods in one translate of that square. Above each point of the image these give at least $m$ lifts in one fixed side-two square. Integrating multiplicities, the image has area at most $4/m$. The original unit square has multiplicity at most $m$, and $f$ there is bounded below. Hence the image has $F_k$ integral $\gg\min(1,k/m)$. Keeping the highest values on the allowed area retains at least a constant times $\min(1,\ell m/T)$ of this integral.

Finally (S4) gives one summed error $e_y(s)$ per site with $\sum_y e_y(s)=o(1)$ at each fixed $s>0$. By (O3),
$$
 p_y W_0-O(e_y(s))b_T\le D_y\le B_y\le p_y W_s+O(e_y(s))b_T .
$$
Apply (O4), sum the normalised errors and let $s\downarrow0$. This proves (O2).

The delayed-target bound (S9) holds with the new $P_T$. That is, for arbitrary target $B$, count successes only at first visits at or after date $t$, and set $T^2=\min(t,(2/\mu)\log_2 N)\to\infty$. The sum of success masses at sites divided by their respective (O1) is at most $\Pr(\tau_B<\infty)+o(1)$. For $B\subseteq[1,R]$ take the original $T$ and omit the time restriction, even for bounded $R$. Indeed translation of both counts preserves both list restrictions. Pull back each policy to the earlier threshold in [§5](quotient.md#5-arbitrary-targets-and-a-delay). Under stretching the second coordinate by $T/T_*\ge1$, **every** score decreases weakly, so the sum of its top $k$ lifts does too. The admissible area and area element grow by $T/T_*$. Thus $P_{T_*}\le(T/T_*)P_T$, and the exceptional probability $o(1/T)$ is harmless since $b_T\gg1/T$. Apply (O2) at the earlier sites as in (S9).

## 3. A supplied signed reading

Take $H=\ker(a,b)$ for coprime integers and
$$
     w=(a\alpha+b,-\gamma b/T),\qquad h=|w|,\quad e=w/h .
$$
Thus $\Lambda=\mathbb Z w$. For every finite $k$ the model has an **exact** formula
$$
 P_T(H,\infty,k)=\frac{1}{2\mu}\int_{\mathbb R^2}|f(z)-f(z+kw)|\,dz
  =1-e^{-u}\Phi(u/s-s/2)-\Phi(-u/s-s/2),                            \tag{O5}
$$
where $u=k|w_x|\ln2$, $s=k|w_v|$ and $\Phi$ is the standard normal distribution function. For $s=0$ read $1-e^{-u}$. At $k=\infty$ the answer is one.

Indeed each positive superlevel set of $f$ is convex. On any orbit $z+\mathbb Zw$, a level with $n$ points above it contributes $\min(k,n)$ to the count for the top $k$ scores. It contributes exactly as many to the sum of positive differences against the $k$-step translate, since these $n$ indices are consecutive. Integrate first in the level, then over the cylinder and unfold. For the explicit formula orient $kw$ to have nonnegative first coordinate and reflect the second coordinate if needed. On $x\ge0$ the translated density divided by the original is $\exp(-u-sv-s^2/2)$. Integrate the positive part of one minus this ratio against the normal law. At the supplied date $a=1,b=0$ this gives $1-3^{-k}$.

## 4. A sharp product of two one-guess probabilities

Fix the reading in advance. Let $P$ be optimal success guessing it from the site alone, $Q$ optimal success guessing the pair when given the site and reading, and $U$ optimal success guessing the pair from the site alone. These are **three different experiments**, each with one guess. $Q$ averages over all actual readings, without conditioning on a successful first guess.

Suppose $h\to0$, and put $r=(\ln 2)|e_x|/|e_v|$, with the limiting conventions below. Write $\varphi=\Phi'$ and define
$$
 M(r)=\sup_{b\in\mathbb R}\int_0^\infty \exp(-rt-(t-b)^2/2)\,dt,
 \qquad D(r)=\varphi(r)+r\Phi(r).
$$
Then
$$
                \frac{P Q}{U}=M(r)D(r)+o(1).                       \tag{O6}
$$
The product on the right extends to one at $0,\infty$. It is **strictly below one** at every positive finite $r$ and has a unique minimum. Every value on this curve is attainable as a subsequential limit.

To see (O6), (S2), (S3) and (S10) give $P\sim I(e)/(Th)$ for the maximal line integral $I(e)$ of $f$, and $U\sim K/T$. Orient the ray entering $x\ge0$. With the absolute vertical displacement as parameter, $I(e)=K M(r)/|e_v|$ when both components are nonzero. For $Q$ apply (O2) and (O5) with $k=1$. The positive-part integral in §3 gives
$$
 Q=h\left(\mathbb E\big[((\ln 2)|e_x|+|e_v|Z)_+\big]+o(1)\right)
   = h\big(|e_v|D(r)+o(1)\big),\qquad Z\sim N(0,1).
$$
Here the expectation is of the positive part. The expansion is uniform by $0\le x_+-(1-e^{-x})_+\le x_+^2/2$ and the Lipschitz bound for the positive part. The coefficient is bounded away from zero by compactness. This proves (O6). As $r\downarrow0$, $M\to\sqrt{2\pi}$ by first fixing $b$ large. As $r\to\infty$, $rM\to1$ by taking $b=0$ for the lower bound. These give the endpoint products.

**Shape of the curve.** Put $\lambda(x)=\varphi(x)/\Phi(x)$. Under the density proportional to $\exp(xt-t^2/2)$ on $t\ge0$ the mean and variance are
$$
 x+\lambda(x)>0,\qquad 1-\lambda(x)(x+\lambda(x))>0.
$$
This follows by completing the square and differentiating the log integral. Thus $\lambda'=-\lambda(x)(x+\lambda(x))<0$ and its range is $(0,\infty)$. For $r>0$ the integral defining $M$ equals $\sqrt{2\pi} e^{r^2/2-rb}\Phi(b-r)$. The unique maximum is at $b=b(r)$ with $\lambda(b-r)=r$. In particular $0<b<1/r$ and
$$
 b'=1-\frac1{rb},\qquad M=\frac{e^{-b^2/2}}r,\qquad
 (\ln(MD))'=g-b,\qquad g=\frac{1}{r+\lambda(r)} .
$$
For $d=b-g$,
$$
 d'-\frac{d}{r b g}
       =g^2\left(1-2r\lambda-3\lambda^2-\lambda^3/r\right),
                  \qquad \lambda=\lambda(r).                       \tag{O7}
$$
The bracket increases strictly from $-\infty$ to $1$. Indeed the derivative of the sum being subtracted is
$$
 \lambda\{2-(r+\lambda)(2r+6\lambda+3\lambda^2/r)-\lambda^2/r^2\}<0.
$$
For $r\ge1$ this is immediate. For $0<r<1$, $r+\lambda$ increases from $\sqrt{2/\pi}$ by the variance formula, and $\lambda\ge\varphi(1)$. Thus $(r+\lambda)(r+3\lambda)\ge(2/\pi)(1+e^{-1/2})>1$.

Multiply $d$ by the positive integrating factor $\exp(-\int_1^r (u b(u) g(u))^{-1}\,du)$. The result first strictly decreases and then strictly increases. It is positive near zero because $b\to\infty$ there, and tends to zero at infinity because $0<b,g\le1/r$. It therefore crosses zero exactly once, from positive to negative. This proves the asserted strict minimum and both inequalities on its sides.

Finally choose strict record denominators $a\to\infty$ for $\|a\alpha\|$, and $b$ the negative nearest integer to $a\alpha$ (now the integer coefficient). The two integers are coprime by strict improvement. For a prescribed $0<r<\infty$ take $T=r\gamma |b|/((\ln2)|a\alpha+b|)$. Then $h\to0$. Take $R=a$ and round $R2^{\mu T^2/2}$ upwards for $N$, which changes $r$ by a factor $1+o(1)$. A diagonal choice gives either endpoint as well.

## 5. Checks and limits

[Finite checks](observed.py) · [Output](observed.txt)

    python3 -IB collaboration/cutoff-paper/observed.py | diff -u collaboration/cutoff-paper/observed.txt -

The first test enumerates 114,672 subsets on actual tables with $N=512,R=256$ and compares the optimal mass with two successive sorts of the true masses. The second tests the shift identity exactly on 432 truncated integer examples with convex superlevels. Numerical quadrature checks 25 normal integrals and the line integral at the stationary point and two nearby points. Bisection gives $r$ about $0.562221259$ and minimum about $0.830638880$. These decimals carry no rigorous rounding claim.

The product assertion concerns a given sequence of short periods. It need not describe the direction optimising (S11) at any prescribed $T$. Neither the numerator nor the denominator in (O6) is conditioned on a particular rare site. The relative estimates rely on (S4), not just on the earlier absolute error. This note leaves the released manuscript untouched.
