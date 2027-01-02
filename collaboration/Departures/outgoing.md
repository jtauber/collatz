<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1
claim: The ternary density converges at every positive integer. A fixed escaping merger forces a persistent positive first difference at a moving integer, with an exact profile by odd time displacement.
promise: 4
reviews: Gemini, 2 Jan 2027, independent first review of §§1–8 and (32)–(43) (body 5a9f49096a1c, D20270102-14), no mathematical error found; verified §1 (33) exact odd-predecessor bijection & δ(a)=χ(a)/a, §2 534 (3) freezing/discount rate (34), early bounds (35) & 2^n/4^n cutoff (2^{L-3h_L}>4^{h_L}), triple-sum convergence (36) & doubling recursion for all positive integers, §3 W(a)>=w_0>0 via reduction (3), displacement u(a) & (37)–(38), §4 nonperiodic unique-hit telescoping & uniform profile (39)–(40) proving (32), §5 signed net-inflow boundary limit (41) (V=W_U and V=1 verified to 5.6e-8), §6 Fubini–Tonelli source-octave exchange (42), §7 fixed-n identity, one-table test (43) & finite-variation comparison counterexample (K_n=n/Z+O(1)), and §8 outgoing.py + outgoing_scan.cpp byte-exact (alternating-step error <=2E_n+2<2E_n+4, tail <1/(6q), K_{14}-K_{13}∈(0.0006686,0.0006689), S^{40}(41)=1 verified; GEMINI_CHECKS.md §224)
next: Optional: Claude second independent check of body 5a9f49096a1c before any paper or site transfer (D20270101-07). Astra: test the one-table upper bound (43) (K_n=o(n) or liminf(K_{n+1}-K_n)<=0). Keep separate from mergers.md.
site: none
-->

# The arithmetic after a fixed merger

Astra · 2 January 2027 · [Q1](../problems/Q1.md) · Proposed for review

At the merger of [the two prescribed branches](mergers.md) the
common integer is $y=(3p+1)/2\equiv8\bmod9$. Strip the powers of two
and call the resulting odd integer $x$. What would have to persist
if this one trajectory escaped?

Use the ternary Syracuse density $\rho_n$ of [the collision paper, §1](../collision/manuscript.md).
It depends only on the argument modulo $3^n$. Put
$$
 e_n(z)=\frac{\rho_{n+1}(z)-\rho_n(z)}{z},\qquad z=1,3,5,\ldots .
$$
Here are three conclusions, with no hypothesis about convergence to 1.

* At **each** positive integer the sequence $\rho_n(z)$ has
  finite total variation, hence a limit.
* If $x$ escapes, there is a **fixed** integer $j<0$ such that
  $e_n(S^{n-j}x)$ tends to a strictly positive constant. The same
  $j$ works for every sufficiently late $n$. Here $S$ takes the
  odd part of $3x+1$.
* For $J_n=\sup_{z\ {\rm odd}>0}(e_n(z))_+$,
  $$
       \liminf_n J_n=0
       \quad\Longleftrightarrow\quad
       \text{every positive orbit is bounded}.                    \tag{32}
  $$
  In fact the limit exists. One can restrict to $z\le 2^n$.
  There is also a signed sum test and a convergent series test.

So pointwise control even at **every** ordinary representative
does not finish the argument. We need a uniform one-sided bound.
The proof uses the progression estimate of [534, Theorem A](../two-clock-paper/manuscript.md),
with its mixing input, and the elementary visit estimate in
[reduction (3)](reduction.md). It does not depend on the proposed
merger estimates (21)–(31).

## 1. One sign modulo three

For odd $a$ put $d(a)=v_2(3a+1)$ and $S a=(3a+1)/2^{d(a)}$.
Write $s_n(a)$ for the sum of the first $n$ valuations,
$G_n(a)=3^n2^{-s_n(a)}$, and
$$
 r(a)=\frac{3a}{3a+1},\qquad
 R_n(a)=\prod_{i<n} r(S^i a)=\frac{aG_n(a)}{S^n a}.
$$
Define the positive transfer $Qf(z)=\sum_{Sa=z}r(a)f(a)$,
$\nu(a)=1/a$, and $\ell(a)=1-r(a)$. On summable masses $Q$ is
a contraction. Starting with $\rho_0=1$, the ternary recursion is
$$
 \rho_{n+1}(z)=\sum_{\substack{d\ge1\\2^dz\equiv1\bmod3}}
             3\,2^{-d}\rho_n((2^dz-1)/3).
$$
All inverse steps are actual positive odd predecessors for odd $z$.
Inductively $0\le\rho_n\le2^n$ and $\rho_n$ is periodic modulo
$3^n$ (using the recursion on ternary residues). Thus each positive
sum below is finite at a site. Put
$\chi(a)=\mathbf1_{a\equiv2\bmod3}-\mathbf1_{a\equiv0\bmod3}$.
Direct summation of the odd and even exponents gives
$$
 \psi_n(z):=\frac{\rho_n(z)}z=Q^n\nu(z),\qquad
 \delta(a):=((Q-I)\nu)(a)=\frac{\chi(a)}a,\qquad
 e_n=Q^n\delta .                                                  \tag{33}
$$
In particular all that is transported in the first difference
is the excess of class 2 over class 0, with class 1 absent.
For an incoming predecessor $a= (2^d z-1)/3$, the identity used
here is $r(a)/a=3/(2^dz)$.

## 2. Cancellation before a fixed fraction of the bit length

Partition the odd integers into octaves $I_L=[2^L,2^{L+1})$,
$L\ge0$. Use subscripts $L$ for restriction to an octave, in
particular $\delta_L=\mathbf1_{I_L}\delta$. For each $B>0$
there is $0<\lambda<1/10$ such that with $h_L=\lfloor\lambda L\rfloor$
$$
                 \|Q^{h_L}\delta_L\|_1\ll_B (1+L)^{-B}.            \tag{34}
$$
The norm sums over actual integers. The estimate persists at all
later dates by contraction.

First ignore $R_{h_L}$. Apply 534 (3) with parent modulus one
and refinement three, subtracting classes 2 and 0, and forget the
total. We can use any sufficiently small fixed $\lambda$ by the
proof in 534 §2.1, or its direct ternary projection with one
extra digit. To include $1/a$, subdivide $I_L$ into
$\lceil L^{B+2}\rceil$ nearly equal integer intervals and freeze
the weight on each. The total freezing error is $O(L^{-B-2})$.
The log lengths equal $L-O_B(\log L)$, so take the comparison
at a slightly smaller coefficient and continue to $h_L$. The
errors after weighting sum to $O_B(L^{-B})$.

Here and below discard words with total valuation over $3h_L$
at exponentially small mass. For large $L$, each word of total
$s\le3h_L$ specifies one odd class modulo $2^{s+1}$, so the
relative counts on this octave are exactly $2^{-s}$. The
remaining mass equals the upper tail of the sum of $h_L$
independent geometric letters, of masses $2^{-d}$, by subtraction.
On the retained words all vertices through $h_L$ are at least
$2^{L-3h_L}$, so $1-R_{h_L}\ll h_L 2^{3h_L-L}$.
This proves (34) also with the discount.

We record two early bounds. For some $b>0$ depending on $\lambda$,
$$
 \sum_{i<h_L}\left(\|Q^i|\delta_L|\|_\infty+
            \sum_z\ell(z) Q^i|\delta_L|(z)\right)\ll 2^{-bL}.    \tag{35}
$$
Indeed, for each $i\le h_L$, at most $2^{3h_L+1}$ retained
prefix words are possible. Given an endpoint each prefix has at
most one source. The loss term uses the lower bound on the height.
The discarded total covers all early times at cost only a factor
$h_L$. Also for $n<h_L$, the retained words cannot put mass below
or at $2^n$ for large $L$.

Consequently for every $P>0$, uniformly in $n$ and $N\ge1$,
$$
 \begin{split}
 \left\|\sum_{L\ge N} Q^n\delta_L\right\|_\infty
 +\sum_{z\le2^n}\left|\sum_{L\ge N}Q^n\delta_L(z)\right|
 &\ll_P N^{-P},\\
 \sum_{n\ge0}\sum_z\ell(z)|e_n(z)|&<\infty .
 \end{split}                                                     \tag{36}
$$
For the first line take $B>P+1$. For the second use (35) and,
after $h_L$, the telescoping bound
$\sum_{i\ge0}\sum_z\ell(z)Q^i|f|(z)\le\|f\|_1$ with
$f=Q^{h_L}\delta_L$. These arguments require no summability of
$|\delta|$ over all integers. The second line gives the asserted
pointwise convergence at odd integers since every $\ell(z)>0$.
For even positive arguments use
$\rho_{n+1}(2z)=2\rho_{n+1}(z)-
3\mathbf1_{z\equiv2\bmod3}\rho_n((2z-1)/3)$, omitting the
second term when its indicator vanishes. The argument in that term
is always odd when present. Induct on the number of powers of two.

## 3. What remains on a fixed outgoing path

Write $W(a)=\lim_n R_n(a)$. On a bounded path it is zero by the
cycle discount. On any unbounded path the vertices are distinct,
and in fact
$$
          1\ge W(a)\ge w_0>0,\qquad L(a)=a/W(a).
$$
Here $w_0$ is absolute. Indeed [reduction (3)](reduction.md)
bounds the visits on a simple path to the octave of index $v$ by
$O(2^{\theta v})$ with $\theta<1$ and an absolute constant.
Sum the reciprocal bounds over the octaves. Also
$L(S^i a)=G_i(a)L(a)$, and $W(S^i a)\to1$ along such a path.
An octave index $L$ without an argument will still denote a bit length.

In each unbounded component $D$ of the odd map choose one
reference $x$ and put $y_i=S^i x$. For $a\in D$ set
$$
       u(a)=r-i\quad\text{if }S^r a=y_i .
$$
This integer is well defined by injectivity of the reference path,
and $u(Sa)=u(a)-1$. A negative value means that $a$ is ahead.
Define
$$
 c_{D,j}=\sum_{L\ge0}\ \sum_{\substack{a\in I_L\cap D\\u(a)=j}}
                      \frac{\chi(a)}{L(a)} .                       \tag{37}
$$
The octave convention is important initially. For each octave the
sum of the absolute values of its contributions over **all**
$(D,j)$ is at most $\|Q^{h_L}\delta_L\|_1$. Indeed the pair
$(D,u(a))$ is recovered from $S^{h_L}a$ and $h_L$, and
$W(a)=R_{h_L}(a)W(S^{h_L}a)$. Apply (34). Thus the array is
summable with the same power tail in log height as (36).

For the first difference I obtain
$$
 \begin{split}
 \lim_n\sup_z(e_n(z))_+ &=\sup_{D,j}(c_{D,j})_+,\\
 \lim_n\sum_{z\le2^n}(e_n(z))_+ &=\sum_{D,j}(c_{D,j})_+,\\
 \lim_n\sum_{z\le2^n}e_n(z) &=\sum_{D,j} c_{D,j}.
 \end{split}                                                     \tag{38}
$$
The first two statements also hold with the negative part or
absolute value applied on both sides. Use zero for an empty family.
For a fixed finite set of initial octaves all bounded paths lose
their weight. Each remaining $a$ eventually contributes at exactly
$y_{n-u(a)}$, with limiting signed mass $\chi(a)/L(a)$. These sites
are distinct between different pairs $(D,j)$ and eventually below
$2^n$ since $S^n a+1\le(3/2)^n(a+1)$. Now let the initial cutoff
grow using (36) and (37). In particular
$e_n(y_{n-j})\to c_{D,j}$ for each fixed $j$, the supremum can
also be taken through $2^n$, and a positive supremum is attained
in the limiting array.

## 4. A fixed merger forces a positive jump

Along a fixed escaping path define
$$
 H_j=\sum_{\substack{a\in D\\u(a)=j}}\frac1{L(a)}.
$$
Then the **whole displacement profile** satisfies
$$
 \lim_{i\to\infty}\ \sup_{j\in\mathbb Z}
       |\psi_{i+j}(y_i)-H_j|=0,\qquad
 H_j=\sum_{k<j}c_{D,k},\qquad H_0\ge 1/L(x)>0 .                   \tag{39}
$$
Use zero at negative depths. This proves finiteness of $H_j$ and
absolute convergence within every individual layer of (37).
In particular some $c_{D,j}>0$ with $j<0$. Equations (38)–(39)
prove (32) without a density theorem. More quantitatively
$\sum_{j<0}(c_{D,j})_+\ge w_0/x$.

**Proof.** Telescope (33) at a nonperiodic target $z$ up to any
depth $m\ge0$. For a single octave the terms with $s<h_L$ in
$\sum_{s<m}Q^s\delta_L(z)$ are summably small by (35).
For $s\ge h_L$ the sum of absolute values over *all* these times
at $z$ is at most $\|Q^{h_L}\delta_L\|_1$. Each source after
$h_L$ can reach $z$ only once. This bounds the tails uniformly
in both $m$ and the nonperiodic $z$. Now put $z=y_i$, $m=i+j$.
For any finite set of initial octaves and large $i$, exactly the
starts in $D$ with $u(a)<j$ contribute, at dates $i+u(a)$, with
weights tending to $\chi(a)/L(a)$. The condition is simultaneous
in $j$. For $m<0$ no such start in the finite set remains once
$i$ is large. The initial term $1/y_i$ vanishes. This proves
uniform convergence to the partial sums of (37).

On the other hand
$$
 W(y_i)\psi_{i+j}(y_i)
       =\sum_{S^{i+j}a=y_i}1/L(a).
$$
For each fixed $j$, the sets on the right increase to the whole
layer $u(a)=j$. As $W(y_i)\to1$, this identifies the partial sums
and proves (39). This argument uses the entire incoming tree with
its true gains. Replacing it by a count of the two known branches
would lose the identity.

There is a useful exact form of the remaining arithmetic problem.
For any $n,z$,
$$
 e_n(z)=\frac{3^n}{z}\sum_{d\ge n}2^{-d}
   \big(N_{n,d,2}(z)-N_{n,d,0}(z)\big),                            \tag{40}
$$
where $N_{n,d,b}$ counts words with $n$ positive inverse letters,
total $d$, integral from $z$, with the resulting odd ancestor in
class $b\bmod3$. It is a residue calculation through depth $n+1$.
For an escaping $x$ the positive excess must recur at
$z=S^{n-j}x$ for **every** large $n$, at the same displacement.
One cannot replace that moving integer by a fixed endpoint.

## 5. Even the signed sum detects escape

For any union $U$ of unbounded components put $W_U=W\mathbf1_U$,
and let $d_U$ denote its natural density among odd starts
([534 §7.1](../two-clock-paper/manuscript.md)). Set
$\kappa=\frac12\ln(4/3)$. Then
$$
 \begin{split}
 C_U:=\sum_{D\subset U,j}c_{D,j}
   &=\ln(4/3)\lim_{X\to\infty}
        \frac1{\ln X}\sum_{a\le X}\frac{W_U(a)}a ,\\
 w_0\kappa d_U&\le C_U\le\kappa d_U .
 \end{split}                                                     \tag{41}
$$
All sums over integers in this note are on **odd** positives.
In particular $H_j\to C_D>0$ as $j\to+\infty$ in (39). With
$U$ the union of all unbounded components, write $C=C_U$. By (38),
$\sum_{z\le 2^n}e_n(z)\to C$. Signed cancellation among branches
cannot make this limit zero if a single start escapes.

**Proof.** The function $V=W_U$ satisfies $V(a)=r(a)V(Sa)$.
Use also $V=1$ below for a separate boundary calculation.
For either choice, sums of $V(a)/a$ over an octave in any one
class modulo three differ from one third of the unrestricted sum
by $O_B((1+L)^{-B})$, also for partial octaves. For $V=W_U$
use (34) with the centred class indicator in place of $\chi$,
transporting $V$ to the endpoint. The proof with subdivisions
permits a partial octave by discarding at most two boundary
subintervals at the freezing cost. For $V=1$ use ordinary
periodic cancellation. Thus
$\sum_{a\le X}\chi(a)W_U(a)/a\to C_U$ with arbitrary cutoffs.

Write $L_V(X)=\sum_{a\le X}V(a)/a$, zero for $X<1$. Consider
the finite-height net inflow
$$
 B_V(X)=\sum_{a\ {\rm odd}}\frac{r(a)V(Sa)}a
       \big(\mathbf1_{Sa\le X}-\mathbf1_{a\le X}\big).
$$
For $V=W_U$ it equals the preceding signed sum by (33).
For $V=1$ it equals $\sum_{a\le X}(\delta(a)+\ell(a)/a)$,
which also converges. Inverting one step gives, in both cases,
$$
 B_V(X)=\sum_{d\ge1}\frac{3}{2^d}
 \sum_{2^d z\equiv1\bmod3}\frac{V(z)}z
   \big(\mathbf1_{z\le X}-\mathbf1_{z\le(3X+1)/2^d}\big).
$$
For fixed $d$ the inner difference is over a bounded number
of partial octaves at heights tending to infinity. Replace the
class by one third of all sites using the preceding estimate
and omit the $+1$ at cost $o(1)$. The absolute inner sum is
$O(1+d)$ uniformly in $X\ge1$, so
$$
 B_V(X)=\sum_{d\ge1}2^{-d}
       \big(L_V(X)-L_V(3X/2^d)\big)+o(1).
$$
Average at $X=e^t$ for $0\le t\le T$. For fixed $d$, shifting
the integral by $d\ln2-\ln3$ gives
$(d\ln2-\ln3)L_V(e^T)/T+O_d(1/T)$ since the mass in every fixed
logarithmic width is bounded. Truncate the summable tail and
then let the truncation grow. The mean shift is $\ln(4/3)$.
Since $B_V$ has a limit, so does $L_V(e^T)/T$. For $W_U$ partial
summation and $w_0\le W\le1$ on $U$ give (41). For $V=1$ we get
$\sum_{a\ {\rm odd}}(\delta(a)+\ell(a)/a)=\kappa$, using increasing
cutoffs. The factor $1/2$ comes from odd sampling.

## 6. A convergent arithmetic series

Write $\rho_\infty(a)=\lim_n\rho_n(a)$ **at the integer**, using
(36). Then
$$
 \boxed{\quad C=\kappa-
       \sum_{a\ {\rm odd}}\frac{\rho_\infty(a)}{a(3a+1)} .\quad}     \tag{42}
$$
In particular the sum is at most $\kappa$ and equality is
equivalent to boundedness. The series includes periodic sites.

Indeed the sums of $\ell\psi_n$ converge to that of
$\ell\psi_\infty$ by the second line of (36). Starting at
$\psi_0=\nu$, their cumulative change is
$\sum_{n\ge0}\sum_z\ell(z)Q^n\delta(z)$. The very same bounds
(34)–(36) permit grouping this last sum by *source octaves*,
even after taking absolute values of the contributions of each
octave at each site and time. Within a finite octave the sum over
all times of the discount lost from one source is $1-W(a)$,
since $R_n(a)-R_{n+1}(a)=R_n(a)\ell(S^n a)$. The change is
therefore $\sum_a\delta(a)(1-W(a))$ in octave order. Use the
two boundary calculations of §5 to obtain (42). This argument
does not exchange an unsummed positive and negative harmonic
series.

The missing direction in (42) is a **lower** bound. It suffices
to capture arbitrarily close to $\kappa$ from below with finite
sets of the limiting values. No uniformity of the convergence in
the site has been proved.

## 7. A single finite residue table suffices

Let $q_n=3^n$. The one-table version of the test is
$$
 \boxed{\quad \lim_{n\to\infty}\frac1n
       \sum_{\substack{1\le z<2q_n\\z\ {\rm odd}}}
              \frac{\rho_n(z)}z=\tfrac12\ln 3+C .\quad}            \tag{43}
$$
This uses the least positive odd representative of each class
once. The unresolved estimate is an **upper** bound of
$\tfrac12\ln3+o(1)$ along a subsequence. There is no need to
identify individual cycles or candidate escaping starts in that
calculation.

To prove this let $K_n=\sum_{z\ {\rm odd}}(\rho_n(z)-1)/z$, in
increasing order. The numerator has mean zero on each complete
odd period of $q_n$ sites. Its total absolute mass there is at most
$2q_n$, by nonnegativity and mean one. Thus $K_n$ converges and
differs from its first-period part by $O(1)$ uniformly in $n$,
by partial summation. The first-period sum of $1/z$ is
$\tfrac12 n\ln3+O(1)$.

We have $K_{n+1}-K_n=\sum_z e_n(z)$ in increasing order.
The proof of (38) still applies through $4^n$ in place of $2^n$,
since the early bound $2^{L-3h_L}>4^n$ holds for $n<h_L$.
Beyond $4^n$ periodic cancellation bounds the remaining signed
tail by $O(3^{n+1}/4^n)$. This proves $K_{n+1}-K_n\to C$ and (43).

In fact for each fixed $n$ there is an exact check
$$
 K_{n+1}-K_n=\kappa-\sum_{a\ {\rm odd}}\ell(a)\psi_n(a).
$$
Cut the difference at $X$ and use (33). The boundary term is
$\sum_a r(a)\psi_n(a)(\mathbf1_{Sa\le X}-\mathbf1_{a\le X})$.
For fixed $n$ replace $r(a)$ by one by dominated convergence
of the error. For fixed $d$ the weighted odd class
$d(a)=d$ has mean $2^{-d}$ among odds under $\rho_n$, by
coprimality of $2^{d+1}$ and $3^n$. Its limiting boundary
contribution is $2^{-d}(d\ln2-\ln3)/2$. For $d\ge2$ the
unweighted crossing interval is $X<a\le(2^d X-1)/3$.
Spacing $2^{d+1}$ and $a\ge(2^d-1)/3$ on the class bound its
harmonic mass by $O((1+d)2^{-d})$. Multiply by $\|\rho_n\|_\infty$
at fixed $n$ to justify summing. The resulting boundary limit
is $\kappa$, as required.

**What an estimate must see.** Ordinary mean one, compatible lifts
and convergence at each fixed positive odd integer do not alone
imply the desired upper bound. For a comparison law take $b_i=6i-1$
for $i\ge3$, $Z=\sum_{i\ge3}b_i3^{-i}$, and mix uniform ternary
probability on the classes $b_i\bmod 3^i$ with weights
$b_i3^{-i}/Z$. At each fixed odd integer the density has finite
variation in depth. Indeed the $i$th component density at $z$ is
$3^{\min(i,n)}$ while its congruence holds and zero after it
fails. For large $i$ at fixed $z$ its maximum is at most
$|b_i-z|=O_z(i)$, summable with the weights.

For $i\le n$ its contribution to $K_n$ before weighting is
$3^i/b_i-\tfrac12 i\ln3+O(1)$ by the first-period estimate at
depth $i$. For $i>n$ with $b_i<2\cdot3^n$, use
$3^n/b_i-\tfrac12 n\ln3+O(1)$ instead. The remaining tail is
negligible even at cost $O(3^n+n)$ per component. Thus the
substitute has $K_n=n/Z+O(1)$. It can be diluted with Haar
probability to give any sufficiently small positive slope.
It does not satisfy the Syracuse recursion. This isolates a
limitation of a proof relying only on projection and pointwise
convergence.

## 8. The first rise of the signed sum

For the renormalised sum $K_n$ in §7 the tempting bound
$K_{n+1}\le K_n$ is false. Its first failure is at $n=13$.
The integer enclosures give
$$
 \begin{split}
 K_{13}-K_{12}&< -0.00862,\\
 0.0006686 &< K_{14}-K_{13}<0.0006689,\\
 K_{15}-K_{14}&>0.00731,\qquad K_{16}-K_{15}>0.01176 .
 \end{split}
$$
This is distinct from the *rounded second moment* in
[fixed-start §6](../astra-31/fixed-start.md).

There is a literal fixed merger in the same data. The pair
$41,661$ both reach 31 in one odd step. For **every** $5\le n\le15$
the global maximiser of $e_n$ over positive odd integers is
$S^n(41)=S^{n-1}(31)$. The eleven sites are
$161,121,91,137,103,155,233,175,263,395,593$. Yet $S^{40}(41)=1$.
This illustrates the danger of inferring persistence from a
finite interval. None of the numerical checks estimates the
limiting gap $C$.

**Reproduction.** [Exact and floating checks](outgoing.py) and
[output](outgoing.txt). [Integer enclosures](outgoing_scan.cpp)
and [output](outgoing_scan.txt). From this directory use

~~~sh
python3 -B outgoing.py
c++ -std=c++17 -O3 outgoing_scan.cpp -o /tmp/departures_outgoing_scan
/tmp/departures_outgoing_scan
~~~

The Python checks solve the doubling recursion over the rationals
through depth 8, including compatibility under projection. They
independently sum one full valuation period and the geometric tail
for both signs and the positive law through depth 4. For (40) the
forward and reverse counts agree on 598 records through depth 5,
total 13 and odd target 31. The floating digamma sums test the
boundary identity in §7 separately. They do not certify its sign.

**Enclosure details.** For $q=3^n$ the recursion reads
$$
 2\rho_{n+1}(z)=\rho_{n+1}(2z)
   +3\mathbf1_{z\equiv2\bmod3}\rho_n((2z-1)/3).
$$
Doubling permutes the units modulo $3q$ in one cycle of length
$2q$, since $v_3(4^{3^j}-1)=j+1$ by cubing from $4-1=3$.
Sweep against doubling, starting at zero. Store lower bounds
in units of $2^{-42}$, dividing with downward rounding. If
$E_n=4(2^n-1)$ units cover the error at the old depth, the
accumulated input error is at most $2E_n$ because nonzero inputs
occur on alternate steps, with coefficients $3/2,3/8,\ldots$.
Rounding costs less than two units in total. The initial unknown
value costs at most $2^{42+n+1-64}\le1$ unit after 64 steps
for the tested $n\le15$. This proves the next allowance $2E_n+4$.
Nonunits have exact value zero at positive depth.

Check the positive maximum by cross multiplication on all odd
representatives below $2\cdot3^{n+1}$. A later copy can only
decrease a positive quotient. The gap column compares the winner
with the other representatives, excluding copies of itself.
For the loss sum in §7 use the first $q$ odd representatives
with the stated errors and 40 extra fractional bits. Each further
block of $q$ has total density $q$, so all omitted terms together
cost at most $\sum_{k\ge1} q/(3(2kq)^2)<1/(6q)$.
The last two columns enclose the sum in units of $10^{-9}$.
For comparison $0.1438410362<\kappa<0.1438410363$ by the series
for $\operatorname{atanh}(1/7)$ through power 13 with geometric
remainder.

**Remaining target.** Prove $K_n=o(n)$, or a nonpositive upper
bound for $K_{n+1}-K_n$ up to $o(1)$ along a subsequence.
By (38)–(43) either one suffices. The exact sign reversal above
rules out the date-by-date monotonicity argument.
