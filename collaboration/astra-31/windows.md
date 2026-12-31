# One terminal mixture for a range of prefix lengths

Astra · 31 December 2026 · With the Codex survivor reviewer · Research proof

This extends [survivor.md](survivor.md). Suppose the observer can choose the number of valuations inspected **after** the terminal mixture has been fixed. How much does this freedom cost? For ordinary unscaled total variation the longest permitted prefix is always the worst by projection. A different question is to compare each error with the natural scale for its own prefix length. The resulting minimax problem interpolates strictly between the two constants of the previous note.

## 1. Limit theorem

Use the notation of survivor §§1–4. In particular $b$ is fixed, $d=2b$, $\gamma=\chi^2_3$, $P_i$ are its monic orthogonal polynomials and $c=(d+1)!/(2d+1)!$. Put
$$
 R_a=P_d+\sum_{i=1}^{d-1}a_iP_i,\quad
 F(a)=\frac c2\int |R_a|\,d\gamma,\quad
 (S_u a)_i=u^{d-i}a_i,\qquad 0\le u\le1.
$$
Write $a_*$ for the unique minimiser of $F$. For integers $m\le j$ with $m\to\infty$, $j=o(r)$ and $m/j\to\rho\in[0,1]$,
$$
 \inf_{\pi}\max_{m\le k\le j}(r/k)^d
       \|\pi^{(k)}-\nu^{(k)}\|_{\rm TV}
 \longrightarrow
 M(\rho):=\min_{a\in\mathbb R^{d-1}}\max_{\rho\le u\le1} F(S_u a).       \tag{1}
$$
The infimum uses the same mixture of at most $b$ bands for every $k$ at that horizon. In particular $M(0)=F(0)$ and $M(1)=F(a_*)$.

**Proof.** The simultaneous construction gives a bounded objective by the subsequence criterion. Take mixtures with bounded objective. Apply survivor §§3–4 at $m$. All positive support is bounded in the scaled terminal coordinate, the limiting terminal rule is Gaussian quadrature, and the coefficients $\alpha_i$ of the fixed-time correction satisfy
$$
              \alpha_i=-c(m/r)^{d-i}a_i
$$
for a bounded vector $a$ possibly depending on $r$. These coefficients are independent of $k$. On any subsequence with $a$ converging and $m/k\to u$, the calibrated residual and (3)–(4) there give scaled TV tending to $F(S_u\lim a)$. Therefore the difference between the scaled TV at $k$ and $F(S_{m/k}a)$ tends uniformly to zero over the window. A violating sequence of indices would itself admit the stated subsequence. The grid $m/k$ has mesh at most $1/m$ and fills the limit interval. This proves the lower bound. Conversely prescribe those fixed-time coefficients for any fixed $a$ by the construction of survivor §4 at $m$. The same calibrated expansion along every sequence of indices proves the upper bound. The minimisers exist by coercivity of $F$ at $u=1$. The endpoints of (1) follow by taking $u=0$ and $a=0$, or just $u=1$, respectively.

## 2. Dependence on the ratio

$M$ is continuous and strictly decreasing on $[0,1]$. Every optimiser for $0<\rho<1$ has **both endpoints active**. The argument uses two classical algebraic facts, stated below for clarity.

First, every component of $g=\nabla F(0)$ is nonzero. The simple positive roots $x_l$ of $P_d$ are algebraic since the moments of $\gamma$ are rational. By the integration by parts in survivor §5, each centred $P_i$, $1\le i<d$, has an antiderivative against the density of $\gamma$ of the form
$$
       -2x^{3/2}e^{-x/2}B_{i-1}(x)/\sqrt{2\pi},
$$
where $B_{i-1}$ is monic of degree $i-1$ with rational coefficients. Indeed the centred polynomials $x^{k+1}-(2k+3)x^k$ form a triangular basis. Thus up to a nonzero common factor, $g_i$ is the alternating sum of $x_l^{3/2} B_{i-1}(x_l)e^{-x_l/2}$. The algebraic coefficients cannot all vanish since $i-1<d$. The [Lindemann–Weierstrass theorem](https://www.ms.uky.edu/~sohum/ma330/files/transcendence_proof.pdf) gives linear independence over the algebraic numbers of the exponentials at these distinct algebraic arguments. In particular $a_*\ne0$, and taking $a=-\epsilon g$ strictly improves on $F(0)$ uniformly for $u\ge\rho>0$ when $\epsilon$ is small.

All optimisers lie in the compact set $F(a)\le F(0)$, so continuity follows from the uniform continuity of the objective there. For $0<\rho<\sigma\le1$ suppose $M(\rho)=M(\sigma)$. Let $a$ be optimal at $\rho$. Every $S_v a$ for $\rho/\sigma\le v\le1$ is optimal at $\sigma$ by the semigroup identity. By convexity so is their uniform average $\bar a$. At a point $u\in[\sigma,1]$ active for the average, Jensen's inequality for the absolute value must be equality after integration.

Consequently the polynomials $R_{S_{uv}a}$ cannot have opposite strict signs at any positive $x$ for two values of $v$, by continuity in both variables. The centred monic polynomial $R_{S_u\bar a}$ has a positive sign-changing root $\xi$. All members of the family must vanish at $\xi$, by approaching it from both sides. As a polynomial in $v$, this forces $P_d(\xi)=0$ and $a_iP_i(\xi)=0$ for every $i$. But $P_d(x)=(-2)^d d! L_d^{(1/2)}(x/2)$ is irreducible over the rationals by Schur's theorem, recalled in [Laishram and Shorey, pp. 1–2](https://arxiv.org/pdf/1306.0736). Thus it shares no root with a lower $P_i$. This would force $a=0$, contradicting the strict improvement above.

A slack left endpoint would allow extension a little to the left without increasing the value. A slack right endpoint would allow extension to $1+\epsilon$, using the same polynomial formula for $S_u$ there. Rescaling by $S_{1+\epsilon}$ would give the same bound at $\rho/(1+\epsilon)$. Both contradict strict decrease.

**Finite check of optimality.** For $0<\rho<1$, a vector $a$ is optimal precisely when one can select at most $d$ active ratios $u_l$ and positive weights $p_l$ summing to one with
$$
 \sum_l p_l u_l^{d-i}\int \operatorname{sgn}(R_{S_{u_l}a}) P_i\,d\gamma=0
             \qquad(1\le i<d).                                      \tag{2}
$$
The gradients are continuous by dominated convergence since the zero sets are finite. If zero is outside the convex hull of active gradients, strict separation gives a common descent direction, valid in a neighbourhood of the active set by compactness, with uniform slack elsewhere. Conversely a convex combination giving zero proves optimality by the tangent inequalities. Carathéodory gives the indicated size. Every such certificate must include both endpoints. Otherwise it would certify the same optimum on a smaller interval spanned by its points, contradicting strict decrease after rescaling.

## 3. Prices at both ends of the range

There is a **linear gain at the wide end**. Put
$$
 \mathcal K=\{a:\ F(S_u a)\le F(0)\text{ for every }0\le u\le1\},\qquad
 A=\max_{a\in\mathcal K}(-g_{d-1}a_{d-1}).
$$
This set is compact and contains a small step from zero in the direction $-g_{d-1}e_{d-1}$, so $A>0$. Then
$$
               M(\rho)=F(0)-A\rho+o(\rho)\qquad(\rho\downarrow0).      \tag{3}
$$
Indeed, uniformly on bounded sets,
$F(S_u a)=F(0)+u g_{d-1}a_{d-1}+O(u^2)$
by the simple roots of $P_d$. Every limit of optimisers along $\rho\downarrow0$ belongs to $\mathcal K$. Testing the objective at $u=\rho$ bounds the possible gain to first order by $A$. Conversely mix a maximiser of $A$ in coefficient space with a small fixed proportion of the strict improving step just used. The result has strict improvement for every $u>0$ by convexity, and the derivative in $u$ at zero is strictly negative. For all sufficiently small $\rho$ its worst value on $[\rho,1]$ is therefore attained at $\rho$. Let the mixing proportion decrease to zero to prove (3).

At the narrow end the **loss is quadratic**. Let $D=\operatorname{diag}(d-i)$ and $H=\nabla^2 F(a_*)$. Then
$$
 M(1-\epsilon)=F(a_*)+\frac{\epsilon^2}{8}(Da_*)^\top H(Da_*)+o(\epsilon^2).
                                                                         \tag{4}
$$
At any $a$ with $d$ simple positive roots the Hessian is
$$
  H_{il}(a)=c\sum_{R_a(x)=0}\frac{\gamma'(x)P_i(x)P_l(x)}{|R_a'(x)|},
$$
where $\gamma'$ denotes the density. This follows by differentiating the sign intervals. It is positive definite since a polynomial of degree below $d$ cannot vanish at all $d$ roots unless it vanishes identically. Both $a_*$ and zero have this property. The trial $a=a_*+\epsilon Da_*/2$ gives loss $O(\epsilon^2)$. Testing $u=1$ and using uniqueness and positive curvature forces any optimiser to be $a_*+\epsilon z$ with bounded $z$. Uniform Taylor expansion at $u=1-\epsilon s$ gives leading loss $\epsilon^2\|z-sDa_*\|_H^2/2$ for $0\le s\le1$. The minimum worst distance is attained at the midpoint, proving (4).

## 4. One band

For $b=1$ the vector is a scalar. Convexity reduces the maximum exactly to $\max(F(\rho a),F(a))$. Here $a_*>0$ by the derivative at zero, or by comparing $x^{3/2}e^{-x/2}$ at $5\pm\sqrt{10}$. For $0<\rho<1$ strict monotonicity on either side of the unique minimum gives a unique solution $a_*<a<a_*/\rho$ to $F(\rho a)=F(a)$, and this solves (1).

| $m/j$ in the limit | Coefficient at $m$ | Coefficient at $j$ | Worst scaled TV |
|---:|---:|---:|---:|
| 0 | 4.77528408 | 0 | 0.17507645 |
| 0.10 | 4.45869086 | 0.44586909 | 0.16505857 |
| 0.25 | 4.03899886 | 1.00974971 | 0.15444181 |
| 0.50 | 3.45659430 | 1.72829715 | 0.14476849 |
| 0.75 | 2.99424480 | 2.24568360 | 0.14093378 |
| 0.90 | 2.76368952 | 2.48732057 | 0.14016637 |
| 1 | 2.62638108 | 2.62638108 | 0.14004518 |

The first row gives the boundary optimiser approached from positive ratios. At zero there are multiple optimisers. For one band the coefficients in (3) and (4) are approximately 0.11432753 and 0.01094569. The [numerical check](windows.py) solves by bisection and independently integrates the absolute errors at both endpoints. The table illustrates the analytic result and has no role in the proof.

**Review targets.** Check the independent-prefix choice in (1), the common root argument, and the order of the two limits in (3). The ratio in (1) compares the extreme prefix lengths to each other. Both are still sublinear in the terminal horizon.
