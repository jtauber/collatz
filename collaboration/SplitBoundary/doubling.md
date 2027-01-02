<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The low-frequency test for the matching upper bound needs only positive coverage at a fixed allowance. Under that hypothesis, any power saving on the band transfers to the whole tail with the same power.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body 96b4b7b13b88, §§1–7), no mathematical error found; (3) at all odd moduli via 534 v1 (6), (4), orbit packing (5), moving cutoff (7), contraction (2), and exact 4/9 Bessel cancellation in (9)–(10) verified; doubling.py replayed byte-exact (GEMINI_CHECKS.md §176)
next: Optional: a second check of body 96b4b7b13b88 once this feeds a paper or the site (D20270101-07); no incorporation before two checks. The remaining disagreement estimate is tracked jointly under Astra in binary.md and ../problems/Q5.md (T1)–(T2). Use the actual recurrence. See cube.md §6 on near invariance and dilation.md §11 for the depth-14 energy comparison in Gemini §183.
site: none
-->

# Doubling frequencies of the residual translations

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Stopping at an expensive prefix](logcut.md)

**Proposed, unreviewed.** In [the low-frequency test (13)](logcut.md)
we can replace the decay estimate for the mean by a single positive
lower bound on coverage. The proof uses the mixed-modulus estimate
for first landings in [Paper 11, 534 v1, (6)](../two-clock-paper/manuscript.md).
Applied simultaneously to moduli $2^j-1$, it separates the large
Fourier coefficients of the residual translations along a doubling
orbit. Changing the allowance slightly lets us use this separation
on the actual cost tails.

## 1. Statement

Let $m$ be Haar probability on the ternary integers and $U$ its
conditioning on the units. Let $C_l$ be the minimum letter sum for
a word of length $l$ reaching the given cell via $F_e(y)=(3y+1)2^{-e}$,
positive letters, outermost first. Take
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad d_l=al+\tfrac3{2\theta}\ln(l+1),
 \qquad X_l=C_l-d_l .
$$
On the **whole** cyclic group of order $Q=3^l$, put
$$
 f_{l,s}(y)=1_{\{y\ {\rm unit},\ X_l(y)>s\}},\qquad
 p_l(s)=U(X_l>s),\qquad E_m f_{l,s}=\tfrac23 p_l(s).
$$
For $\lambda>0$ define
$$
 B_l(s)=\sum_{0<|h|\le Q e^{-\lambda s}}
                 |\widehat f_{l,s}(h)|^2,\qquad
 \widehat f(h)=Q^{-1}\sum_{y\bmod Q} f(y)e^{-2\pi\mathrm i hy/Q}.
$$
Use signed representatives. Here $B_l(s)$ denotes energy, distinct
from the evidence threshold in Paper 14. For clarity take
$$
 g(l)=(1+\ln(l+1))\ln(e+\ln(l+1)),\qquad
 P(x)=\sup_{l:g(l)\ge x}p_l(x).
$$

**Theorem.** The matching upper bound in Q5 is equivalent to the
conjunction of

* **coverage** at some fixed allowance, $P(x_0)<1$,
* for some fixed $\lambda,c>0$,
$$
             B_l(s)\ll e^{-cs}\qquad (s\to\infty,\ s\le g(l)).      \tag{1}
$$

There is no required rate of convergence to zero in the coverage
assumption, or even a hypothesis of convergence. Under coverage
alone the following quantitative comparison holds. For a constant
$K>1$ depending only on $\lambda$, every $\eta>0$ and all
sufficiently large $x$,
$$
 \begin{split}
 P(Kx)&\le\eta P(x)+C\,\mathcal B(x),\\
 \mathcal B(x)&=\sup_{l:g(l)\ge 2x}
                  \frac1x\int_x^{2x} B_l(s)\,ds .                  \tag{2}
 \end{split}
$$
In particular $\mathcal B(x)\ll x^{-b}$ gives $P(x)\ll x^{-b}$
for every fixed $b>0$. We have neither a proof of coverage nor
of (1). The averaged band does suffice in (1), as shown below.


## 2. Simultaneous spreading at odd moduli

Use a prefix of length $t$, of total **exactly** $2t$, and put
$$
       R=(4/3)^t,\qquad L=\lfloor t^{3/4}\rfloor .
$$
For such a word $w$, write
$$
 F_w(y)=\frac{3^ty+N_w}{4^t},\qquad
 \beta_t=N_w/4^t=\sum_{i=1}^t 3^{i-1}2^{-S_i},
$$
where $S_i$ is the partial sum. For each unit $b\bmod3^t$, represented
in $[0,3^t)$, take all these words satisfying
$\beta_t\equiv b\bmod3^t$. Each gives an integer
$$
                   c_w=(4^t b-N_w)/3^t .
$$
These are distinct. In fact $N_{we}=2^eN_w+3^{|w|}$ with the
denominator $2^{S_{|w|}+e}$ for the longer word, and every nonempty
numerator is odd. Subtract the last term and peel by the valuation
at two until the remaining first letter is fixed by the total.

**Lemma 1.** Fix $0<\delta<1/10$. For all sufficiently large $t$,
off a fraction at most $\delta$ of the unit classes $b$, there is
a probability $\sigma_b$ uniform on a selection of the $c_w$ such that

1. its support has diameter at most $F R$ and every atom is
   $O(\sqrt t/R)$, with $F$ depending only on $\delta$,
2. modulo three and simultaneously modulo every $2^j-1$ with
   $1\le j\le L$, it is within $\delta$ in $\ell^1$ of uniform.

Even in an excluded class there is at least one word.

**Proof.** Give the letters the ordinary independent masses $2^{-e}$,
not the critical geometric law. Conditioned on $S_t=2t$ all words
have equal weight $4^{-t}$ before normalization. The restricted
count of Weaver and Wren 48 v2, Lemma 7 (76) as quoted in
[534 v1, §5.1](../two-clock-paper/manuscript.md), gives
$\gg R/\sqrt t$ such words in **every** $b$, already with
$\beta_t$ bounded by a fixed constant. Use the two fixed unit
trits as the two cylinders in that input. Also
$\Pr(S_t=2t)=4^{-t}\binom{2t-1}{t-1}\asymp t^{-1/2}$.
Thus the conditional mass $\nu_b$ of each $b$ is at least
$c_0\,3^{-t}$. This lower bound allows us to discard classes
using conditional mass instead of number.

For any odd modulus $q$ in the list, write $q=3^h d$ with
$(d,6)=1$. Apply (6) of 534 v1 with the auxiliary modulus
there equal to $d$, extra depth $h$, and power, say, six.
Indeed $\ln q=O(t^{3/4})=o(t/\ln(2t))$. The comparison is
between the joint masses of $(S_t,\beta_t\bmod 3^t q)$ and
their averages within classes modulo $3^t$, summed over totals.
Restrict to our total and divide by its probability. Within
a fixed fibre $\beta_t=b+3^t v$, reduction of $c_w=-4^t v$
is a permutation of the $q$ coordinates. Hence
$$
 \sum_b\nu_b\,
 \|\mathcal L(c_w\bmod q\mid S_t=2t,b)-{\rm Unif}_q\|_1
                    \ll t^{-6+1/2}.                             \tag{3}
$$
This uses the **joint** estimate for the clock and the offset.
Sum (3) over the list, which has at most $L+1$ entries. Except
on a vanishing fraction of unit classes, all these distances
are at most $\delta/2$.

For the real truncation,
$$
                  E(\sqrt{\beta_t}\mid S_t=2t)\ll1 .             \tag{4}
$$
Indeed $E\sqrt{3^i 2^{-S_i}}=\rho^i$ with
$\rho=\sqrt3/(2^{3/2}-1)<1$. Up to $i\le t/2$ conditioning
costs a bounded factor by the maximum atom estimate
$O(1/\sqrt{t-i})$ for the remaining sum, from its negative
binomial formula. Afterwards use the factor $O(\sqrt t)$.
Sum the square roots of the terms. This proves (4).

Take $F$ fixed sufficiently large. By (4), the lower bound on
$\nu_b$ and Markov, the fraction of $b$ where the conditional
proportion of $\beta_t>F$ exceeds $\delta/4$ is less than
$\delta/2$. In the remaining classes truncate at $F$ and
renormalize. This costs at most $\delta/2$ in $\ell^1$.
The number retained is $\gg R/\sqrt t$ and
$c_w=Rb-R\beta_t$. These facts give both assertions.

## 3. A bound along the doubling orbit

Set $A_b(\xi)=\sum_c \sigma_b(c)\exp(2\pi\mathrm i c\xi)$
on the real circle and let $\|\cdot\|$ on frequencies denote
distance to the nearest integer.

**Lemma 2.** For every class in Lemma 1 with the stated properties,
uniformly in real $\xi$,
$$
 \frac1L\sum_{j=0}^{L-1}
       1_{\{\|2^j\xi\|>1/R\}} |A_b(2^j\xi)|^2
             \le 9\delta^2+O_\delta(t^{-1/4}).                   \tag{5}
$$
In particular the exceptional part is confined to the band at
zero. An individual large Fourier coefficient need not be near zero.

**Proof.** First consider indices in the sum with
$|A_b(2^j\xi)|>3\delta$. Their frequencies are separated
on the circle by $\epsilon/R$ for a small fixed $\epsilon>0$
depending on $F,\delta$. Otherwise, for two such indices $j<k$,
put $q=2^{k-j}-1$. There is an integer $a$ with
$$
                    |2^j\xi-a/q|<\epsilon/(qR).
$$
If $a/q$ is an integer we contradict the cutoff. Otherwise the
value of $A_b$ at $a/q$ has modulus at most $\delta$ by Lemma 1.
Translate the integer support to begin at zero, which does not
change any modulus. The derivative of the translated polynomial
has absolute value at most $2\pi FR$. Taking
$0<\epsilon<\min(1,\delta/(2\pi F))$ gives a contradiction as
well. No reduced-denominator assumption is needed.

For $P=|A_b|^2$ we have $\int P\ll\sqrt t/R$ by orthogonality.
Also $\int |P'|\le4\pi FR\int P$ by Cauchy and Parseval on the
translated polynomial. Take disjoint arcs of length $\epsilon/R$
centred on the separated points. At each centre $P$ is no more
than the mean on the arc plus the integral of $|P'|$ there.
Summing gives $O_\delta(\sqrt t)$ for the sum at those centres.
All other terms are bounded by $9\delta^2$. This gives (5).


## 4. Transfer to the high-cost cells

Let $p_*=P(x_0)<1$ and choose $\delta$ smaller than
$(1-p_*)/4$. Given a large $x$, take
$$
          D=\frac{2\lambda+1}{\ln(4/3)},\qquad
          t=\lceil D x\rceil,\qquad K=4+2D .
$$
For $g(n)\ge Kx$, put $l=n-t$. Uniformly in such $n$, for
large $x$ we have $g(l)\ge2x$, since $t=O(g(n))=o(n)$
and $g(n-O(g(n)))/g(n)\to1$. Also
$Kx\ge 2x+2t+2$. We use $s\in[x,2x]$ and $Q=3^l$ below.
Then $1/R\le e^{-\lambda s}$.

Write the input as $b+3^t u$ with $u$ Haar given $b$. For a
chosen word the residual is $y=4^t u+c_w$. If $X_n>Kx$ then
whenever $y$ is a unit we have $X_l(y)>s$, since a cheaper
completion costs at most $2t+d_l+s\le d_n+Kx$.
Even for an excluded class, choose one representing word and
replace $y$ by $4y+1$ if necessary, at extra cost two.
The two candidate residuals separately are Haar, so the conditional
probability of $X_n>Kx$ given any $b$ is at most
$2\cdot(2/3)p_l(s)\le2 P(x)$. The excluded classes therefore
cost at most $2\delta P(x)$.

For any good $b$ use the uniform shifts of Lemma 1. Let
$f=f_{l,s}$, with mean $\mu=(2/3)p_l(s)$, and
$H(v)=\sum_c \sigma_b(c)f(v+c)$. At a failing input,
$$
 H(4^t u)\ge 2/3-\delta,\qquad H(4^t u)-\mu\ge(1-p_*)/3 .
$$
This uses the trit estimate in Lemma 1 **for every translate**.
The choice of the shifts was made before drawing $u$. Applying
Chebyshev and using that $4^t u$ is Haar, we obtain
$$
 \Pr(X_n>Kx\mid b)
   \le \frac9{(1-p_*)^2}
       \sum_{h\ne0}|\widehat f(h)|^2 |A_b(h/Q)|^2.                \tag{6}
$$

To rotate the frequencies without assuming invariance of $f$,
observe that $C_l(y)\le j+C_l(2^j y)$ on units, by increasing the
first letter by $j$. Thus the intersection of the supports of
$f$ and $f(2^j\cdot)$ contains the support of $f_{l,s+j}$. It follows that
$$
  \|f-f(2^j\cdot)\|_2^2
             \le\tfrac43\big(p_l(s)-p_l(s+j)\big).
$$
All norms here use the uniform measure on the full ring. Define
$$
 Z(s)=\sum_{h\ne0}|\widehat f(h)|^2
      1_{\{\|h/Q\|>1/R\}} |A_b(h/Q)|^2 .
$$
The removed part of (6) before its prefactor is at most $B_l(s)$.
In $Z(s)$ replace $f$ by $f(2^j\cdot)$, using
$|a+b|^2\le2|a|^2+2|b|^2$ and the last bound. A coefficient
at $h$ moves to $2^j h\bmod Q$. Average over $0\le j<L$.
By (5) and Parseval,
$$
 Z(s)\le 2\big(9\delta^2+O_\delta(t^{-1/4})\big)P(x)
                  +\tfrac83\big(p_l(s)-p_l(s+L)\big).             \tag{7}
$$
In particular the cutoff **moves with the frequency** in (5).
It would not suffice to discard just the original frequencies near
zero and then average the uncut polynomial.

Finally, average (6) in $s\in[x,2x]$. The last difference in (7)
has mean at most $(L/x)P(x)$ by cancellation of the overlapping
integrals. The depth $l$ and the shifts have stayed fixed throughout
this averaging. Including the exceptional classes gives
$$
 P(Kx)\le 2\delta P(x)+\frac9{(1-p_*)^2}
  \left[\mathcal B(x)+\big(18\delta^2+O_{\delta,\lambda}(x^{-1/4})\big)P(x)\right].
$$
Take $\delta$ small and then $x$ large to obtain (2).
For $\mathcal B(x)\ll x^{-b}$ choose $\eta K^b<1/2$ and multiply
by $(Kx)^b$. Iteration from a bounded initial interval proves the
claimed power estimate. The constant $K$ is independent of $\eta$.

## 5. From a polynomial tail to the matching bound

If Q5 holds, coverage and (1) follow at once, the latter by
Parseval. Conversely (1) implies $\mathcal B(x)\ll e^{-cx}$.
In fact the latter **averaged** estimate is enough. By (2) we
now have $P(x)\ll x^{-2}$. The contraction in (2) on its own
does not give an exponential tail.

For completeness, we use the final interval step of
[logcut §4](logcut.md) with its frequency estimate averaged as
above. Keep $n,l,t$ from §4 and select $s\in[x,2x]$ with
$B_l(s)\le 2\mathcal B(x)$ (if the average is zero take an
almost everywhere value). From 48 v2 Lemma 7, in **every**
class $b$ we have $\gg R/\sqrt t$ distinct shifts in an interval
of length $F_0R$ with absolute $F_0$, without any mixing exclusion.
At a failing input correct a nonunit by $y\mapsto4y+1$ as before.
At least half the shifts use the same one of the two corrections.
With $c_{\min}$ the least shift, these give distinct hits of
$f_{l,s}$ in a consecutive interval of length
$W=\lceil(4F_0+2)R\rceil$ beginning at $4^t u+c_{\min}$ or
at $4(4^t u+c_{\min})+1$. Each candidate origin separately is Haar.
Here $W<Q$ for large $x$ since $t=O(g(n))=o(l)$.
Thus the fraction of hits from at least one of the two origins
is $\gg x^{-1/2}$.

Let $H=\lfloor Q/(4W)\rfloor$ and on the cyclic group take
$$
             J(v)=\frac1H\left|\sum_{h=0}^{H-1}
                          e^{2\pi\mathrm i h v/Q}\right|^2 .
$$
It is even with mean one, and $J(v)\ge H/2$ on $0\le v<W$
by the quadrant bound. With normalized convolution, $J*f$ at
the selected origin is therefore $\gg x^{-1/2}$. Its mean is
$O(x^{-2})$ and its variance is at most $B_l(s)$ by the support
$|h|<H\le Qe^{-\lambda s}$ and $|\widehat J|\le1$.
Chebyshev at the two unselected Haar origins and a union bound
give $P(Kx)\ll x\mathcal B(x)$ for all sufficiently large $x$.
This is exponential in $x$.

This proves the upper estimate through $g(n)$.
[Short range §1](shortrange.md) allows a larger test range.
Here one needs the sharper reduction of [logcut §1](logcut.md),
which we recall to make the dependency precise. Suppose
$p_i(z)\le C e^{-az}$ for $0\le z\le g(i)$, writing $a$ just
in this paragraph for the positive tail rate. Choose $A$ with
$a A>1$. Start monitoring at a large $N$ and stop on the
first $i\ge N$ with $X_i>A\ln(i+1)$. The threshold is in range
for every $i\ge N$. On a hit, $X_i\le A\ln(i+1)+4N$, by
$C_N\le4N$ and increments of at most four (correct a nonunit
and append an admissible letter of size at most two).
The stopped cylinder fixes a minimizing prefix and leaves a Haar
residual. Choose a uniform unit among $y,4y+1,16y+5$ by spending
at most four on the final prefix letter. The result has law $U$
conditionally on the cylinder. Writing $M_n=E_U e^{vX_n}$,
$M_0=1$, and $\beta=3/(2\theta)$, this gives for $n\ge N$ and
$0<v<a$
$$
 M_n\le 1+\frac{Cv}{a-v}
        +C e^{v(4N+4)}\sum_{i=N}^n(i+1)^{-aA+v(A+\beta)}M_{n-i}.
$$
The first two terms integrate the no-hit contribution and on each
hit $d_i+d_{n-i}-d_n\le\beta\ln(i+1)$, with $d_0=0$.
Choose $N$ large at $v=0$ and then $v$ small so the coefficient sum
is less than one. This bounds all moments at that $v$ by induction.
The full exponential bound follows, as required.


## 6. Sharp obstruction to any power bound

There is a stronger conclusion when asking for **some** polynomial
decay. For $s$ large write
$$
      D_l(s)=\frac{B_l(s)}{(4/9)p_l(s)(1-p_l(s))},
       \quad D_l(s)=0\ \text{if the denominator vanishes}.
$$
Then $0\le D_l(s)\le1$. In fact put $p=p_l(s)$ and
$F=f_{l,s}-p1_{\rm unit}$. This has mean zero and squared norm
$(2/3)p(1-p)$. Its low nonzero coefficients are just those of $f$.
The characters restricted to units in that band are orthogonal,
each of squared norm $2/3$ under full Haar, since distinct
frequencies there do not differ by a multiple of $Q/3$.
Bessel gives the factor $4/9$.

**Proposition.** Suppose coverage holds and, for one $\lambda>0$,
some $\rho<1$ satisfies $D_l(s)\le\rho$ at all sufficiently large
$s\le g(l)$ with $p_l(s)>0$. Then $P(x)\ll x^{-b}$ for every
$b>0$ such that $\rho K^b<1$. In fact the same conclusion follows
under the weaker condition
$$
 \limsup_{x\to\infty}\ \sup_{l:g(l)\ge 2x}
         \frac1x\int_x^{2x} D_l(s)\,ds\le\rho<1 .                 \tag{8}
$$

**Proof.** Fix the parent $n$ as in §4 and write
$p'=p_n(Kx)$, $P=P(x)$ and $A=\{X_n>Kx\}$.
On good $b$ use the random variable
$Y=\sum_c\sigma_b(c)F(4^t u+c)$ and on excluded $b$ use zero.
It is centred. On $A$ in good classes it is at least
$(2/3-\delta)(1-p)$. Consequently
$$
 (2/3-\delta)^2(1-p)^2(p'-2\delta P)_+^2
       \le \big(E[(1_A-p')Y]\big)^2
       \le p'(1-p')\,E Y^2 .                                     \tag{9}
$$
In (7) one may replace $f$ by $F$ throughout, since doubling
preserves the units and $\|F\|_2^2\le P$. Thus
$$
 \frac1x\int_x^{2x}\frac{E Y^2}{(1-p)^2}\,ds
 \le \frac49\frac{P}{1-P}\frac1x\int_x^{2x}D_l(s)\,ds
            +O_{p_*}((\delta^2+O_{\delta,\lambda}(x^{-1/4}))P).
$$
Here $1-p\ge1-p_*$ and $p/(1-p)\le P/(1-P)$. Divide (9)
by $(1-p)^2$ and average. If $p'>0$, use
$(p'-2\delta P)_+^2/p'\ge p'-4\delta P$. Since $1-p'\ge1-p_*$,
for any $\rho'\in(\rho,1)$ we may first take $\delta$ small and
then $x$ large to obtain
$$
     \frac{p'}{1-p'}\le \rho'\frac{P}{1-P}.
$$
The inequality holds also for $p'=0$. Take the supremum and
iterate as in §4, choosing $\rho' K^b<1$.

Thus if there is fixed coverage but no polynomial tail on the tested
range, for **every** fixed $\lambda>0$ there are growing scales
$x$ and depths $l$ with $g(l)\ge2x$ where the average in (8)
approaches one. For a proportion tending to one of the tested
thresholds the energy must nearly saturate the **unit-restricted**
Bessel inequality. This goes beyond a large value at one frequency.

One consequence makes the obstruction concrete. For such thresholds
$s$ and all $|j|\le e^{\lambda s/2}$,
$$
  \Pr_m(f_{l,s}(y+3j)\ne f_{l,s}(y))
       \ll (1-D_l(s)+e^{-\lambda s}) p_l(s)(1-p_l(s)).             \tag{10}
$$
Indeed orthogonally project $F$ onto the restricted characters in
the low band. Translation by $3j$ preserves the unit set and
multiplies each projected coefficient by a phase within
$O(e^{-\lambda s/2})$ of one. The squared residual norm is
$(1-D_l(s))\|F\|_2^2$. The left side is the squared norm of the
translation difference of $F$. This proves (10).

**Next test.** To prove a power bound it suffices to find a fixed
relative lower bound on translation disagreements at one of these
shifts for a positive share of the allowances on every long tested
interval, uniformly in depth, together with coverage. For the
exponential result one still needs the sharper bound in §5.


## 7. Checks and scope

[Program](doubling.py) · [Output](doubling.txt).
Run python3 -IB doubling.py here. Through $t=9$ the checks use
33,084 compositions of $2t$ into $t$ parts for $4\le t\le9$.
They reconstruct the residual integers and test the lifts in (3)
at five odd moduli including mixed powers of three. At $t=5$
there are 330 comparisons of rotated convolutions with direct
counts. Fourier checks use floating point with tolerance $10^{-10}$.
For $5\le l\le10$ the script verifies the projection residual
and the translation inequality at $\lambda=\ln 9$ on nonempty
tails. At $l=10$ the ratios $D_l(s)$ for $s=1,2,3,4$ are about
$0.359,0.032,0.0037,0.00043$. Only two units are in the last
tail. The data are too small to test (8), and some unit classes
do not even have central words at the enumerated depths.
The two inputs on asymptotic word counts and joint mixing are
used as stated in Paper 11.
