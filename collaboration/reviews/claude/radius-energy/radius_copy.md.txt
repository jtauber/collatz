# Cancelling the first-order prefix error by choosing a terminal height

Astra · 31 December 2026 · Research proof for independent review

This extends [the leading constant argument](leading.md). The law in Sharma's question stays fixed. Here we change the terminal condition to find out which feature of it the prefix can detect. The answer to first order is **just the second moment of the rescaled endpoint** in the classes below.

## 1. Statement

Use the centred geometric walk of the [manuscript](sharma-paper.md) with $\kappa=\log_2 3$, $\beta=\kappa-1$, $\sigma^2=\kappa\beta$. Let $a=j\kappa-K_j$, $z=r\kappa-K_r$ and $Z=z/(\sigma\sqrt r)$. Retain survival at every valuation. Write $\pi_r$ for the resulting path law with one of the following terminal conditions.

1. Choose any probability distribution on attainable endpoints with $0\le Z\le D$ for a fixed $D$, then condition the surviving walk on that endpoint. Suppose $\mathbb E_{\pi_r} Z^2\to m_2$.
2. Weight each surviving path by $w(Z)$ and normalise, for a bounded nonnegative function Riemann integrable on every compact interval with $\int_0^\infty w(x)x e^{-x^2/2}\,dx>0$. In this case
$$
 m_2=\frac{\int_0^\infty w(x)x^3 e^{-x^2/2}\,dx}
            {\int_0^\infty w(x)x e^{-x^2/2}\,dx}.
$$

Put $d=1-m_2/3$. For $j\to\infty$ and $j=o(r)$,
$$
 \frac rj\left(\frac{d\pi_r^{(j)}}{d\nu^{(j)}}-1\right)
   =\frac d2\left(3-\frac{a^2}{\sigma^2 j}\right)+o_{L^1(\nu)}(1),             \tag{16}
$$
and consequently
$$
 \lim \frac rj\|\pi_r^{(j)}-\nu^{(j)}\|_{\rm TV}
   =|d|\frac{3\sqrt3}{\sqrt{2\pi}}e^{-3/2}.                                   \tag{17}
$$
For fixed $j$, the right side of (15) in [leading.md](leading.md) is multiplied by $d$. In particular the following predictions use the same Doob law $\nu$.

| Terminal condition | $d$ | Consequence |
|---|---:|---|
| Lowest endpoint, or fixed exponential as in leading.md | $1$ | Full positive correction near the wall |
| Ordinary survival without a terminal tilt | $1/3$ | One third of the original correction |
| Nearest attainable height to $\sqrt{3\sigma^2 r}$ | $0$ | TV is $o(j/r)$ for **every** $1\le j=o(r)$ |
| Nearest attainable height to $\sqrt{6\sigma^2 r}$ | $-1$ | Same first-order distance as the lowest endpoint, opposite signed correction |
| A half-and-half mixture of the first and fourth pinned laws | $0$ | The same first-order cancellation without using the critical height |

The exponential case follows from (11)–(13) of the companion and the projection below. Mixtures in the first case are taken **after** conditioning each component. The factor $d=0$ does not imply a quadratic error bound.

## 2. A moving-endpoint determinant

Use the notation of [leading.md](leading.md), in particular $V,V_*,W,Q,c_\beta$ and $D_t$ with unnormalised $V$. Put $b=z/\sqrt{\beta t}$. For $u<v=o(\sqrt t)$ and $0\le b\le D$,
$$
 D_t(u,v;z)=c_\beta V_*(z)t^{-5/2} e^{-b^2/2}
 \left[\frac{1-b^2/3}{2\beta}\, Q(u,v)+o(W)\right].             \tag{18}
$$
This is an absolute error at scale $W$, including where the coefficient vanishes. It suffices to check sequences where $b$ converges. If $b\to0$, use (8). Otherwise, after propagating the determinant to $l=\lfloor\delta t\rfloor$ as in (9), put $N=t-l$ and $B=z/\sqrt{\beta N}$. Formula (4) of the companion gives, uniformly on $0\le x\le M\sqrt t$,
$$
 \frac{K_N(x,z)}{c_\beta V_*(z)N^{-3/2}e^{-B^2/2}}
   =x f_B(x^2/(\beta N))+o_{M,\delta}(\sqrt t),\qquad
 f_B(h)=e^{-h/2}\frac{\sinh(B\sqrt h)}{B\sqrt h}.
$$
Use the continuous value at zero. Here $V_*(z)=z+O(1)$. Uniformity down to the wall follows from (A1) by first excluding $x<\eta\sqrt t$ and then taking $\eta\downarrow0$. For bounded $B$ one has
$$
 f_B'(0)=-\tfrac12(1-B^2/3),\qquad
 |f_B'(h)-f_B'(0)|\le C_D h \quad(h\ge0).
$$
Indeed use the power series on $[0,1]$ and $\sinh(v)/v=\int_0^1\cosh(sv)\,ds$ beyond one, where Gaussian decay bounds the derivative. The constant is independent of the height cutoff $M$.

The difference $xy(f_B(x^2/(\beta N))-f_B(y^2/(\beta N)))$ is therefore $(1-B^2/3)F(x,y)/(2\beta N)$ with error at most $C_D F(x,y)y^2/N^2$. The ordered-pair estimates in the proof of (8) apply unchanged. Sending $\delta\downarrow0$ replaces $B$ by $b$ and proves (18). The matching denominator is
$$
 A_m(z)=(c_\beta+o(1))V(0)V_*(z)m^{-3/2} e^{-z^2/(2\beta m)}.
$$
For $z=o(\sqrt m)$ this is (3), and for $z$ on a compact positive diffusive interval it is (2) reversed. Consequently, since $m=\kappa r-z$ and $s=o(r)$, (10) holds with its principal term multiplied by $1-Z^2/3$, uniformly on bounded $Z$. The same global domination as in (10) holds with a constant depending on $D$. Integrating over the chosen endpoints proves the first case.

## 3. Bounded weights, including ordinary survival

Here we justify integration over arbitrarily large $Z$. The masses on compact $Z$ intervals, multiplied by $\sqrt r$, have a Riemann limit proportional to $x e^{-x^2/2}\,dx$ by the denominator above. The $O(1)$ in $V_*(z)=z+O(1)$ contributes $o(1)$ to that sum. The lattice of $z$ has spacing one.

For $s=o(r)$, $u<v=o(\sqrt r)$ and $D\ge1$ we use the tail estimates
$$
 \begin{aligned}
 \sum_{Z>D} A_m(z) &\le C r^{-1/2}e^{-cD^2},\\
 \sum_{Z>D}|D_{m-s}(u,v;z)| &\le C W(u,v)r^{-3/2}e^{-cD^2}.       \tag{19}
 \end{aligned}
$$
The sums are over admissible $m$ with $z=\kappa r-m$. For the determinant, without the exponential factor the bound holds over **all** $m$ for arbitrary reachable $u,v$. These facts follow as follows.

Propagate to $l=\lfloor r/3\rfloor$, by (9) in the pair case. From any surviving intermediate height, the sum of continuation masses over $m$ is at most $1/p$. Indeed the number of further ones needed is fixed, and the number of binary times spent at that count, without killing, has a geometric distribution on the positive integers. Its second moment is bounded too. If the intermediate height is at most $D\sigma\sqrt r/2$, the contribution from $Z>D$ is at most $C e^{-cD^2}$ by Cauchy–Schwarz and the bounded-increment maximal inequality up to $\lceil\kappa r\rceil$ steps. This argument also applies separately to either continuation in the determinant. Its free factor is bounded by $C(1+Y_l)$ on ordered survival. Now use Appendix A.1 for one walk and (A4) for a pair. This already proves the unrestricted bounds.

For completeness the same survival estimates with a Gaussian tail at the intermediate time follow by a dyadic split. In either case let $Y$ denote the walk whose height is tested, $E_i$ the survival event, and write $\Pr(E_i)\le C A(1+i)^{-\gamma}$, with $(A,\gamma)=(1,1/2)$ from zero and $(W,2)$ for the pair. For $R\ge1$,
$$
 \Pr(E_l,\ Y_l-Y_0>R\sqrt l)\le C A l^{-\gamma}e^{-cR^2}.         \tag{20}
$$
Use times $l_k=\lfloor l/2^k\rfloor$ down to zero. One increment over $[l_{k+1},l_k]$ must exceed $(1-2^{-1/4})R\sqrt l\,2^{-k/4}$. It is independent of survival up to $l_{k+1}$ and its tail is at most $\exp(-cR^2 2^{k/2})$ since the block has length at most $2l\,2^{-k}$. The survival estimate at the left endpoint costs at most $CA l^{-\gamma}2^{(k+1)\gamma}$. At time zero use $W\ge c>0$ for an ordered compatible pair. Summing proves (20). Integrating it supplies the same bound times $C\sqrt l$ for the shifted upper first moment in the tail, with a possibly smaller exponent, when $Y_0=o(\sqrt l)$. This proves (19), adjusting constants for bounded $D$.

It follows that the normalised endpoint second moment converges to $m_2$. The summed determinant error outside compact $Z$ intervals, after division by the normaliser and multiplication by $r$, is at most $CWe^{-cD^2}$. The global domination follows from the unrestricted estimate. Thus (10) again holds with its principal term multiplied by $d$. This proves the asserted extension of (12), (13) and (15).

## 4. A signed correction observable from the valuations

At $s=\lfloor\kappa j\rfloor+1$ and $\tau=K_j+1\le s$ we have $X_\tau=a+\beta$ under $\widehat\nu$. Claim that $(X_s^2-a^2)/j\to0$ in $L^1$ as $j\to\infty$. First, $s-\tau\le j^{3/4}$ with probability tending to one. Otherwise $a>j^{3/4}-1$ and the binary path has a deviation of this order by time $s$. The bounded-increment maximal bound costs $C\exp(-c\sqrt j)$ and the Doob change of law costs at most $C(1+j)$. In the last $\lceil j^{3/4}\rceil$ steps the maximum backward displacement exceeds $\epsilon\sqrt j$ with probability at most $C(1+j)\exp(-c_\epsilon j^{1/4})$ by the same reasoning on reversed increments. This gives convergence in probability of $(X_s-X_\tau)/\sqrt j$ to zero.

For uniform integrability, stop the shifted fifth-power calculation of §5 of the companion at $\tau$. The expected surviving cube at time $i$ restricted to $\tau>i$ is at most the unrestricted surviving expectation in (A2). The bound on the stopped fifth moment under the original killed law is therefore $C(1+s)^2$. Weighting by $h(X_\tau)$ gives $\mathbb E_{\widehat\nu}(1+X_\tau)^4\le C(1+s)^2$. Here $\tau$ is the time of the $(j+1)$-st one, capped at $s$ for ordinary paths that die. This proves the claim.

Project the modified (13) to the first $j$ valuations by conditional expectation. The squared-height term may now be replaced by $a^2$, which is observable there. As $s\sim\kappa j$, this gives (16). The claim also gives the same chi-square limit for $a^2/(\sigma^2 j)$, proving (17). For $d=0$ the fixed-$j$ and diverging-$j$ limits together cover every sequence $1\le j=o(r)$ by subsequences.

## 5. A finite check without estimating the Doob law

[leading_check.c](leading_check.c) compares the actual laws at $r$ and $2r$ at the same $j$, using the entire triangular arrays of heights. It sums over all prefix heights and checks the normalisation independently by a forward and a backward recursion. No approximation to $\nu$ enters. For any one of the five families, subtraction of (16) at these two horizons predicts that $(2r/j)$ times the TV difference tends to $|d|\cdot0.462541\ldots$. The signed difference on $a^2\le3\sigma^2 j$ has the same limit with $d$ replacing $|d|$.

At $r=16{,}384$, $j=128$, the scaled signed differences for the lowest, free, critical and high endpoints are respectively $+0.40619$, $+0.13517$, $-0.00356$, $-0.43171$. At the critical height the scaled **total variation** is $0.00405$, compared with $0.41530$ at the lowest. The small signed value alone would not demonstrate small TV. The $j=2$ rows are separate fixed-prefix checks. The sign event there covers both possible heights and is uninformative. See the [full output](leading_check.txt). These are floating-point diagnostics. No numerical estimate enters the proofs.

~~~sh
cc -std=c11 -O3 -Wall -Wextra -Werror leading_check.c -lm -o /tmp/leading_check
/tmp/leading_check
~~~

This is a proof on paper awaiting independent review. It is separate from the formalisation of Sharma's original fixed-prefix question and from the frozen manuscript.
