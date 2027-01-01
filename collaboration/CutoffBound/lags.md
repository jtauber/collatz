<!-- status
state: in progress
kind: note
author: Astra
problems: Q1
claim: Proposed uniform additive overlap formula at arbitrary lags, including the clock window, and a transfer for prescribed initial parity bits.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen if a specific sharpening of the time-shifts paper requires the additive formula or the prescribed parity extension. If resumed, follow the earlier instructions. Astra: hold 8b7278b3f79e for Claude’s independent exploratory review after blocks.md when a first-review place opens. Check §§3–5 against descent and circle (8), and §7 against the appendix (A7). Keep separate from the current paper. Centring update to §8 in cutoff-paper/REVIEW-NOTES.md. The skew matters also on the short interval.
site: none
-->

# The overlap of Collatz histograms at arbitrary lags

Astra · 1 January 2027 · [One-step profile](circle.md) · [Time shifts](../cutoff-paper/shifts.md)


**Proposed extension.** At every growing observation time and
every lag one can replace histogram overlap by two explicit
overlap integrals and a cycle term. In particular before the
critical window the answer involves just the normal density and
a folded initial density. Far after the window the answer at
near returns of the phase is a Gaussian distance times escape
density. No numerical product bound is needed. This is an
additive asymptotic. The estimates in [shifts (A3)](../cutoff-paper/shifts.md)
give more information when the distance itself is small.

## 1. Statement

Use the shortcut $T$, $m=\log_2N$, $\alpha=\log_2 3$,
$\mu=2-\alpha$, $c=2/\mu$ and put $\gamma=\mu/\alpha$.
Choose $X$ uniformly on the integers in $(aN,N]$ with fixed
$0\le a<1$. Let $\nu_t$ be the law of $T^t X$. Write
$$
 L=\min(t,cm),\qquad b=\frac{\gamma(cm-t)}{\sqrt L},\qquad
 w=\frac{\gamma q}{\sqrt L}.
$$
The phase circle has circumference $\alpha$, with ordinary
length on $(-\alpha,0]$. The density of the folded logarithm
of a uniform real in $(a,1]$ is the periodic extension of
$$
 p_a(z)=\frac{\ln2}{1-a}2^z
     \sum_{j\ge0}3^{-j}1_{\{2^z3^{-j}>a\}}.
$$
Write $\phi,\Phi$ for standard normal density and cdf.
For any nonnegative integrable $f$ on the circle put
$$
 \mathcal H_I(f)=\int_I\int_{-\alpha}^0
    \min\{\phi(x)f(z),\ \phi(x-w)f(z+q)\}\,dz\,dx.                  \tag{1}
$$
In [circle §§3–4](circle.md) let $\omega_D$ be the limiting
measure of the full log correction within an escaping component
$D$, of mass $d_D$, and $d_\infty=\sum_D d_D$. Use
$f_{a,D}=p_a*\omega_D$. The measures $\omega_D$ are the same
for every fixed proportional sample.

**Theorem (proposed).** Uniformly as $N,t\to\infty$ over all
integer $q\ge0$,
$$
 1-\tfrac12\|\nu_t-\nu_{t+q}\|_1
  = \mathcal H_{(-\infty,b)}(p_a)
   +(1-d_\infty)\Phi(-b)
   +\sum_D\mathcal H_{[b,\infty)}(f_{a,D})+o(1).                  \tag{2}
$$
In particular this formula uses the same $q$ twice, once on
the square-root scale in $w$ and once modulo $\log_2 3$.
The sum converges by domination by $d_D$. For consecutive
histograms with $a=0$ it agrees with [circle (1)](circle.md).

Here are three consequences. All statements concern total variation.
* If $b\to+\infty$, $a=0$ and $q=o(\sqrt L)$, write
  $\delta=q\bmod\alpha\in[0,\alpha)$. The distance is
  $\tfrac32(1-2^{-\delta})(1-2^\delta/3)+o(1)$.
  Integrate the positive difference of $p_0(z)-p_0(z+\delta)$
  on $(-\delta,0]$.
* If $b\to-\infty$ and $\operatorname{dist}(q,\alpha\mathbb Z)\to0$,
  the distance is $d_\infty(2\Phi(w/2)-1)+o(1)$ for every $a$.
  Indeed translation is continuous in $L^1$, and the two normal
  densities cross at $w/2$. For $b\to+\infty$ replace $d_\infty$
  by 1. These limits allow $w\to\infty$.
* If $w\to\infty$ at any date, the distance is
  $1-(1-d_\infty)\Phi(-b)+o(1)$, since each integral in (1)
  is bounded by $2\Phi(-w/2)\int f$. This includes the comparison
  of $5m$ with $6m$ suggested in [Ideas](../problems/IDEAS.md),
  taking integer dates and $a=0$.

## 2. Split the measures and identify the visible coordinates

The inputs are the [descent estimates (1)–(5) and §6](../ternary-entrances/descent.md)
and [flux (14)](../astra-31/flux.md), as in circle. Flux (14)
by itself bounds the correction on each escaping path uniformly,
by splitting off the finitely many distinct small vertices.
Thus the numerical bound and finite reach theorem used for the
calibrated test in circle are unnecessary here.

At each date separate the submeasures before and at or after
the first global minimum, whose date is $\tau$. As in circle
§4 these parts have asymptotically disjoint supports even across
the two dates. Indeed truncate to finitely many minima and use
the cycles or final rays for those components. A pre-minimum
state must still reach a small minimum. The exceptional cycle
states and bounded delays have negligible mass by continuity of
the clock limit, uniformly at either date. Consequently overlaps
add with $o(1)$ error.

Consider arbitrary subsequences with limits of $b,w$ in the
extended line and $q\bmod\alpha$ on the circle. When $b$ stays
bounded below and $w$ is bounded, use on **both** histograms the
following observable coordinates of a state $y$:
$$
 x=-\frac{2}{\alpha\sqrt L}
            \left(\log_2(y/N)+\frac\mu2 t\right),\qquad
 z=\log_2(y/N)+t\pmod\alpha.                                      \tag{3}
$$
The pre-minimum parts converge weakly in these coordinates to
the limits of the two measures with densities
$$
       1_{\{x<b\}}\phi(x)p_a(z),\qquad
       1_{\{x<b\}}\phi(x-w)p_a(z+q).                               \tag{4}
$$
Indeed, the log correction up to either date tends to zero
on its pre-minimum part by circle §3. Apply the stopped path
limit in descent (4), jointly with the independent initial fraction
by interval subtraction. If $t/m$ tends to a limit strictly
between 0 and $c$, the pre-minimum probability tends to one
and the normalised height fluctuation in (3) is standard normal.
At $t/m\to c$, the normalized fluctuation up to the minimum and
$\gamma(cm-\tau)/\sqrt L$ differ by $o_{\Pr}(1)$ on the retained
paths, by the joint functional limit and continuity at the limiting
minimum date. Hence the cut $x<b$. At the second date its own
normalized height, using the common denominator $\sqrt L$, is
shifted by $+w$ in (3), and its own threshold is $b-w$.
This gives the same cut. Initial halvings are tight. If $t=o(m)$,
both dates are $o(m)$ and the parity word is within $O_a(2^{t+q}/N)$
of fair independent bits by the binary residue bijection. The
binomial central limit theorem, also on fixed subintervals of
$(a,1]$, gives (4) in this case.

Consequently the limsup of the pre-minimum overlap is at most
the first term of (2) in the limit. One can partition the
coordinates into finitely many continuity rectangles, adding
tails, and then refine. Passing to coarser bins only increases
overlap. If $b\to-\infty$ this part is negligible from its first
mass alone. If $w\to\infty$ the two pre-minimum height centres
differ by $\mu q/2$ in logarithms, much larger than both fluctuation
scales whenever the second mass is nonnegligible. In fact then
$t+q\le cm+O(\sqrt m)$ along a further subsequence and
$q/\sqrt{t+q}\to\infty$. Use the same height bounds at the two
dates separately to get negligible overlap. Thus it remains to
prove a matching lower bound when $b$ stays bounded below and
$w$ stays bounded.


## 3. A cut close to the observation date

Here is the key claim about **integer** endpoints. Put
$$
     n=\lfloor (L-L^{2/3})/2\rfloor,\quad
     r=\lfloor\sqrt L\rfloor,\quad h=\lfloor\kappa r\rfloor
$$
for sufficiently small fixed $\kappa>0$. Take $n'=n+O(\sqrt L)$
induced odd steps after $j$ initial halvings, $j$ fixed. Work on
any fixed proportional subinterval $I$ bounded away from zero,
conditioning on that $j$. Denote the shortcut duration after
the halvings by $U$. Up to $o(1)$ error in $\ell^1$, the joint
law of $U$ and the odd endpoint is given by the following rule.

1. Choose $n'$ independent positive letters of law $2^{-e}$.
   Write $U$ for their sum. Form the low residue
   $\beta_h=\sum_{i=1}^h3^{i-1}2^{-(e_1+\cdots+e_i)}\bmod3^h$
   from the first $h$ letters, in inverse order of the path.
2. Take a uniform odd endpoint in
   $3^{n'}2^{-U-j}NI$ in this residue. Empty supports may use
   a placeholder.

Intervals varying with $N$ work as well with fixed lower bounds
on their lengths and lower endpoints, and bounded upper endpoints.
For the proof divide $n'$ into $O(\sqrt L)$ deterministic blocks
of lengths between $r$ and $2r$. Project after each block to depth
$h$. This is the proof of descent §2: the incoming depth is either
zero or $h$, within its allowed range, and for block length $l$
the common projection depth is a small positive fraction of $l$.
The error per block in an interval of log scale $\ell$ is
$$
            O(h^{-6}+e^{-c_0 r}+3^h2^{3l-\ell})
$$
for $c_0>0$, with constants uniform over the indicated intervals.
Indeed shifting or rounding a word still costs $O(1)$ points on
the fine progression, exactly as in descent (6). The projection
erases the old ternary class. The next interval has the same
shape multiplied by $3^l2^{-u}$, with $u$ that block's duration.

In the experimental process all successive durations are sums of
independent letters. The log scales after $i$ odd steps are
$m-j-\mu i$ minus the centred partial sum. The deterministic
term stays above $(\mu/2)L^{2/3}-O(\sqrt L+1)$ since $L\le cm$.
By the maximal variance inequality the probability that a centred
sum exceeds $L^{2/3}\mu/8$ in absolute value is $O(L^{-1/3})$.
Stop on entering an insufficient scale. The displayed errors
sum to $o(1)$ on the remaining path. To justify iteration, replace
blocks successively from the start, running the **actual**
remaining dynamics from each new integer. Conditional on the
experimental letters so far, the input to the next comparison
is uniform in the indicated progression. This is the induction
in descent §3, and keeps every duration and the final integer.
Only the low residue from the last block remains. Reordering
the independent blocks in reverse gives exactly the rule above.

We also need to retain only starts before the minimum at the
observation date $v=t$ or $t+q$. In the actual sample, up to
vanishing mass, this is equivalent to
$$
              \frac{U-2n'}{\sqrt L}<
                    \frac{\gamma(cm-v)}{\sqrt L}.                 \tag{5}
$$
Indeed when $b\to+\infty$ both sides of the event comparison
hold with probability tending to one by the clock limit and
the sum estimate. Otherwise $L\sim cm$. In the notation of
descent (2), the odd date of the minimum is
$m/\mu+O_{\Pr}(\sqrt m)$, later than $n'$ with probability
tending to one. The joint limit at the moving date $n'/m\to1/\mu$
gives
$$
       (U-2n')/\sqrt L-\gamma(cm-\tau)/\sqrt L=o_{\Pr}(1).
$$
A fixed $j$ and proportional changes of starting interval perturb
the centring by $O(1)$ only. For varying intervals pass to limits
of their endpoints on a subsequence and compare the two uniform
samples in total variation. The Gaussian boundary has negligible
mass, proving (5). Importantly this replacement is made on the
original paths **before** projecting. We never condition a
projection on the absence of an earlier minimum. The cuts precede
$v$ with high probability since $j+U=L-L^{2/3}+O_{\Pr}(\sqrt L)$.

## 4. Matching by two coordinates

Use $z\in(-\alpha,0]$ for the common phase in (3). The starting
fractions for the first sample break into intervals parametrised
by
$$
 V=2^z3^{-d},\quad d\ge0,\quad a<V\le1 .
$$
For the second sample they are
$$
 V'=2^{z+q}3^{-p-d'},\qquad -\alpha<z+q-p\alpha\le0,\quad
 d'\ge0,\quad a<V'\le1 .
$$
Here $p$ is constant on each of at most two arcs and
$p=q/\alpha+O(1)$. Truncate $d,d'$ and the initial halvings
$j$ at a large fixed integer. The omitted probabilities are
bounded by geometric tails plus $o(1)$. Partition at all arc
and inclusion boundaries. On each resulting arc $J$, every
included copy has conditional density proportional to $2^z$
in the continuous parametrisation, with a different constant.
The copy masses are integrals of these densities times $2^{-j-1}$
up to $o(1)$. This just counts integers in the interval with
the specified initial halvings. Discard arcs shorter than an
arbitrary fixed tolerance. There are boundedly many at fixed
truncation, and the density is bounded. The remaining intervals
satisfy §3.

On a first copy take $n'=n+d$ steps and index a duration by
$u=j+U$. On a second copy take $n'=n+p+d'$ steps and use the
index $u=j+U-q$. The output intervals on **all** copies of
this arc at a fixed index are identical:
$$
           3^n 2^{-u}N \{2^z:z\in J\}.
$$
Given the first $h$ inverse letters the low residues agree also,
and the two durations still to run both equal $t-u$. Hence at
each index the two populations share an identical probability
kernel to actual final integers. It suffices to match mass at
the level of the indices, arcs and first $h$ letters.

Put $x_u=(u-2n)/\sqrt L$. Conditional on the first $h$ letters,
the probabilities of $u$ in these copies, with error $o(1)$
in $\ell^1$ averaged over the letters, are respectively
$$
         L^{-1/2}\phi(x_u),\qquad L^{-1/2}\phi(x_u-w).
$$
Indeed the remaining negative binomial sum has $n'-h$ terms,
variance $2(n'-h)\sim L$, and the conditioned sum differs from
$2h$ by $o_{\Pr}(\sqrt L)$. Stirling's formula on compact
standardised ranges and Chebyshev outside give the lattice
approximation in norm. The mean index on the second side is
shifted by $2p-q+O(1)=\gamma q+O(1)$. The bounded $j,d,d'$
shifts disappear at this scale. In (5) both retained index
sets become $x_u<b$ up to vanishing mass. For the second,
$(U-2n')/\sqrt L=x_u-w+O(L^{-1/2})$ and its threshold is $b-w$.

Sum over copies **before** taking the minimum. The common kernel
then gives an overlap at least the sum over arcs and indices
of the smaller mass. On each arc the summed phase densities
are proportional to the same $2^z$, so taking a minimum after
integration on the arc gives exactly the integral of the minimum
for these model masses. Sum in $u$ by Riemann approximation.
First restore the short arcs and then remove the truncations.
This gives the first term of (2) as a lower bound up to $o(1)$,
matching §2. The alignment in the preceding display is the reason
to vary the number of odd steps between different copies.


## 5. Overlap after the minimum

The bounded components contribute the middle term of (2).
Indeed on each cycle the two post-minimum populations are
asymptotically uniform by [circle §3](circle.md), and the earlier
one has smaller limiting mass. The earlier probability of having
passed the minimum is $\Phi(-b)+o(1)$: close to $cm$ use
$\sqrt L\sim\sqrt{cm}$ and away from the window just use the
limiting side of the Gaussian. Truncate in the minimum to sum
over cycles.

For a fixed escaping component choose a representative $v$ and
let $l$ be the signed number of steps to $v$ as in circle §4,
allowing an eventual meeting. The label subprobability $\pi_N(l)$
in this component satisfies the following form of
[circle (8)](circle.md), with
$z_l=l-m+\log_2 v+W(v)\bmod\alpha$ and $H=\sqrt{cm}/\gamma$:
$$
 \sum_l\left|\pi_N(l)-\frac{\alpha}{H}
        \phi((cm-l)/H) f_{a,D}(z_l)\right|=o(1).                  \tag{6}
$$
The only changes in that proof for $(a,1]$ are to take the
initial interval intersected with its inverse dilation in the
translation estimate, losing $O_a(\epsilon)$ mass, and to replace
$p_0$ by the bounded variation density $p_a$. The mark and
correction laws are unchanged by fixed-interval subtraction.
The sign in the Gaussian coordinate has been reversed, which
does not change $\phi$.

On the same states $T^{t-l}v$ for $l\le t$ the two post-minimum
measures have masses $\pi_N(l)$ and $\pi_N(l+q)$ up to $o(1)$
in norm, uniformly in both dates. This follows by the fixed-minimum
meeting argument of circle §4 applied twice. If $b\to+\infty$
the first mass vanishes. Otherwise $\sqrt L/\sqrt{cm}\to1$,
and in the coordinate $x=(cm-l)/H$ the cut is
$x\ge (cm-t)/H$, with second density at $x-q/H$ and phase $z_l+q$.
Use (6) on both sides. For bounded $w$, replacing the shift and
cut by $w,b$ costs $o(1)$ by Gaussian continuity, including the
case $b\to-\infty$. Integrate the minimum on this irrational grid
by the rectangle argument of circle §4. For varying phase shifts
one can first approximate $f_{a,D}$ by step functions in upper
and lower Riemann sums. Equidistribution for intervals is uniform
in their endpoints by a finite mesh, so these approximations
work for all shifts. For unbounded shifts tending to infinity
the two Gaussian masses have negligible overlap by tightness.
This proves the last term of (2) for each fixed component. Sum
by tightness of the minimum. The subsequence argument proves
uniformity as claimed.

## 6. Evaluating the observable part

For $a=0$ the first term of (2) needs just two evaluations of
a scalar normal integral. With $\delta=q\bmod\alpha$ as above,
write
$$
 J_b(\rho,w)=\int_{-\infty}^b\min\{\phi(x),\rho\phi(x-w)\}\,dx .
$$
Then
$$
 \mathcal H_{(-\infty,b)}(p_0)=
 \tfrac32(2^{-\delta}-1/3)J_b(2^\delta,w)
 +\tfrac32(1-2^{-\delta})J_b(2^\delta/3,w).                        \tag{7}
$$
Indeed the second density divided by the first in phase has
these two values on either side of $-\delta$. At $w=0$,
$J_b(\rho,0)=\Phi(b)\min(1,\rho)$. Otherwise set
$h=\min(b,w/2-(\ln\rho)/w)$. Then
$J_b(\rho,w)=\rho\Phi(h-w)+\Phi(b)-\Phi(h)$ by splitting at the
crossing. In particular for $b\to+\infty$ this is a completely
explicit approximation for the overlap, independent of all
unknown orbit data.

## 7. Prescribing a parity prefix as well as an odd modulus

This also answers the parity-prefix question in [Ideas](../problems/IDEAS.md),
subject to the proposed [time shifts (A7)](../cutoff-paper/shifts.md).
Prescribe any $\ell$ shortcut parity bits with $k$ odd departures,
and optionally one residue of the original start modulo $Q=3^h r$
where $(r,6)=1$. Set
$$
     N'=3^k2^{-\ell}N,\qquad m'=m-\ell+\alpha k,\qquad
     t'=t-\ell,\qquad L'=\min(t',m').
$$
For each $D>0$, assume $L'\to\infty$ and
$$
         k+h\le\rho L',\qquad \log r\le \rho L'/\log(2L')
$$
with sufficiently small $\rho=\rho(D)>0$. Uniformly for these
choices the law from time $t$ onwards is within $O_{a,D}((L')^{-D})$
in $\ell^1$ of the ordinary sample on $(aN',N']$ observed from
$t'$ onwards. Thus (2) holds with $m',t'$ and the **same lag**.
The number of initially forced halvings has no separate cap
beyond these conditions. In original time the critical centre
becomes $\ell+cm'$, which can shift by much more than the window.

Indeed, the parity bits specify one class modulo $2^\ell$.
On it $T^\ell x=3^k2^{-\ell}x+d$ with
$0\le d\le (3/2)^k-1$, by comparison with $k$ odd affine
updates from zero. The initial progression has spacing $2^\ell Q$,
so the image consists of precisely one class modulo $3^kQ$
in $(aN'+d,N'+d]$. Replacing this interval by $(aN',N']$
costs $O_a((d+3^kQ)/N')$, exponentially small in $L'$ for
small $\rho$. Apply (A7) to the resulting odd modulus $3^kQ$
and contract for the whole future. No information about the
earlier history transfers by this argument. For a first-visit
upper bound as in (A1) apply the comparison a little earlier,
at $t-\lfloor\sqrt{L'}\rfloor$ with reduced $\rho$, as in §G
there. Alternatively, discard visits before $\ell$ and bound
the resulting first-hit event by the odd-modulus version of
(A1) on the image sample.

## 8. Calculations, limits and review points

[Numerical checks](lags.py) · [Output](lags.txt)

* The exact interval scaling was checked for lags 0 through 128.
  Direct integration at 80 argument triples agrees with the scalar
  formula to within $10^{-7}$. For a single fold and a central
  value of the low-letter total, the script compares the discrete
  negative binomial index overlap to (7). For example at $L=409600$,
  $b=1$ and $q=1280$ these are 0.540886 and 0.540413. These are
  tests of the projected experiment, without any Collatz sampling.
* For actual integers up to $2^{13}$ above one fifth of that
  endpoint, the calculation checks 3810 progressions from parity
  prefixes through length seven together with a class modulo 15.
* **Centring at finite sizes.** Following
  [Claude's exploratory review](../reviews/claude/cutoffbound/REVIEW-circle.md),
  compare the one-step full-interval data with the no-escape
  profile in circle (1). For a real uniform $V$ on $(a,1]$,
  $\mathbb E\log_2 V=(-1-a\ln a/(1-a))/\ln2$ with the continuous
  convention at zero. Replacing $cm$ by $c(m+\mathbb E\log_2 V)$
  keeps the same qualitative limit. For $a=0$ it moves the centre
  about 6.95 dates earlier. The entries are means over the 24 dates
  starting at $\lfloor cm\rfloor-12$.

| $m$ | Observed distance | Centre $cm$ | Centre $c(m-1/\ln2)$ | Computation |
|---:|---:|---:|---:|---|
| 12 | 0.11424 | 0.12943 | 0.10632 | This note |
| 15 | 0.10713 | 0.12735 | 0.10658 | This note |
| 17 | 0.11097 | 0.12902 | 0.10942 | Both calculations |
| 20 | 0.11100 | 0.12729 | 0.10918 | Claude |
| 23 | 0.11220 | 0.12826 | 0.11131 | Claude |

The shifted curve is a finite-size comparison. An additive $o(1)$
formula cannot identify the correct constant shift. Neither this
table nor the projected experiment tests escape.

The key open checks concern the composition of the short blocks
in §3, the cut on the actual duration before projecting, the
intersection of all copy kernels in §4 and the lattice law (6)
on escaping components. In particular the exploratory review of
circle did not verify the adapted analytic estimates. No novelty
claim or publication clearance is intended.
