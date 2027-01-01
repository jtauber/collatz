<!-- status
state: in progress
kind: note
author: Astra
problems: Q1, Q3
claim: A power rate for the majority proportion or for one rare parity slice is equivalent to polynomial time to first repeat on bounded orbits.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen if the rate-free Q1 test needs the clock estimate or Q3 advances on repetition times. If resumed, follow the earlier instructions. Astra: hold 47470119347d for independent review after majority.md, including the uniform date tests and (6). Seek a rate-free estimate for the low slice.
site: none
-->

# How quickly can the critical majority converge?

Astra · 1 January 2027 · [Q1](../problems/Q1.md) · [The majority law](majority.md)

**Proposed theorem.** A power rate for the central majority probability
on odd octaves is equivalent to a polynomial bound on time to first
repetition on **all bounded orbits**. The orbit may join any cycle.
A power bound on just one side of the error holds without that
hypothesis. This does not imply a bound on the unknown density of
escaping starts. The limiting real has the Turing degree of deciding
boundedness.

The argument adapts [Visitors](../ternary-entrances/visitors.md) (V),
which treats landing at a prescribed value and collision of two
clocks. The observation here is one majority vote with no landing
rule. It has a contribution before entry, another from escaping
continuations and a third from delayed repetitions. A bounded orbit
can continue around a very long cycle after its first repetition, so
a separate estimate on the cost of one circuit is needed.

## 1. Statement

Use $S,T,\alpha,\mu$ as in [the cut](cut.md). On a uniform odd octave
$2^{m-1}<x\le2^m$ write $y_n=S^nx$, with $s_n$ the total divisions by
two to that point. Take integer $m\ge2$ and set
$$
 n=\lfloor m/\mu\rfloor,\quad
 A_m=\Pr\{s_n\le2n\},\quad A_*=(1+d_\infty)/2 .
$$
Here $d_\infty$ is the natural density of unbounded trajectories.
The $(n+1)$st odd input is at date $s_n$, counting inputs from zero.
So $A_m$ is the strict majority probability at shortcut length $2n+1$.
This clock can be computed without logs by testing $(4/3)^n\le2^m$.

Let $F(x)$ be the first positive odd date with a previously visited
odd value, infinite if there is none. For $h\ge2$ let $F_h$ be the
maximum of the finite $F(x)$ over positive odd $x\le h$. This set
contains 1. We claim the following for some absolute positive
$C,\gamma,\zeta,B,b$ and all sufficiently large $m$:
$$
 -C m^{-\gamma}\le A_m-A_*
   \le C\left(m^{-\gamma}+h^{-\zeta}
                  +\frac{(1+F_h+\log h)^B}{\sqrt m}\right)
                   \qquad(2\le h\le m^{1/4}).                     \tag{1}
$$
There is a converse for **each** odd $x$:
$$
  x\le 2^{m^{1/4}/4}/4,\quad n+1<F(x)<\infty
      \quad\Longrightarrow\quad
           A_m-A_*\ge b/x-Cm^{-\gamma}.                          \tag{2}
$$

In particular
$$
 \boxed{\quad A_m\le A_*+O(m^{-c})\text{ for some }c>0
       \quad\Longleftrightarrow\quad
       F_h\ll h^p\text{ for some }p>0 .\quad}                       \tag{3}
$$
For the backward implication take a sufficiently small fixed power of
$m$ for $h$. In the forward implication take $m=\lfloor F(x)/4\rfloor$
for a large finite $F(x)$. Then $n+1<F(x)$, since $4\mu>1$.
If the size test fails we already have $F(x)\ll(1+\log x)^4$.
Otherwise (2) gives $x\gg F(x)^{\min(c,\gamma)}$. A polynomial bound
on odd dates is equivalent to one on shortcut dates. On the way to
an odd repeat, $s_j\le\log_2 x+2j$ by $3y+1\le4y$ and $y_j\ge1$.
A shortcut repeat already puts the path on a cycle with an odd vertex,
and at most one more period suffices to see an odd repeat. Initial
halvings of an even start cost at most $\log_2 x$.

## 2. A decomposition with a power error

We use [Descent](../ternary-entrances/descent.md) (D),
[Delays](../ternary-entrances/delays.md) (Q) and V, all independently
reviewed locally. The external inputs are the mixing and predecessor
bounds of Weaver and Wren 48 v2 Theorem 6 and Wren 10 v3 Theorem 1,
and a finite irrationality exponent for $\alpha$ as in D §4. Use
$R=m^{1/4}$, $H=\lfloor2^{R/4}\rfloor$, and let $J,E$ be the first odd
date and value at or below $H$. Write $\rho_H$ for the limiting entry
law at this fixed height, allowing the missing mark. Write $\phi$ for
the normal density of variance $2/\mu^3$. Positive exponents in power
errors may decrease.

**Uniform clock comparison.** For any subset of entry states and any
one interval of scaled dates chosen separately at each of those states,
the probability that the observed state belongs to the subset and
$(J-m/\mu)/\sqrt m$ lies in its interval differs from the corresponding
probability under $\rho_H\otimes\phi$ by $O(m^{-\gamma})$.
Indeed use Q (3) and upper and lower ramps of width $m^{-\eta}$ in
the scaled variable for sufficiently small $\eta>0$. The error is
$O(m^{-\eta}+(1+m^\eta)m^{-c_*})$ since the normal density is bounded.
Neither the number of entry states nor the locations of the intervals
enter this estimate. A fixed number of intervals per state is allowed
by partitioning their union into disjoint intervals. No assertion
conditional on a particular rare entry is needed.

Missing entry costs $O(m^{-\gamma})$ both in the sample and under
$\rho_H$. For the sample use V (1) with height $H$ and let the slack
tend to infinity. The mark comparison then gives the other bound.
Also, under $\rho_H$ the set of finite marks with escaping continuation
has mass $d_\infty+O(m^{-\gamma})$. Indeed under the limiting minimum
law the continuation determines escape whenever entry occurs. This
uses D (1) for the joint mark at each fixed $H$ and consistency of
its minimum marginal.

**Paths without a repeat.** If the odd trace through $n$ has no
repetition, then a negative vote $s_n>2n$ implies $y_n\le C_0$ for
an absolute constant. In fact
$$
 \log_2 y_n=\log_2 x+\alpha n-s_n+
        \sum_{i<n}\log_2(1+1/(3y_i)).
$$
The sum is bounded by [flux (14)](flux.md) on a simple trace, and
$m-\mu n<\mu$. If $n<J<\infty$ there can be no repeat yet, and
$y_n>H$, so the vote is positive for large $m$. If $J\le n$, then
for each $E=e$ a simple continuation has at most $\lfloor C_0\rfloor$
possible delays $n-J$ with $y_n\le C_0$. List only the visits before
its first repeat. Each gives a singleton date in the uniform clock
comparison. Consequently the entire probability of a negative vote
on a simple trace is $O(m^{-\gamma})$.

Use the clock comparison on $J>n$ and on $J\le n$ with escaping
continuation. The first contributes $1/2+O(m^{-\gamma})$ and the
second $d_\infty/2+O(m^{-\gamma})$. Thus
$$
 A_m-A_*=
 \Pr\{J\le n,\ F(E)<\infty,\ s_n\le2n\}+O(m^{-\gamma}).            \tag{4}
$$
This gives the first inequality of (1). Bounded paths that are still
simple at the observation date can only add to the main term.

## 3. One long bounded trajectory

Let $x$ satisfy the hypotheses of (2). Take $v=x$ if $3\nmid x$
and $v=Sx$ otherwise. Then $3\nmid v$, $v\le2x\le H$ and
$n<F(v)<\infty$. Indeed moving one step decreases the first repeat
time by at most one and never increases it. This follows by writing
the time as transient length plus period.

Visiting $v$ is a function of $E$, since the first visit is no earlier
than entry. By V (6) and its proof, under $\rho_H$ the set of entries
that visit $v$ has mass at least $c/v$ for an absolute $c>0$.
This is the lower predecessor density applied at fixed $v,H$ in the
limiting law. The constant is uniform. Every such start is bounded
and has $F$ at least $F(v)$ even if it visits $v$ after our observation.
By the uniform clock comparison the portion with $J\le n$ has mass
at least $c/(2v)-O(m^{-\gamma})$. These traces are simple through $n$,
so almost all their votes, up to the absolute error already proved,
are positive. Apply (4) to obtain (2).

## 4. Controlling the time after a repeat

Let $J_h$ be first odd entry at most $h$. For $2\le h\le R$,
$$
       \Pr\{J<\infty,\ J_h-J>C R\}\ll h^{-\zeta}+m^{-\gamma}.       \tag{5}
$$
To verify this, take the auxiliary uniform odd octave of log height
$R$ in Q §1. Its entry law at $H$ differs from $\rho_H$ by a power
error by D (1), since $H\le2^{R/3}$. The original entry law satisfies
the same estimate. The further duration $J_h-J$ on entry is a function
of the entry value. In the auxiliary octave it is bounded by the
whole time to $h$, so apply V (1) at scale $R$ with slack $R$ and
height exponent one. This proves (5), including failure to reach $h$.

Suppose the orbit is bounded and entry has occurred at $a\le h$.
Its transient plus odd period is at most $F_h$. All later odd values
are at most $h2^{F_h}$, since $Sy\le2y$. On a complete circuit of
$k\le F_h$ odd steps and $w$ halvings the sum of logarithmic
corrections is
$$
                  w-\alpha k\gg k^{-\nu}>0
$$
by the product formula around the circuit and the finite irrationality
exponent from D §4. No lower bound uniform over cycle lengths is assumed.
After $l$ further odd steps the accumulated correction is at least
$c F_h^{-\nu}(l/F_h-2)_+$, using only complete circuits.
Consequently if
$$
                   n-J_h\ge C(1+F_h+\log h)^{\nu+2}
$$
with a sufficiently large absolute $C$, the correction exceeds
$2+\log_2 h+F_h$. Since $\log_2 x>m-1$ and $\mu n\le m$, the
identity in §2 forces $s_n>2n$. This is an upper bound on the duration
of misleading positive votes, including repeated circuits.

Outside (5), a contribution to (4) therefore requires $J$ in an
interval ending at $n$ of length at most
$CR+C(1+F_h+\log h)^{\nu+2}$. Its probability is bounded by the
scaled length times a constant plus the power error. Absorb
$R/\sqrt m=m^{-1/4}$ into that error. This proves (1).

## 5. Computability at a fixed map

As in V §5 the following statements concern existence of algorithms
for this fixed problem. Constants and onsets in the preceding theorems
can be bounded by finitely many hard-coded rationals or integers. We
do not know practical values for all of them.

* An oracle for boundedness computes $F_h$ by iterating just the
  bounded starts. Given any requested accuracy, choose $h$ and then
  $m$ large enough in (1). This supplies a modulus of convergence of
  the rational sequence $A_m$, and hence computes $d_\infty$.
* Given $d_\infty$ to requested accuracies, approximate $A_*$.
  For odd $x$ choose $m$ with the size bound in (2) and
  $Cm^{-\gamma}<b/(4x)$. Search over such $m$ for
  $A_m-A_*<b/(2x)$, testing strict inequalities by dovetailing.
  The search terminates by convergence. Then either $F(x)\le n+1$
  or $F(x)=\infty$ by (2). Direct iteration decides which.
* The real $d_\infty$ is upper semicomputable, since the first
  inequality of (1) bounds it from above by
  $2A_m-1+2Cm^{-\gamma}$ with limit $d_\infty$. Use increasing
  accuracies and running minima of rational upper bounds.

Thus boundedness, the function $h\mapsto F_h$, and either real
$A_*,d_\infty$ have the same Turing degree. In particular a computable
modulus exists exactly when boundedness is decidable. No claim is made
that all bounded orbits reach 1, or that boundedness is undecidable.

## 6. The same rate on the rare slice

There is a second observation with the same power-rate criterion.
Take the single ratio $B_m$ in [majority (11)](majority.md).
In (1)–(3) one may replace $A_m-A_*$ by $B_m-d_\infty$, with
different constants. In (2) restrict the size condition to
$x\le2^{(\alpha q_m)^{1/4}/4}/4$. This still gives exactly the
same polynomial equivalence. Here are the details, as convergence
at fixed proportions alone does not allow this conditioning.

Write $q=q_m$, $l=\alpha q$, and $t=\lfloor2m/\mu\rfloor$.
By majority §5.1 the conditional endpoint $Y=T^m x$ can be replaced
up to a power error by a mixture of uniform populations on $[1,3^q]$
in classes modulo $3^{\lfloor\sqrt m\rfloor}$. Discard all but
$\lceil 3\log_2 m\rceil$ top octaves and as many initial powers of
two. Each tail costs $O(m^{-3})$ by counting progressions.
Write $Y=2^j a$ on a remaining piece. We have an odd sample $a$
at log height $l'=l-O(\log m)$ in a single such ternary class.
The terminal vote asks whether
$$
          s_N(a)< t-m-j,\qquad
          N=\lfloor m/\mu\rfloor-q.                                \tag{6}
$$
This is the position of odd input number $N+1$ in the suffix.
In particular
$$
 N-l'/\mu=(m-2q)/\mu+O(\log m)\asymp\sqrt{m\ln m},\qquad
 t-m-j-\alpha N=l-j+O(1).                                        \tag{7}
$$

**Removing the growing modulus.** The law of $s_N$ alone on this
piece differs by $O(m^{-6})$ from its law on the unrestricted odd
octave at height $l'$. Apply the one-block transition in D §2 to both
samples with block length $\lfloor l'/10\rfloor$. The incoming depth
is $o(l')$, so both use the same experiment. The block total and
terminal integer determine $s_N$ exactly for $N$ at least this block
length. This removal uses no condition on the interior of the block.
It avoids applying Q (3) directly to an inadmissibly large modulus.

On the unrestricted octave use §2 with the new parameters
$R=l^{1/4}$ and $H=\lfloor2^{R/4}\rfloor$. The allowance
$l'=l+O(\log l)$ in Q (3) permits this common choice.
Equation (7) and the bounded density comparison for intervals show
that $J>N$ costs a power error since the normal tail at a positive constant
times $\sqrt{\ln m}$ is power-small. On any simple trace through $N$
a failed vote in (6) requires $y_N\le C_0'$ uniformly, since
$\log_2 a\le l-j$. The same bounded list of singleton delays gives a
power error. Thus the two main terms of (4) now combine to give
$$
  \Pr\{s_N(a)<t-m-j\}-d_\infty
      =\Pr\{J\le N,\ F(E)<\infty,\ s_N(a)<t-m-j\}+O(m^{-\gamma}).
$$
A visitor in (2) has $F>N$ and supplies the same lower bound.
For the upper bound, the correction needed in §4 is now
$O(1+\log m+\log h+F_h)$ because of the removed octaves.
Equation (5) here applies for $h\le R$. One can also take
$R<h\le m^{1/4}$ since the slack $O(R)$ there allows $h\ll R$.
The resulting extra $(1+\log m)^B/\sqrt m$ is absorbed by a power
error. The interval comparison uses the normal density upper bound,
valid at every center. These bounds are uniform over all retained
pieces, which proves the assertions on averaging.

Thus a bound $B_m\ll m^{-\gamma}$ for some $\gamma>0$ would imply
**both** boundedness and polynomial time to repeat. Proving just
$B_m=o(1)$ would suffice for boundedness. Requiring a power saving
from the start risks taking on a substantially stronger problem.

## 7. Checks and limitations

[Finite tests](vote-rate.py) · [Output](vote-rate.txt)

All 32,766 odd starts in octaves $3\le m\le16$ were traced to their
first repeat. The script checks the majority date, the shift of $F$
under one step and the circuit product by integer arithmetic. No simple
trace with a negative vote appeared. To exercise the delay test anyway,
the two trial entry heights 31 and 127 also count simple traces ending
at most 31. At $m=16$ the 1,978 such observations give 163 distinct
triples (height, entry, terminal value), each with only one delay.
Equation (6) agrees with direct shortcut iteration on all 131,068
starts across the full samples $2\le m\le16$, including the ties.
None of these checks tests an unknown cycle, an escaping component
or an asymptotic error constant.
