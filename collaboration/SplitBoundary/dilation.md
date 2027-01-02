<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A typical dilation of a sparse word shift splits even very rare cost tails at slow rates, with relative error measured against the product of their probabilities.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body ef64318fb5a7, §§1–11), no mathematical error found; (5)–(6) with message Z, (7)–(9), forced-branch projection & 3k cancellation in (10), Theorem 2, (15)–(16) interpolation, (17) slope direction & n^{-2} mass cutoff, (18)–(20), and §11 (21) + integer Taylor certificate verified; dilation.py & dilation_probe.py replayed byte-exact; §183 explicitly qualified per §11 (GEMINI_CHECKS.md §184)
next: Astra: test retention (20) and the conditional lower bound after (18) for the actual undilated shift, keeping the initial nonunit case. Optional: a second check of body ef64318fb5a7 before any paper or site transfer (D20270101-07); no transfer before two checks.
site: none
-->

# Two rare tails under a dilated word shift

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [One-word test](binary.md#6-consequences-for-one-word-costs)

**Proposed, awaiting independent review.** Start in a very expensive
cell and translate by one random word with total per letter $8/5$
up to rounding. Include a dilation, fixed before the word is sampled.
At a record (2) as the rate tends to zero, for most dilations
in a particular sparse set the chance of arriving in another
expensive cell is asymptotic to the original tail mass. The error is
relative even when that mass tends to zero. One can retain a
complete observation of
one of the two cells, including its selected cheapest word, together
with a short message about the random word. This handles a selection
bias in trying to iterate [binary (10)](binary.md).

The estimate for a prescribed multiplier such as one needs an
additional size condition on the tail, given in §5. For the sparse
random multiplier, §7 gives the first-order term of the loss on
forcing short branches, with a power saving for simultaneous
losses. These are necessary restrictions on any failure of the
matching upper bound. For the original undilated shift §8 also
limits the proportion of expensive cells which stay expensive
under a possible failure with coverage. I cannot exclude such a
failure.

## 1. The probability space

Write $F_e(x)=(3x+1)2^{-e}$ on the ternary integers, with positive
letters, first map outermost. Write $\beta_m$ for the image of
zero under $m$ such maps, reduced modulo $3^m$. As usual $C_n(x)$
is the minimum total of a word of length $n$ whose cell contains
$x$, with no final unit restriction. Put
$$
 \begin{split}
 &a\ln a-(a-1)\ln(a-1)=\ln 3,\qquad a>1,\quad
 d_n=an+3\ln(n+1)/(2\ln(a/(a-1))),\\
 &m=n-1\ge1,\qquad G=\mathbb Z/3^m,\quad
 B(u)=C_n(3u-1),\qquad X(u)=B(u)-d_n.
 \end{split}
$$
In this note $u$ is uniform on $G$. On uniform units the cost is
distributed as $B$ plus an independent fair zero or one, by changing
the first exponent. So the upper tail in question is
$p_s=\Pr(X(u)\ge s)\ll e^{-c s}$ at $s\ge0$, uniformly in $n$ for
some $c>0$, by [Paper 14 IV §11](../split-paper/HIGH-RECORDS.md).

Take two independent words, also independent of $u$.

* The multiplier $D$ is $\beta_m$ for independent letters uniform
  on $\{1,2\}$.
* The displacement $Y$ is $\beta_m$ for a uniform composition of
  $\lfloor8m/5\rfloor$ into $m$ positive parts. Alternatively use
  a second independent sequence of fair letters in $\{1,2\}$.

Both have exponentially small supports as fractions of $G$. For the
composition use the binomial count and $8/5<a$. Set
$$
                 v=A u+b+L D Y                                      \tag{1}
$$
where $A,L$ are units and $b$ arbitrary. Unless otherwise stated
these are fixed parameters. Both marginals are uniform even given
both words. Use the same convention for every choice of affine map.

Call $s$ a record at rate $t>0$ if $p=p_s>0$ and
$$
               p_{s-h}\le p e^{t h}\qquad(h\ge0).                    \tag{2}
$$
This is at depth $n$ only. The estimates below apply at **all**
such levels for $0<t\le t_0$, with an absolute $t_0>0$.

**Theorem 1.** At a record,
$$
 E_D\sup_{b}
 \left|\frac{\Pr_{u,Y}(X(u)\ge s,\ X(v)\ge s\mid D)}{p^2}-1\right|
                  \ll t .                                           \tag{3}
$$
Here $A,L$ are fixed, and the supremum over all $b$ is unrestricted.
One may take a maximum over a fixed finite set of pairs $A,L$ at
the cost of its size. Allowing $L$ to depend arbitrarily on $D$
could undo the random dilation.

Let $Z$ be **any** function of the displacement word with at most
$K$ values. Provided $t\ln K\le1$, given the two high events the
law of $(u,D,Z)$ differs in total variation from
$$
          \mathcal L(u\mid X(u)\ge s)\otimes
                  \mathcal L(D)\otimes\mathcal L(Z)                  \tag{4}
$$
by $O(t(1+\ln K+\ln(1/t)))$. The same is true with $v$ in place
of $u$. In particular the entire cheapest representation selected
from either **one** observation is allowed. No bound on the number
of its possible values enters. We do not assert independence
given both selected representations.

## 2. Two bounds by depth

Use normalised counting measure for Fourier coefficients of functions
and take the Fourier transform of a probability by expectation. A
frequency in the $q$th layer has exact denominator $3^q$.

**Sparse displacement.** Let $\pi_q$ be the law of $Y$ projected
to $q$ trits, $1\le q\le m$. We have
$$
            \sum_x\pi_q(x)^2\ll(q+1)(73/121)^q .                    \tag{5}
$$
For independent geometric letters of parameter $5/8$, the first
trit is determined by the parity of the first letter. The masses of
the two parities are $8/11,3/11$. Conditional on a specific first
letter the higher trits are an affine permutation of the next
$q-1$ trits of an independent copy. Within each parity class take
a convex mixture of these permutations. The squared norm is convex,
so each step costs at most $(8/11)^2+(3/11)^2=73/121$.

Condition now on total $\lfloor8m/5\rfloor$ at $m$. All compositions
are equally likely. The density of the first $q$ letters relative to
the independent law is at most $C\sqrt{q+1}$. Indeed the conditioning
probability is $\gg1/\sqrt m$ and the remaining prescribed total
has probability at most $C/\sqrt{m-q+1}$, by the negative binomial
formula and Stirling. Use $m\le2q$ and $m>2q$ separately. This proves
(5). For fair letters the $2^q$ prefixes have distinct images by
parity and inversion at each letter, giving $2^{-q}$ exactly.
This also gives the maximum mass $2^{-q}$ for $D$.

Write $\mu$ for the law of $Y$, and $\mu_z$ for its conditional
law at a value of $Z$ of positive probability $w_z$. For a
frequency $h$ in layer $q$,
$$
 \begin{aligned}
 E_D|\widehat\mu(LDh)|^2
  &\le 2^{-q}3^q\sum_x\pi_q(x)^2
    \ll(q+1)(219/242)^q ,\\
 \sum_z w_z \big(E_D|\widehat\mu_z(LDh)|^2\big)^{1/2}
  &\ll \min\{1,K\sqrt{q+1}(219/242)^{q/2}\}.                                \tag{6}
 \end{aligned}
$$
The first line uses injectivity on residues modulo $3^q$ of
multiplication by the reduced numerator times $L$, then Parseval.
For the second, the projected conditional atom is at most
$\pi_q(x)/w_z$. Take the square root after applying the
same estimate to that law, then sum with weights $w_z$. The
factor $1/w_z$ cancels. Set $r=\sqrt{219/242}<1$.

**Expensive cells.** Write $P_q$ for conditional expectation on the
first $q$ low trits of $u$ and $P_0$ for the mean. Set
$f=1_{\{X\ge s\}}/p$. The key upper bound is
$$
     0\le P_q f\le p_{s-3q}/p,\qquad
     \sum_{j=1}^q\sum_{h\text{ in layer }j}|\widehat f(h)|^2
       \le p_{s-3q}/p-1\le e^{3tq}-1 .                              \tag{7}
$$
Only the last inequality here requires (2).

Indeed on $u$ consider the maps from [binary §6](binary.md)
$$
  H_0u=3u/2,\qquad H_1u=(3u+1)/4,\qquad H_2u=(3u+5)/16 .
$$
They give $F_1(x),F_1(x/2),F_3(x/2)$ on $x=3u-1$.
Halving costs one extra and truncating the last letter saves at
least one, so $B(H_i u)\le B(u)+3$. A composition of $q$ fixed
maps sends uniform probability onto uniform probability on one
cylinder of depth $q$. Every such cylinder occurs, since the maps
have distinct trits and division of the difference by three leaves
a unit slope. This proves the first assertion. Use mean one and
Parseval to finish. Bounding by the supremum **before** squaring
saves the entire rare probability.

## 3. Proof of Theorem 1

Expand the average of $f(u)f(Au+b+LDY)$ by characters at fixed
$D$. Subtract the constant term. At layer $q$ the absolute value
of the remaining sum, uniformly in $b$, is at most
$$
 \sum_{h\text{ in layer }q}
       |\widehat f(-Ah)\widehat f(h)\widehat\mu(LDh)|.
$$
After averaging over $D$, (6), Cauchy–Schwarz and (7) bound
this by $C\sqrt{q+1}\,r^q(e^{3tq}-1)$. Choose $t_0$ small enough
that $r e^{3t_0}<1$. Summing gives (3) since
$e^{3tq}-1\le3tq e^{3tq}$. With a second threshold satisfying
(2) at the same rate the same reasoning works after dividing by
the product of the two masses.

For the assertion about (4), let $0\le g(u,D,z)\le1$ be any test.
We must bound
$$
 E\big[g(u,D,Z) f(u)(f(v)-1)\big].                                  \tag{8}
$$
Put $R=\min(m,\lceil C_1\ln(K/t)\rceil)$ for a large fixed $C_1$.
The part with $P_R f(v)-1$ costs at most
$2e^{3tR}(e^{3tR}-1)$ in absolute value. Indeed given $D$ and
the entire word for $Y$, project $g f$ in $u$ to the first $R$
trits, where it is bounded by $e^{3tR}$. The other factor has
mean zero and positive part at most $e^{3tR}-1$. This costs
$O(t R)$ since $t\ln K\le1$.

At each layer $q>R$, fix $D,z$ and put $G_{D,z}(u)=g(u,D,z)f(u)$.
By (7), $\|P_q G_{D,z}\|_2\le e^{3tq/2}$. Pair it in Fourier space
with $(P_q-P_{q-1})f$ after translation by the conditional word
and composition with $Au+b$. At this layer, by Cauchy–Schwarz in
frequency and then in $D$, the average absolute value at fixed
$z$ is at most
$$
 e^{3tq/2}
 \left(\sum_{h\text{ in layer }q}|\widehat f(h)|^2
                        E_D|\widehat\mu_z(LDh)|^2\right)^{1/2}
       \ll e^{3tq}\sqrt{q+1}\,r^q/w_z .
$$
Thus the total high-frequency error is at most
$C K\sum_{q>R}\sqrt{q+1}(r e^{3t_0})^q\ll t$ for a sufficiently
large $C_1$, or zero if $R=m$. This bounds (8) as claimed.
The normalisation of the two-high-event law is $1+O(t)$ by (3),
bounded below by $1/2$ on reducing $t_0$. Reverse the affine map
to interchange the two observations, using that $v$ is uniform
independently of both words. This proves the result.

**A single observation.** The law of $(v,D)$
given $X(u)\ge s$ has squared $L^2$ distance of its density from
one, relative to uniform $v$ times the law of $D$, at most
$$
    \sum_{q=1}^m C(q+1)r^{2q}(e^{3tq}-1)\ll t .                       \tag{9}
$$
This is (6) and (7) by Parseval. In particular for every event $E$
of the translated cell, with ordinary probability $b_E$,
$$
 |\Pr(v\in E\mid X(u)\ge s)-b_E|\ll\sqrt{t b_E}.
$$
The relative control in (3) matters when $b_E=p\ll t$.
No assertion about a particular fixed $D$ follows from (9).

## 4. Pairing the first available unit branches

The preceding argument has two sharper consequences for prefixes.
Fix $1\le k\le m$ with $tk\le1$.

**First observations.** Given the two high events, the law of
$$
          (u\bmod3^k,\ v\bmod3^k,\ D,\ Z)
$$
differs from its **unconditioned** law in total variation by
$O(t(1+k+\ln K))$ if $t\ln K\le1$. This retains the relation
between the two low cells. For example, in the translation case
$A=L=1,b=0$ they necessarily have different first trits.

To see this enlarge $Z$ to include $Y\bmod3^k$, replacing $K$ by
$K'\le3^k K$. Each test $g$ of these observations is then a
function of $u\bmod3^k,D$ and the enlarged message. In (8) choose
$R=\min(m,\lceil C_1(1+\ln K')\rceil)$, with $C_1$ large enough
that $R\ge k$. Above $R$, the projection of $G_{D,z}$ to layer
$q$ is exactly $g(P_q-P_{q-1})f$, with norm at most
$\sqrt{e^{3tq}-1}$. The bound for the other factor in (8) uses
this same square root from (7). Thus the sum above $R$ costs
$$
          O\left(K'\sum_{q>R}\sqrt{q+1}\,r^q(e^{3tq}-1)\right)
                = O(t)
$$
when $R<m$, and vanishes otherwise. Below and through $R$ we pay
$O(t R)$. Finally removing the first density $f$ from the
reference law costs at most $e^{3tk}-1$ by (7).

**Forcing branches before minimising.** Write $u=H_I(x)$,
using the unique word $I=(i_1,\ldots,i_k)$ of branches read from
the first $k$ trits, outermost first. The residual $x$ is taken
modulo $3^{m-k}$. In the uniform law $I$ and $x$ are independent
and uniform. Let $\ell=(1,2,4)$ indexed from zero, and set
$$
     B^\circ(u)=B_{n-k}(x)+\sum_{j=1}^k\ell_{i_j},
       \qquad B_i(y)=C_i(3y-1).
$$
Here $B_1=1$. The first unit remainder gives the upper bound
$B_n(u)\le B^\circ(u)$, by the three maps in §2. For $H_2$
the letter one leaves a nonunit and the first usable letter
is three. The extra one in its cost comes from the halving of
the remaining input. Competing initial letters are retained in
$B_n$.

For a pair of inputs (1), let $E$ be the event that **both**
$B_n$ costs are at least $d_n+s$, and $E^\circ$ the corresponding
event with both costs replaced by $B^\circ$. Then
$$
             E\subset E^\circ,\qquad
             \Pr(E^\circ\setminus E)\ll tk\,p^2.                    \tag{10}
$$
In particular conditioning on the forced pair in place of the
actual pair changes the law of **every** observation by $O(tk)$
in total variation. A union bound with the one-cell error would
only give $O(tk p)$.

Indeed $f^\circ=1_{\{B^\circ\ge d_n+s\}}/p$ has mean between
$1$ and $e^{3tk}$. Given the first $k$ trits use the remaining
uniform digits to lift $x$ to depth $m$. Truncating $k$ letters
saves at least $k$, so $B^\circ(u)\le B_n(x)+3k$ on that lift.
If $q\ge k$ trits of $u$ are given, exactly $q-k$ trits of $x$
are specified, the rest still uniform. Thus by (7) applied to
the lower threshold, or directly by composing another $q-k$ maps,
$$
 P_q f^\circ\le p_{s-3\max(q,k)}/p\le e^{3t\max(q,k)} .
$$
For $q<k$ average the bound at $k$. Consequently
$\operatorname{Var}(P_q f^\circ)\le e^{3tk}(e^{3t\max(q,k)}-1)$.
Apply the proof of (3) with this variance and the new constant
term. It gives $\Pr(E^\circ)/p^2=1+O(tk)$. Subtract (3) to obtain
(10). The same proof allows either member of the pair to use
the true minimum throughout.

**Exact recursion for the forced pair.** For $k=1$, write
$c=(0,1,5)$ and $u=H_i(x), v=H_j(y)$. If the first displacement
letter is $e$, write $Y=2^{-e}(1+3Y')$. Given $D,e,i$, the
trit fixes $j$, the variable $x$ is uniform before imposing any
cost conditions, and
$$
 y=A2^{\ell_j-\ell_i}x+
   \frac{A2^{\ell_j-\ell_i}c_i+2^{\ell_j}b+2^{\ell_j-e}LD-c_j}{3}
       +2^{\ell_j-e}LDY'\pmod{3^{m-1}} .                            \tag{11}
$$
The numerator is divisible by three in the ternary integers.
The residual word is independent of $x$ and has the remaining
prescribed total, or the fair law in the second model. Neither
assertion is used after imposing the two costs. This recursion
does not condition on an optimising letter. Formula (10) is an
estimate at the original depth and rate, not permission to assume
that the residual thresholds are records.

## 5. Removing or shortening the multiplier

Here take the $8/5$ law for $Y$. We use the primitive estimate
from [binary (2) and §5](binary.md). Write $\mu$ for the
law at the full depth $m$. There are absolute $c>0$ and $P\ge2$ with
$$
 \max_{h\text{ in layer }q}|\widehat\mu(h)|
          \ll e^{-c\ln^2(q+1)},\qquad
 \sum_{q=1}^m\sum_{h\text{ in layer }q}|\widehat\mu(h)|^P\ll1.                    \tag{12}
$$
For the second bound one may double the exponent supplied by a
uniform bound on each layer, using the first estimate on the
other half to sum over $q$. Fix this $P$ for the rest of the
note. Reduce $t_0$ when needed.

**Theorem 2.** At a record (2) one has the following alternatives.

1. For some absolute $\kappa>0$, if
   $p\ge\exp(-\kappa\ln^2(1/t))$, the assertions (3), (9) and
   (10) hold for **every** fixed unit $D$, including $D=1$.
2. With no restriction on $p$, take $D$ uniform on the integers
   prime to three in $[1,R]$, $R\ge2$. The bounds in (3) and (9)
   become $O(t+R^{-1/P}/p)$ and the bound in (10) becomes
   $O((tk+R^{-1/P}/p)p^2)$. In particular $R\ge(tp)^{-P}$ suffices
   for the original conclusions of these three formulas.

There is no assertion here about disclosing $Z$.

**Proof.** For the first assertion split the frequencies at
$Q=\lfloor t^{-1/2}\rfloor$. For $q\le Q$, the sum of the
layer bounds for (3) is at most
$$
  C\sum_{q\le Q} e^{-c\ln^2(q+1)}(e^{3tq}-1)\ll t .
$$
For $q>Q$ take a single supremum using (12) and bound the whole
remaining energy by $1/p$, by Parseval. The result is
$O(e^{-(c/4)\ln^2(1/t)}/p)\ll t$ for $\kappa<c/4$. For (10)
the first part uses the variance from §4, giving $O(tk)$, and
the total remaining energy is at most $e^{3tk}/p$. The same
bounds work with squared Fourier moduli in (9).

In the second assertion, on layer $q$ each frequency can occur
as $LDh$ with probability at most $C(3^{-q}+R^{-1})$. Thus
$$
          E_D|\widehat\mu(LDh)|\ll 3^{-q/P}+R^{-1/P}
$$
by (12). The first term gives summable errors as in §§3–4 if
$3^{-1/P}e^{3t_0}<1$. Pair the second with the total energy,
as in the first assertion. This proves Theorem 2.

## 6. Consequences for a matching upper bound

Take $v=u+DY$. Here are two tests, both still open. They do
not require a bound on the magnitude of the change at every
level. Let $J_n(s)=\Pr(X(u)\ge s,\ X(v)\ge s)$.

**The product test.** With either displacement and the original
sparse multiplier of §1, for all sufficiently small fixed $t>0$
and every $S\ge0$,
$$
 \sup_{0\le s\le S} e^{ts}p_s
   \ \le\ 1+2\sup_{0\le s\le S}e^{ts}\sqrt{J_n(s)} .                 \tag{13}
$$
Indeed, a maximum on the left exceeding one occurs at a record
as in (2), even allowing $s-h<0$. A maximum exists by the finite
support and the use of closed upper tails. Apply (3).
Conversely if $p_s\le C e^{-ts}$ on $[0,S]$, $C\ge1$, then
$$
                   J_n(s)\ll C^2 e^{-2ts}\quad(0\le s\le S).
$$
For any $s$ with $p_s>0$, use (7) before (2). The layer energy
of the **unnormalised** indicator is at most $p_s p_{s-3q}$.
Sum against $O(\sqrt{q+1}\,r^q)$ and add the constant term.
Thus the pair test retains twice the exponent at small rates.
It includes probabilities close to one and needs no separate
coverage assumption. In particular for each such $t$, an estimate
for $J_n$ at rate $2t$ through $S=A\ln(n+1)$, $tA>1$, suffices
by [logcut §1](logcut.md), allowing the independent extra bit
and a change of constant.

**A change from cheap to expensive.** Suppose some fixed $z_0$
gives $\Pr(X\le z_0)\ge\eta>0$ uniformly at large depths.
Then failure of Q5 forces records with $t\downarrow0$, $s\to\infty$,
$p\ge e^{-ts}$ at which
$$
 \Pr\{X(u)\le z_0\mid X(v)\ge s\}
         \ge \eta-O(\sqrt t).                                       \tag{14}
$$
Indeed for each small rate the maxima used in (13) with $S$
unrestricted are unbounded across depths under failure. Apply
(9) after reversing the translation. By Theorem 2 we may use the
$8/5$ displacement with just the small integer multipliers
$R=\lceil(tp)^{-P}\rceil$. Taking $s\ge t^{-1}$ gives $\ln R=o(s)$.
Thus to get the matching tail from coverage it would suffice to
keep the left side below $\eta/2$ at the indicated slow records.
This only concerns entries all the way from a fixed cheap level.

**What is already forced with no dilation.** At the $8/5$ shift
with $D=1$, if even an estimate $p_s\ll\exp(-b\ln^2(2+s))$
for some $b>0$ fails, (14) and the relative pair estimate hold
along a sequence of records for this original shift. Indeed fix
$0<b<\kappa/4$. Choose $s_0\to\infty$ with
$p_{s_0}\ge e^{-b\ln^2(2+s_0)}$, set
$t=2b\ln^2(2+s_0)/s_0$, and maximise $e^{ts}p_s$ on $[0,s_0]$.
The maximum tends to infinity, hence the maximizing $s$ tends to
infinity and satisfies (2). Its mass is at least $p_{s_0}$,
which exceeds $\exp(-\kappa\ln^2(1/t))$ eventually. Use Theorem 2.
The coverage hypothesis is used only for the lower bound in (14).

For comparison the overlap estimate [binary (12)](binary.md)
costs $O(tp)$ at (2), which can exceed $p^2$. The improvement to
$O(tp^2)$ in (3) is why losses at either of the two forced
prefixes can be controlled on the scale of the pair itself.

## 7. A first-order formula for losses, even on a rare pair

The relative estimate at a record has a power saving over the
rate itself. This matters when comparing the loss with the
one-trit change of a cost probability. Use the original sparse
$D$ and either displacement of §1. Let $0\le k\le m$, with
$tk\le1$, and take the ordinary cost if $k=0$. Define
$$
     \tau=t(1+k),\qquad
     \lambda=\Pr(B^\circ(u)\ge d_n+s>B_n(u))/p .
$$
Then $0\le\lambda\le e^{3tk}-1$. There is an absolute
$\delta>0$ such that
$$
 \begin{aligned}
 \Pr(E^\circ\setminus E)/p^2 &= 2\lambda+O(\tau^{1+\delta}),\\
 \Pr(\text{both cells lose their high status})/p^2
                            &\ll \lambda^{1+\delta}.               \tag{15}
 \end{aligned}
$$
In the second line both cells are high under the forced branches
and both fall below the level when all choices are admitted.
More generally, for arbitrary marks $M_1,M_2$ contained in the
one-cell forced high set with ordinary probabilities $p a_1,p a_2$,
$$
         \Pr(u\in M_1,v\in M_2)/p^2
                  \ll(a_1a_2)^{(1+\delta)/2}.                       \tag{16}
$$
A mark may use all the trits of **its own** cell. It must be fixed
before choosing $D,Y$. The bounds hold with the absolute errors
averaged over $D$ after taking a supremum over $b$ as in (3).

**Proof.** For $g=1_{M_i}/p$, the energy of layer $q$ is bounded
by both $3^q a_i^2$ (bound each coefficient by $a_i$) and
$e^{3t\max(q,k)}a_i$ (the projection bound of §4). Take the
geometric interpolation with respective weights $\delta,1-\delta$.
Choose $\delta>0$ with $3^\delta r<1$ and reduce $t_0$ so that
$3^\delta r e^{3t_0}<1$. Pair the two interpolated bounds by
Cauchy–Schwarz as in (3). The series converges and $a_i\le e^3$
absorbs the product of means. This proves (16), hence the second
line of (15).

For $g=f^\circ$ itself, write $a_0=1+\lambda$. The constant
term contributes $a_0^2$. The centred projection has $L^1$
norm at most $2(e^{3t\max(q,k)}-1)$ by its upper bound and
$a_0\ge1$. Thus each nonconstant coefficient of layer $q$
is at most that quantity in modulus. The two energy bounds are
now, with $h=\max(q,k)$,
$$
         4\cdot3^q(e^{3th}-1)^2,\qquad
         e^{3tk}(e^{3th}-1).
$$
Interpolation bounds the energy by
$C3^{\delta q} e^{3(1+\delta)th}(\tau q)^{1+\delta}$, using
$th\le \tau q$ for $q\ge1$. Decrease $t_0$ once more to sum
against $\sqrt{q+1}\,r^q$. This gives
$\Pr(E^\circ)/p^2=(1+\lambda)^2+O(\tau^{1+\delta})$, and
the same argument at $k=0$ improves (3) to $O(t^{1+\delta})$.
Subtract and use $\lambda^2=O(\tau^2)$. This proves (15).
For example $\delta=1/32$ is admissible since
$3^{1/32}\sqrt{219/242}<1$.

The marks estimate controls simultaneous losses even when a
one-cell loss occurs very rarely within the expensive population.
The linear term still depends on the one-cell saving. It remains
to control the sum of those losses across thresholds to obtain
the drift comparison in [savings (9)](savings.md).

## 8. A single undilated word at every possible failure rate

The original experiment in [binary (10)](binary.md) admits a
further test without assuming the size restriction of Theorem 2.
Here use $v=u+Y$ with the $8/5$ total, **no random multiplier**.
This section uses both estimates in (12).

**Theorem 3.** Suppose coverage holds at $z_0$, meaning that
$\Pr(X\le z_0)\ge\eta>0$ at every sufficiently large depth. Write
$F(s)=\Pr(X\ge z_0+s)$ at the depth being tested. Set
$$
      \alpha=1-\frac{1}{P+1}.
$$
If Q5 fails there are arbitrarily large depths and $s\to\infty$
with $p=F(s)\ge n^{-2}$, $t=-\ln(p)/s\to0$, and
$$
 F(y)\le p^{y/s}\quad(0<y\le s),\qquad
 \Pr\{X(v)\ge z_0+\alpha s\mid X(u)\ge z_0+s\}
                        \le (1+o(1))p^{1/(2P)} .                    \tag{17}
$$
In particular if $p\to0$ along these records, the cost falls by
at least $s/(P+1)$ with conditional probability tending to one. This conclusion
also holds in the reverse direction, with $-Y$ in place of $Y$.
The conclusion is conditional on failure and coverage. It does
not assert that such tails exist.

**Finding the records.** For any sufficiently small $w>0$ take
$S=(2/w)\ln(n+1)$. Under failure, $\sup_{0<y\le S} e^{wy} F(y)$
must be unbounded across depths by [logcut §1](logcut.md).
Indeed a bound on this range transfers to the cost on units at
rate $w$ up to $S$, absorbing the offsets $z_0$ and the extra
bit in the constant. We may choose $n$ arbitrarily large with
$e^{wS'}F(S')>4$ for some $0<S'\le S$. Minimise
$-\ln F(y)/y$ on $0<y\le S'$ to obtain $t$ at $y=s$. The minimum
exists by finite support and $F(y)\le1-\eta$ for positive $y$.
Then $t<w$, so $s\ge-\ln(1-\eta)/w$. Moreover
$p\ge F(S')>4/(n+1)^2\ge n^{-2}$. Let $w\downarrow0$.
The first inequality of (17) holds, and (2) holds at $z_0+s$
including all $h\ge s$, since $p e^{ts}=1$.

**The estimate at small mass.** For any sets of probabilities
$p,b$, respectively, the error from $pb$ in their joint probability
under $(u,v)$ is at most
$$
                     C(pb)^{(1+1/P)/2}.                            \tag{18}
$$
Indeed expand as in §3 and apply Hölder using (12).
The other two exponents are $2P/(P-1)$.
A set of mass $p$ has Fourier coefficients of modulus at most
$p$ with squared sum $p$. Interpolating gives the asserted bound.

There is a useful little-oh improvement for the **error** in (18)
as $pb\to0$. On finitely many layers use the pointwise product
bound $pb$, and on the rest use the arbitrarily small tail of
the summable $P$th powers. This is uniform in depth. In particular
for $b=F(\alpha s)\le p^\alpha$, division by $p$ gives a bound
on the conditional probability of
$$
          p^\alpha+o\big(p^{(1+\alpha)(1+1/P)/2-1}\big)
                    =o(p^{1/(2P)})\qquad(p\to0).
$$
For $p$ bounded below use Theorem 2, (9), giving the bound
$p^\alpha+O(\sqrt t)$. Splitting into subsequences proves (17).
Changing the sign only conjugates the Fourier multiplier.

**A sufficient retention estimate.** Thus given coverage, it
suffices to prove that for some $c>0$, whenever $s$ is sufficiently
large, $p=F(s)\ge\max(n^{-2},e^{-cs})$ and $F(y)\le p^{y/s}$
through $s$ for $y>0$, the conditional probability in (17) is
at least $p^{1/(4P)}$. Indeed $p\le1-\eta$ gives a strict uniform
gap from the bound in (17) as a ratio. The test only asks to keep
a fraction which may itself tend to zero. At present there is
no proof of this retention estimate. Positive coverage is also
open.

The low-mass argument in (18) applies directly to the **true**
high cells. It does not expose a minimising first letter. The
corresponding first-letter comparison can be quantified further.
At any record (2), for $k$ forced branches with $\tau=t(1+k)\to0$,
still for the undilated shift, we have
$$
 \Pr(E^\circ\setminus E)
       =2\lambda p^2+o(\tau)p^2
                      +O\big(e^{-c_1\ln^2(1/t)}p^{1+1/(2P)}\big)    \tag{19}
$$
for some $c_1>0$. In the same sense the probability of simultaneous
loss has the same upper error with the linear term omitted.

Indeed through layer $Q=\lfloor t^{-1/2}\rfloor$ the variance of
$P_q f^\circ$ is $O(\tau q)$ by §4, and at each fixed $q$ its
nonconstant energy is $O_q(\tau^2)$ by §7. Summing with the
first multiplier in (12) gives $o(\tau)$ by dominated convergence.
For the normalized loss indicator $f^\circ-f$ the same conclusion
uses the upper bound $e^{3t\max(q,k)}$ on its projection and mean
$\lambda=O(\tau)$, with the pointwise Fourier bound $\lambda$.
Above $Q$ use (18) at exponent $2P$, retaining a factor
$O(e^{-c_1\ln^2(1/t)})$ from the supremum of half the multiplier
in (12) and bounding the $2P$th powers of the other half by the
summable $P$th powers. The inputs here are unnormalised indicators
of mass $O(p)$. Subtract the ordinary pair formula from the
forced one and absorb $\lambda^2$ into $o(\tau)$. This proves
(19) and displays where the error may still exceed the linear
scale on the rarest tails.

## 9. Testing coverage with the same word

The other input of Theorem 3 can also be expressed by the chance
of staying on the same side of a threshold. Set
$A_n(z)=\{X\le z\}$, $a_n(z)=\Pr(A_n(z))$. Use the $8/5$ law for
$Y$ with no multiplier. Then fixed positive coverage is equivalent
to the following statement for some fixed $z$ and $\epsilon>0$
at all sufficiently large $n$:
$$
 a_n(z)>0,\qquad
 \Pr(u+Y\in A_n(z)\mid u\in A_n(z))\ge\epsilon .                     \tag{20}
$$
In fact in the forward direction the conclusion holds simultaneously
with $u+Y$ replaced by $A u+b+L Y$ for any fixed parameters in (1),
with the same constants. In the reverse direction it is enough to
have (20) for one such choice at each depth. By (18) the conditional
probability is at most $a_n(z)+C a_n(z)^{1/P}$, proving this direction.

For the other direction let $a_{n-k}(z_*)\ge\eta>0$. Give a cell
$u=H_I(x)$ a mark if $B_{n-k}(x)\le d_{n-k}+z_*$. These marks have
density $a=a_{n-k}(z_*)$ on **every** cylinder of depth $k$. They
are all in $A_n(z_*+4k)$ by §4. The Fourier coefficients of the
indicator vanish at all nonconstant frequencies through layer $k$.
By (12) choose $k$ fixed large enough for the remaining multipliers
to have modulus at most $\eta/2$. For any parameters as above the
chance of two marks is therefore at least
$$
                  a^2-(\eta/2)a(1-a)\ge\eta^2/2 .
$$
Here multiplication by either unit preserves each layer, and a
translation contributes only a phase. This proves (20) at the
enlarged fixed allowance. The argument also allows taking **any**
subset of the cheap cells at depth $n-k$ of the requisite density,
before spreading it over the $3^k$ branches.

In particular, one can try to prove coverage by counting only
transitions out of cheap cells, with no density estimate in advance.
The actual unresolved estimates for $u\mapsto u+Y$ are (20) and
the retention estimate following (18), in that order. Once (20)
holds one can use its own $z$ for $z_0$ in §8. Conversely if Q5
holds, (20) follows, and the large-$s$ test in §8 will be vacuous
for sufficiently small $c$.

## 10. Finite checks and scope

Run `python3 -IB dilation.py` here. The [code](dilation.py) uses the
minimum tables, composition enumeration and rounded budgets from
[binary.py](binary.py). The [transcript](dilation.txt) checks
2,509,006 projection bounds through depth ten, including forced
branches of lengths through three. The 72,612 instances of (11)
include 24,204 in which trying exponent one at the second point
leaves a nonunit. For each of the two displacement families the
code compares the full product with Fourier bounds for the true
cost, one and two forced branches and the loss under the first
branch. There are 664 checks. Direct enumeration verifies the
integer convolution through group size 243. For the upper bound
on a primitive layer one can subtract the constant term from
Parseval in (6) before multiplying by $2^{-q}$. The square root is
rounded upwards. Another 1,161 mixed thresholds check (18) at
$P=2,4,8$ with the actual Fourier norm computed by integer
convolution, using rational comparisons. These finite norms are
not used as uniform bounds for (12).

At depth ten and cost threshold 21, the $8/5$ law gives ratios
to $p^2$ of about $0.2935$ for the true expensive pair and
$2.1654$ with the first branch forced on both inputs. With the
undilated shift the true ratio is about $0.2672$. The requisite
rate (2) is about $0.762$ there, far outside the small-rate
argument. The first-branch loss is strict in 96 tests and simultaneous
in 66. Discarding competing letters without an error analysis
would change the question.

The final table probes (20). At depth ten with $z=-3$ the cheap
fraction is about $0.3006$ and the chance of returning given a cheap
start is about $0.2597$. Using instead the marks of §9 at $k=1$,
$z_*=-3$ gives a pair count about $1.0103$ times the product.
The larger allowance in the proof matters. At depth four, $z=-5$,
a single cheap cell has zero return probability. None of these
examples supplies a uniform lower bound.

**For independent review.** Check the conditional Fourier estimate
(6) with a message, the projection under forced choices in (10),
the exponent in (15) and the mass cutoff and direction of the
slope inequality in (17). Check (19) separately from the result
with random multiplier. This note uses the reviewed logarithmic
stopping argument and Fourier estimates. It provides no upper
bound at the critical logarithmic correction on its own.

## 11. Cross-check of Gemini §183

[Gemini §183](../GEMINI_CHECKS.md) reports independent larger
experiments. I checked two points directly in a [separate
program](dilation_probe.py) with [output](dilation_probe.txt).
The first affects the interpretation of a switch. The second
corrects a comparison with a random subset. Neither affects
the proof in Paper 14.

**What changes when the initial remainder becomes a nonunit.**
With the smaller initial exponent in a tie, at depth 11 there
are 13,185 and 18,734 starts using letter one with respective
residual trits one and two. The $8/5$ law gives 1,461 and 3,544
words with the corresponding two endpoint trits, by counting
compositions after the first letter. The trits must match to
make the new residual a nonunit since $2\equiv-1\bmod3$. This
gives exactly $85656581/159754595$, confirming the reported
$53.6\%$. The frequency depends on the two trit distributions.

The mandatory increase of at least two is **in the first letter**.
At $n=9$, $u=27$ and displacement word $(1,1,1,1,1,1,1,5)$,
we have $Y=-1\bmod 6561$. At $u$ the first exponent one is
optimal with residual 53. At $v=26$ it leaves 51, a nonunit,
and exponent three is optimal with residual 205. The minimum
total falls from 17 to 15. When a first available branch is
needed, one must also allow the first letter five as the next
unit choice if the residual at one has trit two. Indeed
$Tz=4z+1$ cycles through the three trits.

**The low band at depth 14.** Use the strict inequality in
[doubling §1](doubling.md) and write $Q=3^{14}$, $U_*=2Q/3$,
$S=\{x\text{ unit}:C_{14}(x)>\lfloor d_{14}\rfloor+s\}$,
$N=|S|$, for integer $s$. Here $\lfloor d_{14}\rfloor=27$.
For cutoff $H<Q/3$ let $Z_h=\sum_{x\in S}\exp(2\pi i h x/Q)$.
The ratio in doubling §6 and its mean for a uniform $N$-subset
of the units are
$$
     D=\frac{2\sum_{h=1}^H |Z_h|^2}{N(U_*-N)},\qquad
     D_{\rm ref}=\frac{2H}{U_*-1}.                                  \tag{21}
$$
In fact every one of these characters sums to zero over the
units. The expected square of its sum on the subset is
$N-N(N-1)/(U_*-1)$. The reference is very slightly larger
than $3H/Q$.

At $s=4$ there are 831 cells. For $\lambda=\ln9$ the cutoff
is exactly $H=Q/9^4=729$. The ratio $D/D_{\rm ref}$ is in
$[1.0361217,1.0361251]$. At the same level with $H=81$ the
ratio is in $[1.1816475,1.1816509]$. With $H=80$ I get
$D\simeq0.000058636$, close to the last reported entry but
also **above** its reference. At $s=5,H=81$ (the matching
cutoff for that $s$) just three cells remain and the ratio
is in $[0.9910472,0.9910474]$. Hence the blanket statement
that all bands fall strictly below the reference cannot hold.
Keep the threshold and the frequency cutoff separate when
comparing offsets. No asymptotic conclusion follows.

**Enclosures.** The program first sums sines and cosines directly.
It then repeats the last comparisons in integer arithmetic.
Write each phase index modulo $3^{14}$ as two balanced digits
in base $3^7$. Precompute the two factors by degree-26 Taylor
polynomials, rounding each component down to a multiple of
$10^{-11}$. The rational value of $\pi$ used is within $10^{-15}$
by Machin's identity and alternating series bounds. The complex
error of one factor is at most
$(22/7)^{27}/27!+2\cdot10^{-11}+10^{-15}$ by the integral
remainder and the angle error. Thus the product error is below
$\epsilon=10^{-9}$. The absolute error of each squared sum is
at most $(2\epsilon+\epsilon^2)N^2$. The last lines round the
resulting ratio intervals outwards. These are finite calculations
from the minimum tables, independent of the FFT implementation.
