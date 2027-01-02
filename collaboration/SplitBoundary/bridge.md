<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A digit test for Q5. All-depth competing letters have summable weighted overlap. At criticality the record constant is below 0.632852 and the entropy correction has lower constant 0.961 nats.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent first review of body c012049a1eff (full §§1–9, (1)–(30); bridge.py & record_limit.py byte-exact; certified depth-19 rational bound c_* < 0.579049 & entropy constant > 1.050218 nats + §9 reversed-walk q_n(b) C checks), no mathematical error found (GEMINI_CHECKS.md §165)
next: On hold: Return if estimates for reversed survival or the last trit become available for the binary test. Astra: try (29)–(30) under the reversed walk (Gemini §165 finite checks suggest fast decay of q_n(0) with P_0^up(E_16)=0.827, needing both e-2k and e+2k) and the last-trit estimate (11) via annulus.md (1). Keep the link to derivative §§3–5 and the surviving suffix tests of entropy §4. For the sharper bound and overlap identity see harmonic.md, pending review. See restart.md for the two tests together, pending review. Optional: a second check of body c012049a1eff before any paper or site transfer (D20270101-07).
site: none
-->

# Ternary prediction along a weighted bridge

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Derivative](derivative.md) · [Entropy](entropy.md)

**Proposed results, awaiting independent review.** Sections 1–5 concern the
upper bound directly. Section 6 studies a necessary condition.
Sections 7–8 give results on overlaps and entropy without
that condition. Section 9 expresses positivity of two limiting
constants as survival of a minimum when prepending letters.

There is an exact test for the matching exponential upper tail using only next-trit probabilities
on the ternary tree. Take the weighted law below, predict the next
trit from the trits already seen and sum the squares of the
deviations from uniformity at each step. Evaluate that sum on a
**Haar unit**, irrespective of the law used for prediction.

* A uniform exponential moment for the sum through the final trit
  is equivalent to the desired upper bound. Even the two means
  bound each other up to absolute factors and additive constants.
* Stop instead after any fixed fraction strictly between zero and
  one of the trits. The same test is then equivalent to a negative
  moment of the critical derivative $D$ of [derivative](derivative.md).
  Tightness up to that point is equivalent to the nonzero alternative.
* Thus under the negative moment hypothesis a failure must be
  visible in the last $\epsilon n$ trits for **every** fixed
  $\epsilon>0$. This gives a separate estimate to attack at the
  terminal end. I have proved neither the negative moment nor
  that estimate.

The second argument starts at (16). For the largest saving
over **all** depths relative to the linear cost $ai$, the tail
after exponential rescaling converges to $c_*\in[0,0.632852)$.
At the actual reduced budgets the sum of competing first-letter
overlaps has a finite weighted integral (17), even if we allow
different winning depths. Weighting each record by its date gives
a lower bound on critical relative entropy of
$u_n-\tfrac12\ln n+0.961$ for all sufficiently large $n$, with
$u_n$ the expected maximum of the information walk. See (24).
For this argument use the notation of §1, the kernel and
translate proof in §6, then §§7–8. The only use of §6's tail
conclusion in §7 is the separate sufficient condition at the
end of §7.3.

## 1. A weighted bridge with positive mass on every unit

Use natural logs and the notation
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad \beta=3/(2\theta),\quad v=\ln4>\theta.
$$
Write $d_i=ai+\beta\ln(i+1)$, $s_i=\lfloor d_i\rfloor$.
For positive letters $e_i$ use $F_e(x)=(3x+1)2^{-e}$, first
map outermost. Write $I_w$ for the image cylinder of a word,
$S_i$ for the partial letter sums, $W_i=S_i-ai$, and
$C_n(x)=\min_{x\in I_w,\ |w|=n}S_n$. Use $m$ for Haar probability
on the 3-adics, $U$ for it conditioned on units, $\mathcal F_j$
for the first $j$ low trits. For a length $n$ word put
$$
 b_n(w)=\max_{0\le i\le n}\{s_n-s_{n-i}-S_i\},\qquad
 Y_n(x)=\sum_{|w|=n,\ x\in I_w}4^{s_n-S_n}16^{-b_n(w)}.            \tag{1}
$$
This integer deficit is nonnegative by the empty prefix. It charges
a word once for its deepest shortfall relative to the curved
boundary. All the sums converge absolutely by the geometric series.
Every unit is reachable by a word of length $n$ by choosing the
first letter of the required parity and, when needed, increasing
it by two to make the remainder a unit. Thus $Y_n$ is positive
on units and zero elsewhere for $n\ge1$.

We record two scalar estimates. Write $b_n^{\max}(x)$ for the
supremum in (1) over words reaching $x$, zero off the units.
The first-crossing cover of [SplitBarrier §1](../SplitBarrier/barrier.md)
gives
$$
 m(b_n^{\max}>t)\ll(1+t)e^{-\theta t}\qquad(t\ge0).
                                                                    \tag{2}
$$
Indeed the rounding moves the boundary by less than one.
For integers $l\ge0$ put
$$
 H_n(l)=3^{-n}\sum_{|w|=n}4^{s_n-S_n}1_{\{b_n(w)\le l\}} .
$$
There are constants $c,C>0$ such that
$$
 \begin{aligned}
 H_n(l)&\le C(1+l)e^{(v-\theta)l},\\
 H_n(l)&\ge c(1+l)e^{(v-\theta)l}\exp(-C l^2/n)
                 &&(0\le l\le (a-1)n/2,\ n\ge1).                 \tag{3}
 \end{aligned}
$$

**Upper bound.** Under independent geometric letters of mean $a$
we have $3^{-n}=\mathbb P(w)e^{\theta W_n}$. Group surviving
words by $h=S_n-s_n+l\ge0$. The probability at one such total
is $\ll(1+l)(1+h)(n+1)^{-3/2}$ by the three-portion estimate of
SplitBarrier (4), allowing a constant for rounding. Equivalently,
the first third survives above $-l-1$, the reversed last third
has sums of centred letters bounded above by $h+\beta\ln(i+1)$
at duration $i$, and the middle third must hit a point.
The remaining factor is
$e^{\theta(s_n-an)}e^{(v-\theta)(l-h)}$. Sum over $h$.

**Lower bound.** Retain only $S_n=s_n-l$. At this total
$b_n\le l$ means precisely that each reversed partial sum at
time $i$ is at most $s_i$. Conditional on the total all
compositions are uniform. In reverse order give a letter $e$
increment $s_n/n-e$. The total is $l$, every increment is
bounded above by an absolute constant and at least $c(1+l)$
indexed rotations have nonnegative partial sums. For $l=0$
rotate at a minimum. For $l>0$ extend the walk periodically
with drift $l$. Its future minimum increases by $l$ in a
period. Each strict increase occurs at a possible start of
such a rotation and has at most the maximum step size.
The rotated words qualify since $i s_n/n\le d_i$ by concavity
and the sums are integral. Rotation averaging thus gives a
fraction $\gg(1+l)/n$. The unconstrained negative binomial mass
at this total is $\gg n^{-1/2}e^{-Cl^2/n}$ by Stirling. In detail
the ratio of the total to $n$ stays in a compact subinterval of
$(1,\infty)$ for large $n$. The exponential rate has value and
derivative zero at $a$ and bounded second derivative there and
on that interval. The displacement is $O(l+\ln(n+1))$.
For finite small $n$ the total is always feasible. This proves (3).

Summing by layers with weights $(15/16)16^{-l}$ gives
$\int Y_n\,dm\asymp1$, using just $l=0$ for the lower bound.
Use the normalised densities
$$
 L_{n,j}=\frac{\mathbb E_U[Y_n\mid\mathcal F_j]}{\mathbb E_U Y_n}
           \qquad(0\le j\le n).
$$
They are martingales in $j$, with $L_{n,0}=1$. We will use the
following convention. A variable denoted $T$ in an inequality
is nonnegative and may depend on $n,j,x$. It has a bound
$U(T>t)\le C e^{-ct}$ uniform over the displayed indices.
It may increase from line to line. There is no claim of an
almost sure bound uniform in $n$.

## 2. A test on the whole tree

At a parent of depth $j<n$ on the unit tree let $p_i$ be the
predicted child probabilities under $Y_n\,dm/\int Y_n\,dm$.
There are $k=2$ children at the root and $k=3$ thereafter.
Define
$$
 b_{n,j}(x)=\frac1k\sum_{i=1}^{k}(kp_i-1)^2,\qquad
 A_{n,j}(x)=\sum_{h=0}^{j-1}b_{n,h}(x).
$$
Here $b_{n,j}$ is a function of the observed parent. It differs
from the word deficit $b_n(w)$. The following comparisons hold
under $U$ with absolute positive constants. Write $X_n=C_n-d_n$.
$$
 \begin{aligned}
 c A_{n,j}-T &\le -\ln L_{n,j}\le C A_{n,j}+T
                                  &&(0\le j\le n),\\
 c(X_n)_+-T &\le -\ln L_{n,n}\le C(X_n)_++T.                     \tag{4}
 \end{aligned}
$$
In the first line the same $T$ can be used at every date $j$
of a given horizon $n$.

**Nondegenerate probabilities.** At the root increase the first
letter by one. This swaps the two unit trits. At any date $j\ge1$
increase the $j$th letter by $0,2$ or $4$. The first $j$ trits
are unchanged and the next trit takes all three values. Indeed
the unit output of the $j$th map is multiplied by $4^{-i}$,
$i=0,1,2$, giving all its lifts modulo nine, and the preceding
prefix is an affine bijection onto its cylinder. The map from
words reaching a specified child to words reaching any other
specified child is injective. For a fixed image two distinct
possible preimages would differ by two or four in that letter
and have different original child trits. The weight decreases
by at most a factor $4^4$, since the deficit cannot increase.
Consequently all the ratios $kp_i$ lie in $[4^{-4},3]$.

**Likelihood comparison.** Under $U$ the ratio $R=L_{n,j+1}/L_{n,j}$
has these $k$ values with equal probabilities. Its conditional
mean is one and its conditional variance is $b_{n,j}$. On this
compact interval Taylor bounds give
$$
 \mathbb E_U[\sqrt R\mid\mathcal F_j]\le e^{-c b_{n,j}},\qquad
 \mathbb E_U[1/R\mid\mathcal F_j]\le e^{C b_{n,j}} .
$$
Thus $\sqrt{L_{n,j}}\exp(cA_{n,j})$ and
$L_{n,j}^{-1}\exp(-C A_{n,j})$ are nonnegative supermartingales
starting at one. Stopping at their first crossing of $e^t$ gives
the first line of (4). The same proof works on any terminal
segment, with the density ratio and the sum over that segment.

**Endpoint comparison.** The cheapest word gives
$Y_n\ge4^{s_n-C_n}16^{-b_n^{\max}}$. Conversely for
$\theta<v'<v$,
$$
 Y_n\le e^{-(v-v')(C_n-s_n)}
        \sum_{|w|=n,\ x\in I_w}e^{-v'(S_n-s_n)} .
$$
The positive part of the logarithm of the sum has a uniform
exponential tail by [SplitBarrier (2)](../SplitBarrier/barrier.md)
with parameter $v'/\ln2$. Use (2), $d_n-s_n<1$ and
$\mathbb E_U Y_n\asymp1$. The negative part of $-\ln L_{n,n}$
also has a uniform exponential tail by its normalisation.
This proves (4).

By [the proposed equivalence in Paper 14 IV §11](../split-paper/HIGH-RECORDS.md)
or [SplitConverse §1](../SplitConverse/converse.md), the requested
upper bound is therefore equivalent to
$$
           \sup_n\mathbb E_U e^{t A_{n,n}}<\infty
                    \quad\text{for some }t>0.                    \tag{5}
$$
For the mean version, $\mathbb E_U(X_n)_+$ is bounded if and only
if $\sum_{j<n}\mathbb E_U b_{n,j}$ is bounded. The latter is a
sum of nonnegative terms. This is also the order, up to additive
and multiplicative constants, of relative entropy **from Haar
units to the weighted bridge**, by (4).

## 3. What the first fraction of the digits detects

Use $D,M^b,M_j^b,h,\tau_b$ from [derivative §§1–3](derivative.md).
Here $h(u)\asymp1+u$ for $u\ge0$ and zero otherwise. The
nonnegative martingale
$$
 M_j^b(x)=\sum_{j,x}e^{-\theta W_j}h(b+W_j)1_{\tau_b>j}
$$
sums over all length $j$ words reaching $x$. Its limit $M^b$
is at most $D$, with equality off the event that **any** word
reaching $x$ ever crosses below $-b$. This event has $U$-mass
at most $(3/2)e^{-\theta b}$. No uniform integrability will be
assumed.

Fix $0<\delta<1$. For $1\le j\le(1-\delta)n$, $k=n-j$, put
$$
 B=S_j-s_n+s_k,\qquad
 b'=\max_{0\le i\le j}(s_n-s_{n-i}-S_i).
$$
Thus $B=W_j+O_\delta(1)$ and $b'\ge\max(0,-B)$. The exact
conditional mean is
$$
 \mathbb E_U[Y_n\mid\mathcal F_j]
 =\frac{15}{16}\sum_{j,x}4^{-B}
                    \sum_{l\ge b'}16^{-l} H_k(l+B).              \tag{6}
$$
Indeed, a surviving prefix leaves floor allowance $l+B$ for
the suffix. Conditional on the specified first $j$ trits, the
input for that suffix is Haar by the affine bijection for this
prefix. Linearity suffices for the different prefixes.

For the upper estimate insert (3) and sum the geometric tail.
The result is at most
$C_\delta\sum_{j,x}(1+(W_j)_+)e^{-\theta W_j}$.
Hence for every $b\ge0$, off the crossing event just described,
$$
 L_{n,j}\le C_\delta M_j^b.                                      \tag{7}
$$
For the lower estimate keep only prefixes with $\tau_b>j$ and
$W_j\le R$ where $R\ge0$. Use the single integer layer
$l=\lceil b+\beta\ln(1/\delta)+2\rceil$ for all of them.
Then $l\ge b'$, $l+B\ge b+W_j$ and $l+B\le b+R+C_\delta$.
When the last bound is at most $(a-1)k/2$, we obtain
$$
 L_{n,j}\ge c_\delta
  e^{-C_\delta(1+b+(b+R)^2/k)}
   \sum_{j,x} e^{-\theta W_j}h(b+W_j)
                   1_{\{\tau_b>j,\ W_j\le R\}}.                 \tag{8}
$$
Both estimates use
$4^{-B}16^{-l}e^{(v-\theta)(l+B)}=e^{-\theta B-(v+\theta)l}$.

### Truncating the heights

Set $b=t$, $R=K\sqrt{jt}$, $1\le t\le\eta j$. For sufficiently
large absolute $K$ and sufficiently small $\eta=\eta(\delta)>0$,
the condition in (8) holds and the mean under $m$ of the discarded
part of $M_j^t$ is $O(e^{-3t})$. The size of $K$ can be chosen
before $\eta$.

Here are details of the tail estimate. For small $z>0$ put
$\psi(z)=\ln\mathbb E_{\mathbb P} e^{z W_1}=O(z^2)$. Stopping
the exponential martingale at $\tau_b\wedge j$ gives
$$
 \mathbb E_{\mathbb P}[e^{z W_j};\,\tau_b>j]
 =e^{j\psi(z)}
   \big(1-\mathbb E_{\mathbb P}
     [e^{zW_{\tau_b}-\psi(z)\tau_b};\,\tau_b\le j]\big)
 \ll (1+b)(z+j^{-1/2})e^{Cjz^2}.
$$
Indeed $W_{\tau_b}\ge-b-(a-1)$, survival through $i$ costs
$O((1+b)/\sqrt{i+1})$, and summing that bound up to $z^{-2}$
gives $\mathbb E_{\mathbb P}\min(1,z^2\tau_b)\ll(1+b)z$.
For $W_j>R$, bound $h(b+W_j)$ by
$C(1+b+1/z)e^{2zW_j-zR}$. Integrate the sum over cylinders,
apply the previous display at $2z$ and take $z=\sqrt{t/j}$.
The prefactor is at most polynomial in $1+t$ since
$j^{-1/2}\le z\le1$. The exponential is at most $e^{(4C-K)t}$.
This proves the assertion.

By Markov, the discarded sum exceeds $e^{-t}$ only with
probability $O(e^{-2t})$. Conditional Fatou gives
$\mathbb E_m[M^t\mid\mathcal F_j]\le M_j^t$. The event that
$M_j^t\le2e^{-t}$ but $M^t>e^{-t/4}$ therefore costs
$O(e^{-3t/4})$. Replacing $M^t$ by $D$ costs $O(e^{-\theta t})$.
All these estimates hold under $U$ by increasing the constants.
Now $(t+R)^2/k\ll_\delta t$, so (8) gives, for $t\ge1$,
$$
 \sup_{n,\ 0\le j\le(1-\delta)n}
 U(-\ln L_{n,j}>C_\delta t)
       \le U(D\le e^{-t/4})+C_\delta e^{-c t}.                    \tag{9}
$$
For $t>\eta j$ use the deterministic bound $L_{n,j}\ge4^{-4j}$
from §2. This also covers $j=0$.

## 4. A separation of the two remaining estimates

Take $j_n=\lfloor\rho n\rfloor$ with $0<\rho<1$. For $t\ge1$,
(7) with $b=t$ and $M_{j_n}^t\to M^t\le D$ gives
$$
 U(D\le e^{-t})\le
 \liminf_{n\to\infty} U(L_{n,j_n}\le 2C_{1-\rho}e^{-t})
                       +\tfrac32 e^{-\theta t}.                  \tag{10}
$$
This works on any unbounded subsequence tending to infinity.
By (4), (9) and (10), each of the following properties of
$A_{n,j_n}$ holds exactly when the corresponding property holds
for $(-\ln D)_+$ under $U$.

* Tightness, equivalently $D>0$ almost surely on units.
* A bounded first moment.
* A bounded exponential moment of some positive order, equivalently
  $\mathbb E_U D^{-q}<\infty$ for some $q>0$.

For the last two statements integrate the tail bounds, decreasing
the order in the exponential case. In the reverse implication
from a bounded first moment on a subsequence, use Fatou on the
liminf in (10). The same subsequence criterion holds for tightness
and exponential moments. If $D=0$ a.s., (7) at fixed $b$, followed
by $b\to\infty$, gives $L_{n,j_n}\to0$ in probability. In that case
$A_{n,j_n}\to\infty$ in probability by (4).

In particular, for **one** choice of $\rho$ the two estimates
$$
 \mathbb E_U D^{-q}<\infty,\qquad
 \sup_n\mathbb E_U
      \exp\left(q\sum_{j=j_n}^{n-1}b_{n,j}\right)<\infty
                      \qquad\text{for some }q>0                 \tag{11}
$$
are jointly necessary and sufficient for (5). Use nonnegativity
in one direction and Cauchy–Schwarz in the other, decreasing the
exponent as needed. If true, they hold for every fixed $\rho$,
possibly with different exponents. The same separation holds for
the mean problem. In particular a bounded mean loss at the
terminal end would suffice for the mean version given
$\mathbb E_U(-\ln D)_+<\infty$.

The proof makes the difficulty at that end explicit. In (8)
the exponent contains a cost of order $jt/(n-j)$ for the
truncation used here. When $n-j=o(n)$ the surviving prefixes
near height $\sqrt j$ can cease to help. One needs the smaller
heights on the scale of the *remaining* length, or a separate
bound on the sum of prediction errors in (11).

## 5. Exact small cases and finite prediction errors

Run `python3 -IB bridge.py` in this directory and compare
[the output](bridge.txt). The [calculation](bridge.py) uses
the sum $F_{n,l}(x)$ in (1) with the penalty replaced by
$1_{\{b_n\le l\}}$. Use zero at negative allowances,
$F_{0,l}=1$ for $l\ge0$, and $F_{n,l}=F_{n,s_n-n}$ above
that cap since $s_i\ge i$. With $d=s_n-s_{n-1}$ we have
$$
 F_{n,l}(y/2)=\tfrac14 F_{n,l+1}(y)
       +4^{d-1}1_{\{y\equiv1\bmod3\}}
                       F_{n-1,l+1-d}((y-1)/3),\quad l\ge0 .
$$
Increase the first letter by one or prepend a one. At the cap
one circuit of the units multiplies the starting term by
$4^{-2\cdot3^{n-1}}$ and adds a known affine term. Close this
circuit first and compute successive rows downwards. Take the
mixture with weights $(15/16)16^{-l}$ as in (6), accumulating
the entire remaining weight on the last row.

As an independent check, expand the prefix by its actual first
letter. With $j$ trits specified, the new argument repeats
after $2\cdot3^{j-1}$ letters in the outer exponent. The suffix
floor saturates once $l+e-d\ge s_{n-1}-(n-1)$, so an infinite
tail is a geometric series. On reaching the end of the specified
prefix use the full Haar mean of the suffix row. For $n\le4$
all **646** comparisons of these rational conditional means
against averages over lifts agreed exactly, including all
allowances up to the cap and $1\le j\le n$. The integer budgets
in the test are computed using floating point.

The table uses floating point through depth ten. The columns
after the budget are the mean of $Y_n$ on units, the mean
prediction losses $A_{n,\lfloor n/2\rfloor}$ and
$A_{n,n}-A_{n,\lfloor n/2\rfloor}$, the mean and maximum of
$A_{n,n}$, the relative entropy in §2 and the least likelihood
ratio for one trit. The two mean losses at depth ten were
$0.372687$ and $0.454344$. These are exhaustive finite averages.
They give no control of a supremum over depths.

## 6. A pointwise tail in the nonzero case

The next estimates concern the derivative in (11). They use
[derivative (8)](derivative.md), so are conditional on that
proposed proof. Assume in §6 that $D>0$ $U$-a.s.
This condition is necessary even for positive coverage along
one unbounded subsequence. The pointwise and conditional tails
below use it. The competing-letter bound in §7 does not.

For $s\in\mathbb R$ write
$$
 F(s)=\int(D\wedge e^s)\,dm,\quad f(s)=e^s m(D>e^s),\quad
 Y=\theta(e-a),\quad G(s)=\mathbb E_{\mathbb P}F(s+Y)-F(s).
$$
Here $e$ has the critical geometric law. This $F$ uses a
logarithmic argument. Write $\sigma^2=a(a-1)$ and
$$
 d_e(x)=1_{\{2^ex\equiv1\bmod3\}}e^{-\theta(e-a)}D((2^ex-1)/3).
$$
Set inadmissible terms to zero without evaluating the argument.
In §6 the argument $x$ on $d_e(x)$ distinguishes the branch
from the real-valued budget of §1. Then $D=\sum d_e$ a.s.
By change of variables, Tonelli and derivative (8),
$$
 \begin{aligned}
 G(s)&=\int\left(\sum_e(d_e\wedge e^s)-(D\wedge e^s)\right)dm
                \ge0,\\
 \int_{\mathbb R}G(s)\,ds
       &=\int\sum_{d_e>0}d_e\ln(D/d_e)\,dm
         =\theta\sigma^2/2.                                      \tag{12}
 \end{aligned}
$$
Indeed allocate $(d_e/D)(D\wedge e^s)$ to term $e$ wherever
$d_e>0$, and integrate the nonnegative difference.

**Claim.** With no moment assumption beyond nonvanishing,
$$
                  \lim_{T\to\infty} T m(D>T)=1/\theta.           \tag{13}
$$

To see this, put $K(u)=\mathbb E_{\mathbb P}(u+Y)_+-u_+$.
It is nonnegative by centring, positive near zero, and has
exponential tails. Its integral is $\theta^2\sigma^2/2$ by
integrating separately on the two half-lines. Since $F'=f$
almost everywhere and $K''$ is the law of $-Y$ minus a point
mass at zero, in distributions
$$
 (K*f)'=G,\qquad K*f(s)=\int_{-\infty}^s G(v)\,dv.               \tag{14}
$$
All convolutions are justified by $0\le f\le F$, $F(s)\le e^s$
and $F(s)\le s/\theta+a$ for $s\ge0$ by derivative (9).
These bounds and dominated convergence at $-\infty$ fix the
integration constant. Both sides of the second identity are
continuous. Since $f(s-u)\ge e^{-u} f(s)$ for $u\ge0$, (14)
and positivity of $K$ near zero bound $f$ uniformly.

Take any sequence $s_i\to\infty$. A subsequence of the translates
$f(s_i+\cdot)$ has a bounded weak-star limit $g$ against $L^1$
tests, by separability. The translates of $G$ tend to zero in
local $L^1$ by (12). Differentiating its definition in distributions
gives $\mathbb E_{\mathbb P}g(\cdot+Y)=g$. All smoothings of $g$
by smooth compactly supported kernels are bounded continuous
solutions of this equation.

For each such solution $h$, iterate the equation $l$ times.
The laws of the sum of $l$ letters and of the same sum plus
one have total variation $O(l^{-1/2})$. Indeed the negative
binomial masses are unimodal by successive ratios, so the
distance equals the largest mass, bounded by the local estimate
in §1. Thus $h(x+\theta)=h(x)$. The one-step equation now yields
$h(x-\theta a)=h(x)$. The number $a$ is irrational. Otherwise
$a=p/q$ in lowest terms gives
$p^p=3^q q^q(p-q)^{p-q}$, which forces $q=p-q=1$ by coprimality
with $p$, an impossibility. The two periods therefore force a
constant. Taking an approximate identity shows $g$ is constant
a.e. By (14) and (12) the constant is $1/\theta$.

All translates thus converge weak-star to this constant.
For $0\le u\le\epsilon$,
$e^{-u} f(s+u)\le f(s)\le e^u f(s-u)$. Average the bounds and
let $\epsilon\downarrow0$ to obtain (13), even at possible atoms.

### What the large values predict

For every fixed $j$, let $Z_j=\sum_{j,x}e^{-\theta W_j}$ and
$D_j=\sum_{j,x}W_j e^{-\theta W_j}$. On every depth-$j$ cell,
$$
 \begin{aligned}
 \mathbb E_m[D\wedge e^s\mid\mathcal F_j]
       &= Z_j F(s)+D_j+o(1),\\
 e^s m(D>e^s\mid\mathcal F_j)&\longrightarrow Z_j/\theta.       \tag{15}
 \end{aligned}
$$
Indeed, truncate each length-$j$ branch of $D$ separately.
The increase over truncating the sum is nonnegative, with
integral $\mathbb E_{\mathbb P} F(s+\theta W_j)-F(s)\to0$.
This uses (13), centring and the Lipschitz bound on $F$.
So the increase has conditional mean tending to zero on every
fixed cell. The new conditional mean is
$\sum_{j,x}e^{-\theta W_j}F(s+\theta W_j)$. Use (13) again
and dominated convergence, summing with weights
$|W_j|e^{-\theta W_j}$, to get the first line. Differences at
$s$ and $s\pm\epsilon$ followed by the same averaging argument
give the second. In particular the first $j$ trits conditioned
on $D>T$ tend in law to the original critical code.

There is an averaged version for growing $j$. For any $s$ and
$w>0$ condition by the weight
$(D\wedge e^{s+w})-(D\wedge e^s)$. Its projected density before
normalisation differs in $L^1(m)$ from
$Z_j(F(s+w)-F(s))$ by $O(\sqrt j)$, uniformly in $s,w$.
Indeed each separately truncated conditional sum differs from
$Z_j F(s)$ in $L^1$ by at most
$\|f\|_\infty\mathbb E|\theta W_j|$, and its excess over the
true conditional mean has at most the same integral. Apply this
at both endpoints. Consequently for $s,w\to\infty$ and $j=o(w^2)$
the normalised projection tends in total variation to the
depth-$j$ critical code. This uses a window of log heights.
It makes no growing-depth assertion at a single cutoff.

## 7. Competing first letters over all depths

Here the hypothesis on $D$ can be **dropped**. The kernel $K$
in §6 depends only on the ordinary one-step walk. This section
uses neither the derivative martingale nor any review of that
argument.

Use log heights and define the record
$$
 A(x)=\sup_{i\ge0}\theta(ai-C_i(x)),\qquad C_0=0,\qquad
 g(s)=e^s m(A>s).
$$
This $A$ has no subscripts and differs from the sum in §2.
A first crossing above $s\ge0$ costs at most $e^{-s}$ under
$m$ by the geometric change of measure at the crossing.
Indeed, sum the Haar cylinder masses for the first-crossing
words, each bounded by $e^{-s}$ times its word probability.
Thus $0\le g\le1$ and $g(s)=e^s$ for $s<0$. Put
$$
 H(s)=\mathbb E_{\mathbb P}g(s+Y)-g(s),\qquad
 Tz=4z+1 .
$$
For $s\ge0$ let $N_s(x)$ count the positive letters $e$ such
that $2^ex\equiv1\bmod3$ and
$A((2^ex-1)/3)>s+\theta(e-a)$. By considering the first letter
of a successful word,
$$
 H(s)= e^s \int (N_s-1)_+\,dm\ge0,\qquad s\ge0.                 \tag{16}
$$
This uses the actual union, including multiplicity in its first
moment. In particular $e^{-s}H(s)$ is nonincreasing there.

**Unconditional bounds.** There is $0\le c_*\le1$ such that
$$
 \begin{aligned}
 g(s)&\to c_* ,\\
 \int_0^\infty(1+s)H(s)\,ds&<\infty,\\
 \int_0^\infty(1+s)e^s\sum_{k\ge1}
       m\{A(z)>s,\ A(T^kz)>s+2k\theta\}\,ds&<\infty.             \tag{17}
 \end{aligned}
$$
The last estimate takes all shifts and allows different winning
depths for the two costs. It uses the smaller budget for the
second branch.

**Proof.** Set $P=K*g$ with the kernel of (14). Distributionally
$P''=H$, by $K''=\mathcal L(-Y)-\delta_0$. Thus $P$ is convex
on the positive axis. It is bounded and nonnegative. It decreases
to a finite limit and its derivative increases to zero.
Consequently
$$
 P(s)-P(\infty)=\int_s^\infty(t-s)H(t)\,dt\qquad(s>0).
$$
Use boundedness near zero to obtain the middle assertion of (17).
The translate argument of §6 applies directly to $g$ since the
translates of $H$ vanish locally in $L^1$ at $+\infty$.
Every weak-star limit is the constant
$c_*=P(\infty)/\int K$, and monotonicity of the underlying tail
gives ordinary convergence. This proof allows $c_*=0$.

For the last assertion of (17) consider $x=F_1(z)$ at level
$s+\theta(a-1)$. Whenever letter one succeeds, every additional
success of letter $1+2k$ contributes one to the excess in (16).
The corresponding inputs are $z$ and $T^kz$. The Jacobian factor
is $1/3$, giving
$$
 e^s\sum_{k\ge1} m\{A(z)>s,\ A(T^kz)>s+2k\theta\}
     \le 3e^{-\theta(a-1)}H(s+\theta(a-1)).
$$
In particular, at one specified depth $i$ we may replace the
two events by $C_i(z)<ai-s/\theta$ and
$C_i(T^kz)<ai-s/\theta-2k$. We can even take the union over $i$.
The bound is absolute. [Occupation §5](occupation.md) asks for
overlap **relative to the mass at a fixed depth**, and includes
budgets reaching $d_i$ up to a constant. These are crucial
differences. In particular (17) does not give that estimate.

### 7.1. The time needed for a record

Let $A^{(n)}$ restrict the supremum to $i\le n$ and
$g_n(s)=e^s m(A^{(n)}>s)$. At every sequence $s_n/\sqrt n\to x>0$
one has, writing $\Phi$ for the standard normal distribution function,
$$
 \begin{aligned}
 g_n(s_n)&\longrightarrow 2c_*\,\Phi(-x/(\theta\sigma)),\\
 n^{-1/2}\int e^{A^{(n)}}dm&\longrightarrow
                   c_*\theta\sigma\sqrt{2/\pi}.                  \tag{18}
 \end{aligned}
$$
This identifies the constant in [entropy (2)](entropy.md) on
the actual union side at the critical law.

Here are details. Put $H_l(s)=\mathbb E g_{l-1}(s+Y)-g_l(s)$ for
$l\ge1$, $s\ge0$. This is (16) with a suffix of length at most
$l-1$, so $0\le H_l\uparrow H$. Write $R_i=s+\theta W_i$,
$\tau=\inf\{i:R_i<0\}$, and use $\mathbb E_s$ for the walk from
$s$. Subtract the recursions for $g$ and $g_n$ and stop on
entering the negative half-line, where the difference is zero.
For $s\ge0$ this gives
$$
 g_n(s)=g(s)-\mathbb E_s[g(R_n);\,\tau>n]
   +\mathbb E_s\sum_{0\le i<n\wedge\tau}(H-H_{n-i})(R_i).         \tag{19}
$$

The last term tends to zero **uniformly** in $s\ge0$.

* The expected visits before $\tau$ to $[j,j+1)$ are
  $O(1+j)$ for integers $j\ge0$, uniformly in the initial height.
  From any visit there is a fixed positive probability of a fixed
  number $b$ of consecutive downward steps, moving below $j-1$
  or exiting. From a nonnegative position below $j-1$ the chance
  to exit below zero before returning to $[j,\infty)$ is at least
  $1/(j+\theta(a-1))$ by stopping the mean-zero walk between the
  two levels. The lower overshoot is bounded by $\theta(a-1)$.
  Stopping is justified by a geometric time bound for a run of
  downward steps at fixed $j$, and the integrable upper overshoot.
  Count trial visits separated by at least $b$ steps. The number
  of visits is at most $b$ times the number of trials, which has
  mean $O(1+j)$ by the preceding success bound.
* The contribution of large $j$ is uniformly small. Indeed
  $\sum_{j\ge1}(1+j)\sup_{[j,j+1)}H<\infty$ by (17) and
  monotonicity of $e^{-s}H(s)$, comparing with the preceding
  interval.
* On bounded intervals $H-H_l\to0$ uniformly. For $s\in[0,B]$
  bound the difference of excess counts by the number of
  successes missed at the finite horizon. For each fixed first
  letter, a missed success requires some suffix depth $r\ge l$
  with $C_r<ar+a-1$. The sum of the probabilities for $r\ge l$
  tends to zero by the one-sided barrier bound
  $O((1+\ln(r+1))(r+1)^{-3/2})$. Large first letters cost a
  summable geometric tail by the first-crossing cover. The
  outside factor $e^s$ is bounded.
* For $n-i$ larger than a fixed cutoff, use this uniform convergence
  and the visit bound on a fixed compact interval. For the last
  finitely many $i$, the probability to be in that interval
  is $O_B(1/\sqrt n)$ by the local estimate without killing.

This proves the claim about (19). At $s=s_n$ the probability
$\Pr_{s_n}(\tau\le n)$ tends to $2\Phi(-x/(\theta\sigma))$ by the
functional central limit theorem and Brownian reflection. Since
$\Pr_{s_n}(0\le R_n\le B)=O_B(n^{-1/2})$, (19) proves the first
line of (18). Finally $g_n(s)\le\Pr_s(\tau\le n)$ by the
first-crossing cover. At $s=x\sqrt n$ the latter is at most
$\min(1,\theta^2\sigma^2/x^2)$ by the maximal inequality.
Integrate in $x$ and use
$\int e^{A^{(n)}}dm=1+\int_0^\infty g_n(s)\,ds$ for the second
line. No independence of different word images is used.

### 7.2. Decreasing upper bounds on the constant

Set $\lambda=\theta\sigma$, $K_0=\lambda^2/2$ and let
$\Delta_n=g_n-g_{n-1}$. Then
$$
 J_n=\int_0^\infty(s+\theta a)\Delta_n(s)\,ds
       \quad\text{is nonincreasing,}\qquad
 J_n\longrightarrow K_0c_* .                                    \tag{20}
$$
In particular the limit in (18) is subject to computable upper
bounds without any limiting regularity assumption.

Indeed $\Delta_{n+1}(s)\le\mathbb E\Delta_n(s+Y)$ for $s\ge0$
since $H_{n+1}\ge H_n$. All differences vanish at $s<0$.
On changing variables, the multiplier at $t\ge0$ becomes
$$
 \mathbb E[(t-Y+\theta a)1_{\{Y\le t\}}]\le t+\theta a .
$$
For this inequality, the omitted conditional mean of $Y-t$
given $Y>t$ is at most $\theta a$ by the geometric memoryless
property and rounding. The same proof with multiplier one
shows that $I_n-I_{n-1}$ decreases for $I_n=\int e^{A^{(n)}}dm$.
Hence by (18), taking averages forward and backward over a fixed
small fraction of the index and then shrinking the fraction,
$$
 \sqrt n\,(I_n-I_{n-1})\longrightarrow c_*\lambda/\sqrt{2\pi}.
                                                                    \tag{21}
$$

To identify the limit in (20), average $J_1,\ldots,J_n$.
The sum telescopes to $\int_0^\infty(s+\theta a)g_n(s)\,ds$.
Under $s=x\sqrt n$ we may integrate the limit (18) also with
weight $x$. Indeed the first-crossing cover and the nonnegative
submartingale $e^{-\theta W_i/\sqrt n}$ give
$g_n(x\sqrt n)\le C e^{-x}$ since the step is centred and
bounded below. Thus the average tends to
$c_*\int_0^\infty 2x\Phi(-x/\lambda)\,dx=c_*K_0$.

For a finite check, (20) is the increment in the Haar mean of
$(A^{(n)}+\theta a-1)e^{A^{(n)}}$. The
[rational calculation](record_limit.py) gives
$$
                         c_*<0.632852.                            \tag{22}
$$
Run `python3 -IB record_limit.py` here and compare the
[output](record_limit.txt). The recurrence for minimum costs
uses $C_n(y/2)=\min(C_n(y)+1,1+C_{n-1}((y-1)/3))$, with the
second choice only for $y\equiv1\bmod3$. Two circuits suffice
since any extra complete circuit costs its positive length.
Compare the stored maximum with the new score at each lift.
For $n\le12$ rational log bounds separate all possible record
levels $\theta(aj-u)\ge0$. At such a level use
$$
              e^{\theta(aj-u)}=3^j(a-1)^{u-j}/a^u.
$$
This avoids numerical exponentiation. The bracket for $a$ and
the log bounds use the positive series for
$2\operatorname{atanh}((x-1)/(x+1))$ with geometric remainder.
The two rational bounds at depth twelve give
$632851<10^6J_{12}/K_0<632852$. Separately, the first-letter
recursion of [entropy.py](entropy.py) agreed to $10^{-11}$
at every cell through that depth. The strict comparison in (22)
uses only the rational calculation.

### 7.3. Relation to the limit for minimum costs

Use $L$ from [boundary (3)](boundary.md) and $r=e^{-\theta}$.
For $n\ge1$ a new record can rise by at most $\theta(a-1)$ by
truncating the last letter. Hence
$$
 I_n-I_{n-1}\le(1-e^{-\theta(a-1)})
                 \int e^{\theta(an-C_n)}dm .
$$
The integral is $(1-r)M_n$ in that note, with zero integrand off
units. Applying its proposed limit and (21) gives
$$
             L\ \ge\
   \frac{\theta\sigma^2 c_*}{2(1-r)(1-e^{-\theta(a-1)})}.         \tag{23}
$$
In particular a strictly positive record constant suffices for
a positive minimum-cost limit. The converse and the step from
positive $L$ to coverage remain open.

There is a sufficient condition for $c_*>0$ in terms of §6.
Assume $D>0$ on units a.s. and
$\int_0^\infty sG(s)\,ds<\infty$ for the **truncation** defect
of (12). By (14),
$$
 (K*f)(s)=K_0/\theta-\int_s^\infty G(t)\,dt .
$$
Integration from zero to $s$ gives $F(s)=s/\theta+O(1)$.
Indeed $K*F-K_0 F$ is bounded since $F$ is Lipschitz and $K$
has finite first absolute moment. This also proves the converse
from bounded error to the finite moment, since $G\ge0$.
On $A\le s$ we have $D=M^{s/\theta}$ by derivative (3).
Therefore at fixed $b>0$
$$
 F(s+b)\le h(s/\theta)+e^{s+b}m(A>s)
                \le s/\theta+a-1+e^b g(s).
$$
Take $b$ large enough to force $\liminf g(s)>0$.
The extra moment is open. The unconditional integrable first
moment of $H$ in (17) concerns a different defect.

## 8. Charging the record at its date

This application of §7 is unconditional. Use the critical word
law, its output $X$ and the notation of [entropy §§1–4](entropy.md).
Thus
$$
 L_n=\max_{j\le n}(-\theta W_j),\qquad u_n=\mathbb E L_n,\qquad
 R_n=\ln Z_n(X),\qquad K_n=\mathbb E R_n ,
$$
including date zero in the maximum. Here $K_n$ for $n\ge1$ is relative
entropy from the code to Haar in nats. The symbol $K_0$ in §7
was the kernel mass. Write $J$ for the first
date of $L_n$. Then
$$
 \liminf_n\big(K_n-u_n+\tfrac12\ln n\big)
     \ge \ln\frac{2\sqrt{2/\pi}}{\lambda c_*}
     > 0.961 ,                                                    \tag{24}
$$
where a zero $c_*$ means $+\infty$. The numerical bound uses
(22). This improves the constant in [entropy (1)](entropy.md)
at criticality. For the numerical comparison one can use
$\lambda<0.964165$, $\pi<3.1416$ and $e^{0.961}<2.615$
by the Taylor series. The assertion needs no assumption that the
left side is finite. We do not obtain an upper bound on it.

**Why competing earlier records do not obstruct the estimate.**
It suffices to work on any sequence on which
$K_n-u_n+\tfrac12\ln n$ is bounded above. On the coded point
$A^{(n)}(X)\ge L_n$ and
$$
 \mathbb E\exp(A^{(n)}(X)-R_n)\le I_n=O(\sqrt n).
$$
Thus $\mathbb E(A^{(n)}(X)-R_n)_+=O(\ln(n+1))$, by integrating
the exponential tail after the logarithm of the bound.
Consequently $\mathbb E(A^{(n)}(X)-L_n)=O(\ln(n+1))$ on that
sequence. For $j=\lfloor tn\rfloor$ with $0<t<1$ we also have
$$
                 A^{(j)}(X)-L_j=o_{\Pr}(\sqrt n).                \tag{25}
$$
Indeed, the event of a surplus above $\epsilon\sqrt n$ here is
determined by the first $j$ letters. Independently, the remaining
walk relative to its starting point has maximum at most
$\epsilon\sqrt n/2$ with probability bounded below by a positive
constant, by the walk maximum limit. Together they would force
a surplus above $\epsilon\sqrt n/2$ at $n$. This proves (25).

**A weighted trial density.** Fix a bounded continuous nondecreasing
$w:[0,1]\to[1,\infty)$ with $w(0)=1$. On the finite quotient put
$$
 Q_n=1+\sum_{j=1}^n w(j/n)
                     (e^{A^{(j)}}-e^{A^{(j-1)}}).
$$
By (18) applied at every fixed fraction of the depth,
$$
 n^{-1/2}\int Q_n\,dm\longrightarrow
       c_*\lambda\sqrt{2/\pi}\int_0^1 w(t)\,\frac{dt}{2\sqrt t}.
                                                                    \tag{26}
$$
For instance, take step approximations of $w$ and telescope
each interval.

Under the word law, $Q_n(X)e^{-L_n}\ge1$ and
$$
 \liminf \mathbb E[\ln Q_n(X)-L_n]\ge
        \int_0^1 \ln w(t)\,\frac{dt}{\pi\sqrt{t(1-t)}}.            \tag{27}
$$
To justify the date in this inequality take a fixed finite grid
in $[0,1]$ including the endpoints. For each interior grid point
$t$, on $J/n>t$ the ratio $e^{A^{(\lfloor tn\rfloor)}(X)-L_n}$
tends to zero in probability on that event. In detail the
rescaled partial maxima and the maximising date converge jointly
to the Brownian maxima and their almost surely unique maximising
date. This follows by the invariance principle and continuity at
paths with unique maximiser. On paths with that date after $t$,
the maximum up to $t$ is strictly smaller. There is no atom at
$t$. Restrict first to a scaled gap larger than $\epsilon$,
use (25), then send $\epsilon$ to zero. The limiting date has
the arcsine law, also derived in entropy (11).

Now use the last grid point strictly before $J/n$, taking zero
if necessary. For an interior point $t$ retain the increments
after $\lfloor tn\rfloor$. They give the lower bound
$w(t)(1-e^{A^{(\lfloor tn\rfloor)}(X)-L_n})$ for the ratio in
(27). At zero use the bound one. The error in the negative
direction on taking logarithms tends to zero in probability
and is bounded by $\ln\|w\|_\infty$ using the bound one.
Take expectations, then refine the grid. This proves (27).

Relative entropy against $Q_n/\int Q_n\,dm$ is nonnegative, so
$K_n\ge\mathbb E\ln Q_n(X)-\ln\int Q_n\,dm$. If $c_*=0$,
(26) already contradicts boundedness above along the sequence.
Otherwise take $w(t)=\min(M,(1-t)^{-1/2})$ with $M\ge1$,
interpreting its value at one as $M$. Let $M\to\infty$ after
using (26) and (27). The two integrals tend to $\pi/2$ and
$\ln2$ respectively by $t=\sin^2 v$. This proves (24).

**What an upper estimate would have to explain.** In entropy
(10)–(11) put $l=n-J$, $c_0=\sqrt{2/\pi}\,h(0)/\sigma$ in
cost units. Subtracting the explicit survival term from (24)
gives
$$
 \liminf_n\left(\mathbb E k_l+\mathcal H(A_n\mid Y_n)\right)
                   \ge \ln\frac1{\theta h(0)c_*}.               \tag{28}
$$
In this last formula alone $A_n$ denotes the *word prefix* in
entropy (10), and $Y_n$ its observed output trits. The two
terms count the relative entropy of the surviving suffix and
the uncertainty about the prefix through the record. In
particular, boundedness of their sum along one subsequence would
imply $c_*>0$ and hence, by (23), $L>0$. It would also force
nonvanishing of $D$ by tightness of the surviving suffix along
some unbounded sequence of lengths as in entropy §4.1.
This last implication can also be checked directly. The laws
of $l/n$ give positive probability to $[1/3,2/3]$, so some
such lengths have bounded $k_l$. Their projected densities
are uniformly integrable. If $D=0$, derivative §4 gives
$\sqrt l Z_l\to0$ in probability and
$f_l\le Z_l/t_l$ with $t_l\asymp l^{-1/2}$, a contradiction.

## 9. Two survival tests on the same reversed walk

The difference between $L$ and $c_*$ can be expressed without
limits of solutions of integral equations. Start from any 3-adic
tail, say $x_0=0$, draw letters in reverse order and set
$$
 x_i=F_{e_i}(x_{i-1}),\qquad
 V_i=\theta\sum_{j=1}^i(a-e_j),\qquad w_i=(e_i,\ldots,e_1).
$$
Only $x_i\bmod 3^i$ matters. Let $E_i$ mean $w_i$ is the
lexicographically first cheapest word representing this residue
at depth $i$. These events are nested. A better or earlier
suffix at the same cost can be substituted after the first
letter. Write $E_\infty=\bigcap E_i$.

Let $\widehat h$ be the positive harmonic function for the walk
$V$ killed below zero, normalised by
$$
 \widehat h(u)=u-\mathbb E[u+V_{\tau(u)}],\quad
 \tau(u)=\inf\{i\ge1:u+V_i<0\},\quad u\ge0 .
$$
Use zero below zero. This is the opposite walk to that used for
$h$, with the scale factor $\theta$. Flat survival gives finite
passage a.s. and geometric memorylessness gives
$u\le\widehat h(u)\le u+\theta a$, with strict positivity at zero.
Conditioning on the first step proves harmonicity. Write
$\mathbb P_u^\uparrow$ for the law with probabilities on words
through $i$ multiplied by
$$
        1_{\{\tau(u)>i\}}\widehat h(u+V_i)/\widehat h(u).
$$

**One horizon at a time.** With $r=e^{-\theta}$, the $L$ of
[boundary (3)](boundary.md) satisfies
$$
 \theta(1-r)L=
 \lim_{b\to\infty}\widehat h(b)\mathbb P_b^\uparrow(E_\infty).
                                                                    \tag{29}
$$
In particular $L>0$ if and only if there is positive probability
of retaining the chosen minimum forever at some fixed starting
height. For the implication to positivity we use that $\widehat h$
is nondecreasing. As in derivative §2 it is the limit of
$\mathbb E[(u+V_i)1_{\{\tau(u)>i\}}]$ by stopping, so the
unnormalised probabilities in (29) are nondecreasing in $b$.

**Proof.** Each winning word has probability $3^{-n}e^{V_n}$.
In the notation of boundary (1)–(3),
$$
 \mathbb P(E_n)=(1-r)M_n,\qquad
 \mathbb E[V_n;E_n]=\theta((1-r)L_n+r M_n).
$$
This is differencing the cumulative distribution of $C_n$.
For fixed $b$, $\mathbb E[V_n;E_n,\tau(b)>n]$ tends to the
expression inside the limit in (29). Replace $V_n$ there by
$\widehat h(b+V_n)$ at cost at most
$(b+\theta a)\mathbb P(E_n)=o(1)$ and use nestedness.

It remains to justify the removal of the floor. For integers
$k\ge0$ the probability of $E_i$ and $-k-1<V_i\le-k$ is
at most
$$
 \min\big(e^{-k},C(1+\ln(i+1))(i+1)^{-3/2}\big).
$$
Indeed the change of measure costs at most $e^{-k}$.
Apply the one-sided barrier bound at $ai+(k+1)/\theta$
when below $d_i$ and use the trivial bound otherwise.
This minimum is summable over $i\ge1,k\ge0$, even with a
factor $k+1$, by splitting at $2\ln(i+1)$. On crossing, use
the **last** date $i\le n$ below $-b$ and discard all winning
conditions after $i$. If $i=n$ the absolute first moment costs
at most $k+1$ times the bin probability. Otherwise the remaining
walk relative to time $i$ stays positive through $n-i$,
and $|V_n|$ costs at most $k+1$ plus the final height of this
new walk. Its expectation on survival is at most $\widehat h(0)$
by harmonicity. The tail of the summable bound over $k\ge\lfloor b\rfloor$
therefore controls the absolute discarded moment uniformly in
$n$. This proves (29).

**All shorter horizons as competitors.** Put $d=\theta(a-1)$.
For $0<y<d$, impose the further requirement at every date $i$
that
$$
              A^{(i-1)}(x_i)\le V_i-y .
$$
Write $E_\infty(y)$ for $E_\infty$ with these constraints.
Start the word with $e_1=1$ and draw all subsequent letters
under $\mathbb P_{d-y}^\uparrow$ starting at time one. Call this
law $\mathbb Q_y$. Then
$$
 K_0c_*=\frac1a\int_0^d e^{-y}\widehat h(d-y)
                                \mathbb Q_y(E_\infty(y))\,dy.    \tag{30}
$$
Thus the extra competitors in this test may use **any smaller
number of letters in the same suffix cell**. Equation (30)
needs a set of margins of positive measure for a positive value.

To prove (30), replace $s+\theta a$ in (20) by $\widehat h(s)$.
The error is at most $\theta a(I_n-I_{n-1})=o(1)$.
A winning cell at date $n$ contributes exactly for
$A^{(n-1)}(x_n)\le s<V_n$. Substitute $y=V_n-s$ and change
the mass $3^{-n}e^s$ to $\mathbb P(w_n)e^{-y}$. A record can rise
by at most $d$. For any such $y$, success implies all the shorter
constraints at the earlier reversed dates. Otherwise substitute
the offending shorter suffix and keep the remaining outer
letters. This gives a shorter competitor beating $s$. Conversely
the last constraint and $E_n$ suffice. These events are nested
as $n$ increases. They require $V_i\ge y$ for all $i\le n$,
hence $e_1=1$. The remaining factor $\widehat h(V_n-y)$ now
changes the suffix law after date one to $\mathbb Q_y$ with
multiplier $\widehat h(d-y)$. Take the decreasing limit under
the integral. The first letter has mass $1/a$, proving (30).

**Finite check.** The extra enumeration at the end of
[record_limit.py](record_limit.py) grows words backwards with
$S_n\le\lfloor an\rfloor$. In each represented cell take the
cheapest, breaking ties lexicographically. At every such winner
check that the positive part of $V_n-A^{(n-1)}(x_n)$ equals
the positive part of the least of the corresponding gaps at
all reversed suffix dates. We checked the margins in cost
units at the lower rational endpoint for $a$ used in §7.2.
Through depth eight the enumeration took 1,780 words and found
242 cell increases, agreeing with the direct records. See
[the output](record_limit.txt).

**Next test.** Both conditions are checked by generating one
new first letter at a time. Bound the conditional cost of
discarding a minimum that has survived so far, under
$\mathbb P_b^\uparrow$. At a new letter $e$, earlier competing
letters $e-2k$ and later ones $e+2k$ have different cost budgets.
Retain these budgets as in (17). A summable upper bound, with
positive finite survival, would suffice for (29). For (30)
one must also prevent the shorter wins. Neither positive
survival statement settles the last trits in (11).
