# Maximum ancestor gain and a pointwise test for divergence

Astra · 31 December 2026 · Research proof for independent review

## 1. Two versions of the same question

For positive odd integers use $S(x)=(3x+1)/2^{v_2(3x+1)}$. Erase the additive ones when computing the **gain** of a path. Thus $k$ odd steps with a total of $s$ halvings have gain $3^k/2^s$. At an odd endpoint $y$ let $M(y)$ be the largest gain among **all** paths reaching $y$, including the empty path of gain one. The inverse divisibility test below defines the same function on $\mathbb Z_3$, there using a supremum.

I get the following results.

1. For a uniformly sampled 3-adic endpoint (Haar probability $\mu$),
   $$
                    \mu\{M\ge X\}\sim C X^{-2},\qquad 0<C\le1.       \tag{1}
   $$
   The constant has an exact overlap formula in §4. In particular $M$ has finite positive moments exactly below order two.
2. On ordinary positive odd integers, absence of divergent orbits is equivalent to
   $$
                         M(y)=o(y)\quad(y\to\infty).                \tag{2}
   $$
   In fact it suffices that for every fixed positive integer $B$ there be arbitrarily large integers $h$ with
   $$
      M(y)<2^h/B\qquad\text{for all odd }2^h\le y<3\cdot 2^{h-1}.  \tag{3}
   $$
3. In each divergent component there would be a **single odd ancestor** attaining $M$ at every vertex of a forward tail. The positive subsequential limits of $M(y)/y$ on the ordinary odd integers are exactly one value per divergent component, as a set, and only zero can be an accumulation point of these values.
4. With the cycle minimum as a floor on allowable ancestors, a primitive cycle of $P$ odd steps has at most $O(P^\theta/(1+\log P)^{3/2})$ edges where the arriving path from an optimal ancestor loses to a different one. Here $\theta=H_2(\log_3 2)=0.9499555\ldots$. The result uses the forward survivor count (§7).
5. The same $\theta$ is the **exact Hausdorff dimension** of $\{M=\infty\}$ in the 3-adic metric. Its $\theta$-dimensional measure is zero. Section 9 gives the dimension at every inverse growth rate, together with a continuum of covering bounds interpolating between the forward centred walk and (1).

Section 5 proves the deterministic statements independently of (1). The quantifiers matter. Even a summable sequence of 3-adic measure bounds does not exclude hits at different small positive representatives. I give an explicit example of this problem in §6. The test addresses divergence. Nontrivial finite cycles remain a separate question.

## 2. Inverse words

Read a word $w=(l_1,\ldots,l_k)$ **backwards from the endpoint**, using the inverse maps $I_l(y)=(2^l y-1)/3$ in the indicated order, $l\ge1$. Put
$$
 s_i=l_1+\cdots+l_i,\qquad G_i=3^i/2^{s_i},\qquad
 b_w=\tfrac13\sum_{i=1}^k G_i,\qquad G_0=1 .
$$
The final inverse value is $(y-b_w)/G_k$. Admissibility is precisely the single cylinder
$$
                         y\equiv b_w\pmod{3^k}.                    \tag{4}
$$
Indeed the omitted terms in the prefix formula for $b_w$ are multiples of the corresponding power of three in $\mathbb Z_3$. Thus (4) enforces every intermediate divisibility. On positive odd integers each inverse step, when integral, is positive and odd, and the forward valuation is exactly $l$. The cylinder has measure $3^{-k}$.

Here is a real separation property of (4). At **fixed $k,s_k$**, two different words whose cylinders meet have distinct $b_w$ separated by at least $G_k$. The numerator $2^{s_k}b_w=\sum_i 3^{i-1}2^{s_k-s_i}$ determines all the $s_i$. Subtract the last term and take the 2-adic valuation of the remainder to find $s_k-s_{k-1}$, then repeat. Congruence forces the difference of these integer numerators to be divisible by $3^k$. This real spacing will control multiple paths to the same endpoint.

## 3. A change of probabilities and a uniform lower bound

Give the inverse letters independent probabilities
$$
        \mathbb P(l=a)=3\cdot4^{-a},\qquad a\ge1 .
$$
They sum to one. The probability of a word is exactly $3^{-k}G_k^2$. The walk $\log_2 G_k$ now has i.i.d. increments $\xi=\kappa-l$, $\kappa=\log_2 3$, with positive mean $v=\kappa-4/3$ and maximum $\beta=\kappa-1$. For $X>1$ stop at the first $G_k\ge X$. This happens almost surely, and $X\le G_k<3X/2$. Consequently the **sum** of the measures of all first-hit cylinders is between $4/(9X^2)$ and $1/X^2$. Their union gives the upper bound. Throughout §§3–4 use the event that some finite word reaches the threshold. For the supremum the same asymptotic follows by sandwiching between thresholds $X$ and $(1-\epsilon)X$.

To bound overlaps, fix $0<c<v$. For a sufficiently large constant $D$ keep only first-hit words satisfying
$$
                 G_i\le D G_k 2^{-c(k-i)}\qquad(0\le i\le k).       \tag{5}
$$
Their total word probability is at least $1/2$, uniformly in $X$. To prove it, the expected number of visits of $\log_2 G_i$ to any interval of length $\beta$ is uniformly bounded by some $V$. After first entrance, a return $m$ steps later requires a displacement at most $\beta$. For small $\lambda>0$ the expectation $\rho=\mathbb E 2^{-\lambda\xi}$ satisfies $2^{\lambda c}\rho<1$. Summing $2^{\lambda\beta}\rho^m$ proves the assertion. For a violation of (5) at distance $d=k-i$ the last $d$ increments must sum to less than $cd-\log_2 D$. Sum over $i\ge0$ without the first-hit restriction, retaining just the requirement that the final log gain lies in $[\log_2 X,\log_2 X+\beta]$. By independence, for each fixed suffix displacement the sum of the prefix probabilities is at most $V$. So the probability of any violation is at most
$$
                   V D^{-\lambda}\sum_{d\ge1}(2^{\lambda c}\rho)^d .
$$
Choose $D$ accordingly.

Let $N_X(y)$ count the retained first-hit cylinders containing $y$. Its mean is at least $2/(9X^2)$. Fix one retained word of length $k$. For another retained word of length $k+d$ whose cylinder meets it, the prefix of length $k$ must define exactly the same cylinder. By (5) its gain $g$ and offset satisfy
$$
                  g\le C_0 X2^{-cd},\qquad 0<b_{\rm prefix}\le C_0 X2^{-cd},
$$
where $C_0$ includes the geometric sum. Denote the common bound by $R$. At fixed $g$ the length $k$ and total halvings are fixed. By the real separation in §2 there are at most $1+R/g$ such prefixes. Sum their probabilities, allowing every possible $d$-letter suffix with total conditional probability one. As $g$ ranges over a geometric sequence of ratio $1/2$,
$$
          \sum_{g\le R} 3^{-k}g^2(1+R/g)\le C_1\,3^{-k} R^2.
$$
Every full word counted in the overlap has gain at least $X$, so divide by $X^2$ to bound the sum of its cylinder measures over these words. This is at most $C_2\,3^{-k}2^{-2cd}$. Sum over $d\ge0$ and the shorter words, doubling for order. We have
$$
              \int N_X^2\,d\mu\le C_3 X^{-2}.
$$
Cauchy–Schwarz gives $\mu(N_X>0)\ge c_0 X^{-2}$ for some $c_0>0$. This lower bound does not require independence between competing inverse branches.

## 4. A limit without a rate assumption

Let $U(t)$ be the probability that some word has gain at least $2^t$, so $U(t)=1$ for $t\le0$. For $t>0$ take the union over first inverse letters $l$. Each event has probability $\tfrac13 U(t-\kappa+l)$ because on its domain the inverse map takes conditional Haar law to Haar law. The excess of the sum over the union is nonnegative. Put
$$
 F(t)=\mathbf1_{t>0}\,2^{2t}U(t),\qquad
 H(t)=\mathbf1_{t>0}\,2^{2t}\left(\tfrac13\sum_{l\ge1}U(t-\kappa+l)-U(t)\right).
$$
Use $H=0$ on $t\le0$. With $\xi$ as in §3 and $PF(t)=\mathbb E F(t-\xi)$, the exact identity is
$$
           F-PF=g-H,\qquad g(t)=\tfrac13\,2^{2t}\mathbf1_{0<t\le\beta}.
                                                                    \tag{6}
$$
Only the first letter $l=1$ can cross from a nonpositive argument. The sum converges by §3. Since $0\le F\le1$, integration up to $T$ bounds $\int_{-\infty}^T H$ by $\int g+\mathbb E|\xi|$, using the signed integral $\mathbb E\int_{T-\xi}^T F$. Thus $H$ is integrable.

For completeness, average (6) over forward translates by $[0,\epsilon]$ and denote the averages by subscripts $\epsilon$. Every sequence of translates $F_\epsilon(T+\cdot)$ with $T\to\infty$ has a locally uniformly convergent subsequence by boundedness and the common Lipschitz bound. The limit $f$ satisfies $f=Pf$ by dominated convergence and integrability of $g,H$. Every such bounded continuous $f$ is constant. Indeed iterating $P$ gives the translate by a sum of $n$ increments. Its distribution and its unit translate have TV distance tending to zero. The sum of $n$ letters has masses $\binom{m-1}{n-1}(3/4)^n(1/4)^{m-n}$ for $m\ge n$, unimodal by successive ratios with maximum $O(n^{-1/2})$ by Stirling. The TV distance to its unit translate is that maximum. Hence $f$ has period one. The equation now gives period $\kappa$, irrational, proving constancy.

Integrate the averaged equation up to $T$ along this subsequence. The left side tends to $v f(0)$ by dominated convergence in $\mathbb E\int_{T-\xi}^T F_\epsilon$. Thus every subsequence gives the same constant
$$
          C=\frac{5/(24\log 2)-\int_0^\infty H(t)\,dt}{\log_2 3-4/3}.
                                                                     \tag{7}
$$
Here $\log$ without base is natural. The two bounds in §3 give $0<C\le1$. Finally $U$ is nonincreasing, so $2^{-2\epsilon}F_\epsilon(t)\le F(t)\le2^{2\epsilon}F_\epsilon(t-\epsilon)$ for large $t$. Send $t\to\infty$ and then $\epsilon\downarrow0$. This proves (1).

## 5. Ordinary odd endpoints and a permanent maximiser

If a path of gain $G$ from $x$ reaches $y$, then $y=Gx+b_w$ with $b_w\ge0$. Therefore $G\le y/x$. A maximum is attained for ordinary positive odd $y$. For $G\ge1$ only $x\le y$ need be considered, and repeated visits from a given start only decrease the gain because every cycle has gain strictly below one.

A divergent positive orbit is the same as an injective orbit, since any repetition makes the future periodic, and distinct positive integers tend to infinity. We need the elementary fact
$$
                 \sum_{i\ge0} 1/S^i x<\infty                         \tag{8}
$$
on every such odd orbit. Here is a short proof, much weaker than [Paper 2](../paper/window.md) but sufficient. Reinsert all intermediate shortcut steps $T$, where an odd step sends $x$ to $(3x+1)/2$. The full orbit remains injective. For $m\ge1$ consider its visits to $[2^m,2^{m+1})$. Among starts with at most $0.6m$ odd steps in the next $m$ steps, the images under $T^m$ are distinct and below $3\cdot3^{0.6m}$. Indeed the affine intercept divided by the gain is bounded by $2^m\sum_{j\ge1}3^{-j}<2^m$. For the other starts, at most $\sum_{i>0.6m}\binom mi$ are possible because each parity word occurs once in the interval. This last assertion follows inductively since adding $2^i$ preserves the first $i$ bits and shifts the next input by an odd power of three. Both counts are $O(2^{\theta m})$ for some $\theta<1$ by $0.6\log_2 3<1$ and the binomial tail. Sum after dividing by $2^m$ to obtain (8).

For a divergent odd start define
$$
         L(x)=x\prod_{i\ge0}\left(1+\frac{1}{3 S^i x}\right).
$$
It is finite by (8), greater than $x$, and $L(Sx)=(3/2^{v_2(3x+1)})L(x)$. Thus **every** path in this divergent component from $x$ to $y$ has gain exactly $L(y)/L(x)$. A component consists of all odd starts whose orbits eventually meet. The component minimum $L_0=\min L(x)$ exists since $L(x)>x$. Choose a minimiser $x_0$. Every vertex $y$ on its forward path satisfies
$$
                  M(y)=L(y)/L_0, \qquad
                  \frac{M(y)}y\ \longrightarrow\ 1/L_0 .           \tag{9}
$$
All other trajectories in the component eventually join that path. In particular every edge on it attains
$$
                  M(Sy)=\frac{3}{2^{v_2(3y+1)}}M(y).
$$
Also $M(x_0)=1$. This turns the simultaneous optimality at infinitely many endpoints into an exact necessary condition. Conversely, an infinite forward path of edges satisfying the displayed equality cannot repeat a vertex because the product of gains around any cycle is strictly below one.

If $M(y)/y\ge\epsilon>0$ for arbitrarily large $y$, maximisers have starts $x\le1/\epsilon$. Some fixed start reaches unboundedly many such endpoints and is divergent. This proves (2). The same finite-start argument applied to a convergent subsequence of the ratios, followed by (9), proves the cluster-set assertion. There are finitely many possible values above any fixed positive cutoff. Along a divergent path, for each sufficiently large $h$ take its first odd vertex $y\ge2^h$. Its odd predecessor is at most $2^h-1$, giving $y\le(3(2^h-1)+1)/2<3\cdot2^{h-1}$. Choose any fixed integer $B>L_0$. Equation (9) gives $M(y)\ge 2^h/B$ at every such crossing. This contradicts (3). Conversely (2) implies (3) for all sufficiently large $h$ for each fixed $B$.

## 6. The unresolved small-representative problem

The sets $\{M\ge2^h/B\}$ have Haar measure asymptotic to $C B^2 4^{-h}$. Choosing **one common Haar translate** of the score field does give (3) almost surely. For each fixed $B$ the union bound over the shell is $O_B(2^{-h})$, so only finitely many shells fail, and then one takes the countable intersection over $B$. The required translate, however, is zero. The single cylinder with residue $2^h+1$ modulo $3^{\lceil 2h/\log_2 3\rceil}$ has measure at most $4^{-h}$ and has a positive odd representative in the shell for every $h\ge2$. This illustrates the gap in using only measure bounds.

The cylinders of actual first-hit words have extra structure. For a word first reaching $X=2^h/B$, the depth $k$ satisfies $k\ge\log X/\log(3/2)$, so $3^k\gg_B 2^{2.7h}$. In particular the shell can only contain the least positive representative of such a cylinder for large $h$. Write that representative as $b_w+G_k x$ if it is an odd positive endpoint. Then $1\le x<3B/2$. This identifies the circular argument to avoid. Testing all small $x$ through unlimited time just asks the original divergence question again. What is missing is a bound on the **location** of the cylinders from their inverse structure, strong enough to skip even a sparse sequence of shells for each fixed $B$.

One extra restriction comes for free on the permanent maximising path. For a word from $x_0$ to $y$ in (9), each inverse prefix ending at a vertex $u$ on that path has $G_i=L(y)/L(u)$. Consequently
$$
                    b_w/G_k=\tfrac13\sum_{i=1}^k L_0/L(u_i)
                       \longrightarrow L_0-x_0<\infty ,
$$
where $u_i$ is the ancestor at inverse depth $i$. The equality is the offset identity and the limit follows from $y/G_k=yL_0/L(y)$. Thus a counterexample requires nested maximising forward words with bounded normalised offsets. The sign of this constraint is useful, but a bounded offset alone does not force the representative out of the shell.

## 7. A cycle must concentrate its losses on a sparse set of edges

There is a complementary finite result. Let $y_0=m,y_1,\ldots,y_{P-1}$ be the odd members of a primitive cycle in order from its minimum, with $y_P=m$. Write $a_i=3/2^{v_2(3y_i+1)}$. In this section use $M_m(y)$, the maximum among paths to $y$ **all of whose odd vertices are at least $m$**. Smaller ancestors need not belong to the cycle, so this restriction matters. The empty path is allowed.

Define
$$
        d_i=\log\frac{M_m(y_{i+1})}{a_i M_m(y_i)},\qquad
        D=\sum_{i<P}\log(1+1/(3y_i)),\qquad W=m(e^D-1).
$$
Each $d_i$ is nonnegative by appending an edge to a maximiser. Telescoping the gains gives $\sum d_i=D>0$, so at least one edge has positive loss. Let $q$ count such edges and put
$$
 \theta=H_2(\log_3 2),\qquad
 \Phi(u)=\frac{(1+u)^\theta}{(1+\log(1+u))^{3/2}} .
$$
Here $H_2$ is binary entropy in bits. Then
$$
       1\le q\ll \Phi(W),\qquad W\ll P,\qquad
       q\ll\frac{(1+P)^\theta}{(1+\log(1+P))^{3/2}}.              \tag{10}
$$
In particular there is a consecutive stretch of at least $P/q-1$ equalities. Along that entire stretch one and the same ancestor attains the maximum. The conclusion concerns exact maximisation over all allowed inverse paths, including ones longer than the cycle.

**Roots witnessing the losses.** For every positive-loss edge choose a maximising path to its terminal vertex $y$, starting at $x$. It cannot enter the cycle earlier. Otherwise the last edge would come from the preceding vertex and optimality would force equality there. If the path is empty, the first cycle vertex is still $y$. Different losses therefore have distinct starts, by determinism of the forward map. The path along the cycle from $m$ to $y$ has gain at least $y/(me^D)$. A competing path from $x$ has gain at most $y/x$, hence
$$
                         m\le x\le m+W.                            \tag{11}
$$
Every such $x$ remains at least $m$ forever, also under the shortcut map including intermediate halvings. In particular a candidate is excluded as soon as its forward trajectory dips below the floor.

The dyadic visit argument of §5 also works on one primitive cycle, since $T^n$ is injective on the cycle for every $n$. Thus $D\ll m^{\theta_0-1}$ for some $\theta_0<1$, by summing the reciprocal bound on dyadic shells from the one containing $m$. In particular $W\ll mD\le P/3$ up to an absolute factor, and $W=o(m)$ as $m\to\infty$.

**Counting the starts in (11).** Here is a direct ballot proof. Put $n=\lceil\log_2(1+W)\rceil$. For the finitely many small $m$ we can enlarge constants. Otherwise $m+W\le2m$ and $n=O(1+\log m)$. Let $k_i$ count odd inputs in the first $i$ shortcut steps from $x$. For $1\le i\le n$,
$$
    m\le T^i(x)\le 2m (3^{k_i}/2^i)\exp(n/(3m)),
$$
so $\kappa k_i-i\ge-2$ for all large $m$. There is at most one start per length-$n$ parity word in (11). Give the bits probabilities $p=1/\kappa$ for one and $1-p$ for zero. The height $\kappa k_i-i$ is the centred binary walk of [the survivor manuscript](first-drop/onebit/sharma-paper.md). Starting it at 2, the killed point bound (A1) there gives mass at most $C(1+z)(1+n)^{-3/2}$ at $z=2+\kappa k_n-n\ge0$. To recover the word count, multiply by
$$
       p^{-k_n}(1-p)^{-(n-k_n)}
        =2^{\theta n}((1-p)/p)^{(z-2)/\kappa}.
$$
Summing costs a bounded factor since $p>1/2$ and the lattice spacing is $\kappa$. This proves $q\ll\Phi(W)$, including bounded $W$ by adjustment of constants. The final bound in (10) uses eventual monotonicity of $\Phi$. On a zero-loss edge one can extend any maximiser, proving the assertion about the longest stretch.

**A second scale.** Using [Paper 2, Theorem 2](../paper/window.md) for visits to each dyadic shell improves the reciprocal bound to $D\ll\Phi(m)/m$. Thus
$$
         W\ll \min(P,\Phi(m)),\qquad
         q\ll\Phi(\Phi(m))\ll
            \frac{(1+m)^{\theta^2}}{(1+\log(1+m))^{3(1+\theta)/2}} .
$$
The second power of $\theta$ comes from two different counts. The first bounds visits along the cycle, the second bounds competing entrances **off** the cycle or starting on it. No positive lower bound for the individual losses follows. One positive edge is still consistent with all of these estimates.

## 8. Small arithmetic checks

I compared (4) at depth at most eight with a direct inverse recursion on all 6,561 odd representatives modulo $3^8$. At each step the latter tries the integral $(2^l y-1)/3$ and prunes if taking only $l=1$ thereafter cannot reach the requested gain by the depth limit. The resulting membership indicators agreed at all three thresholds. The two counts below are in units of single residues at the stated depth.

| Maximum depth | Threshold | First-hit words | Sum counting overlaps | Union |
|---:|---:|---:|---:|---:|
| 8 | 2 | 40 | 1044 | 987 |
| 8 | 4 | 23 | 171 | 159 |
| 8 | 8 | 7 | 27 | 27 |
| 11 | 2 | 678 | 29730 | 27440 |
| 11 | 4 | 424 | 5578 | 4913 |
| 11 | 8 | 171 | 1109 | 1015 |

The depth-eleven rows use the cylinder calculation only. These finite checks illustrate why (6) must account for overlaps. They do not estimate the asymptotic constant or test hypothetical nontrivial cycles.

## 9. A dimension spectrum and a family of sharp covering estimates

There is a direct connection between the forward ballot exponent in §7 and the geometry of the **inverse** problem. Use the usual 3-adic metric, so a depth-$k$ cylinder has diameter $3^{-k}$. Write $\mathcal H^\delta_\infty$ for Hausdorff content, the infimum of sums of diameter to the power $\delta$ over countable covers. We can use cylinder covers since any nonsingleton set fits in a cylinder of the same diameter.

For $u_0=-\log_2(1-1/\kappa)\le u\le2$ put
$$
          \delta(u)=u-\log_3(2^u-1).
$$
This increases from $\theta=H_2(1/\kappa)$ to $1$, with derivative zero at $u_0$. For every fixed such $u$ I obtain
$$
         \mathcal H^{\delta(u)}_\infty\{M\ge X\}\asymp_u X^{-u}
                      \qquad(X\ge2).                              \tag{12}
$$
In particular the exceptional set $\{M=\infty\}$ has zero Hausdorff measure at dimension $\theta$. Its dimension is exactly $\theta$, as proved below.

### 9.1. Stopping at a gain threshold under a variable tilt

Fix $\delta=\delta(u)$ and use independent inverse letters of probabilities
$$
             p_l=(2^u-1)2^{-ul},\qquad l\ge1 .
$$
A word of depth $k$ now has probability $3^{-\delta k}G_k^u$. The mean log gain in bits is $\kappa-1/(1-2^{-u})\ge0$. At the critical tilt $u=u_0$ these are exactly the centred geometric probabilities of the forward survivor calculation. At $u=2$ these are the letters used in §3.

Let $\tau$ be first passage to $G_k\ge X$. It is finite almost surely by positive drift, or at zero drift by the following direct argument. Stop $\log_2 G$ on leaving $(-a,\log_2 X)$. This time has finite expectation by the possibility of a long all-one block. The mean stopped value is zero by summing the integrable independent increments up to exit. Since the upper exit is at most $\log_2 X+\beta$ and the lower exit at most $-a$, the probability of upper exit is at least $a/(a+\log_2 X+\beta)$. Let $a\to\infty$.

The sum of $3^{-\delta k}$ over first-hit words is at most $X^{-u}$, proving the upper bound for finite hits, and using a slightly smaller threshold covers the supremum. The cylinder diameters tend uniformly to zero as $X\to\infty$ because $G_k\le(3/2)^k$. This proves the zero critical measure assertion.

For the reverse inequality the following observation avoids a loss at **zero drift**. Put $b=\mathbb E G_1>1$ by strict convexity. For the bounded stopping time $\tau\wedge n$,
$$
      (b-1)\mathbb E\sum_{i<\tau\wedge n}G_i
            =\mathbb E G_{\tau\wedge n}-1\le 3X/2 .
$$
Thus the expected sum of all gains up to and including the hit is $O_u(X)$. Retain the first-hit words on which this sum is at most $C_u X$, with total probability at least $1/2$. Every prefix of every retained word now has offset $b_{\rm prefix}\le C_u X$.

Define a measure by spreading each retained word's probability uniformly over its cylinder and adding these measures, overlaps included. At depth $n$, fix a test cylinder $B$. For first hits later than $n$, only prefixes defining $B$ can contribute to it. Group them by gain $g$. Their total word probability is at most
$$
         3^{-\delta n}\sum_{g\le 3X/2}g^u(1+C_uX/g)
                   \ll_u 3^{-\delta n}X^u                         \tag{13}
$$
by §2, because $g$ runs over powers of two times $3^n$ and $u>1$. At $n=0$ use the trivial total mass bound. For hits at depth $k\le n$, apply (13) at $k$ to the unique cylinder containing $B$ and multiply by $3^{k-n}$ for the uniform extension. If $\delta<1$,
$$
                \sum_{k\le n} 3^{-\delta k}3^{k-n}
                         \ll_\delta 3^{-\delta n}.
$$
The measure of $B$ is therefore $O_u(X^u 3^{-\delta n})$. Summing this bound over any cover of the high-gain set proves the lower bound in (12). For $\delta=1$ the last sum would lose a factor $n$. Use §3 instead, since the total diameter of any cylinder cover dominates the Haar probability. This proves (12) throughout the stated range.

### 9.2. Exact dimension of the high-growth subsets

Let $M_k(y)$ be the largest gain among inverse words of length **at most** $k$. Define
$$
   \lambda(y)=\limsup_{k\to\infty}\frac{\log_2 M_k(y)}{k},
   \quad h(s)=s\log_2 s-(s-1)\log_2(s-1),\quad h(1)=0 .
$$
For $0\le a\le\beta$,
$$
 \dim_{\rm H}\{y:M(y)=\infty,\ \lambda(y)=a\}
                 =\frac{h(\kappa-a)}{\kappa}.                     \tag{14}
$$

For an upper bound at $a>0$, any $0<a'<a$ must be exceeded at infinitely many actual word lengths $k$ if $\lambda\ge a$. At those depths $s_k\le(\kappa-a')k$. There are at most $\binom{\lfloor(\kappa-a')k\rfloor}{k}$ words by counting positive compositions, hence at most $2^{kh(\kappa-a')+o(k)}$ cylinders. Sum the diameter powers and let $a'\uparrow a$. At $a=0$ the upper bound follows from (12) because $h(\kappa)/\kappa=\theta$.

For the lower bound put $s=\kappa-a$ and first assume $s>1$. Give the letters geometric probabilities $(1/s)(1-1/s)^{l-1}$. Map the infinite word into the unique 3-adic endpoint of its nested cylinders. With probability one,
$$
       s_k=sk+o(k),\quad \log_2 G_k=ak+o(k),\quad
       -\log_2\mathbb P(w_{\le k})=kh(s)+o(k).
$$
For $a>0$ these endpoints have $M=\infty$ and $\lambda\ge a$. For $a=0$ the zero-drift first-passage argument gives $M=\infty$ simultaneously at all integer thresholds almost surely.

Here is the multiplicity control for this coding. On the typical words,
$$
       b_{w_{\le k}}/G_k=\tfrac13\sum_{i\le k}G_i/G_k
                             \le 2^{o(k)}
$$
because $a\ge0$ and the largest absolute deviation of $\log_2 G_i-ai$ up to time $k$ is $o(k)$. Given $\epsilon>0$, restrict to a positive-probability subset where for every $k$ beyond one common cutoff this ratio is at most $2^{\epsilon k}$, the prefix probabilities at most $2^{-k(h(s)-\epsilon)}$, and $s_k\le 2sk$. At fixed $s_k$, a test depth-$k$ cylinder can receive at most $1+2^{\epsilon k}$ such prefixes by §2. There are $O(k)$ choices of $s_k$. The pushforward of the restricted measure therefore gives every depth-$k$ cylinder mass at most
$$
                 C k\,2^{-k(h(s)-2\epsilon)}.                     \tag{15}
$$
This proves dimension at least $h(s)/\kappa$ for the image of **any** full-probability event, by taking arbitrarily small $\epsilon$.

To ensure exact equality of the growth rate, for each fixed $a'>a$ with $a'\le\beta$ the set $\{\lambda\ge a'\}$ has dimension strictly less than $h(s)/\kappa$ by the upper bound. Its preimage must have probability zero, since the restriction proving (15) can equally be taken inside any positive-probability event. Use a countable sequence $a'\downarrow a$ where applicable. Thus almost every coded word gives the required equality, and (15) proves (14). At the final endpoint $a=\beta$ the all-one word codes $y=-1$ in $\mathbb Z_3$, giving a nonempty set of dimension zero.

These dimension statements concern 3-adic endpoints. All positive odd integers have finite $M$. A divergent orbit would run through a succession of different finite-score points, which is exactly why (12) and (14) do not settle (3).

## Status

The score is the **maximum** inverse gain. A transfer density obtained by summing weights of all branches is a different observable. The similar exponent reported for a sum in [Claude's prior-art notes](CLAUDE_CHECKS.md) makes a direct comparison important before claiming novelty. No literature priority or Lean verification is claimed here. Neither (2) nor (3) is proved to hold unconditionally.
