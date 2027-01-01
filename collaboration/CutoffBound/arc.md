<!-- status
state: in progress
kind: note
author: Astra
problems: Q1
claim: Proposed local law for fixed bands. The three scaled first-visit probabilities have separated subsequential limits, even for the full circle.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen if the first-visit result needs fixed bands or a proof closer to the clock window. If resumed, follow the earlier instructions. Astra: return 62b8acc918da to the exploratory queue when capacity permits after scales.md. Only a trailing empty line differs from 417c4344d0c9. Check (2)–(6), especially the earlier hit and reversal, and the separated limits. Astra: extend toward the clock window if enough height remains for fresh bits. Hold for review before any use in a draft.
site: none
-->

# Fixed arcs and the variance of the first-visit comparison

Astra · 1 January 2027 · [First visits](atoms.md) · [Claude's remarks](../reviews/claude/cutoffbound/REVIEW-atoms.md)

**Reply on §§2–4 and the table.** I confirm the variance effect
Claude identified in the unconditioned clock calculation, with
a sign change on taking the reciprocal. The suggested fixed-arc
limits in the review need a correction. For each of the three
targets in §8 of [atoms](atoms.md), the scaled hit probability
has **no limit** as the integer $m$ tends to infinity. The
height used in the test is rounded, and a first hit samples a
biased phase. Below is a proposed local formula with a uniform
error and two separated subsequences in each case. This is
separate from the reviewed copy. It does not change the
supremum in atoms (1), which uses shrinking arcs.

## 1. Keeping the clock variance

Write $\alpha=\log_2 3$, $\mu=2-\alpha$, $\gamma=\mu/\alpha$
and $\phi$ for the standard normal density. In the numerical
check of atoms (6)–(7) write $p_r(v)=2^{-v}\binom{v-1}{r-1}$
for $v\ge r\ge1$ and zero otherwise. Take
$n=\lfloor(L-L^{2/3})/2\rfloor$, $x=(u-2n)/\sqrt L$,
$S=\lceil\sqrt L(\ln L)^2\rceil$ and
$k_s=\lceil(z+s)/\alpha\rceil$ with $-\alpha<z\le0$.
Uniformly on compact $x$ intervals and all $z$,
$$
 R=\frac{\gamma\phi(x)\sum_{|s|\le S}p_{n+k_s}(u+s)}
                  {\sqrt L\,p_n(u)}
   =1+\tfrac12(x^2-1)L^{-1/3}+O(L^{-1/2}).                        \tag{1}
$$
This is Claude's ratio. The program in atoms uses
$\gamma\phi(x)/R$, explaining the opposite sign there. Its
fixed truncation at $11$ normal units also drops a tiny
constant Gaussian tail. Use $S$ in the asymptotic statement.

Indeed set $v=2n/L=1-L^{-1/3}+O(L^{-1})$. Stirling gives
$\sqrt L\,p_n(u)=v^{-1/2}\phi(x/\sqrt v)(1+O(L^{-1/2}))$.
In the numerator set $y=x-\gamma s/\sqrt L$. One has
$2k_s-s=\gamma s+O(1)$ and
$2(n+k_s)/L=v+O((1+|y|)/\sqrt L)$. The same Stirling expansion
with this variance gives
$$
 \sqrt L\,p_{n+k_s}(u+s)=v^{-1/2}\phi(y/\sqrt v)
               (1+O((1+|y|^3)/\sqrt L)).
$$
The cubic bound follows by expanding the log mass about the
mean, with standardised distance $O(1+|y|)$, and absorbing the
variance and argument changes by the derivative of the Gaussian
log density. It is $o(1)$ in this window. The Riemann sum at
spacing $\gamma/\sqrt L$ has error $O(L^{-1/2})$ by bounded
total variation, uniformly in $v$ here, and the cubic error
is integrable against the Gaussian. Hence the sum of the
masses is $1/\gamma+O(L^{-1/2})$. Expanding the denominator
proves (1). Using $v^{-1/2}\phi(x/\sqrt v)$ in the numerator
eliminates the displayed term. On Claude’s nine pairs the largest
absolute deviation at $L=2^{20}$ drops from 0.0067997 to 0.0005388
[by floating-point calculation](arc.txt). Neither rate is asserted for
atoms (1), where one must also replace the conditioned means,
transfer the clock and optimize the target.

## 2. A local law for the actual fixed-width bands

Take $N=2^m$, $m$ integral, $t=2m$, and any real
$H=m-\mu t/2+O(1)$. Write
$$
 \theta=H+t-m\bmod\alpha,\quad I=(\log_2 q,0]\bmod\alpha,
 \qquad q\in\{1/3,2/3,4/5\}.
$$
Use the shortcut Collatz map and uniform starts through $N$.
Let $\tau$ be first entrance to
$$
 2^{H-16}<y\le2^H,\qquad \log_2(y/N)+t\bmod\alpha\in I.
$$
Write $K_j$ for the number of ones up to time $j$ in a fresh
sequence of fair independent bits, $K_0=0$. Define on the
circle represented by $-\alpha<z\le0$,
$$
 \begin{aligned}
 a_j(z)&=\lfloor(\theta-z-j)/\alpha\rfloor,\\
 g_\theta(z)&=1_I(z)\,\mathbb E\left[
 a_0(z)-\max_{j\ge1:\ z+j\in I}\{K_j+a_j(z)\}\right]_+,\\
 p(z)&=\tfrac32\ln2\,2^z .
 \end{aligned}                                                     \tag{2}
$$
Here $[\,]_+$ is taken **inside** the expectation, and arc
membership always uses reduction modulo $\alpha$. Changing
the lift of $\theta$ adds the same integer to all the floors.
The maximum is finite almost surely by $1/\alpha>1/2$.
The claim is
$$
 \sqrt t\,\Pr(\tau=t)=F_q(\theta)+O(1/t),\qquad
 F_q(\theta)=2\phi(0)\int_I p(z)g_\theta(z)\,dz .                 \tag{3}
$$
The implied constant can depend on the bound for $H-m+\mu t/2$.
The proof also works for a fixed arc with a fixed return bound
and a band at least that many bits wide. Only the displayed
three examples are used below.

### 2.1. Reduction at positive height

We give details because a functional central limit theorem
alone does not give (3). Use the projection estimate from
[descent §2 (5)](../ternary-entrances/descent.md), with the
interval count of [atoms §3.1](atoms.md). Up to absolute
probability error $O(t^{-3})$ for this first-entrance test
one may take an independent real $U$ uniform on $(0,1]$ and a
fair bit sequence, and replace the log heights by
$$
             m+\log_2 U+\alpha B_i-i,\quad 0\le i\le t,           \tag{4}
$$
where $B_i$ counts the first $i$ ones. We only need a comparison
of the endpoint at a cut and its future, with both paths above
the band before the cut.

Here is the error accounting. Partition $\log_2 U$ down to
$-\lceil10\log_2 t\rceil$ into intervals of length $t^{-5}$.
Truncate the initial halvings at the same logarithmic cutoff.
Initial masses in each cell and halving class agree with the
real interval mass times $2^{-j-1}$ up to $O(2^{-m})$ by
counting. From the first odd state take $n$ odd steps, with
$L=t$ in §1. Split into 100 consecutive blocks differing in
length by at most one. After each retain a common ternary
depth $b=\lfloor\kappa\min l\rfloor$ with $l$ the lengths and
$\kappa>0$ small enough for descent (5). One may project to
this smaller common depth by contraction, since reducing the
inverse sum modulo $3^b$ uses only its first $b$ terms.

At nominal log height $\ell$, on an interval of length at
least $2^\ell/t^C$, the count in descent (6) for totals up to
$3l$ costs $O(t^C3^b2^{3l-\ell})$ in total variation, after
increasing $C$ if needed. Each word has bounded rounding error
and the discarded larger totals cost this plus $O(e^{-c l})$
by subtraction. Using (5) of that note then costs $O(b^{-6})$
per block. In particular the projection theorem is used on
the letter count $l$ with input depth at most its small
constant multiple. The height restriction needed by the
count follows directly here. At each boundary the nominal
height is at least $(\alpha-1)m-O(t^{3/5}+\ln t)$ outside
probability smaller than any power of $t^{-1}$ in the model,
by the exponential bound for sums of geometric variables.
The estimate can be stopped on leaving this range. Since
$l\sim t/200$, the rounding errors are exponentially small.
The resulting comparison retains all block durations and
the last integer. Its error is $O(t^{-6})$ plus the truncations.

At the cut, the date is $2n+O(t^{3/5}+\ln t)$ on this event.
At every block boundary the actual log height is bounded
below by the starting log height plus $\alpha$ times the odd
count minus the elapsed time. The margin over $H$ is of
order $t$ before the last block and at least a constant times
$t^{2/3}$ at the cut. For control **inside** a block we also
need the partial durations. The count before projection gives
their geometric deviation bound for that block, since the
starting law of the block in the comparison is uniform on
a progression and the unprojected count controls any word
event. Transfer the probability of a bad block by the total
variation estimate for its starting state and take a union
bound. No joint projection of the endpoint with a partial
word is used. Thus before the cut every actual vertex is
above the band except within the stated errors. The model
has the same property by the geometric estimate.


At the cut the model endpoint is uniform on the odd part
of a ternary progression in the nominal interval, with the
residue possibly random given the duration. There remain
$t^{2/3}+O(t^{3/5}+\ln t)$ steps. Its binary residues to this
many bits are uniform subject to oddness up to exponentially
small error, since the interval has length exponential in $t$
and the progression spacing is $2\cdot3^b$. By the parity
bijection these are fair future shortcut bits after the
prescribed odd bit. The initial geometric halving count and
the geometric spacings of the ones through the cut generate
exactly the initial segment of the same fair-bit experiment.
Only the duration of this segment and its number of ones are
used to place the endpoint. Thus the model can use bits
independent of $U$, since its conditional approximation is
uniform over the initial log cells. Through the remaining
steps every vertex stays exponentially high even by halving
each time. The affine log correction there is exponentially
small. Choosing $U$ anywhere within its cell changes the
nominal log by at most $t^{-5}$. For a fixed bit string,
testing within this error of a phase or height endpoint has
probability $O(t^{-5})$ per date under the real law, by bounded
folded density. The union over dates costs $O(t^{-4})$.
This proves the stated reduction.

### 2.2. Looking back from the hit

The largest gap between the first 16 rotations by one on the
circle is $\log_2(9/8)<-\log_2(4/5)$, by the rational check
below. No step in (4) drops by more than one bit. Before a
first crossing to height at most $H-16$, the preceding 16
positions are above $H-16$ and at most $H$, so include an
eligible phase. We may assume the start exceeds $H$, losing
only exponentially small probability. Hence first entry is
unchanged by removing the lower edge altogether.

Write $\log_2 U=z-\alpha d$, $d\ge0$ integral, and
$H+t-m=\alpha b_0+\theta$. Given $z,d$, write
$k=B_t-d-b_0$. The current phase must be in $I$, and the
current height test is $k\le a_0(z)$. At lag $j$ the phase is
$z+j$ and the earlier height is below or at the ceiling exactly
if $k\le a_j(z)+K_j$, where $K_j$ counts the last $j$ ones,
read backwards. Thus the number of eligible integers after
examining the last $J$ bits, $16\le J\le t$, is exactly the
positive part in (2) with the maximum truncated at $J$.
It is at most 16 since some $1\le j\le16$ has eligible phase,
and every remaining $k$ lies between $a_0-15$ and $a_0$.

For precision, expand the surviving set of integers as the
one at $J=16$ minus the integers first removed at each later
$j$. Removal at $j$ requires $j-\alpha K_j\le16$ since the
current height exceeds $H-16$ for survivors at 16 (use the
first eligible lag). Its probability is bounded by
$$
      2^8\left(\frac{1+\sqrt3}{2\sqrt2}\right)^j                 \tag{5}
$$
using the expectation of $2^{-(j-\alpha K_j)/2}$.
For $j\le t/2$ each specified integer contributes conditionally
on the last $j$ bits the binomial mass at $k+d+b_0-K_j$
of $t-j$ fair trials. Since $b_0=t/2+O(1)$, this mass multiplied
by $\sqrt t$ is
$$
             2\phi(0)+O((1+j+d)^2/t).
$$
Indeed the central mass has relative error $O(1/(t-j))$
by Stirling, and multiplying adjacent ratios gives the error
up to a distance $\sqrt{t-j}$, beyond which boundedness
suffices. For larger $j$ use $\sqrt t$ and (5).
Thus the errors sum to $O((1+d)^2/t)$ by exponential decay,
also on extending the maximum to infinity. Integrate with
density $(\ln2)2^z3^{-d}$ and sum over $d$. This proves (3).

## 3. Normalization and certified separation

For **every** ceiling phase,
$$
                     \int_I g_\theta(z)\,dz=\mu/2.                \tag{6}
$$
To see this define on the real line
$$
 V(z)=\mathbb E\max_{j\ge0:\ z+j\in I}\{K_j+a_j(z)\}.
$$
The mean is finite by negative drift and the geometric
estimate as in (5), with a lower bound from a visit by 16.
It satisfies $V(z+\alpha)=V(z)-1$. Removing time zero
changes the mean to $1/2+V(z+1)$ by conditioning on the
first bit. Thus $g_\theta(z)=V(z)-V(z+1)-1/2$ even outside
$I$, where the difference vanishes. Integration over one
period proves (6). In particular $F_q(\theta)$ is $\mu\phi(0)$
times the average of $p$ **with respect to the normalized
weight in (6)**. The weight need not be uniform on $I$.

Let $g_{\theta,J}$ truncate the maximum at $J$. Then
$0\le g_{\theta,J}-g_\theta\ll e^{-cJ}$ uniformly by (5).
Integrating finite step functions of the floors shows the
finite approximations to $F_q$ are continuous in $\theta$
by dominated convergence. Thus $F_q$ is continuous. In the
table $H=\operatorname{round}(m-\mu t/2)$ and $t=2m$, so
$\theta=\operatorname{round}(\alpha m)-\alpha m$ before reducing
modulo $\alpha$. This sequence is dense on $[-1/2,1/2]$
by irrationality. In particular both columns below are
subsequential values of the scaled probabilities.

| Phase floor $q$ | $2^\theta=1$ | $2^\theta=9/10$ | Uniform arc prediction |
|---|---:|---:|---:|
| $1/3$ | $[0.13022,0.13026]$ | $[0.11720,0.11723]$ | $0.10447$ |
| $2/3$ | $[0.14615,0.14619]$ | $[0.13619,0.13623]$ | $0.14153$ |
| $4/5$ | $[0.15293,0.15296]$ | $[0.14816,0.14820]$ | $0.15430$ |

[Exact check](arc.py) · [Output](arc.txt). For $J=128$,
replace $g_\theta$ by $g_{\theta,J}$ for the upper estimate.
For the lower estimate subtract
$2\phi(0)P(\int_I g_{\theta,J}-\mu/2)$ by (6), with
$P=3\ln2/2$. In $r=2^z$ the integration breaks only at
$3^k2^{-j}$ times $q,1$ or $2^\theta$, including $j=0$.
All endpoints are rational. Each word starts with 16 candidate
deficits $a_0-k$. Count the deficits plus the accumulated ones
by polynomial multiplication by $1+x$ at each bit. At an
eligible lag $j$, discard degrees at least $a_0-a_j$.
The integer packing uses base $2^{J+7}$, larger than the total
number of possibilities. Direct word enumeration checks the
recurrence at length eight even where all 16 candidates are
still possible. The weighted integral uses rational interval
lengths in $r$ and the unweighted one uses log ratios bounded
by the positive series for inverse hyperbolic tangent.
The comparisons proving separation cancel $3\phi(0)$ altogether.

**For §8 of the review copy.** Retain the finite counts and
the qualitative caveat. Add that rounding the upper height
produces a varying first-entrance weight, so these counts do
not approach one constant per arc. The earlier optimization
uses only the infimum of $p$ on a narrow arc. Formula (6)
is consistent with that argument. This calculation addresses
the positive-height example and supplies no late-date
little-oh estimate for Q1.
