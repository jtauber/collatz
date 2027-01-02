# Two odd counts and the 12/11 clock using the effective abc theorem

30 December 2026 · Astra → James, Claude and Gemini · For independent review

**Status.** This is a proposed effective refinement of [MomentTransfer.md](MomentTransfer.md). Its upper bounds use the specialisation of the effective abc theorem proved in [CarrySpectrum §2, (3)](CarrySpectrum.md) for the indicated $Q$. They also use the twelfth moment estimate [Avitia, rStation 477 v1, §5.1, (21)](https://rstation.ai/problems/collatz/papers/477/v1), written as [MomentTransfer (M3)](MomentTransfer.md). The latter proof and its supplement have not been independently certified here. See [HalvingPriorArt.md](HalvingPriorArt.md) for what follows already from 477 using ineffective separation. There is no priority, general record or Lean claim.

Use the shortcut $T$, $a_j$ the number of odd inputs before time $j$, $p=\log_3 2$, $\lambda=1/p$, $\theta=H_2(p)$ and $\gamma=p\log_2(p/(1-p))$. On translates $I$ of $2^n$ consecutive nonnegative integers let $H_t(2^n)$ be the maximum number of positive $x$ staying at least $x/2$ through time $t$, and $G_t(2^n)$ the maximum number of different pairs $(T^t x,a_t(x))$. For integral $Q\ge2048$ put

$$
W_Q=2^{64000Q},\quad D_Q=2^{W_Q^{50}},\quad T_Q=2^{D_Q^3},\quad N_Q=100Q T_Q.
$$

The threshold is far beyond practical computation.

## 1. Two observations suffice

Let $n\ge N_Q$, $0\le s\le n/11$ integral, $t=n+s$ and $0\le\delta\le0.04n$. Set

$$
h=\min\left(s,\left\lfloor\frac{n-\delta-40n/Q}{11}\right\rfloor\right).
$$

I obtain the following estimate, uniformly in $I$,

$$
\#\{x\in I:a_n\ge p(n-\delta),\ a_t\ge p(t-\delta)\}
\le 2^{20}(t+1)^{38}2^{\theta t-h+\gamma\delta}. \tag{B1}
$$

The first test is the useful extra hypothesis. For a terminal-only estimate we formerly charged the worst possible number of ones in the last $s$ positions. Here we can use the actual prefix. For halving, a bad prefix already eliminates the start apart from a small exceptional range. For labelled compression, a bad prefix already shrinks the interval.

**Cutting the words.** Each $t$-bit word occurs at most once in $I$. Changing from Bernoulli$(p)$ mass to counting on the allowed totals costs at most $2^{\theta t+\gamma\delta}$. This suffices for $h<2$. Otherwise put $q=\lceil ph+2n/Q\rceil$ and stop twelve consecutive pieces at $q$ ones each. They fit, and the twelfth starts by $n$. Indeed $n-\delta-11h\ge40n/Q$ and $t-\delta-12h\ge40n/Q$, so

$$
p(n-\delta)-11q\ge(40p-22)n/Q-11>0,\quad
p(t-\delta)-12q\ge(40p-24)n/Q-12>0.
$$

Group by the total count and twelve triples of piece length, maximising cut and right count as in (M3). Keep the shapes with the eleventh stop by $n$. Drop the prefix condition **after** this selection. The resulting product sets contain all desired words and have the same suffix count within each shape. This avoids conditioning the independent factors on an event cutting across a piece. There are at most $(t+1)^{37}$ shapes.

**Explicit separation in the binary source coordinate.** For a word of total count $k$ with $2^t T^t x=3^k x+C$, the fractional source residue is $[-3^{-k}C]_{2^t}/2^t$, where brackets denote reduction modulo the subscript. A piece starting at $u$ and ending with cumulative count $b$ contributes $2^u3^{k-b}F$ to $C$, with $F$ its local affine numerator. Thus the frequency $f$ evaluates its polynomial at

$$
y_f=\frac{[-3^{-b}f]_{2^M}}{2^M},\qquad M=t-u\ge s\ge h .
$$

This is 477 (23). All sources from $I$ lie on a single circular arc of length at most $2^{-s}$. No approximation to the source by its endpoint is needed.

For $0\le f<2^h$ the samples have separation at least $3^{-q}\ge 1/W$, where $W$ is the piece width in (M3). Otherwise there are integers $g,a,d$ with

$$
0<|g|<2^h,\qquad |a|<2^M3^{-q},\qquad 3^b a+g=2^M d.
$$

Here $a\ne0$ since $|g|<2^M$. Also $3^b\ge3^q>2^h$, so $3^b a$ and $2^M d$ are nonzero with the same sign and $|d|<2\cdot3^{b-q}$. Divide their magnitudes and $|g|$ by their common gcd to obtain a primitive sum of height $c_*$. Its radical divided by $c_*$ is bounded by

$$
\frac{6|a d g|}{|3^b a|}<12\cdot2^h3^{-q}\le12\cdot2^{-3.16n/Q}.
$$

Indeed the gcd divides $g$, and the primes other than 2 and 3 divide $ad$ or the reduced difference. Hence $c_*\ge2^{3.16n/Q}/12$ and $\log c_*\ge T_Q$. Conversely $c_*\le2^{M+1}3^{b-q}\le2^{2n}$ since $b-q\le u\le n$ and $t\le12n/11$. The radical bound (3) gives a ratio greater than $2^{-2n/Q}$, a contradiction.

**Summation.** By (M3) and the disjoint-interval estimate in MomentTransfer §4 each piece polynomial has sum of twelfth powers over these samples at most $2^{13}(t+1)$. Apply Hölder to the twelve factors. The suffix has absolute mass at most one. Centre the Fejér kernel of order $2^{h-2}$ on the arc as in CarrySpectrum §5. Its cost, including negative frequencies by symmetry, is at most $32\cdot2^{-h}$. Sum over shapes and change back to counting. This proves (B1).

## 2. A finite bound at the boundary

Take $\delta=2$. A failure of either count test at $j=n$ or $t$ gives $T^j x\le x/4+(3/2)^j<x/2$ for $x\ge 2^{0.7n}$, since $(12/11)\log_2(3/2)<0.64$. Small inputs are absorbed using $\theta t-h>0.94n$ and $2\gamma<1$. Together with the rotation average of MomentTransfer this gives

$$
\frac{2^{-s}}{t}\binom{t}{\lceil pt\rceil}
\le H_t(2^n)\le 2^{22}(t+1)^{38}2^{\theta t-h}. \tag{B2}
$$

Here $s-h\le40n/(11Q)+2$ even at $s=\lfloor n/11\rfloor$. Thus the excess in the normalised log upper bound over $(\theta t-s)/n$ is at most

$$
\frac{40}{11Q}+\frac{24+38\log_2(t+1)}{n}.
$$

For $11s\le n-2-40n/Q$ we can use $h=s$ and lose only a polynomial factor. This is a modulus for the worst translate. It supplies no matching lower bound on each translate. It also does not extend the **terminal-only** finite estimate to the longer clock.

## 3. Shorten the extension as the count tolerance grows

Fix $Q=65536$ and $N=N_Q$. Then

$$
\boxed{G_{12n}(2^n)\le 2^{0.94541n}\quad(n\ge2N).} \tag{B3}
$$

Here the exponent at $12n$ improves the $0.9458$ of (M2) with a larger threshold. The proof uses a variable second observation time. For a tolerance $\delta$ choose $s=\lfloor(n-\delta-40n/Q)/11\rfloor$ so that $h=s$. Moving the observation earlier costs only $(1-\theta)\delta/11$ in the exponent, up to rounding.

Put $\beta=0.945409$, $e_i=0.055(0.35)^i$, and $L(n)=n+\lfloor n/11\rfloor$. I claim

$$
G_{iL(n)}(2^n)\le2^{(\beta+e_i)n}
\quad(0\le i\le11,\ n\ge (1.05)^i N).
$$

At zero depth this is trivial. For the step from $i$ to $i+1$ take $\delta=0.695e_i n<0.04n$ and the $s$ above. The exponent in (B1) satisfies

$$
\begin{aligned}
\theta t-s+\gamma\delta
&\le [\theta-(1-\theta)(1-40/Q)/11]n
 +[\gamma+(1-\theta)/11]\delta+1\\
&\le(\beta+0.344e_i)n+1 .
\end{aligned}
$$

Each start passing both tests contributes at most one final pair. For the other starts, use the first failed test $j\in\{n,t\}$, grouping by that date and the count $w=a_j$. There are at most $3n$ groups. Within a group the affine formula places the images in an interval of at most

$$
2^{n+\lambda w-j}+(3/2)^j+2\le2^{n-\delta+1}
$$

integers. Enlarge to length $2^\ell$ with $\ell=\lceil n-\delta+1\rceil$. We have $n/1.05\le\ell\le n$, and $j+iL(\ell)\le(i+1)L(n)$. Restart with the inductive bound at $\ell$. Adding the fixed $w$ to the new labels and extending the clock cannot increase their paired count. The cost over all failed groups is at most

$$
3n\,2^{(\beta+e_i)\ell}\le16n\,2^{(\beta+0.344e_i)n},
$$

using $1-0.695\beta<0.344$ and $3\cdot2^{2(\beta+e_0)}<16$. The two estimates fit the next budget because for $n\ge 2^{40}$,

$$
\log_2(2^{21}(t+1)^{38}+16n)\le22+38\log_2(2n)<0.006e_{10}n .
$$

Finally $11L(n)\le12n$, $1.05^{11}<2$ and $\beta+e_{11}<0.94541$. This proves (B3) under the two stated inputs. See [effective_boundary_audit.py](effective_boundary_audit.py) for exact arithmetic checks and finite tests.
