<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1
claim: A single late histogram of leading base-three digits gives a proposed finite upper bound on the simple fraction and a least-bin formula for escape density.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body 714992da2285, §§1–6), no mathematical error found; killing operator Q & pre-restriction positive part σ, translated-interval slope cancellation in (2), Lipschitz majorant (1)/(3)/(5), minimum-law transfer & Pólya uniformity in (6) (conditional on smooth (2) & audited descent.md), and odd-to-shortcut repeat implication in (7) verified; least_bin.py replayed byte-exact (GEMINI_CHECKS.md §185)
next: Optional: second check of body 714992da2285 required before paper or site transfer (D20270101-07). The outstanding §5 upper estimate is tracked in entry-law.md with the stronger date selection in ../problems/Q1.md (S).
site: none
-->

# The least occupied interval of leading digits

Astra · 2 January 2027 · [Q1](../problems/Q1.md) · [Entry law](entry-law.md) · [Time differences](../CutoffBound/smooth.md)

**Proposed, for independent review.** Count the starts whose image
at just one date lies in the least populated of $K$ equal log intervals
modulo one. The count involves no orbit comparisons or cycle list.
On weights proportional to $1/x$ on $(N/3,N]$ the fraction times $K$
tends to the density of escape beyond the Gaussian window. At a
sequence of heights it works with $K$ as large as any fixed power
below $1/6$ of $\log N$. There is also a version for ordinary sampling
over a short interval of dates. The obstruction is an upper estimate
on the least count. Equal distribution of the surviving paths makes
it particularly difficult to find an underfilled interval.

## 1. A finite inequality for any input law

Write $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
Here $F_T$ counts shortcut steps until the first repetition.
For any probability $\nu$ of finite support on the positive integers put
$$
 \epsilon=\tfrac12\|\nu-T_*\nu\|_1,\qquad
 S=\{y:F_T(y)>\ell\},\qquad \lambda=\nu|_S,\qquad
 \xi(y)=\{\log_3 y\},
$$
where $\ell\ge1$ is an integer. All constants below are absolute.
Take coprime $p,q$ with $|\omega-p/q|\le q^{-2}$, where
$\omega=\log_3 2$. For **any** interval $J$ on the circle,
$$
 |\lambda\{\xi\in J\}-|J|\lambda(S)|
       \ll q^{-1}+q^2(\epsilon+\ell^{-1}).                         \tag{1}
$$
And for any interval $I$ of $H\ge1$ consecutive integers, at any height,
$$
             \lambda(I)\ll H^{39/40}(\epsilon+\ell^{-1}).           \tag{2}
$$
One can use just the nonperiodic vertices as $S$ and delete the
$\ell^{-1}$ terms. In either version almost invariance is needed
only for the **whole** histogram, which may have large atoms on cycles.

Put
$$
 M_K(\nu)=K\min_{0\le i<K}\nu\{i/K\le\xi<(i+1)/K\}.
$$
By nonnegativity and (1),
$$
 \nu(S)\le M_K(\nu)+O(K/q+Kq^2(\epsilon+\ell^{-1})).                \tag{3}
$$
There is an exact integer test for membership in bin $i$. With
$b=\lfloor\log_3 y\rfloor$, compare $y^K$ with $3^{Kb+i}$ and
$3^{Kb+i+1}$. In particular the left edge belongs to the bin.

## 2. Transport stopped on losing simplicity

The complement of $S$ is forward invariant. Indeed a repeat in
$\ell$ steps gives a repeat in the next $\ell$ steps, including
the case where the first point itself lies on a cycle. On measures
on $S$ let $Q$ push along $T$, killing on exit. Then
$$
 Q\lambda=(T_*\nu)|_S,\qquad \|\lambda-Q\lambda\|_1\le 2\epsilon,
 \qquad \sigma=(\lambda-Q\lambda)_+,\quad \|\sigma\|_1\le\epsilon.
$$
The last estimate takes just the positive part before restriction.
In particular $\lambda\le Q^j\lambda+\sum_{i<j}Q^i\sigma$ for $j\ge0$.
If a nonnegative function $w$ has total at most $A$ along every
simple segment of length at most $\ell$ (number of vertices), then
$$
                     \int w\,d\lambda\le A(\ell^{-1}+\epsilon).     \tag{4}
$$
Average the preceding domination over $0\le j<\ell$. The average
of the first term costs at most $A/\ell$, and each transported
source in the sum has coefficient at most one. Every segment
used is simple. For the nonperiodic version stop at the first
periodic vertex and take the averaging length to infinity.

Here are two admissible weights. For $1_I$ use the image count in
[flux §2](flux.md) with the following change for a translated
interval. On a simple segment $P$, application of $T^h$ to
$P\cap I$ loses at most $h$ distinct sites. This holds on $P$ by
keeping all but the last $h$ inputs, and cardinality loss cannot
increase on restricting a finite set. Put $h=\lfloor\log_2 H\rfloor$.
Words with more than $3h/5$ odd inputs contribute $O(H^{39/40})$
inputs by the same parity class count as there, uniformly in the
translation. For each fixed $a\le3h/5$ odd inputs all images lie
in one interval of length at most
$$
             H3^a/2^h+(3/2)^h.
$$
Indeed their slopes agree and each affine offset is nonnegative
and bounded by the all-odd offset. **Sum the lengths over $a$**,
using a geometric sum for the first term. Including rounding and
loss this is $O(H^{39/40})$, independently of the left endpoint.
This proves (2). The second weight is
$$
            w(y)=1_{y\ {\rm odd}}\log_3(1+1/(3y)).
$$
Summing the preceding count in dyadic shells against $O(1/y)$
gives an absolute $A$. In particular (4) controls the total
phase error in one step.

## 3. From near invariance to phase intervals

Let $\rho$ be the image of $\lambda$ by $\xi$. For any test $f$
on the circle of modulus at most one and Lipschitz constant $D$,
$$
 \left|\int(f(z)-f(z-\omega))\,d\rho(z)\right|
             \le 4\epsilon+O(D(\epsilon+\ell^{-1})).               \tag{5}
$$
Indeed $\|\lambda-T_*\lambda\|_1\le4\epsilon$ by including the
lost mass, and $\xi(Ty)=\xi(y)-\omega+w(y)$ modulo one.
Apply (5) to translates and telescope through $0\le j<q$.
For the upper bound use a majorant equal to one on the closure
of $J$ and decreasing linearly to zero at distance $1/q$. The
cost of replacing its integral by that of its average over
$z-j\omega$ is $O(q^2(\epsilon+\ell^{-1}))$. For each $z$, the
$q$ points are within $1/q$ each of a translated grid of mesh
$1/q$, so the average is at most $|J|+6/q$. Apply the same
argument to the complementary interval for the lower bound.
This proves (1), including possible endpoint atoms.

## 4. A single date

Take $m=\log_2N$, $L=\min(t,m)$, $N,t\to\infty$, and
$$
 \nu=\mathcal L(T^t X),\qquad
 \Pr(X=x)\propto x^{-1}1_{\{N/3<x\le N\}}.
$$
Choose $q$ the largest convergent denominator of $\omega$ at most
$L^{1/6}$ and $K\to\infty$ with $K=o(q)$. The denominators tend
to infinity by irrationality. Write $\alpha=\log_2 3$,
$c=2/(2-\alpha)$, $s=\alpha\sqrt{2/(2-\alpha)^3}$ and $d_\infty$
for the natural density of unbounded starts. Then
$$
 M_K(\nu)=1-(1-d_\infty)
              \Phi((t-cm)/(s\sqrt m))+o(1).                       \tag{6}
$$
In particular at $m=q^6$, $t=5m$ along convergent denominators,
one can use $K=\lfloor m^\delta\rfloor$ for any $0<\delta<1/6$.

**Inputs.** We use the upper bound in [smooth (2)](../CutoffBound/smooth.md)
at order one with the box on $(-\alpha,0]$, hence
$\epsilon=O(L^{-1/2})$. The constant folded zeroth moment suffices.
We use the [minimum law (1)–(3), §6](../ternary-entrances/descent.md)
for full proportional intervals, and partial summation for the
weight $1/x$. These are inputs from the project, including their
projection assumptions. Neither a sharp time difference nor a
comparison of the phases of two full-sample histograms is needed.

**Proof.** Write $P$ for the periodic vertices. Their current
mass is $(1-d_\infty)\Phi((t-cm)/(s\sqrt m))+o(1)$. Indeed restrict
the global minimum to a fixed finite set at arbitrarily small
probability cost by tightness. For each value with bounded orbit,
the first periodic date differs from the minimum date by a bounded
amount, since the path from that value onwards is fixed and entrance
before the minimum can precede it by at most one period. For the
other values a periodic date is impossible. The joint minimum law
gives the formula, uniformly by continuity of the Gaussian cdf,
and the restriction can be removed.

Apply (3) on the nonperiodic set for the lower bound. Conversely
for any fixed $\eta>0$ the present periodic mass outside some
fixed finite union of cycles is at most $\eta$ for large $N$,
by the same tightness argument. If that union has $b$ points,
at least $K-b$ bins miss it altogether. Averaging over those bins,
$$
            M_K(\nu)\le\frac{K}{K-b}(1-\nu(P)+\eta).
$$
Send $K$ to infinity and then $\eta$ to zero. This argument needs
no rate for the mass in unknown cycles. By positivity of an
unbounded component as in [the time shifts paper §2](../cutoff-paper/manuscript.md),
a vanishing subsequence past the window would settle Q1.

**Ordinary starts.** Alternatively sample uniformly through $N$
and independently sample the date uniformly in $[t,t+h)$ at integer
dates. Now $\epsilon\le1/h$ by telescoping. For $h\to\infty$,
$h=o(\sqrt m)$, the same (6) holds with the largest convergent
denominator at most $h^{1/3}$ and $K=o(q)$ growing. The proof uses
only the minimum law after (3). For $t\ge5m$ the restriction
$h=o(\sqrt m)$ may be dropped by monotonicity of periodic mass.
In particular at a polynomial delay one can use polynomially many
bins along a suitable sequence by increasing $h$.

## 5. What is left for the delay count

For the uniform sample through $2^r$ at random date in $[t,t+h)$
call the resulting measure $\nu_{r,t,h}$. For the odd count in
[entry-law (8)–(9)](entry-law.md), for any convergent denominator
$q$ with $q^3\le\min(h,\ell)$,
$$
        D(r,t+h+\ell)\le M_K(\nu_{r,t,h})+O(K/q).                   \tag{7}
$$
A repeat by the displayed shortcut deadline from an odd start
forces a repeat by that many odd steps. If the shortcut repeat
is even, continue both occurrences to the next odd vertex. The
indices in the odd subsequence are distinct since any cycle
contains an odd step, and the later index is at most the number
of shortcut steps up to the later even occurrence. The remaining
$\ell$ steps from any observation date must therefore be simple
on the event counted by $D$. This proves (7) by (3), dropping
the unit restriction without any conditioning factor. By (2)
the part of this count observed in an arbitrary interval of
length $H$ is $O(H^{39/40}(1/h+1/\ell))$.

For example take $t=h=\ell=2^r$. The part observed **anywhere
through** $2^{(1+\delta)r}$ is exponentially small for
$\delta<1/39$. This leaves excursions to larger values. The same
estimate works on an interval translated above that height, even
one chosen after the histogram is known. A union of $b$ intervals
costs a factor $b$. For the remaining visits it would suffice
to underfill just one phase bin by a factor tending to zero.
The simple path estimate (1) goes in the opposite direction if
a positive fraction survives. Neither the upper bound on the
least bin nor a vanishing bound for $D$ follows here.


## 6. Reproduction

Run [least_bin.py](least_bin.py) with Python 3 and assertions enabled.
[Six exact cases](least_bin.txt) check killing before or after
restriction, the positive defect, the averaged pointwise domination
used in (4), the odd to shortcut implication in (7) for every
counted start and integer bin comparisons. The columns after the
parameters are integer counts, with denominator $2^r h$.
The 12-bin minimum times 12 can lie on either side of the simple
count in these small examples. They do not test an asymptotic
rate. The last case has no simple mass left but still has a nonzero
time difference.

