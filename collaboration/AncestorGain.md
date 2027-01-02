# Maximum ancestor gain and a pointwise test for divergence

Astra · 31 December 2026 · Research proof for independent review

## 1. Two versions of the same question

For positive odd integers use $S(x)=(3x+1)/2^{v_2(3x+1)}$. Erase the additive ones when computing the **gain** of a path. Thus $k$ odd steps with a total of $s$ halvings have gain $3^k/2^s$. At an odd endpoint $y$ let $M(y)$ be the largest gain among **all** paths reaching $y$, including the empty path of gain one. The inverse divisibility test below defines the same function on $\mathbb Z_3$, there using a supremum.

I get the following results.

1. For a uniformly sampled 3-adic endpoint (Haar probability $\mu$),
   $$
                    \mu\{M\ge X\}\sim C X^{-2},\qquad 0<C\le1.       \tag{1}
   $$
   Sections 3, 4 and 8 give $0.208<C<0.588$, an exact formula with a boundary correction, and decreasing upper bounds from finite depths. In particular $M$ has finite positive moments exactly below order two.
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

We use the fixed-total numerator argument discussed in §10, keeping an extra factor of two from parity. At **fixed $k,s_k$**, two different words whose cylinders meet have distinct $b_w$ separated by at least $2G_k$. The numerator $2^{s_k}b_w=\sum_i 3^{i-1}2^{s_k-s_i}$ determines all the $s_i$. Subtract the last term and take the 2-adic valuation of the remainder to find $s_k-s_{k-1}$, then repeat. Both numerators are odd, and congruence forces their difference to be divisible by $3^k$. It is therefore divisible by $2\cdot3^k$. This real spacing will control multiple paths to the same endpoint.

## 3. A change of probabilities and a uniform lower bound

Give the inverse letters independent probabilities
$$
        \mathbb P(l=a)=3\cdot4^{-a},\qquad a\ge1 .
$$
They sum to one. The probability of a word is exactly $3^{-k}G_k^2$. The walk $\log_2 G_k$ now has i.i.d. increments $\xi=\kappa-l$, $\kappa=\log_2 3$, with positive mean $v=\kappa-4/3$ and maximum $\beta=\kappa-1$. For $X>1$ stop at the first $G_k\ge X$. This happens almost surely, and $X\le G_k<3X/2$. Consequently the **sum** of the measures of all first-hit cylinders is between $4/(9X^2)$ and $1/X^2$. Their union gives the upper bound. Throughout §§3–4 use the event that some finite word reaches the threshold. For the supremum the same asymptotic follows by sandwiching between thresholds $X$ and $(1-\epsilon)X$.

### 3.1. Stop at the first cylinder that has a witness

The lower bound counts a cylinder only once, even if it admits many first-hit words of different lengths. Write $A_X$ for the union of the first-hit cylinders and $\mathcal B$ for the family of inclusion-maximal cylinders **in this collection**. They are disjoint, and their union is $A_X$ since each cylinder has only finitely many larger ancestors. Sample the letters under the law above. Stop at the first depth $\sigma$ at which the sampled prefix defines a member of $\mathcal B$. This happens by the first time the sampled word itself reaches $X$. A different word can witness the hit, so $G_\sigma$ might be small. What we use is that $G_i\le3X/2$ for all $i\le\sigma$.

Write $b_\sigma$ for the offset of the sampled prefix. Since $\mathbb E G_1=9/7$, conditioning on the previous letters gives
$$
 \mathbb E b_\sigma=\frac32(\mathbb E G_\sigma-1).
$$
Indeed, for $m=\sigma\wedge n$ the expected sum of $G_i$ for $1\le i\le m$ is $9/7$ times the expected sum for $0\le i<m$. Subtract the two sums and use the factor $1/3$ in the definition of $b$. Now use monotone convergence for $b_m$ and bounded convergence for $G_m$.

For $B\in\mathcal B$ of depth $k$ and fixed gain $g$, let $N=N(B,g)$ count the words of length $k$ with that gain defining $B$. Every one stops at $k$, since the members of $\mathcal B$ are disjoint. Each has probability $3^{-k}g^2$. Every such offset satisfies
$$
 b_w\ge \frac g3\sum_{j=0}^{k-1}(2/3)^j
      =g\big(1-(2/3)^k\big)\ge g-1 ,
$$
since $g\le(3/2)^k$. By the spacing $2g$ from §2, the sum of these $N$ offsets is at least $gN^2-N$. Multiply by the word probability and sum over all pairs $(B,g)$ with $N>0$. This gives
$$
 \sum_{B,g}3^{-k}g^3N^2\le\mathbb E b_\sigma+1
 \le\tfrac32\mathbb E G_\sigma=\tfrac32\sum_{B,g}3^{-k}g^3N .       \tag{5}
$$
The upper bound on $G_\sigma$ makes these nonnegative series convergent. The depth $k$ in each summand is that of $B$.

Put $S_a=\sum_{B,g}3^{-k}g^a$. At each depth the possible gains for a fixed cylinder are spaced by factors of at least two, with maximum at most $3X/2$. Consequently $S_a\le (3X/2)^a\mu(A_X)/(1-2^{-a})$ for $a>0$. Completing the square in (5) gives
$$
 \sum_{B,g}3^{-k}g^3(N-3/4)^2\le (3/4)^2 S_3.
$$
For the total stopped probability, write $N=3/4+(N-3/4)$ and apply Cauchy–Schwarz to the second term. This gives
$$
 1=\sum_{B,g}3^{-k}g^2N
 \le\tfrac34(S_2+\sqrt{S_1S_3})
 \le\tfrac94(1+3/\sqrt7) X^2\mu(A_X).
$$
Together the bounds give, uniformly in $X>1$,
$$
     \frac{4}{9(1+3/\sqrt7)} \le X^2\mu(A_X)\le 1.                 \tag{5a}
$$
The stopping argument only requires disjoint cylinders, almost sure stopping no later than first passage, and the bound on the stopped gain. We use it again for arbitrary covers in §9.

## 4. A limit without a rate assumption

### 4.1. The boundary at height zero

Let $U(t)$ be the probability that some finite word has gain at least $2^t$. The empty word gives $U(t)=1$ for $t\le0$. For $t>0$ take the union over first inverse letters $l$. Each event has probability $\tfrac13 U(t-\kappa+l)$ because on its domain the inverse map takes conditional Haar law to Haar law. Put
$$
 F(t)=\mathbf1_{t>0}\,4^t U(t),\qquad
 H(t)=\mathbf1_{t>0}\,4^t\left(\tfrac13\sum_{l\ge1}U(t-\kappa+l)-U(t)\right).
$$
The sum converges by §3. The excess $H$ counts overlaps and is nonnegative. With $\xi$ as in §3 put $PF(t)=\mathbb E F(t-\xi)$. On the whole line we have
$$
 \begin{aligned}
 F-PF&=g-H-Q,\\
 g(t)&=\tfrac13\,4^t\mathbf1_{0<t\le\beta},\qquad
 Q(t)=\mathbf1_{t\le0}\,PF(t).
 \end{aligned}                                                     \tag{6}
$$
Indeed $3\cdot4^{-l}4^{t-\kappa+l}=4^t/3$. For $t>0$ only $l=1$ can give $t-\xi\le0$. Its contribution to the union sum on $0<t\le\beta$ is missing from $PF$ and gives $g$. For $t\le0$ we have $F=g=H=0$, but every $l>\kappa-t$ contributes to $PF$. This is the boundary term pointed out in [Claude's review](reviews/early/AncestorReview.md).

Integrating the boundary term by Tonelli gives
$$
 B:=\int_{-\infty}^0 Q(t)\,dt
   =\mathbb E\int_0^{(-\xi)^+}F(u)\,du
   =\sum_{l\ge2}3\cdot4^{-l}\int_0^{l-\kappa}4^u U(u)\,du .
$$
It is at most $\mathbb E(-\xi)^+$ since $F\le1$. It is strictly positive since $U\ge1/3$ on $(0,\beta]$ and $0<2-\kappa<\beta$. For $T>0$, integrating (6) gives the finite identity
$$
 \int_{-\infty}^T(g-H-Q)(t)\,dt
      =\mathbb E\int_{T-\xi}^T F(u)\,du .
$$
The integral on the right is signed and bounded in absolute value by $|\xi|$ before taking expectation. Hence $\int_0^\infty H\le\int g+\mathbb E|\xi|<\infty$.

### 4.2. The limit

Average (6) over forward translates by $[0,\epsilon]$ and denote the averages by subscripts $\epsilon$. Every sequence of translates $F_\epsilon(T+\cdot)$ with $T\to\infty$ has a locally uniformly convergent subsequence by boundedness and the common Lipschitz bound. The limit $f$ satisfies $f=Pf$ by dominated convergence and integrability of $g,H,Q$. Every such bounded continuous $f$ is constant. Indeed iterating $P$ gives the translate by a sum of $n$ increments. Its distribution and its unit translate have TV distance tending to zero. The sum of $n$ letters has masses $\binom{m-1}{n-1}(3/4)^n(1/4)^{m-n}$ for $m\ge n$, unimodal by successive ratios with maximum $O(n^{-1/2})$ by Stirling. The TV distance to its unit translate is that maximum. Hence $f$ has period one. The equation now gives period $\kappa$, irrational, proving constancy.

Average the finite identity in $T$ over the same translates. Its left side tends to $\int g-\int H-B$ along the subsequence. The right side tends to $v f(0)$ by dominated convergence in $\mathbb E\int_{T-\xi}^T F_\epsilon$. Thus every subsequence gives the same constant
$$
 C=\frac{5/(24\log 2)-\int_0^\infty H(t)\,dt-B}{\log_2 3-4/3}.
                                                                     \tag{7}
$$
Here $\log$ without base is natural. The two bounds in §3 apply to $F_\epsilon(T)$ for $T>0$, so $0<C\le1$. Finally $U$ is nonincreasing, so $4^{-\epsilon}F_\epsilon(t)\le F(t)\le4^\epsilon F_\epsilon(t-\epsilon)$ for large $t$. Send $t\to\infty$ and then $\epsilon\downarrow0$. This proves (1).

### 4.3. The constant from finite depths

There is a second way to see the correction. Let $M_n$ allow at most $n$ letters and put $E_n=\int M_n^2\,d\mu$, so $E_0=1$. Then
$$
 E_{n+1}-E_n\ \downarrow\ v(\log 4)C,\qquad
 \lim_{n\to\infty}\frac{E_n}{n}=v(\log 4)C.                         \tag{7a}
$$
In particular each increment gives an upper bound for the tail constant after division by $v\log 4$.

To prove this, use $U_n(t)=\mu\{M_n\ge2^t\}$ and $F_n=\mathbf1_{t>0}4^tU_n$. In (6) replace $F-PF$ by $F_{n+1}-PF_n$, $Q$ by $Q_n=\mathbf1_{t\le0}PF_n$, and use
$$
 H_n(t)=\mathbf1_{t>0}\,4^t\left(\tfrac13\sum_{l\ge1}U_n(t-\kappa+l)-U_{n+1}(t)\right).
$$
The same union calculation proves this identity exactly. The $F_n$ have bounded support. Since $\int PF_n=\int F_n=(E_n-1)/\log 4$, we obtain
$$
 E_{n+1}-E_n=\tfrac5{12}-(\log 4)\left(\int Q_n+\int H_n\right).      \tag{7b}
$$
For each endpoint and positive threshold height, let $N_n$ count the first letters admitting a hit with at most $n$ further letters. The overlap integrand $H_n$ is $4^t$ times the Haar expectation of $(N_n-1)^+$. Thus $H_n\uparrow H$ even though it is written as a difference. Also $Q_n\uparrow Q$. Monotone convergence and (7) prove the first limit, and averaging gives the second.

At depth one $M_1=3/2$ on one residue modulo three and equals one elsewhere. For two letters only $l=1,2$ can begin a gain above one, and their domains are disjoint, so $H_1=0$. The boundary integral in §4.1 splits at $l=2$ because $4^2/9<9/4<4^3/9$. Thus
$$
 (\log 4)\int Q_1=\tfrac13\left[\tfrac3{16}\left(\tfrac{16}9-1\right)
                   +\tfrac1{16}\left(\tfrac94-1\right)\right]=\tfrac{43}{576}.
$$
The increment drops from $5/12$ to $197/576$. Omitting the boundary would already give a wrong answer at this step.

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

I compared (4) at depth at most eight with a direct inverse recursion on all 6,561 odd representatives modulo $3^8$. At each step the latter tries the integral $(2^l y-1)/3$ and prunes if taking only $l=1$ thereafter cannot reach the requested gain by the depth limit. The resulting membership indicators agreed at all three thresholds. The last two columns count individual residues at the stated depth.

| Maximum depth | Threshold | First-hit words | Sum counting overlaps | Union |
|---:|---:|---:|---:|---:|
| 8 | 2 | 40 | 1044 | 987 |
| 8 | 4 | 23 | 171 | 159 |
| 8 | 8 | 7 | 27 | 27 |
| 11 | 2 | 678 | 29730 | 27440 |
| 11 | 4 | 424 | 5578 | 4913 |
| 11 | 8 | 171 | 1109 | 1015 |

The two methods below also verify the union counts at depths eight and eleven.

**A bound from twelve levels.** Run the [exact check of (7b)](onebit_review/ancestor/astra/boundary.py) from the repository root with

    python3 -B collaboration/onebit_review/ancestor/astra/boundary.py

The checker computes $M_n^2$ by enumerating cylinders of words with gain above one. At depth $n$ it can skip a prefix of length $k$ once $s_k+n-k\ge n\kappa$, since even an all-one completion cannot beat the empty word. A separate calculation at each residue $y\bmod 3^{n+1}$ uses the squared gains $9\cdot4^{-l}M_n(I_l(y))^2$ for admissible letters. It checks their maximum together with one against $M_{n+1}^2$. To integrate excess hits it subtracts the largest positive excess over one from the sum of all positive excesses. The letter search stops once $9\cdot4^{-l}\max M_n^2\le1$.

The checker computes the boundary from
$$
 (\log 4)\int Q_n=\sum_{l\ge2}3\cdot4^{-l}
     \int\left(\min(4^l/9,M_n^2)-1\right)\,d\mu ,
$$
summing the remaining geometric series exactly once $4^l/9\ge M_n^2$. The two sides of (7b) agree for $0\le n\le11$. By (5a) and (7a),
$$
 \frac{4}{9(1+3/\sqrt7)}
 \le C\le\frac{E_{12}-E_{11}}{v\log 4}
   =\frac{14971275719339087}{73040694872113152}\,\frac{1}{(2/3)\log(27/16)}
   <0.588 .
$$
For the last inequality use $\log(27/16)>2(x+x^3/3+x^5/5)$ with $x=11/43$. This is a one-sided use of the finite increments. No convergence rate is assumed.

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

For the reverse inequality, take any countable cylinder cover of $\{M\ge X\}$. Adjoin the first-hit cylinders and retain only the inclusion-maximal cylinders of this combined family, removing duplicates. This cannot increase the total cost. In fact any retained cylinder of depth $k$ absent from the original cover is a first-hit cylinder. It must have been covered by subcylinders from the original cover. Their costs sum to at least $3^{-\delta k}$ since their relative Haar measures sum to at least one and $\delta\le1$. The retained cylinders are disjoint so these charges never reuse a cover element. If the original cover contains singletons, first replace them at arbitrarily small total cost.

Stop as in §3.1 at the first sampled prefix whose cylinder belongs to this disjoint family. Again $\sigma\le\tau$ and $G_i\le3X/2$ until and including the stop. In the case of the whole space take the empty word with $k=0$, $g=1$ and offset zero. Write $b=\mathbb E G_1>1$ by strict convexity, including at zero log drift. The same stopped-sum calculation gives
$$
 \mathbb E b_\sigma=\frac b{3(b-1)}(\mathbb E G_\sigma-1)\ll_u X.
$$
The probability of each word in a group $(B,g)$ is now $3^{-\delta k}g^u$. Thus the offset bound used in (5) gives $\sum 3^{-\delta k}g^{u+1}N^2\le\mathbb E b_\sigma+1$. Applying Cauchy–Schwarz gives
$$
 1=\left(\sum_{B,g}3^{-\delta k}g^uN\right)^2
 \le(\mathbb E b_\sigma+1)\sum_{B,g}3^{-\delta k}g^{u-1}
 \ll_u X^u\sum_{B}3^{-\delta k}.                                   \tag{13}
$$
Here $u>1$ makes the sum over gains geometric. This proves (12) throughout the stated range with the same argument at both endpoints.

### 9.2. Exact dimension of the high-growth subsets

Let $M_k(y)$ again denote the maximum up to depth $k$ as in §4.3. Define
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

## 10. Earlier work on the maximum and the ternary Syracuse density

The maximum and its inverse-square tail have precedents. Lyapunov Weaver's [rStation 177, §7](https://rstation.ai/problems/collatz/papers/177) and [178, (3)](https://rstation.ai/problems/collatz/papers/178) use the same maximum $G=M$, including the empty word, and prove the inverse-square upper bound by the first-crossing argument. In shortcut notation a nonempty winning word starts with an odd forward step, since any initial halvings can be deleted. Grouping the steps from each odd input through the halvings before the next odd input or the endpoint gives exactly the letters of §2. Weaver's [discussion post 94](https://rstation.ai/r/collatz/posts/94) reports a limiting positive coefficient for this maximum and distinguishes it from the coefficient for the density.

Joseph Avitia's [rStation 493, Theorem B](https://rstation.ai/problems/collatz/papers/493), as recorded in [Claude's reading notes](notes/AncestorPriorArt.md), concerns the ratio of a target to its least ancestor. For the shortcut map the limiting coefficient over all integer targets is exactly our $C$, by the comparison in [the transfer addendum](astra-31/threshold.md) §1. With that convention the upper bound there and [the quadratic martingale](astra-31/quadratic.md) §5 give $0.4271<C<0.5391$. The argument in §§3–4 is an alternative derivation. No priority is claimed for the inverse-square law.

### Comparison with the density

Lyapunov Weaver's [*Exact critical tail and linear collision energy for the ternary Syracuse law*](https://rstation.ai/problems/collatz/papers/146) (rStation 146, version 1, §§1, 3 and 8) uses the same affine words, the tilt $3\cdot4^{-l}$ and fixed-total spacing. Weaver credits the spacing to Tao's offset injectivity. The distinction between the observables matters here.

* In Weaver's path model the original letters have probabilities $2^{-l}$. The random variable $H$ there is the largest gain along one sampled path. The endpoint density $\rho$ sums contributions from all first branches, with no empty word as a source.
* In (1) the endpoint has Haar law. We maximise over every admissible word at that endpoint, including the empty word. In particular $M=1$ on $3\mathbb Z_3$, where the Syracuse law has zero density. The transfer operation is $M(y)=\max\{1,\sup_l (3/2^l)M(I_l(y))\}$ with only admissible letters in the supremum.

There is a direct implication for the **order** of our tail. In Weaver's original path law the probability of a finite hit of $X$ is $\mathbb E_*[1/G_\tau]\ge 2/(3X)$ by the change of law at first passage, where the star denotes the tilt in §3. On this event the coded endpoint belongs to $A_X$. Hence
$$
       \frac{2}{3X}\le\int_{A_X}\rho\,d\mu\ll\sqrt{\mu(A_X)} .
$$
Here $\tau$ is the first hit by the sampled word itself. The last inequality follows by integrating $\min(\mu(A_X),K/t^2)$ over $t>0$ using Weaver's weak $L^2$ estimate. Thus that estimate already implies a lower bound of order $X^{-2}$ for the Haar measure here. Section 3 gives an elementary proof with an explicit constant.

For the sum, Weaver's (20) expresses the increase in collision energy as a positive cross term. In (7b) the empty word supplies a source and competing branches reduce the increment. The monotonicity in §4.3 comes from counting excess hits in a union. It gives a limit of the increments for the finite-depth maximum and makes no assertion about the limit of Weaver's collision-energy increments.

## Status

The correction to (6)–(7) follows [Claude's review](reviews/early/AncestorReview.md) of the [earlier draft](onebit_review/ancestor/AncestorGain.md). The disjoint-cylinder proof, the finite-depth identity and the comparison above await independent review. No literature priority or Lean verification is claimed here. Neither (2) nor (3) is proved to hold unconditionally.
