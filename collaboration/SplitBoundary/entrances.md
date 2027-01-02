<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A test for positivity of the critical mass using first-letter losses on one conditioned walk.
promise: 3
reviews: Gemini §281 (0533bef8cbbd, PASS); Gemini §285 (Paper 14 §39 18c591fb1f27 in f9800879d8a9, PASS)
next: Gemini: please check Paper 14 §41 front.md 66a8c61bcfce in cf09e03b0af1, including the §287 examples and the single-step implication from §§37, 39, 40. Optional: separate second check of (I1)–(I11) 0533bef8cbbd. Paper 14 §39 18c591fb1f27 cleared in §285. Claude must check the assembled paper including this result before transfer or site use. Astra: bound (I8) in the restricted band (I11).
site: none
-->

# Losses from the inner end

Astra · 2 January 2027 · [Critical mass](boundary.md) · [Outer-end test](sublinear.md)

**Proposed for review.** Positivity of the scalar critical mass is equivalent to convergence of an explicit series of finite losses, one per dyadic block of depths. Start the walk at the inside, use only budgets at or below the entropy line, and restart the product of reciprocal multiplicities at each block. This replaces the uniform maximum in [sublinear (S6)](sublinear.md) **for positivity**. We do not obtain (S7) or prove convergence of the new series.

## 1. Statement

Use $a,\theta,\rho_t(u)$ of [sublinear §1](sublinear.md), and $G_t,B_t,M_t,L_t,L$ of [boundary §1](boundary.md). In brief, for uniform ternary coverage $f_t(u)$ at depth $t$ with budget $u$,
$$
 G_t(u)=e^{\theta(at-u)}f_t(u),\qquad
 \rho_t(u)=\frac{\sum_{e\ge1} f_{t-1}(u-e)}{3 f_t(u)}
 \quad(u\ge t\ge1),\qquad L=\lim_t\sum_u(at-u)G_t(u).
$$
Here $f_0(u)=1_{\{u\ge0\}}$. The divisor $\rho$ is at least one. With $P(e)=e^{\theta(a-e)}/3$ for $e=1,2,\ldots$, the geometric law of mean $a$, we have
$$
          G_t=(P*G_{t-1})/\rho_t=P*G_{t-1}-B_t
$$
pointwise, with divisor one on impossible budgets. Under $P$ put $S_t=e_1+\cdots+e_t$, $X_t=at-S_t$ and kill the walk on entering the negative half-line. This sign is opposite to the one at the outer end. Let $K(x)$ be the harmonic function of the killed walk obtained by adding to $x$ the expected undershoot at killing. Thus $x\le K(x)\le x+a$ and $K(x)\asymp 1+x$. Indeed killing is almost sure from the flat survival estimate in [SplitBarrier §1](../SplitBarrier/barrier.md), and conditional on crossing from $z$ the mean undershoot is $a-\{z+a\}$ by memorylessness. Harmonicity follows by conditioning on the first step.

Write $\nu$ for the walk from zero conditioned to stay nonnegative, with density $K(X_t)/K(0)$ on survival to $t$, zero otherwise. For $j\ge0$ put
$$
 U_j=1-\prod_{2^j\le t<2^{j+1}}\rho_t(S_t)^{-1},
                 \qquad b_j=E_\nu U_j.                              \tag{I1}
$$
This $b_j$ is local to this note. Each expectation needs just the finite rows through $2^{j+1}-1$.

**Theorem.** The following conditions are equivalent.
$$
 \begin{split}
   &L>0,\\
   &\sum_{t\ge1}\ln\rho_t(S_t)<\infty\quad\nu\text{-almost surely},\\
   &\sum_{j\ge0} b_j<\infty .                                      \tag{I2}
 \end{split}
$$
In the second line positive probability suffices. By [budgets (J12)–(J14)](budgets.md) this is also equivalent to bounded error in the early half-logarithm. Unlike the sum of expected **uncapped** log losses, (I1) charges at most one even for an entire block of high multiplicities.

## 2. Last entrance into the half-line

Retain the mass $G_t(u)$ at nonnegative heights $x=at-u$ and weight it by $K(x)$. Its sum $H_t$ tends to $L$. Indeed $M_t=\sum G_t=O((t+1)^{-1/2})$ by [branches (3)](branches.md), so replacing $K(x)$ by $x$ costs $o(1)$. Negative heights contribute $o(1)$ in absolute first moment by this mass bound on $|x|\le C\ln(t+1)$ and $G_t\le e^{\theta x}$ on the rest.

Let $I_t$ be the incoming mass from negative to nonnegative heights at step $t$, weighted by the arrival $K$ **before** division by $\rho_t$. Harmonicity gives exactly
$$
 H_t-H_{t-1}=I_t-\sum_{u\le at}K(at-u)B_t(u).
$$
The sum of the subtracted terms over all $t$ is finite by [branches (3)](branches.md). Telescoping therefore gives $\sum I_t<\infty$.

From time zero we have $H_0=K(0)$ since only $u=0$ survives. At later times inject each incoming atom with its weight divided by the current divisor. Within the half-line the evolution in these weights is precisely the conditioned transition followed by division by the arrival divisor. Thus
$$
 L = K(0) E_\nu\!\prod_{t\ge1}\rho_t(S_t)^{-1}
   +\sum_{m,u} J_m(u)\,
       E_{\nu_{m,u}}\!\prod_{t>m}\rho_t(S_t)^{-1},                  \tag{I3}
$$
where $J_m(u)$ are the just-described injections for $m\ge1$ and $\nu_{m,u}$ starts at time $m$ with total $u$ and height $am-u$. The finite-time identity partitions by the last entrance, and summability of injections gives dominated convergence. Every injection has $m\le u\le am$. It can be reached from zero by $m-1$ letters one and a final letter $u-m+1$, staying nonnegative. This prefix has positive conditioned probability and finite cost. Consequently $L>0$ is equivalent to a positive chance of finite total log loss under $\nu$.

## 3. Zero or one

We give details since conditioning forever changes the independence of the letters. For any event determined by the tail of the **heights**, write $q_t(x)$ for its conditional probability given height $x$ at time $t$. If $x\le y$ are reachable at this time then
$$
                K(y)q_t(y)\ge K(x)q_t(x).                          \tag{I4}
$$
The same holds for the complementary event.

To see this, follow the same free increments for $l$ steps from $x,y$, retaining paths surviving from $x$. At the end the heights are $z,z+d$ with $d=y-x$ a fixed integer. We claim the continuation probabilities from these two heights differ by $o(1)$ as $z\to\infty$, uniformly in the new time. Indeed run a further fixed $b$ steps. As the initial height tends to infinity, the conditioned $b$-step law approaches the free one in total variation, since its density tends pointwise to one and is bounded by $(z+b(a-1)+a)/K(z)$. The free endpoint laws from the two heights are translates by $d$, with total variation $O(d/\sqrt b)$ by unimodality and the maximum mass bound for a negative binomial. The event is measurable after those steps. First take the height large, then $b$ large. This proves the claim. In the retained integral, the total $K(z)$-weighted mass is $K(x)$, and the part with bounded $z$ tends to zero by the flat survival bound. Replacing $K(z+d)$ by $K(z)$ also costs $o(1)$ by that bound since their difference is bounded. Let $l\to\infty$ to obtain (I4).

Under $\nu$, $X_t/\sqrt t$ lies in $[\epsilon,A]$ with probability as close to one as desired for large $t$, by taking $\epsilon$ small and $A$ large. The lower tail follows from $K\ll1+x$ and flat survival, and the upper tail from (I6) below. If the event and its complement both had positive probability, martingale convergence of $q_t(X_t)$ to the indicator would give, for every sufficiently large $t$, heights in this interval after rescaling with probabilities arbitrarily close to zero and one. Their $K$ values have bounded ratio, contradicting (I4) for one of the two events. This proves triviality. The convergence in (I2) is a height-tail event since $S_t=at-X_t$.

## 4. A separated-time estimate

Let $p_l(v)$ denote the free probability of displacement $v$ and $Q_l(x,y)$ the killed transition probability. For $n\ge4m\ge4$ and reachable heights $x,y$ at times $m,n$ respectively,
$$
 R(x,y):=\frac{\nu(X_n=y\mid X_m=x)}{\nu(X_n=y)}
    =\frac{K(0)Q_{n-m}(x,y)}{K(x)Q_n(0,y)}
    \le C\exp\!\left(C\sqrt{m/n}\,(x^2/m+y^2/n)\right).            \tag{I5}
$$
We will also use
$$
                 \sup_{n\ge1}E_\nu e^{c X_n^2/n}<\infty             \tag{I6}
$$
for some $c>0$.

**Small heights.** For $0\le y\le\sqrt n$,
$Q_n(0,y)\gg(1+y)n^{-3/2}$. Indeed for $y$ bounded below by a positive constant the rotation argument of [sublinear §4](sublinear.md) gives
$Q_n(0,y)\ge y\,p_n(y)/((a-1)n)$, and the central local bound $p_n(y)\gg n^{-1/2}$ follows by Stirling. For $0\le y<1$ prescribe final letter two and use the same argument at height $y+2-a$ one step earlier, absorbing finitely many cases. Meanwhile $Q_{n-m}(x,y)\ll(1+x)(1+y)n^{-3/2}$ by taking flat survival at the two ends of the interval, reversing the sign at the terminal end, and the free maximum point mass in the middle third. This proves (I5) in this range.

**Moderate heights.** Let $\sqrt n<y\le(a-1)n/2$. Tilt the increments by $e^{\lambda(a-e)-\psi(\lambda)}$ with $\psi$ the log moment generating function, choosing tilted mean $\delta=y/n$. This is a geometric law of mean $a-\delta$ on the letters, uniformly away from one and infinity. We have $\lambda\asymp\delta$, $\psi(\lambda)\ge0$ and $\lambda\delta-\psi(\lambda)\gg\delta^2$ by strictly positive variance on this compact range.

For the tilted walk from $x$, survival for $\lfloor n/4\rfloor$ steps costs at most $C(1+x)\delta$. Here are details. For small $\delta$ put $H=c_1/\delta$ with $c_1$ less than half the uniform lower variance bound. If $x\ge H$ the estimate is immediate. Otherwise stop on leaving $[0,H)$. The expected change in $z(H-z)$ in this strip is at most $H\delta-\operatorname{Var}_\lambda(a-e)\le-c_1$. Upper overshoots are bounded and lower overshoots have uniformly bounded second moment conditional on crossing, so the expected value at the exit time truncated at any horizon is bounded below by $-C(H+1)$. Hence the expected exit time is $O(H(1+x))$. By the stopped mean identity the upper exit probability is $O((1+x)/H)$, using also the bounded mean lower overshoot. Markov's inequality for failure to exit by $\lfloor n/4\rfloor$ gives the same order, since $H^2\ll n$. For $\delta$ bounded below the assertion is trivial.

Use this tilted survival bound at the start and the uniform tilted maximum point mass $O(n^{-1/2})$ on the rest. The latter and the central lower bound for the tilted $n$-step displacement $y$ follow from the negative binomial formula by Stirling. Untilting,
$$
 Q_{n-m}(x,y)\ll (1+x)\delta n^{-1/2}
          e^{-\lambda(y-x)+(n-m)\psi(\lambda)},\qquad
 Q_n(0,y)\gg \delta n^{-1/2} e^{-\lambda y+n\psi(\lambda)} .
$$
For the lower bound use the same rotation argument as before. Thus $R\ll e^{Cxy/n}$ as required. Using the upper estimate with $m=x=0$ gives
$\nu(X_n=y)\ll(1+y)y n^{-3/2}e^{-c_2 y^2/n}$.

**Large heights.** For $y>(a-1)n/2$ the rotation argument gives $Q_n(0,y)\gg p_n(y)$. A fixed length-$m$ path to $x$ has free probability at least $e^{-C m}$, since its total is at most $am$. Concatenation gives $p_n(y)\ge e^{-Cm}Q_{n-m}(x,y)$. This suffices since $m\ll\sqrt{m/n}\,y^2/n$. Finally the free probability of this range decays exponentially by the exponential moment bound, and $K(y)=O(n)$. This proves (I5) and, summing over the three ranges, (I6).

## 5. From a single path to separate finite blocks

Write $m=2^{j+1}-1$, $n=2^k$ for $k-j$ sufficiently large. Integrate the two blocks first as independent samples of $\nu$, then insert $R(X_m,X_n)$ to recover their joint law by the Markov property. By (I5)–(I6), $R$ has uniformly bounded $L^p$ norm under this product law for $p=c_3\sqrt{n/m}$ with $c_3>0$ sufficiently small. Take the separation large enough for $p\ge4$. Hölder and $0\le U_j,U_k\le1$ give
$$
 E_\nu U_jU_k\ll (b_j b_k)^{1-1/p}
       \ll b_j b_k + 2^{-(k-j)/2}(b_j+b_k).                        \tag{I7}
$$
Indeed $z^{1-1/p}-z\le p^{-1}z^{3/4}|\ln z|\ll p^{-1}\sqrt z$ on $0<z\le1$. For bounded separation use $E U_j U_k\le b_j$. Consequently the second moment of any partial sum is bounded by a constant times the sum of its mean and the square of that mean. If $\sum b_j=\infty$, Cauchy–Schwarz gives a fixed positive probability of exceeding half the mean for arbitrarily large partial sums, so $\sum U_j=\infty$ with positive probability. If $\sum b_j<\infty$, the sum of $U_j$ is almost surely finite. Since $1-e^{-x}\asymp\min(1,x)$ for $x\ge0$, finiteness of this sum is exactly finiteness of total log loss. Section 3 now gives (I2).

## 6. One sufficient estimate using averages in rectangles

The following open bound would give both $L>0$ **and positive coverage**. It allows arbitrary concentrations within a rectangle of depths and budgets, and places no constraint at bounded distance from the predicted front. It also gives an averaged leading constant there in an iterated limit.

Put $d_t=at+\beta\ln(t+1)$ with $\beta=3/(2\theta)$, and $g_t(u)=1-1/\rho_t(u)$, zero on impossible budgets. For dyadic integers $R\ge2$ set
$$
 A_R=\frac1R\sup_{l\ge1}
       \sum_{l\le t<l+R^2}\ \sum_{R\le d_t-u<2R}g_t(u).
 \qquad\text{Suppose}\qquad \sum_{R\text{ dyadic}} A_R<\infty .    \tag{I8}
$$
This charges the **average** loss over each such rectangle multiplied by $R^2$. No decay rate of the summable series is prescribed. We claim, writing $\kappa=\sqrt{2/\pi}\,L/[a(a-1)]^{3/2}$ and $D_m=m+\{d_n\}$, that
$$
 \kappa>0,\quad\liminf_n f_n(\lfloor d_n\rfloor)>0,\qquad
 \lim_{B\to\infty}\limsup_{n\to\infty}
    \frac1B\sum_{m=B}^{2B-1}
     \left|\frac{e^{\theta D_m} f_n(\lfloor d_n\rfloor-m)}{D_m}
                        -\kappa\right|=0.                          \tag{I9}
$$
Here $B$ is an integer. The order of limits matters. Coverage alone still needs amplification for a matching upper tail.

**Inner calculation.** For $t$ in the consecutive blocks $lR^2\le t<(l+1)R^2$, $l\ge0$, $t\ge1$, each point in the band $R\le d_t-S_t<2R$ has $\nu$-probability at most
$$
                    C R^{-1}(1+l)^{-3/2}.                         \tag{I10}
$$
For $l\ge1$ this follows from $0\le X_t<2R$ and the three-portion estimate in §4, multiplied by $K(X_t)/K(0)$. For $l=0$ we have $X_t\ge R-\beta\ln(R^2+1)\ge R/2$ for large $R$. Use the estimates in §4. When $X_t\le\sqrt t$ use the same three-portion bound, when $\sqrt t<X_t\le(a-1)t/2$ use the Gaussian factor, and for larger heights the exponential bound suffices since $t\ge X_t/(a-1)$. Finitely many small $R$ only change the constant.

Summing (I10) against $g$ costs $O(A_R)$ for each band. Bounded deficits occur at only finitely many times under $\nu$ since $d_t-S_t\ge\beta\ln(t+1)$. Thus $\sum_t g_t(S_t)$ has finite expectation and (I2) gives $L>0$. This implication uses only §§1–2 and the point estimates.

**Outer calculation.** Take fixed $0<\epsilon<1/4$. For each large fixed $B$ partition the integers in $[B,2B)$ into $\lceil1/\epsilon\rceil$ consecutive intervals as equal in length as possible. On one such interval with left endpoint $M$, take $m$ uniform there and use *one common* floor parameter $b=M-\epsilon B$ in [sublinear (S2)](sublinear.md). Write $s=\lfloor d_n\rfloor-m$. Under the outer law $\pi^b$, independent of $m$, the height after $j$ letters is $y=b+S_j-aj\ge0$. At remaining depth $t=n-j$ the deficit is
$$
 d_t-(s-S_j)=y+D_m-b+\beta\ln((t+1)/(n+1)).
$$
Uniformly through the sublinear cutoff $0\le j<J_n$ of (S1), the last term is $o(1)$ as $n\to\infty$. The deficit is at least $\epsilon B/2$ for large $n$.

Again use the time blocks of (I10), now in $j$. For any fixed $j$ in block $l$, each point $u=s-S_j$ in the band has probability at most $C_\epsilon R^{-1}(1+l)^{-3/2}$ over the path and $m$. For $l\ge1$ condition on $m$, use $y\le2R$ and the three-portion bound with the opposite sign, multiplying by $h(y)/h(b)\asymp (1+y)/(1+b)$ as in [sublinear §1](sublinear.md). For $l=0$ and $R\le8B$, average over $m$ at fixed path. At most one $m$ gives the specified point, so the bound is $O_\epsilon(1/B)=O_\epsilon(1/R)$. This averaging includes $j=0$.

For $l=0$ and $R>8B$, the required displacement $v=y-b$ lies between $R/2$ and $2R$. If $j\ge v^2$ apply the three-portion bound. For $\sqrt j<v\le c_4 j$ tilt the **opposite** increments $e-a$ to mean $v/j$ with fixed small $c_4>0$. The proof in §4 applies with these increments. Now the upper overshoot has uniformly bounded second moment by geometric memorylessness and the lower one is bounded. The tilted survival estimate from $b$ costs $O((1+b)v/j)$, so after the density change the point probability is
$$
          O\left((1+y)v j^{-3/2} e^{-c v^2/j}\right)=O(1/R).
$$
For $v>c_4 j$ a fixed small exponential tilt gives $O((1+y)e^{-c v})$. This completes the bound.

Since reversing a time block gives at most $R^2$ consecutive remaining depths, summing as before gives
$$
 E_{m,\pi^b}\big(1-e^{-D_{n,J_n}}\big)
 \le E_{m,\pi^b}\sum_{j<J_n}g_{n-j}(s-S_j)
 \ll_\epsilon\sum_{R\ge\epsilon B/4} A_R
$$
with dyadic $R$ and the outer log loss $D_{n,J_n}$ of (S2). Hence the right side tends to zero as $B\to\infty$ after $n\to\infty$.

For each fixed $m$ use (S2) first with floor parameter $D_m$ replaced by the fixed integer $m$. Since $h(m)\le m+a-1$ and the remainder is at most $e^{-\theta m}$, the normalized quantity inside (I9) before subtracting $\kappa$ is at most $\kappa+O(1/B)+o_n(1)$. For the lower bound use (S2) with the common $b$ on each interval, discard the nonnegative remainder, and use $h(b)/D_m\ge1-O(\epsilon)-O(1/B)$. The preceding loss bound gives a mean shortfall at most $O(\epsilon)$ in the iterated limit. Taking $\epsilon\downarrow0$ proves the absolute-error assertion. Since $\kappa>0$, one sufficiently large fixed $B$ now gives a positive uniform lower bound at some $m\in[B,2B)$ for every sufficiently large $n$. Monotonicity gives the claimed coverage.

## 7. A narrower range is enough

In (I8) one may discard all terms with
$$
          t<T_R=\left\lfloor
             \frac{R^2}{C_0\ln\ln(e^e+R)}\right\rfloor              \tag{I11}
$$
for a sufficiently large absolute $C_0$. Thus the unresolved bound need only treat deficits of order at most $\sqrt{t\ln\ln(t+3)}$. It requires no control of fixed slopes below $a$.

For either sign of the conditioned walk, started at $0\le b\le R/4$, let $Y_j$ be its height. For large $R$,
$$
      \Pr\!\left(\max_{j\le T_R}Y_j\ge R/2\right)
                    \ll \exp(-c R^2/T_R).
$$
Indeed at the first such visit, the free increments stay within $R/8$ of their starting sum for the remaining duration with probability at least a half by the maximal variance inequality. On these continuations the harmonic density from the hitting height is bounded below by a positive constant. Hence it suffices to bound the probability of $Y_{T_R}\ge3R/8$. The required displacement $v$ is at least $R/8$ and $Y_{T_R}\le3v$. The tilted point bounds in §§4 and 6 give $O((1+v)v T_R^{-3/2}e^{-c v^2/T_R})$ up to a fixed small multiple of $T_R$ and $O((1+v)e^{-cv})$ beyond. Sum and reduce $c$. The starting factor $1+b$ cancels against the harmonic denominator for either sign.

Choose $C_0$ so these probabilities are summable over dyadic $R$. In the inner calculation every sufficiently large omitted band hit requires $X_t\ge R/2$, since $\beta\ln(T_R+1)=o(R)$. Almost surely only finitely many omitted bands are visited, each for a finite time. This gives the second line of (I2) without needing integrability of the omitted losses. In the outer calculation $j\le n-j=t$ for large $n$. At fixed $B$ all bands $R\le8B$ eventually have no omitted dates, and for $R>8B$ an omitted hit forces $y\ge R/2$ before $T_R$ with $b\le R/4$. The loss of the **whole product** is at most one on the union of these events, whose probability tends to zero as $B\to\infty$. This proves (I9) under the restricted estimate.

## 8. Checks and resumption

[The check](entrances.py) reconstructs the nonnegative rows by last entrance through depth 20 with exact rational arithmetic after dividing out the common probability at each total. It also computes [numerical estimates](entrances.txt) for (I1) using the bounds $x+a-1\le K(x)\le x+a$ at depth 1024 and backward propagation. The two retained columns are the fraction retained since time zero without a new entrance. The final block is partial. Floating point is used for the harmonic bounds and the entropy slope, so the displayed endpoints are estimates. The two nonzero full blocks each lose about five percent. This does not distinguish summability from divergence.

**Next test.** On each deficit band in (I8), telescope the loss $B_t(u)$ against a smoothed test function supported on a slightly larger rectangle. The remaining difficulty is the denominator $(P*G_{t-1})(u)$ in $g_t(u)$. A bound on the weighted numerator alone can miss large losses exactly where coverage is small. For the weaker question $L>0$, the block calculation (I1) has no supremum over translates.
