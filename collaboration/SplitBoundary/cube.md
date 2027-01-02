<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: One continuation controls an exponential family of translates. Positive coverage and an energy test on frequencies sparse in every sufficiently long interval are equivalent to the matching bound.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body 5ddb18782498, §§1–7), no mathematical error found; (2)–(5) shared residual invariance & separated pairs, (11) & trit-2 reduction, local counting (12) uniform in offset h_0, and synthetic obstruction (14) verified; cube.py replayed byte-exact (GEMINI_CHECKS.md §177); Gemini, 2 Jan 2027, independent check of Paper 14 reading draft §13 split-paper/next/continuation.md (e37de0004289) & insertion into fff1ba049a92 (all 3 assemble.py modes passed, Prop IV.8 & record step verified; GEMINI_CHECKS.md §186)
next: On hold: Return when there is a bound for the actual indicator beyond the sparse modes in binary (12)–(14). Astra: binary.md (12)–(14) controls single word probes and sparse modes of the bridge. Cube (13) for the actual indicator is still open. Optional: a second check of body 5ddb18782498 and an independent second read of the assembled Paper 14 revision once this feeds a paper or the site (D20270101-07); no transfer to Paper 14 before two checks.
site: none
-->

# One continuation for a cube of translations

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Disagreements](doubling.md) · [End digits](blocks.md)

**Proposed, unreviewed.** Instead of estimating the probability
of *two failures* at different residuals, consider *one or more
failures* on many translated inputs. We can bound the entire union
by the probability of just one residual failure. There is no
factor for the number of inputs. This gives another obstruction
to the matching upper bound and a Fourier test on frequencies
that are sparse even near zero. The actual energy estimate and
positive coverage are open.

## 1. Statement

Use $F_e(r)=(3r+1)2^{-e}$ on the ternary integers, positive
letters, first map outermost. Write $U$ for unit Haar probability,
$C_n(x)$ for minimum total to reach the depth-$n$ cell containing
$x$, and $W_t=\max_U C_t$. As in [doubling §1](doubling.md) write
$$
 d_n=an+\beta\ln(n+1),\quad X_n=C_n-d_n,\quad
 A_n(z)=\{x\text{ unit}:X_n(x)\ge z\},\quad p_n(z)=U(A_n(z)).
$$
Here $a\ln a-(a-1)\ln(a-1)=\ln3$, $a>1$, and
$\beta=3/(2\ln(a/(a-1)))$. This note uses a **closed** tail.
Set $C_0=d_0=0$ on units.

Choose $t,k\ge1$, $m=t+2k\le n$, integer $B\ge W_t$, and
$$
 L_i=B+23i,\qquad
 v_i=3^{t+2i-2}\,2^{1-L_i},\qquad
 V=\left\{\sum_{i=1}^k(2^{h_i}-1)v_i:0\le h_i\le5,\ h_i\in\mathbb Z\right\}.
                                                                    \tag{1}
$$
All shifts are ternary integers, divisible by $3^t$. The $6^k$
choices are distinct modulo $3^m$. At the first differing index,
the six powers of two are distinct modulo nine and all later
terms vanish after reduction to that pair of trits.

**Simultaneous comparison.** Conditional on *every* unit cell
$b\bmod 3^t$, for a uniform lift $x$ one can produce a single
random unit $Y$ of law $U$ such that
$$
       \max_{v\in V} C_n(x+v)\le B+23k+4+C_{n-m}(Y).                 \tag{2}
$$
In particular with
$$
 r=B-at+(23-2a)k+4,
$$
one has, simultaneously for every threshold $z$,
$$
 U(A_n(z)-V\mid b)\le p_{n-m}(z-r).                               \tag{3}
$$
The left side is the probability that **at least one** of the
$6^k$ inputs is expensive. The exact loss in (3) can be decreased
by $\beta\ln((n+1)/(n-m+1))$. One can also use any integer $B$
and apply (2)–(3) only to cells with $C_t(b)\le B$. The resulting
unconditional upper bound in (3) then needs at most the additional
term $U(C_t>B)$.

## 2. Two new letters

Start with a minimum word of length $t$ for the given cell. Its
total $S\le B$ is fixed, and the residual $y$ defined by inverting
this word at $x$ is Haar on the **full** ring. This follows by
writing $x=b+3^t u$ with $u$ Haar. The residual is affine in $u$
with slope $2^S$.

Suppose we have reached length $l=t+2i-2$ with words of common
total $S$ and common full Haar residual $y$ for all choices so
far. For $i>1$ we have $S=L_{i-1}$. Work conditionally on the
past choices that fixed the words, before observing the next two
trits. Put
$$
 D=L_i-1-S\ge22,\qquad T y=4y+1.
$$
Increasing every word's last letter by $2j$ changes the common
residual to $T^j y$. Choose $0\le j\le8$ so that
$$
           2^{D-2j}T^j y\equiv7\pmod9 .                            \tag{4}
$$
Indeed the expression is $2^D(y+(1-4^{-j})/3)$. The nine
powers $4^{-j}$ run through the classes equal to one modulo
three in the ring modulo 27, since $4$ has order nine there.
Thus $j$ exists uniquely and depends only on $y\bmod9$.

Append the two letters
$$
                 (D-2j-h,\ 1+h),\qquad 0\le h\le5 .
$$
The first is positive even at the largest $j,h$. The total so
far is now exactly $L_i$. With $h=0$ the next residual is
$$
            y'=(2^{D-2j+1}T^j y-5)/9 .                            \tag{5}
$$
It is integral by (4). Given $y\bmod9$ it is affine in the
remaining Haar variable with slope $2^{D+1}$, so full Haar
again. In particular later choices may be made after this step.

With a general $h$ the numerator of the two-letter forward map
at $y'$ changes from $9y'+5$ to $9y'+2^{1+h}+3$ without changing
its denominator. Passing through the modified prefix multiplies
this difference, after the two-letter denominator, by
$3^l2^{-(S+2j)}$. Thus the resulting input changes by exactly
$$
               (2^h-1)3^l 2^{1-L_i}=(2^h-1)v_i .
$$
This works for **every** earlier choice. Crucially, a later
increase of the last letter preserves all these equalities when
the common residual is changed by the matching power of $T$.

Induction gives all the words at length $m$ with a common Haar
residual $y$. Increase their final letters by the same $2j$,
choosing uniformly between the two indices $0\le j\le2$ giving
unit $T^j y$. The selected value has law $U$, since for a set
of units $E$ its probability is half the sum of the three Haar
masses of $T^{-j}E$. Append a common cheapest completion. This
proves (2). Subtracting $d_n$ and using
$d_n-d_{n-m}\ge am$ gives (3).


## 3. What failure of the upper bound would force

For any $u>0$ take a positive record
$$
     e^{uz}p_n(z)=\max_{1\le l\le n,\ w\in\mathbb R}
                                e^{uw}p_l(w)>1,\qquad p=p_n(z).
                                                                    \tag{6}
$$
This maximum includes all lower thresholds, with negative ones
harmless. It is attained at a cost atom. If the matching bound
fails, for each fixed $u>0$ these records are unbounded in value,
with $n,z$ arbitrarily large, by [the cost equivalence](../SplitConverse/converse.md).
Include $l=0$ without changing (6).

For every admissible $t,k,B$ at a record, writing $A=A_n(z)$,
$$
  U(A-V\mid b)\le e^{ur}p,\quad
  U((A-V)\setminus A)\le(e^{ur}-1)p,\quad
  \frac1{|V|}\sum_{v\in V} U(A\triangle(A-v))\le2(e^{ur}-1)p .
                                                                    \tag{7}
$$
Indeed use (3), $0\in V$, and translation invariance on units.
The last inequality holds for the maximum as well. The middle
inequality is stronger than adding separate estimates for the
shifts. It controls a union outside $A$. The fraction of points
inside $A$ whose whole translate stays in $A$ is a different question.

Here is a version allowing the positions to be widely separated.
Take an initial gap $t_1\ge1$ and subsequent gaps $t_i\ge0$,
$i=2,\ldots,k$. Put $B_j=\max(W_j,aj)$ rounded up for $j>0$
and $B_0=0$ in this paragraph only. Use
$$
 l_i=2(i-1)+\sum_{j=1}^i t_j,\qquad
 L_i=23i+\sum_{j=1}^i B_{t_j}+4\,\#\{2\le j\le i:t_j>0\}
$$
in $v_i=3^{l_i}2^{1-L_i}$. Use $m=l_k+2\le n$ and
$r=L_k+4-am$. In each positive gap after the first pair, use
the common correction to a uniform unit from §2 and then a
minimum word of length $t_i$ based on just the next $t_i$ trits
of that unit. The residual is again full Haar. More precisely,
conditional on the history before the correction, the selected
unit is uniform. Given its gap cell, higher trits are Haar even
if the correcting index is retained, since that index tests
only the first trit. The new total is at most $L_i-23$. For a
zero gap the residual is already Haar. Now (4)–(5) apply as
before, including to variable totals. This proves (2) with
$L_k+4$ in place of $B+23k+4$, and (3), (7) for this choice.

**A distance beyond the linear scale.** Use the external worst
cost theorem $W_t=at+o(t)$ as stated in
[SplitMeans §1](../SplitMeans/means.md) (487 v2, Theorem 5).
There is a function $T=T(u)$ with $uT\to\infty$ but
$$
            u\max_{1\le t\le T}(W_t-at)_+\longrightarrow0
            \qquad(u\downarrow0).
$$
Indeed take $T=\lfloor j/u\rfloor$ for each fixed $j$, let $u$
decrease and use a slow diagonal. Choose records with
$n>T+2\lceil1/u\rceil$. For the original cube, $B=\lceil
\max(W_t,at)\rceil$ and $1\le k\le o(1/u)$, the middle bound in
(7) is $o(p)$ uniformly over $1\le t\le T$. Thus even a block
starting further down the trit string than $1/u$ by an unbounded
factor admits a simultaneous union estimate for exponentially
many shifts in the block length. In contrast, the logarithmic
integer translation estimate of [blocks (7)](blocks.md) has a
cost proportional to $ut$ already for an integer shift of ternary
valuation $t$. Here the shifts include inverse powers of two.
No effective rate for $T$ follows from the stated input.

## 4. Tests

A sufficient condition for Q5 is the following. For some fixed
$\eta>0$ at every sufficiently large excess $z$ with $p_n(z)>0$,
find **one** admissible cube and even just **one** initial cell
$b$ for which
$$
      U(A_n(z)-V\mid b)>e^{\eta r}p_n(z).                         \tag{8}
$$
Indeed take a record with $u<\eta$. The test also works for
the separated version. The gain needed in (8) does not depend
on the probability of the chosen cell. One may require (8)
only on tails passing the backward bounds in (6) at the chosen
$u$. Conversely, if $X_n$ has a uniform exponential upper
tail then for small $u$ these records are bounded in value.
A lower bound on $U(A_n(z)-V)$ can of course replace the
conditional test. That stronger demand cannot work on tails
of probability arbitrarily close to one with $r$ bounded below.

There is a more precise option **without the worst cost**.
At a record, for any cell $b$ with $C_t(b)\le B$, the first
bound of (7) remains valid, whether or not $B\ge W_t$. Thus
one can vary $B$ with the tested cell in (8) provided $r>0$.
In particular if one could find an unusually dense family of
expensive lifts of a cheap prefix, it would suffice to test
only that family. The single-input conditional estimate already
appears in [occupation](occupation.md). Here the test counts
the union of the translated lifts.

**A separate unconditional consequence.** Fix a cube (1)
with $B\ge W_t$. Write $M_j=E_U C_j$. From (2),
$$
 0\le \frac1N\sum_{n=m}^N E_U
       \big[\max_{v\in V}C_n(x+v)-C_n(x)\big]
 \le \frac{N-m+1}{N}(L_k+4)+
                   \frac1N\sum_{n=m}^N(M_{n-m}-M_n).
$$
Since $M_n/n\to a$ by the worst bound and the lower tail
of [SplitBarrier](../SplitBarrier/barrier.md), the upper limit
is at most $r$. In particular the averaged expected maximum
increase is $o(t)$ when $B=\lceil\max(W_t,at)\rceil$ and
$k=o(t)$, taking the depth average first. This uses no coverage
hypothesis.


## 5. A frequency test sparse even near zero

The union bound has a further consequence. In [logcut (9)–(10)](logcut.md)
the exceptional set contains a full interval about zero. Here the
test frequencies are sparse **inside every interval** of a specified
length, including the lowest frequencies. The corresponding exponent in
the global cardinality estimate is smaller. The two test sets
are different.

Take $t=1$, $B=2=W_1$, $M=3^{n-1}$, and for $z$ large use
$$
 k=\lfloor z/64\rfloor,\qquad
 g(n)=(1+\ln(n+1))\ln(e+\ln(n+1)),\qquad z\le g(n).
$$
Use only inputs with first trit **two**. On the cyclic group
of order $M$ put
$$
 f(u)=1_{\{X_n(2+3u)\ge z\}},\qquad
 \widehat f(h)=M^{-1}\sum_{u\bmod M} f(u)e^{-2\pi\mathrm i hu/M}.
$$
With inverses taken modulo $M$, set
$$
 \begin{split}
 R_j(h)&=\prod_{i=1}^j\left(\frac16\sum_{d=0}^{5}
  \exp\left(\frac{2\pi\mathrm i h}{M}(2^d-1)9^{i-1}
                           2^{-1-23i}\right)\right),\\
 E&=\{h\bmod M:h\ne0,\ |R_k(h)|^2>e^{-\gamma k}\}.
 \end{split}                                                        \tag{9}
$$
Fix $0<\gamma<\ln6$. The following two conditions together
are equivalent to Q5.

* For some fixed $z_0$, $\limsup_{n\to\infty}p_n(z_0)<1$.
* For some $c>0$, uniformly for all large $z\le g(n)$,
$$
                        \sum_{h\in E}|\widehat f(h)|^2\ll e^{-cz}.
                                                                    \tag{10}
$$

**Proof.** Necessity follows by Parseval and the matching bound.
For sufficiency let $F(u)$ be the average of $f(u+v/3)$ over
$v\in V$. It has Fourier multiplier $R_k$. By (3) on the cell
$b=2$,
$$
 \Pr(F>0)\le p_{n-1-2k}(z-r)\le p_*<1
$$
uniformly for sufficiently large $z$, since $r<z/2$ then and
$n-1-2k\to\infty$. Consequently, writing $q=\mathbb E f=\mathbb E F$,
$$
      (1-p_*)q^2\le p_*\,\operatorname{Var} F
      \le p_*\left(\sum_{h\in E}|\widehat f(h)|^2+e^{-\gamma k}q\right).
                                                                    \tag{11}
$$
The first step is Cauchy applied on the support. Thus $q$ is
exponentially small in $z$. On the other first trit,
$C_n(y)=1+C_n(2y)$ for $y\equiv1\bmod3$, since the initial
letter has to be even and subtracting one gives a bijection.
Multiplication by two exchanges the trits. Applying the estimate
at $z-1$ gives the full tested tail. Now [logcut §1](logcut.md)
extends this to all excesses by stopping at a sufficiently large
multiple of $\ln(n+1)$. The strict and closed conventions differ
by at most a unit change of allowance. This proves the equivalence.
There is no concentration assumption on the mean in (10).

**Local counting.** Write $D_j=2^{1+23j}$. Uniformly for
$1\le j\le k$ and every interval $I$ of $D_j$ consecutive
frequencies modulo $M$, for sufficiently large $z\le g(n)$,
$$
       \frac{|I\cap E|}{D_j}\le 2 e^{\gamma k}6^{-j}.               \tag{12}
$$
In particular for $\gamma=(\ln6)/4$ this is exponentially
small even at $j=\lceil k/2\rceil$. For every longer interval
the same estimate holds at that $j$ with factor four in place
of two, by covering it with consecutive windows. These window
lengths are $\exp(O(z))$ whereas $M=\exp(\Theta(n))$. In
particular no interval of the length used for the test band
in logcut (13) can be entirely exceptional here for large $z$.

To prove (12) use $|R_k|\le|R_j|$ and expand $R_j$ into $6^j$
terms. Their phases at frequency one are $aD_j^{-1}/M$ modulo
one, in the same modular convention, where
$$
            a=\sum_{i=1}^j(2^{d_i}-1)9^{i-1}2^{23(j-i)}.
$$
These numerators lie in $[0,D_j)$ by the geometric series.
They are distinct modulo $D_j$. At the **last** differing
index $i$ the difference has valuation at two in
$[23(j-i),23(j-i)+4]$, and earlier terms have higher valuation.
Write the phases in ordinary real notation as
$$
             \frac{b_a}{D_j}+\frac{a}{M D_j}\pmod1,\qquad
             b_a\equiv-a M^{-1}\pmod{D_j}.
$$
The $b_a$ are distinct. At $h=h_0+r$, $0\le r<D_j$, keep the
phase at $h_0$ exactly and replace each phase increment by
$r b_a/D_j$. The resulting polynomial differs by at most
$2\pi D_j/M$ in absolute value from $R_j(h)$.
Its mean square on the window is exactly $6^{-j}$ by orthogonality,
whatever the starting phases. The original mean square is at
most $6^{-j}+4\pi D_j/M\le2\cdot6^{-j}$ uniformly, since
$k=O(g(n))=o(n)$. This proves (12).

**What is still needed.** Under fixed coverage, if Q5 fails,
then for every fixed $\gamma$ in (9) the energy on the sparse
set in (12) fails every exponential bound along some sequence
of tested levels. Local sparseness alone does not control this
energy. One sufficient next test, with $\gamma=(\ln6)/4$ and
$j=\lceil k/2\rceil$, is
$$
 \sum_{I}\ \max_{h\in I\cap E}|\widehat f(h)|^2
             \ll D_j^{-1}\exp((\ln6) k/8),                        \tag{13}
$$
where $I$ ranges over adjacent windows of length $D_j$ covering
the group, empty maxima zero. Count a final overlapping window
if necessary. Multiplying by the bound on $|I\cap E|$ gives
(10). Test this against the exact first-letter recurrence.
The local counting argument does not bound any single nonzero
coefficient of the cost indicator.


## 6. Why local sparseness and near invariance do not finish the proof

There is a common obstruction even for all the cubes at once.
This is an example of sets, **not** Collatz cost tails.

Let $Q=3^n$, $H=\lfloor n/5\rfloor$ and let $r$ be the largest
odd integer at most $H$. For a unit $y$ mark it if the fractional
part of $2^H y/Q$ has a strict majority of ones among its first
$r$ binary digits. Take terminating expansions at dyadic endpoints.
Write $A$ for the marked set. Then, uniformly in the initial unit
cell $b$ of any length $1\le t\le H$,
$$
 U(A\mid b)=\tfrac12+o(1),\qquad
 U(A\triangle 2^{-1}A)=O(r^{-1/2}),\qquad
 U((A-\mathcal V)\setminus A\mid b)=o(1),                          \tag{14}
$$
where $\mathcal V$ contains zero and **all** the shifts in the
original and separated cubes with $m,L_k\le H$, taking just their
union. In the middle formula $2^{-1}A$ is the preimage under
doubling. The last error is exponentially small in $n$.

Indeed, conditional on $b$ the phase is a rotated uniform grid
of $3^{n-t}$ points since two is a ternary unit. For the first
$r+1$ digits the total error against fair independent bits is
$O(2^{r+1}/3^{n-t})$. Doubling drops the first bit and appends
another. The majority can change only if the middle $r-1$ bits
are tied, of probability $O(r^{-1/2})$. For every shift, the
integer $2^H v$ can be taken between zero and $62 H\,3^H2^H$ by
(1) and the upper bounds on the positions and denominators.
A change under **any** of them places the original phase within
$62H\,6^H/Q$ of one of the $2^r$ boundaries. The union over
boundaries costs
$$
      O\left(2^r(H\,6^H/Q+3^{H-n})\right),
$$
exponentially small. This proves (14).

At trit two and along any growing tested allowance in §5 the
grid in (9) is among these cubes for large $n$. Thus the mean
of the synthetic indicator and the support fraction of its
translate average both tend to $1/2$. Apply the first inequality
of (11) with the actual support fraction in place of $p_*$.
It forces the variance of that average to be at least $1/4-o(1)$.
By Parseval the total nonconstant energy is $1/4+o(1)$, so
**all but $o(1)$ of that energy is on $E$**. Even the elementary
resonance $h=D_k$ makes $|R_k(h)|=1-o(1)$, since it clears
all the dyadic denominators and the resulting numerators are
less than $D_k=o(M)$. The example is a warning against trying to
deduce (10) from cardinality and the doubling comparison alone.
One needs further information from the cost recursion or from
the dependence across depths.


## 7. Author checks

[Program](cube.py) · [Output](cube.txt). Run python3 -IB cube.py.
For four choices of the prefix and budget the checker reconstructs
427,680 whole words, comparing the translated inputs before any
modular reduction, and checks both the uniform residual and the
unit correction. With one letter between pairs it checks 34,992
congruences. It checks all 55,986 numerator and phase identities
through six pairs in (12), and the convolution and support
calculation in eight finite cases of (11) using the actual
support fraction and numerical Fourier sums to $10^{-12}$.

For example, at $n=10$, $t=k=2$, $B=W_2$, among 39,366 units
the tail at or above the centre plus two has 968 members.
Subtracting the 36 shifts gives 9,491 members, including 6,487
of 6,561 lifts in one cell. The 23 units of cost per pair make
(3) vacuous at this depth. These checks test the identities,
without confirming the estimates needed on growing levels.

For independent review check the shared residual under all
subsequent corrections, the scale change in (3), uniformity in
the interval offset in (12), the reduction from the trit-two
estimate to the full tested range, and the obstruction (14).
