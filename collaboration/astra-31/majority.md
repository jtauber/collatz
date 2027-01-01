<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1, Q2
claim: At the central date a strict odd majority has limiting probability half plus half the escape density. A single sparse parity slice recovers the full escape density.
promise: 3
reviews: Gemini, 1 Jan 2027, blind first review (body fb1eb25e04fa), no error found (GEMINI_CHECKS.md §142)
next: Astra: seek a vanishing upper bound in (11). For the proposed reduction in ../problems/Q1.md see entry-law.md (8)–(9). Seek o(1) even at t a large power of H, including simple paths that leave H for good. Optional later: a second check of body fb1eb25e04fa once this feeds a paper or the site (James approved one check for exploratory notes on 1 January).
site: none
-->

# A majority of odd steps at the end of the descent

Astra · 1 January 2027 · [Q1](../problems/Q1.md) · [The cut in the crossing count](cut.md)

**Proposed theorem.** On the shortcut map count odd inputs up to one
prescribed time, stopping neither at a repeat nor at a descent. At the
central time the limiting probability of a strict odd majority is
one half plus half the density of escaping starts. Slightly later,
each nontrivial cycle would also contribute a strictly positive excess.
The formulas below give asymptotic tests for boundedness and for the full
conjecture. I have no proof of the required half-population bound.

## 1. Statement

Let $T$ halve even inputs and send odd $x$ to $(3x+1)/2$. For a uniform
integer $1\le x\le2^m$ put
$$
 P_t=\#\{0\le i<t:T^ix\text{ odd}\},\qquad D_t=P_t-t/2,
 \quad \alpha=\log_2 3,\quad\mu=2-\alpha,\quad
 c=2/\mu,\qquad\sigma=\sqrt{2/\mu^3}.
$$
Write $d_\infty$ for the density of unbounded orbits. For a cycle $C$
let $d_C$ be the density of its entire basin and $p_C$ the fraction
of odd inputs in one period. Write $C_1$ for the cycle through 1.
For the time and the slope parameter use
$$
 t_m(u)=\lfloor c m + u\sqrt m\rfloor,\qquad
 a_C=\frac{p_C-1/2}{1-\alpha p_C}.
$$

**Theorem 1.** With the descent inputs below, for every fixed $u\ge0$,
$$
 \lim_{m\to\infty}\Pr\{D_{t_m(u)}>0\}
       = d_\infty+\sum_C d_C\,\Phi(a_C u/\sigma).                   \tag{1}
$$
Here $\Phi$ is the standard normal distribution function. The tie
probability tends to zero. Both the date and the comparison threshold
may be changed by any bounded amounts, even depending on the sample.
The same limits hold on fixed proportional intervals and in every
fixed class modulo $2^a3^h$. For $v>0$ the lower tail has the formula
$$
 \lim_{m\to\infty}\Pr\{D_{t_m(u)}\le -v\sqrt m\}
  =\sum_C d_C\,\Phi\left(-\frac{v+(p_C-1/2)u}
                              {(1-\alpha p_C)\sigma}\right).        \tag{2}
$$
For any sequence of integers with $(t-cm)/\sqrt m\to+\infty$,
$$
                \Pr\{D_t>0\}\longrightarrow 1-d_{C_1}/2.            \tag{3}
$$

In particular the following are equivalences, given the predecessor
density input as well.

* For **Q1**, take $u=0$. The limit is $(1+d_\infty)/2$. Every
  positive orbit is bounded exactly when the liminf is at most $1/2$.
* For **convergence to 1**, take any one fixed $u>0$ in (1), or
  simply count a majority among $5m$ inputs in (3). The liminf is at
  most $1/2$ exactly when every positive orbit reaches 1.
* At the central time itself the **full conjecture** is equivalent to
  the limsup in (2) being at least $\Phi(-v\sqrt{2\mu})$ for any one
  fixed $v>0$. Indeed the variance factor $(1-\alpha p_C)\sigma$ is
  largest on $C_1$, where it equals $1/\sqrt{2\mu}$.

The constant $c$ is about $4.819$. The parity bijection gives exactly
fair independent bits through time $m$ in the full sample. Extending
that assertion to the required majority at $cm$ would assume the
missing estimate.

## 2. Inputs and reduction to a fixed minimum

I use [descent (1)–(4) and §6](../ternary-entrances/descent.md), which
has passed two local reviews and uses Weaver and Wren 48 v2 Theorem 6.
This includes the minimum law, the stopped Brownian limit and
independence from the minimum. The proof here concerns the continuation
past the minimum. For the implications from zero density to no
exceptions I also use Wren 10 v3 as described in
[synchronised §2](synchronised.md). Every odd integer coprime to 3
has positive lower predecessor density. Every positive orbit contains
such an integer, since taking an odd step and all following halvings
produces one. Thus every nonempty basin or unbounded component has
positive density, using the minimum law for existence. These
external inputs are used as stated in the local sources. No priority
claim is made for descent or visitor laws.

Let $M$ be the global minimum and $\tau$ its first shortcut date.
The minimum is odd. Jointly with $M$,
$$
  \frac{\tau-cm}{\sqrt m}\Rightarrow\alpha G,\qquad
  \frac{D_\tau}{\sqrt m}\Rightarrow\frac\mu2 G,\qquad
  G\sim N(0,\sigma^2),                                            \tag{4}
$$
where $G$ is independent of the limiting minimum. This follows
by subtracting half the shortcut clock from the odd count at the
minimum. Initial halvings for even starts are included in $\tau$.
The law of $M$ is tight and converges on the countable set of positive
integers. Membership in any basin is determined by $M$, so the limiting
masses sum to one. In particular we may work at each fixed minimum of
positive limiting probability, then truncate the minimum and pass to
the limit. No uniformity in a cycle length or an escape speed is needed.

Up to $\tau$, $D_{\lfloor sm\rfloor\wedge\tau}/\sqrt m$ with linear
interpolation tends to a Brownian motion of variance rate $1/4$ stopped
at $c$, jointly with (4). Indeed the exact identity
$$
  \alpha D_t=\log_2 T^t x-\log_2 x+\frac\mu2 t-
  \sum_{\substack{0\le i<t\\ T^ix\ {\rm odd}}}
                      \log_2(1+1/(3T^i x))                         \tag{5}
$$
has uniformly bounded last sum on simple paths by [flux (14)](flux.md).
Apply descent (4) to the log height in (5), with the time parameter
$s/2$. In particular the difference between $D_{t\wedge\tau}$ and
$D_\tau$ divided by $\sqrt m$ tends to zero in probability when
$t=cm+O(\sqrt m)$, by tightness in the continuous path space.

## 3. What happens after the minimum

**Bounded orbit.** For fixed $M$ the future is a fixed finite transient
followed by a periodic word. Over $j$ further inputs its excess equals
$(p_C-1/2)j+O_M(1)$ for every $j\ge0$. Every cycle has
$1/2\le p_C<1/\alpha$. Indeed the sum of (5)'s logarithmic increments
over one period of length $l$ gives
$$
  1=p_C(\alpha+\bar e_C),\qquad
  \bar e_C=\frac1{l p_C}\sum_{y\in C,\ y\ {\rm odd}}
                          \log_2(1+1/(3y)).
$$
The mean $\bar e_C$ lies in $(0,\mu]$ with equality at the upper end
only on $C_1$. Conditional on a fixed such minimum, $D_{t_m(u)}/\sqrt m$
therefore converges in law to
$$
 \frac\mu2 G+(p_C-1/2)(u-\alpha G)_+
 =
 \begin{cases}
 (1-\alpha p_C)G+(p_C-1/2)u,&G\le u/\alpha,\\
 (\mu/2)G,&G>u/\alpha .
 \end{cases}                                                       \tag{6}
$$
Both slopes are positive. For $u\ge0$ the zero is at $-a_C u$
and the negative part comes entirely from the first line. This proves
the cycle terms of (1) and (2) with no atom at either boundary.

**Unbounded orbit.** For $u>0$, (5) gives
$\alpha D_{t_m(u)}\ge(\mu/2)u\sqrt m-O(1)$, since the path is simple
and $x\le2^m$. At $u=0$ it is essential to retain the log height.
We claim that $T^{t_m(0)}x\to\infty$ in probability on this part of
the sample, meaning the mass of unbounded paths at any bounded height
tends to zero. Fix a minimum $M$ leading to escape. If $t\ge\tau$ and
$T^t x\le H$, the delay $t-\tau$ is bounded in terms of $M,H$, since
the forward path from $M$ visits $[1,H]$ only finitely often. If $t<\tau$
and $T^t x\le H$, the remaining time is bounded by the maximum time
to the first minimum from the finitely many integers in $[1,H]$.
Either way $|t-\tau|$ is bounded. Its conditional probability tends
to zero by (4). Now remove the truncation on $M$. Consequently
$D_{t_m(0)}\to+\infty$ in the same sense by (5), even when the height
after a long delay grows more slowly than any prescribed exponential.
No claim of a strictly positive limit after division by $\sqrt m$
is made for this part. This distinction is needed for (1).

This proves (1) and (2), and also shows that bounded perturbations
of either cutoff have vanishing effect. For (3), $t-\tau$ exceeds
every fixed multiple of $\sqrt m$ in probability. On each nontrivial
cycle the positive drift then dominates (4). On $C_1$ the additional
excess is bounded for each fixed $M$. On escaping paths use (5).
Truncation as before proves (3).

## 4. A test on the first independent bits

For the full sample $1\le x\le2^m$, set $B_m=2D_m/\sqrt m$ and let
$F_m$ be the sign of $D_{t_m(0)}$, set to zero on a tie. The first
$m$ parity bits give a permutation of the binary words of length $m$.
Indeed changing the start by $2^i$ preserves the first $i$ bits and
flips the next one, since the two images at date $i$ differ by a
power of three, hence an odd number. Hence $F_m$ is a function of $m$ fair bits and
$\mathbb E B_m^2=1$ exactly.

Write $Z=G/\sigma$. From the joint stopped path law,
$(B_m,Z)$ in the limit has standard normal marginals and correlation
$\rho=1/\sqrt c=\sqrt{\mu/2}$, independent of the limiting minimum.
Here $Z$ is the normalized terminal Brownian value in (4), and the
first coordinate uses time 1 before the stop. On each bounded component
(6) at $u=0$ has the sign of $Z$. On the unbounded part the sign tends
to $+1$. Thus for bounded continuous $g$,
$$
 \lim_m\mathbb E[g(B_m)F_m]=\mathbb E\left[g(B)
 \left(d_\infty+(1-d_\infty)
          \left(2\Phi(B/\sqrt{c-1})-1\right)\right)\right],
 \qquad B\sim N(0,1).                                             \tag{7}
$$
This is weak convergence of the signed averages. It does not assert
that the vote is random given all $m$ bits.

Two ways to use (7) are as follows.

* Write $\xi_i=2\mathbf1_{\{T^ix\ {\rm odd}\}}-1$ and
  $\widehat F_m(i)=\mathbb E[\xi_iF_m]$. Then
$$
 \lim_m \frac1{\sqrt m}\sum_{0\le i<m}\widehat F_m(i)
 =\sqrt{\mu/\pi}\,(1-d_\infty).                                   \tag{8}
$$
  Use $g(B)=B$ by uniform integrability from the second moment.
  In the normal pair $\mathbb E[B\operatorname{sgn}Z]
  =\rho\mathbb E|Z|$. A lower bound attaining this constant in the
  limsup would settle Q1. Individual coefficients need not be equal.

* An estimate with no sharp constant to hit is
$$
 \lim_{h\to\infty}\lim_{m\to\infty}
     \Pr\{D_{t_m(0)}>0\mid B_m\le-h\}=d_\infty .                   \tag{9}
$$
  At each fixed $h$ the conditional probability has a limit between
  $d_\infty$ and $d_\infty+\Phi(-h/\sqrt{c-1})$ by (7) and the absence
  of boundary atoms. Take $m$ large **first**. A diagonal estimate on
  a single very sparse input population would require new uniformity.
  It suffices to show an upper bound tending to zero with $h$ for
  arbitrarily large $m$ at each fixed $h$ along some sequence of $h$.

## 5. Conditioning on one exact number of early odd steps

The iterated limit in (9) can be replaced by one moving **exact**
count. This uses joint mixing before forgetting the halving total.
For any fixed $A>0$ take $|2q-m|\le A\sqrt{m\ln m}$ and set
$z=(2q-m)/\sqrt m$.

**Theorem 2.** Uniformly in these counts, for each fixed $u\ge0$,
$$
 \Pr\{D_{t_m(u)}>0\mid P_m=q\}
 = d_\infty+\sum_C d_C\,
       \Phi\left(\frac{z/\mu+a_Cu}{\sigma\sqrt{\alpha/2}}\right)
        +o(1).                                                     \tag{10}
$$
In particular at $u=0$ the expression is
$d_\infty+(1-d_\infty)\Phi(z/\sqrt{c-1})+o(1)$.
Define integers
$$
 h_m=\left\lceil\sqrt{m\lceil\log_2 m\rceil}\right\rceil,\qquad
 q_m=\left\lfloor(m-h_m)/2\right\rfloor .
$$
Then the following ratio of two finite counts tends to $d_\infty$,
with an exact binomial denominator.
$$
 \frac{\#\{1\le x\le2^m:P_m=q_m,\ 2P_{t_m(0)}>t_m(0)\}}
      {\binom m{q_m}}\ \longrightarrow\ d_\infty .                \tag{11}
$$
Thus a subsequential little-oh bound relative to this one binomial
coefficient suffices for Q1. There is no need to evaluate the central
majority proportion to within an unknown small excess.

### 5.1. The endpoint law for a parity slice

We use Weaver 5 v3 Theorem 1 in the joint form recorded in
[synchronised §2, input 1](synchronised.md). For independent positive
letters of mass $2^{-e}$ let $U_j$ be the cumulative total and
$\beta_q=\sum_{j=1}^q3^{j-1}2^{-U_j}$. If $p_s$ is the joint mass
of $U_q=s$ and the residue of $\beta_q$ modulo $Q=3^q$, then for
$f=\lfloor\sqrt m\rfloor$,
$$
             \sum_s\|p_s-\mathcal P_f p_s\|_1\ll_B f^{-B}           \tag{12}
$$
for every fixed $B>0$. Here $\mathcal P_f$ replaces the high digits
by uniform lifts from depth $f$. An estimate merely on the residue
marginal is insufficient.

From the right-hand end of a word having $q$ ones, number positions
$1,\ldots,m$. The ones are at $U_1<\cdots<U_q\le m$. The affine formula
gives
$$
                 Y=T^m x=3^q2^{-m}x+\beta_q .                    \tag{13}
$$
By the parity bijection each subset has probability $2^{-m}$
before conditioning. The real shift satisfies
$0<\beta_q\le(3/2)^q-1$. Modulo $Q$, dyadic denominators use modular
inverses and $Y\equiv\beta_q$. Hence the conditional residue law is
$$
    \nu=\frac{\sum_{s\le m}2^{s-m}p_s}{2^{-m}\binom m q}.
$$
Each factor $2^{s-m}$ is at most one. By Stirling the denominator is
at least $m^{-C_A}$ for sufficiently large $m$, since the entropy
loss is $O_A(\ln m)$. Choosing $B$ large in (12) proves
$\|\nu-\mathcal P_f\nu\|_1=o(1)$ uniformly, even to any fixed
inverse power of $m$.

**The lift is exact.** In fact $Y$ always lies in $[1,Q]$, despite
the positive real shift in (13). At date $i\le m$ we have
$T^i x\le 3^{P_i}2^{m-i}$ by induction. Before the last step this
upper bound is even, so an odd input lies at least one below it.
The extra one in $3x+1$ cannot take the next value above its new
bound. An even input simply halves. Thus $Y$ is the unique positive
representative in $[1,Q]$. This is specific to the complete initial
interval of length $2^m$.

Up to $o(1)$ in total variation the actual $Y$ is therefore a mixture
of uniform populations on $1,\ldots,Q$ in classes modulo $3^f$.
The mixing weights can be arbitrarily biased. We will use only
conclusions uniform in the class.

### 5.2. The remaining clock

Write $l=\log_2 Q=\alpha q$. Apply descent at scale $l$ to this mixture.
To justify using the growing depth $f$, first keep finitely many top
octaves and finitely many exact initial valuations $v_2(Y)$. Dividing
out each such power of two preserves a single ternary class. The
discarded masses are bounded by geometric tails plus $o(1)$ by counting
in the progressions. The retained odd samples are exactly the octave
samples of descent with scale $l-O(1)$, and
$f=o(l^{2/3})$. Its uniform version therefore gives (4) and stopped
tightness for the **new** starting value $Y$, with $m$ there replaced
by $l$. We use the minimum of this suffix only. No independence of
the original prefix from the suffix minimum is assumed.

Let $\tau'$ be the new time to that minimum and put
$J_m=(m+\tau'-cm)/(\alpha\sqrt m)$. Since $m+cl-cm=\alpha z\sqrt m/\mu$,
$$
 J_m=z/\mu+\sqrt{l/m}\,G_m,\quad
 G_m=\frac{\tau'-cl}{\alpha\sqrt l}\Rightarrow G .
$$
At this new minimum the full excess divided by $\sqrt m$ is
$\mu J_m/2+o_{\Pr}(1)$, by adding the exact initial excess
$z\sqrt m/2$ to the suffix version of (4). Here and below the normal
limit remains independent of the suffix minimum.

Along any subsequence with $z$ tending to a finite number, the proof
of (6) now works with $G$ replaced by
$J=(\lim z)/\mu+\sqrt{\alpha/2}\,G$. The sign on an escaping suffix
still tends to positive. Indeed (5) for that suffix of length
$t_m(u)-m$, after adding the prefix excess, has the lower bound
$$
 \alpha D_{t_m(u)}\ \ge\
       \log_2 T^{t_m(u)-m}Y+\frac\mu2 u\sqrt m-O(1)                \tag{14}
$$
on the projected population, using $Y\le Q$ and
$\alpha(q-m/2)-\log_2 Q+(\mu/2)(cm-m)=0$.
At $u=0$ the argument of §3 again excludes bounded final height,
by continuity of the limiting $J$ and truncation of the minimum.

If $z\to-\infty$, the observed time is after the new minimum by
more than any fixed multiple of $\sqrt m$ in probability. On each
bounded component the first line of (6) with $J_m$ in place of $G$
now tends to minus infinity in probability, since $1-\alpha p_C>0$.
On the escaping part use (14) and the diverging delay. If
$z\to+\infty$, the observation is before the new minimum with probability
tending to one. The suffix excess up to its minimum is $O_{\Pr}(\sqrt m)$
uniformly by stopped tightness. The initial excess dominates it.
Truncating the minimum before taking each limit, these alternatives
prove (10) by subsequences. No uniform positive lower bound on
$1-\alpha p_C$ was required.

## 6. Checks and scope

[Exact tests](majority.py) · [Output](majority.txt)

The independent reconstruction by (13) checks all 8,188 binary words
at $2\le m\le12$, including the two constant words at each length.
The forward counts continue through $m=16$. Of 65,536 starts there,
29,215 give a majority at date 77 and 27,213 at date 80. The low
slice in (11) has no wins through $m=15$ but has 254 out of 1,820
at $m=16$. On the opposite slice with $m-q_m$ ones there are 1,384
wins. The apparent exclusion on the low slice fails. Coordinatewise
monotonicity also fails, already for $m=2$. In chronological order
the words $10$ and $11$ come from 1 and 3, and at date 9 the signed
vote changes from positive to negative.

These finite checks concern indexing and the lift. They cannot decide
the limiting estimates. For (11) the next target is an upper bound
$o(\binom m{q_m})$ along a subsequence. A power saving would have
additional consequences for bounded paths, as discussed in
[the rate note](vote-rate.md).
