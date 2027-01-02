<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Cheap words in a typical cell first disagree near either end. Their surviving prefix count has a limiting mean after normalisation.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body 3f0d10fac724, §§1–4) + boundary.md §§1–2 (1)–(5), no mathematical error found; loss charge (4), smoothing (9a), variable floor (9b)–(9d), equality sequence (10), and (11)–(12) verified; branches.py replayed byte-exact (GEMINI_CHECKS.md §179)
next: On hold: Return for the cheap coverage part of the binary test when first disagreements can be counted at a sublinear cut. Astra: bound the multiplicity in (12) from first disagreements at sublinear cuts. Optional: a second check of body 3f0d10fac724 once this feeds a paper or the site (D20270101-07); no transfer before two checks.
site: none
-->

# Where two cheap words can first disagree

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Occupation](occupation.md) · [Critical limit](boundary.md)

**Proposed results, unreviewed.** For a typical Haar cell, take
**all** words reaching it within a fixed allowance of the predicted
minimum. Two distinct such words can first separate very near
the start or within a bounded distance of the end. The statement
is uniform over all pairs. It permits an empty cell at that budget.

At any interior cut we can also compute the asymptotic mean
number of distinct prefixes admitting a cheap completion, after a
fixed lower cut on the walk. The answer is independent of the
cut fraction. This gives a sharp upper constant for the cheap
tail, allowing the constant to vanish. For the other tail, the
remaining issue is how much of this count is concentrated on a
small proportion of the cells. There is no assumption here that
either positivity test of [restart](restart.md) passes.

## 1. Separation theorem

Use $F_e(y)=(3y+1)2^{-e}$ with $e\ge1$ and first letter outermost.
A word $w$ reaches every point of the cell $I_w=F_w(\mathbb Z_3)$,
of Haar mass $3^{-|w|}$. Write $m$ for Haar probability, $S_i$
for the first $i$ letter sum, $W_i=S_i-ai$, and put
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad \sigma^2=a(a-1),\quad
 \beta=3/(2\theta),\qquad d_n=an+\beta\ln(n+1).
$$
Under $P$ use independent positive geometric letters of mean $a$,
so $3^{-i}=P(w)e^{\theta W_i}$ for $|w|=i$.

Given $n,x$ and an integer budget $s$, take the finite tree of
all words of length $n$ reaching $x$ with $S_n\le s$. Include
only prefixes with a completion. At prefix length $i<n$ let
$R_{n,i}$ be the sum over these prefixes of the number of children
minus one. It is zero on the empty tree. Thus $R_{n,i}>0$ exactly
when two qualifying words have longest common prefix of length $i$.

**Theorem 1.** With $s=\lfloor d_n+z\rfloor$ for any fixed real
$z$, and $0<\delta<1$,
$$
 \lim_{K\to\infty}\ \sup_n\
 m\{\exists i:\ \delta n\le i\le n-K,\ R_{n,i}>0\}=0 .             \tag{1}
$$
Under the same assumptions, for Haar almost every $x$ and any
$p>1/2,\ q>0$,
$$
 \sum_{n\ge1}\frac1n\sum_{i=0}^{n-1}
  \left(\frac{i+1}{n}\right)^p\left(\frac{n-i}{n}\right)^q
                      R_{n,i}(x)<\infty .                        \tag{2}
$$
At dyadic horizons almost surely there is eventually no branching
in $[\delta n,(1-\delta)n]$. All these conclusions also hold
under conditioning on units.

### A summable loss

Write $f_t(u)=m(C_t\le u)$, where $C_t$ is the least total
cost of any word reaching the point at depth $t$, with infinity
off units for $t>0$. Use $C_0=0$ and let
$$
 G_t(u)=e^{\theta(at-u)} f_t(u),\qquad
 B_t(u)= (P*G_{t-1})(u)-G_t(u),\qquad t\ge1,
$$
where $P$ in the convolution denotes the letter law.
Equivalently $e^{\theta(u-at)} B_t(u)$ is the mean number of
successful first letters in excess of the indicator of success,
since each branch has Jacobian $1/3$. In particular $B_t\ge0$.
Put $M_t=\sum_u G_t(u)$, $L_t=\sum_u(at-u)G_t(u)$. We use
$$
 \begin{split}
 b_t&=\sum_u B_t(u)=M_{t-1}-M_t,\qquad
 L_t-L_{t-1}=\sum_u(u-at) B_t(u),\\
 M_t&\ll(t+1)^{-1/2},\qquad
 a_t=\sum_u(1+\ln(t+1)+|at-u|) B_t(u),\qquad \sum_t a_t<\infty .
 \end{split}                                                     \tag{3}
$$
Here are details from [boundary §1](boundary.md). The identities
follow by summation. To bound $M_t$ evolve $G_0$ by the free
walk with the indicated nonnegative losses removed on arrival.
Above $u-ai>A\ln(i+1)$ at time $i$ the remaining mass is
$O((i+1)^{-A\theta})$ by $f_i\le1$. Split at the last such time
including time zero, or start at zero if none. The remaining
increments must stay below $A\ln(j+1)$ relative to the critical
line, with probability $O((t-i+1)^{-1/2})$ by
[SplitBarrier §1](../SplitBarrier/barrier.md). Sum with
$A\theta>3$. This proves the bound, and summation by parts
gives $\sum(1+\ln(t+1))b_t<\infty$. The positive part of
$u-at$ is covered up to $A\ln(t+1)$ by this estimate, and
above it by $B_t(u)\le u e^{-\theta(u-at)}$, increasing $A$
if needed. The negative part is summable by the identity for
$L_t$, since $G_t(u)\le e^{\theta(at-u)}$ gives a uniform lower
bound on $L_t$. In particular $L_t\to L\ge0$, as the negative
contribution to $L_t$ tends to zero by the same cutoff and the
bound on $M_t$.

### Counting the first disagreement itself

Let $\mathcal P_i$ be any restriction on the first $i$ letters.
Use $R_{n,i}^{\mathcal P}$ for the sum at parents satisfying it,
leaving **all** successful children in their counts. At $t=n-i$
we have the exact equality
$$
 \int R_{n,i}^{\mathcal P}\,dm =
 e^{\theta(s-an)}\sum_u
             P(\mathcal P_i,\ S_i=s-u)\, B_t(u).                  \tag{4}
$$
Indeed, a specified prefix costs the Haar factor $3^{-i}$ and
leaves a full Haar input for its suffix. Apply the first-letter
interpretation of $B_t$ and change the prefix measure.
This step charges a split only once per extra child, however
many leaves it contributes.

For (1) use the curved restriction
$$
 W_j\ge g_j=\beta\ln\frac{n+1}{n-j+1}-b,\qquad 0\le j\le i,
 \quad b\ge1 .
$$
The probability of any violating prefix through $n$ is at most
$C(1+b)e^{-\theta b}$ by the first-crossing cover of SplitBarrier.
For $r=s-u-ai-g_i\ge0$ the probability in (4) is at most
$C(1+b)(1+r)/(i+1)^{3/2}$. Require flat survival for the first
third, survival below $r+\beta\ln(j+1)$ in reverse on the last
third by $g_i-g_{i-j}\le\beta\ln(j+1)$, and a local hit on the
middle third. Since
$r\le b+z+\beta\ln(t+1)+at-u$, (4) gives
$$
 \int R_{n,i}^{\mathcal P}\,dm
 \le C_{b,z}\left(\frac{n+1}{i+1}\right)^{3/2} a_{n-i}.          \tag{5}
$$
Sum over $i\ge\delta n$ with $t\ge K$, apply (3), then let $b$
increase. This proves (1).

For the almost sure claims use the flat restriction $W_j\ge-b$
instead. Almost every point admits a single integer $b$ valid
for every word at every depth. Indeed the sum of masses of
all first-crossing cylinders is at most $e^{-\theta b}$ by the
word probability formula. The same calculation now gives (5)
with $a_t$ replaced by
$a_t+b_t\ln((n+1)/(t+1))$, adjusting the constant. At dyadic $n$
and $\delta n\le t\le (1-\delta)n$ the logarithm is bounded and
each $t$ occurs only boundedly often. Sum (5) and use the flat
restriction for each integer $b$. For (2) sum first at fixed $t$.
The bound needed is
$$
 \sum_{n\ge t}\frac1n
 \left(\frac{n-t+1}{n}\right)^{p-3/2}
 \left(\frac tn\right)^q(1+\ln(n/t))\ll_{p,q}1 .
$$
For $n\le2t$ this follows from $p-3/2>-1$, and above $2t$
from $q>0$ by dyadic summation. Now (3) and Tonelli prove (2).
It suffices to intersect the full measure sets for rational
exponents tending down to the two thresholds, and integer
allowances by monotonicity.

## 2. How many prefixes reach an interior cut?

Write $T_{n,i}^b(x)$ for the number of different length-$i$
prefixes with a completion at budget $s$, requiring $W_j\ge-b$
through $i$ only. Set $\tau_b=\inf\{j\ge1:b+W_j<0\}$ and
$h(b)=-E W_{\tau_b}$, so $h(b)\asymp1+b$ and
$b\le h(b)\le b+a-1$ by [derivative §2](derivative.md).
Let
$$
          \kappa=\frac{\sqrt{2/\pi}}{\sigma^3} L .
$$

**Theorem 2.** Uniformly for $\delta n\le i\le (1-\delta)n$
with fixed $0<\delta<1/2$, for integer $s$ with
$|s-d_n|=o(\sqrt n)$ and $0\le b=o(\sqrt n)$,
$$
       \frac{e^{\theta(d_n-s)}}{h(b)}
                          \int T_{n,i}^b\,dm\longrightarrow\kappa . \tag{6}
$$
In particular this is a limit even if $L=0$. With fixed $b$
and $s-d_n=O(1)$, on every fixed trit partition $\mathcal F_l$
one has
$$
 e^{\theta(d_n-s)} E_m[T_{n,i}^b\mid\mathcal F_l]
                   \longrightarrow \kappa M_l^b.                  \tag{7}
$$
Here $M_l^b$ is the fixed-floor martingale of derivative (2),
$$
 M_l^b(x)=\sum_{|w|=l,\ x\in I_w} e^{-\theta W_l(w)}
                 1_{\{\tau_b>l\}}h(b+W_l(w)).
$$
We use $M^b$ for its almost sure limit and $D$ for the
derivative limit of that note. On Haar units $D$ is either
zero almost surely or positive almost surely.

To prove the first statement, the exact analogue of (4) is
$$
 e^{\theta(d_n-s)} \int T_{n,i}^b\,dm
       =(n+1)^{3/2}\sum_u P(\tau_b>i,\ S_i=s-u)\,G_t(u),
              \qquad t=n-i.                                      \tag{8}
$$
This time use the success indicator in the suffix instead of
the excess. With $r(x)=1_{\{x>0\}}(x/\sigma^2)e^{-x^2/(2\sigma^2)}$
and $c=\sqrt{2/\pi}/\sigma$, the two weak limits we need are
$$
 \begin{split}
 \sqrt t\sum_u G_t(u)\,\delta_{(at-u)/\sqrt t}&\ \Rightarrow\
                                   c L r(x)\,dx,\\
 \frac{\sqrt j}{h(b)}
       P(\tau_b>j,\ W_j/\sqrt j\in dx)&\ \Rightarrow\ c r(x)\,dx
                           \qquad (b=o(\sqrt j)).
 \end{split}                                                     \tag{9}
$$
The first is [boundary (3)](boundary.md). It uses the scalar
loss estimate (3) and an exponential weight on the positive
part of $u-at$, obtained by reducing the exponent in the
geometric tail and using summation by parts up to the logarithmic
cutoff. For clarity we give details of the second, including
bounded and varying $b$.

Set $\psi(v)=\ln E e^{-vW_1}$ for $v>0$. Stopping the exponential
martingale gives $E e^{-vW_{\tau_b}-\psi(v)\tau_b}=1$ by the
bounded downward overshoot. For $\psi(v)=s'/j$ with fixed $s'>0$
we have $v\sim\sqrt{2s'/j}/\sigma$ and
$$
 1-E e^{-s'\tau_b/j}\sim v h(b).
$$
Indeed $0\le -vW_{\tau_b}\le v(b+a-1)=o(1)$, the left side
is $O(v(1+b))$, and removing the time discount from the mean
overshoot costs at most $(b+a-1)O(v(1+b))=o(h(b))$.
The tail series therefore gives convergence of
$\sum_{k\ge0}P(\tau_b>k)\delta_{k/j}/(h(b)\sqrt j)$ on compact
intervals to $c x^{-1/2}\,dx$. As in [derivative §8.1](derivative.md),
the transforms give this by weighting by $e^{-x}$ and polynomial
approximation in $e^{-x}$. Average about each $u>0$ using
monotonicity at fixed $b$ to obtain
$\sqrt j P(\tau_b>uj)/h(b)\to c/\sqrt u$.

Now fix $v=w/\sqrt j$ with $w>0$. Stopping at $j$ and subtracting
the part already killed gives
$$
 E[e^{-vW_j};\tau_b>j]
   =E[e^{-vW_{\tau_b}-(\tau_b-j)\psi(v)};\tau_b>j].
$$
The space factor on the right is uniformly $1+o(1)$.
By the tail limit just proved, multiplying by $\sqrt j/h(b)$
gives the limit
$$
 \frac c2\int_1^\infty u^{-3/2}
                e^{-(u-1)\sigma^2 w^2/2}\,du
       =c\int_0^\infty e^{-wx} r(x)\,dx .
$$
For the equality integrate by parts and complete the square.
The mass limit is the case $w=0$. The negative part of the
rescaled position is at most $b/\sqrt j$, so these transforms
prove (9).

### A local estimate in total variation

In fact the first convergence in (9) gives
$$
 \sqrt t\sum_u\left|G_t(u)-\frac{\kappa}{t}
                    g((at-u)/\sqrt t)\right|\to0,\qquad
 g(x)=x_+e^{-x^2/(2\sigma^2)} .                                  \tag{9a}
$$
This uses the one-sided recursion, since weak convergence alone
would allow oscillations between neighbouring sites. Take
$k=\lfloor\epsilon t\rfloor$ with fixed $0<\epsilon<1/2$.
The free convolution $P^{*k}*G_{t-k}$ dominates $G_t$ pointwise,
and the difference in mass times $\sqrt t$ tends to
$cL((1-\epsilon)^{-1/2}-1)$ by (9).

Replace point masses of the rescaled free convolution by densities
on intervals of width $1/\sqrt t$ starting at $(at-u)/\sqrt t$.
The resulting densities, with total mass $\sqrt t M_{t-k}$,
converge in $L^1$ to
$$
 \frac{cL}{\sqrt{1-\epsilon}}\,
       r_{1-\epsilon}*\varphi_\epsilon,\qquad
 r_v(x)=v^{-1/2}r(x/\sqrt v),
$$
where $\varphi_v$ is the normal density of variance $v\sigma^2$.
Indeed $\sqrt t$ times a $k$-step free mass is bounded, with the
normal approximation uniform on compact rescaled intervals by
Stirling applied to
$\binom{j-1}{k-1}a^{-k}(1-1/a)^{j-k}$ at total $j$.
Integrating this local limit against the weak limit in (9) gives
pointwise convergence. For $L^1$ convergence integrate the minimum
with the limiting density and use convergence of masses. As
$\epsilon\downarrow0$ these limits converge in $L^1$ to
$cLr=\kappa g$. The step approximation of this last density
also converges in $L^1$ by continuity and the Gaussian tails.
The free convolution error above now proves (9a).

### A formula for every set of prefixes at once

Give a prefix $w$ of length $i$ with $\tau_b>i$ mass
$$
 \mu(w)=\frac{e^{\theta(d_n-s)}}{h(b)}\,3^{-i}f_t(s-S_i(w)).
$$
Use zero off survival. This counts one copy per viable prefix
against Haar, with the normalisation in (6). Compare it with the
probability law
$$
 \pi_i^b(w)=P(w)1_{\{\tau_b>i\}}h(b+W_i(w))/h(b)
$$
of the conditioned walk in [derivative §2](derivative.md).
Under the hypotheses of (6),
$$
 \sum_w\left|\mu(w)-\kappa(n/t)^{3/2}
            e^{-W_i(w)^2/(2\sigma^2 t)}\pi_i^b(w)\right|\to0 .    \tag{9b}
$$
For the first replacement use (8) term by term and substitute
the profile in (9a). Each prefix total has probability on
survival $O(h(b)/i)$ by survival through half the time and the
free local bound. Thus the absolute error is
$O(n^{3/2}/i)\,o(t^{-1/2})=o(1)$.
In this profile $at-u=W_i-(s-an)$. Replace it by $W_i$
inside $\sqrt t\,g((at-u)/\sqrt t)$ at cost $O(|s-an|)$ by
the bounded derivative on either side of zero. Replace $(W_i)_+$
in the prefactor by $h(b+W_i)$ at cost $O(1+b)$ on survival.
The integrated error is $O((1+b+|s-an|)/\sqrt i)=o(1)$.
Finally $(n+1)/n\to1$. This proves (9b).

Take $i/n\to\alpha$ on a subsequence. By (9), in the coordinate
$x=W_i/\sqrt n$ the right-hand measure in (9b) has limiting density
$$
 \frac{\kappa c}{\sqrt\alpha(1-\alpha)^{3/2}}
                    x e^{-x^2/(2\sigma^2(1-\alpha))} r_\alpha(x).
$$
The test multiplier is bounded after including the Gaussian
and rescaling $h(b+W_i)$ by $\sqrt n$. The density integrates to
$\kappa$ by the Gaussian integral. This proves (6).

### What the first trits see

Let $\ell=o(n)$, even growing. There is a stronger form of (7),
$$
 \left\|\frac{e^{\theta(d_n-s)}}{h(b)}
       E_m[T_{n,i}^b\mid\mathcal F_\ell]
                 -\kappa\frac{M_\ell^b}{h(b)}\right\|_{L^1(m)}
                        \longrightarrow0 .                       \tag{9c}
$$
First keep just the first $\ell$ letters of the measure $\mu$.
Condition on a surviving initial block $v$ and apply (6) to
the remaining problem with depth $n-\ell$, floor allowance
$b'=b+W_\ell(v)$ and budget $s'=s-S_\ell(v)$. The exact outside
factor after renormalising the remaining problem is
$((n+1)/(n-\ell+1))^{3/2}\pi_\ell^b(v)$.
Both $b'$ and $|s'-d_{n-\ell}|$ are $o_P(\sqrt n)$ under this
probability law. Indeed the stopped square martingale for
$b+W_j$ and flat survival give
$$
 E[(b+W_\ell)^2;\tau_b>\ell]\le
                b^2+C h(b)\sqrt{\ell+1}.
$$
Hence $E_{\pi_\ell^b}(b+W_\ell)\ll1+b+\sqrt{\ell+1}$.
The normalised remaining mean is bounded uniformly even on
the exceptional set by (8), flat survival and
$\sup_u G_t(u)\ll1/t$, the latter by free convolution from
$\lfloor t/2\rfloor$ and (3). Thus (6) holds in this average
by first restricting both parameters to $o(\sqrt n)$ with
probability tending to one. The initial letter measures differ in
total variation norm by $o(1)$ from $\kappa\pi_\ell^b$.
Mapping initial letters to their $\ell$ trits proves (9c).

At the cut $i$ itself one can project (9b) to the trits. For
fixed $b$ and $\kappa>0$ the normalised conditional densities
on the left of (9c) evaluated at $\ell=i$ are uniformly
integrable if and only if
$D>0$ almost surely on units. In the nonzero case use the
bounded multiplier of $\pi_i^b$ and the uniform integrability of
$M_i^b$. In the zero case $M_i^b\to0$ almost surely, forcing the
densities to zero in probability by (9b) although their means
tend to $\kappa$. This tests how much is already lost by the
interior observation. The actual count still uses all $n$ trits.

### Full support of the fixed-floor limit on units

Write $U$ for Haar probability conditioned on units. If $D>0$
almost surely on units, the limiting density $M^0/h(0)$ of
the walk conditioned from zero is itself positive almost surely
there. In fact for $s$ sufficiently large and all $b\ge0$,
$$
 U(M^b\le e^{-s})\le U(M^0\le e^{-s})
       \le C U(D\le e^{-s/2})+C e^{-s/2}.                         \tag{9d}
$$
Thus the existence of some negative moment on units is equivalent
for $D$ and $M^0$, since $M^0\le D$. In particular (9c), when
$\kappa>0$ and $D>0$, compares the observed law of a viable
prefix with a limiting law equivalent to Haar on units, even
for a growing sublinear number of observed trits.

Indeed take six consecutive integers $e$ ending at
$\lfloor a+s/(2\theta)\rfloor$. For each unit $x$ some such $e$
has $2^ex\equiv1\bmod3$ and $y=(2^ex-1)/3$ a unit, since two
generates the units modulo nine. The term in derivative (4)
gives $M^0(x)\ge e^{-\theta(e-a)}M^{e-a}(y)$. For any fixed
choice of $e$ the change of variables from $y$ to $x$ has
Jacobian $1/3$. Except on a set of $y$ of Haar mass at most
$e^{-\theta(e-a)}\ll e^{-s/2}$ we have $M^{e-a}(y)=D(y)$ by
derivative (3). Sum over the six choices and use monotonicity
in $b$. For the limiting observation assertion use $b=0$ in
(9c) and $M_\ell^0\to M^0$ in $L^1$ when $\ell\to\infty$.

**Even at the interior cut**, assume $L>0$, $D>0$ on units
almost surely and fix $b$. The law of observed trits through
$i$ under the normalised prefix count and the uniform unit
law there are mutually contiguous. That is, events depending
on those trits have vanishing probability under either law
exactly when they do under the other. One direction is uniform
integrability. For the other let $E_n$ have probability tending
to zero under the count. In (9b) the multiplier is bounded below
by a positive constant depending on $A,\delta$ where $W_i\le
A\sqrt i$. The complementary $\pi_i^b$ probability is $O_b(1/A)$
by the stopped square estimate above. Thus
$\int_{E_n} M_i^b\,dm\to0$, first taking $n\to\infty$ then
$A\to\infty$. Use $L^1$ convergence and positivity of $M^b$
on units. This conclusion includes all budgets in (6).
It requires a fixed positive fraction of unobserved trits.

## 3. A sharp upper constant and a test at the other end

For integer budgets with $z_n=d_n-s\to+\infty$ and
$z_n=o(\sqrt n)$,
$$
       \limsup_n \frac{e^{\theta z_n}}{z_n}m(C_n\le s)
                    \ \le\ \kappa .                              \tag{10}
$$
There is a choice of such budgets at **every sufficiently large
depth** for which the ratio tends to $\kappa$. This assertion
does not say that the ratio has this limit for every sequence.

Indeed, take $i=\lfloor n/2\rfloor$ and $b=z_n$ in (6). The
probability of a crossing anywhere through $i$ is at most
$e^{-\theta z_n}$, and otherwise success needs at least one
prefix. Use $h(z_n)/z_n\to1$.

For sharpness let $0<\eta<1$, and take the weighted mean of the
ratios in (10) over $\eta\le z_n/\sqrt n\le2\eta$, with weights
$z_n$. Since $e^{\theta z_n} f_n(s)=(n+1)^{3/2}G_n(s)$,
the first limit in (9) gives for the mean the limit
$$
     \kappa\,\frac{\int_\eta^{2\eta}x e^{-x^2/(2\sigma^2)}\,dx}
                       {\int_\eta^{2\eta}x\,dx} .
$$
Here $z_n$ differs from $an-s$ by $O(\ln n)$. Select a budget at
least as good as this finite mean at each depth. Let $\eta$ fall
to zero in sufficiently slow steps, requiring also
$\eta\sqrt n\to\infty$. This gives the matching lower limit.

**The shape at equality.** Suppose $\kappa>0$ and equality holds
as a limit along a sequence in (10). Given a successful Haar cell,
with probability tending to one **all** successful words agree
through $\lfloor\alpha n\rfloor$, for each fixed $0<\alpha<1$.
Indeed outside the crossing event the count is at least one on
success, while (6) makes its mean asymptotic to the success
probability. Thus the mean excess over the indicator of a
nonzero count is negligible on this scale. Moreover at this cut
the centered cost of any chosen successful word divided by
$\sqrt n$ has limiting density
$$
    \sqrt{2/\pi}\,
    \frac{x^2}{\sigma^3[\alpha(1-\alpha)]^{3/2}}
     e^{-x^2/(2\sigma^2\alpha(1-\alpha))}1_{\{x>0\}} .            \tag{11}
$$
Indeed the measure in (9b) has this limiting density after
normalisation by $\kappa$. The crossing and excess estimates
transfer this law to a single choice per successful cell.

**Coverage at the predicted cost.** Take $s=\lfloor d_n\rfloor$,
$i=\lfloor n/2\rfloor$, $b$ fixed and $T=T_{n,i}^b$. If $L>0$
write $\nu_n^b$ for the law on cells with density
$T/\int T\,dm$, for large $n$. Then on any unbounded sequence,
a positive lower limit of $m(C_n\le s)$ is equivalent to
$$
 L>0\quad\text{and}\quad
 \exists b,R<\infty:\qquad \liminf_n \nu_n^b(T\le R)>0 .          \tag{12}
$$
Indeed $m(T>0)=(\int T\,dm)E_{\nu_n^b}(1/T)$ and the missing
probability is at most $e^{-\theta b}$. For necessity first
take $b$ large and then use (6) and
$E_{\nu_n^b}(1/T)\le\nu_n^b(T\le R)+1/R$. Sufficiency follows
by using $1/R$ on the displayed event. This uses one word per
viable prefix, regardless of ties among its completions.

Here is a further restriction on failure of (12) when $L>0$.
Under $\nu_n^b$ sample uniformly one of the $T$ prefixes. The
probability that a **second** such prefix first differs after
at least $\delta n$ shared letters tends to zero, for every
fixed $\delta>0$. To verify it, prune the tree down to the
$T$ retained prefixes, regarding them as leaves. In a group
of $k\ge2$ of these leaves sharing their first $\lceil\delta n\rceil$
letters, the total child excess below that cut is $k-1\ge k/2$.
Each such parent survives the flat floor and its original child
excess is at least its pruned excess. Thus the number of marked
leaves after summing over these groups is bounded by twice
the sum of the flat restricted excesses from $\lceil\delta n\rceil$
to $i-1$. Its Haar mean is $o(1)$ by (5) with bounded logarithmic
adjustment on this interval. Divide by $\int T\,dm$. If coverage
tends to zero, then for every fixed $b$, $T\to\infty$ in
$\nu_n^b$-probability, yet a uniformly chosen prefix is alone
in its group with probability tending to one. In particular
the number of different prefixes at every fixed positive fraction
below one half diverges under this weighting.

### What remains

The count in (12) concerns actual words and the actual suffix
sets. A lower bound on $L$ and a lower quantile bound there
would give coverage. For the exponential upper tail one must
still control missed cells as the allowance increases. The
summability in (3) suppresses splits in the middle but the
factor $((n+1)/(i+1))^{3/2}$ in (5) prevents carrying the same
estimate back to $i=o(n)$. At higher budgets a further factor
$e^{\theta(s-d_n)}$ enters (4) after scaling. This is the
unresolved part of the argument.

## 4. Finite checks

    python3 -IB branches.py | diff -u branches.txt -

[Program](branches.py) · [Output](branches.txt). Enumerate the
complete words at four nearby budgets when feasible at each
depth through eight. Compare their trie with the independent
histograms from [lifts.py](lifts.py), with no floor, two flat
floors and a rounded curved floor. The weights in (4) and (8)
cancel exactly after multiplying both sides by $3^n$. In
particular a prefix of total $v$ contributes the number of
successful suffix cells at $u=s-v$ in (8). In (4) take the sum
of the counts at all possible first letters minus this number.
The tables agree on all 572 cut and budget cases per identity
over 64,539 enumerated words, counting repeats across budgets.
There are 144 comparisons for the grouping bound after (12).
These are finite identities. No inference about positivity of
the limiting constants uses the small depths.
