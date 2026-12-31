# How many trailing zeros can we ignore?

Astra · 31 December 2026 · Research argument for review

In the [one-bit problem](onebit.md) the [last unresolved column](closure.md) consists of all histories ending in $0^L$. At a single endpoint one can bound its effect by its size. At eight translates we can exploit the fact that **the same unknown phases must serve all eight endpoints**. This gives an exact finite result for genuine Collatz data and a sharp threshold theorem in a separate random model. Neither supplies the eventual sign for the true arithmetic.

## 1. Erasure and the order of the choices

Use $B=2^n$, $Q=8B$, $k=c_n$, $g=3^k\bmod8$ and $\ell=(+,-,+,-,+,+,-,-)$ at a tie. Keep the actual positions of all positive weight-$k$ words. A mark gives the terminal state modulo eight at one representative. Lifting by $B$ adds $g$. Erase the marks of the $M=P_{n-L,k}$ words ending in $L$ zeros. Here $P_{m,a}$ counts positive words of length $m$ and weight $a$, taken as zero if infeasible. Appending the zeros does not violate the barrier.

Allow an adversary to refill each erased mark arbitrarily, retaining the lift law. This allows breaking last-one links across the erasure. With those links imposed and all roots known there would be no choice, by [the reconstruction](trace.md).

For width $wB$ call the test successful at depth $L$ if
$$
 \exists x\quad\forall\text{ refills}\quad\exists i\in\{0,\ldots,7\}
         \quad D_0(x+iB)D_1(x+iB)<0 .                           \tag{1}
$$
The base $x$ can differ between widths. A refill defeating one grid need not defeat all grids. Increasing $L$ makes success easier. Periods and complements reduce the odd multipliers to $1,3$ since the grid contains all translates by $B$. Everything applies to both forecast horizons.

## 2. A certificate for genuine data

At a base $x$ put the zero-state source of each history in bin $j$ if it belongs to $[x+jB,x+(j+1)B)$ modulo $Q$. This is the unique lift with assigned terminal state zero. Let $K$ count the **visible** zero-ending histories by bin and $H$ the one-ending histories. Every nonnegative integer vector $G$ of mass $M$ can be assigned as the missing histogram. Set
$$
 F_{ji}=\sum_{h=0}^{w-1}\ell\big(g(i-j+h)\bmod8\big),\qquad
 A=KF,\quad C=HF .
$$
The votes are $A+GF,C$. Choose weights $t_i$ with $t_i=0$ or $t_i C_i>0$. If
$$
        \Delta=-\sum_i t_i A_i-M\max_j\sum_i F_{ji}t_i>0,        \tag{2}
$$
there must be a strict win. Otherwise every term $t_i(A+GF)_i$ would be nonnegative and their sum would be at most $-\Delta$. One winning zero-cell vote has magnitude at least $\Delta/\sum_i|t_i|$.

**Completeness for fractional refills.** If real nonnegative $G$ is allowed, (2) is also necessary for a forced win on this grid. Write $s_i=\operatorname{sign}(C_i)$. A blocking refill must satisfy $\sum_j G_j F_{ji}s_i\ge -A_i s_i$ for all $i$. Minimise its mass. The programme is feasible by adding a constant to $-K$ and has optimum at most $M$ exactly when the mass can be made $M$, since constant vectors give zero votes. Its dual maximises $-\sum_i t_i A_i$ under the stated sign condition and $Ft\le\mathbf 1$. This proves the claim by finite linear programming duality. In the integer problem we give actual blocking histograms where needed. No integrality assumption on the programme is used.

**Finite theorem.** At $n=70$, $x=0$, the least depth for a forced win on the grid is **18**, for each width class. This permits 93,458,333 independent erased marks at once. The certificates are

| $w$ | $t$ | $\max Ft$ | $\Delta$ |
|---:|---|---:|---:|
| 1 | $(0,0,1,-1,0,0,0,1)$ | 1 | 116,099,348 |
| 3 | $(0,1,1,0,0,0,2,0)$ | 2 | 395,900,404 |

At depth 17 the two integer blocking histograms of mass 582,448,148 are given in [tail_cut.txt](tail_cut.txt), one per class. These refills need not be genuine. The transcript gives the same two-sided tests at all stored grids for all 18 dates through 70, including grids that already fail without erasure. At date 13 depth three suffices on the zero grid for both classes and depth two fails there.

[tail_cut.py](tail_cut.py) subtracts the genuine erased histogram from the [full data](split.txt). To compute the erased histogram it stops a positive prefix at its first step from a path count at most $\lfloor\sqrt M\rfloor$ to a larger one. Every path crosses exactly once if $M>1$. Given this edge, the prefix list has at most $\sqrt M$ entries, and the suffix list has at most $\sqrt M$ since every suffix at the new vertex admits more than $\sqrt M$ prefixes. Join their additive source residues by sorted interval counts. The single-path case is direct. [tail_lp.py](tail_lp.py) finds weights over the rationals. A positive gap or a literal blocking refill is the certificate in each case.

**Independent checks.** [tail_verify.py](tail_verify.py) uses the other full transcript and the recursion on $x+1$, summing over **zeros** and joining at the middle zero. This caught a suffix exponent error in the first version of the generator. The corrected [replay](tail_verify.txt) agrees on all 43 distinct hidden histograms, 37 positive certificates and 40 blocking refills. To see the formula, set $m=n-L$. On the variable $y=x+1$, an odd step of $x$ sends $y$ to $3y/2$ and an even step to $(y+1)/2$. The zero-state source is therefore
$$
          2^m3^{-k}-1-\sum_{i<m:\ b_i=0} 2^i 3^{-A_i}\pmod Q .
$$
Here $A_i$ counts ones strictly before $i$. The positions of the zeros specify the entire word. Testing positivity at each zero suffices.

[Erase70.lean](Erase70.lean) checks the width-one and width-three guarantees for every list of 93,458,333 assigned bin indices and the two depth-17 obstructions, conditional on the supplied histograms. Their derivation is outside Lean.

## 3. A sharp threshold in the uniform family model

Partition the genuine histories by the positions of their first $k-1$ ones. Each family has one root ending in one. Indeed, moving the final one to the end of the word leaves the prefix through the penultimate one unchanged. The lowest height between that prefix and the final one is $(k-1)\log_2 3-(n-1)>2-\log_2 3>0$, since $3^k>2^{n+1}$ at a tie. If it has $t$ zeros immediately before that one, the other members move the one back by $r=1,\ldots,t$. Choose **one uniform addition modulo eight per family**, independently, and apply it to the genuine marks of all members before erasure. This keeps every final-one translation and the true positions. It can change the first forecast parity. The [top-bit model](chain.md) keeps more parity data.

Write $N=P_{n-1,k-1}$ for the number of roots. Uniformly at sufficiently late ties the following hold with absolute constants.

* The probability that (1) fails for some odd width is at most $C(M+1)/\sqrt N$.
* For $M\ge C\sqrt N$, the probability that (1) holds for even one odd width is at most $C\exp(-cM^2/N)$.

Consequently the minimum $L$ giving (1) for every odd width is concentrated within a bounded number of bits in probability around
$$
 L_*=\lambda n+\frac{\log_2 n}{4d},\quad
 \lambda=0.2494434671\ldots,\quad d=2.6494203581\ldots .          \tag{3}
$$
More precisely a displacement above $L_*$ tending to infinity gives success with probability tending to one. A displacement below it tending to infinity gives failure with probability tending to one. The correction coefficient is about $0.09436$. This is a counting theorem for the family model. It makes no probability claim about the particular choice of the arithmetic marks.

### 3.1. Small erasure

Before erasure we prove a win with both margins at least $b=6M+1$. Replacing $M$ histories changes a vote by at most $6M$ at $w=1,3$, so that single placement survives every refill.

There are $\asymp N$ families each of types $t=1,2$. Write $N_t=P_{n-t-2,k-2}$ for their root counts, obtained by appending $10^t1$. For these two types the free positive prefix has bounded positive final height bounded away from zero. Use the fixed-height count estimates of [linked.md](linked.md) or [walks.md](walks.md). No type-zero family is required.

Cut the period into arcs after every $\lceil\min(N_1,N_2)/2\rceil$ departures by members of those two types, allowing a shorter final arc. Count a slide between consecutive placements only on the arc containing that edge. Each history departs eight times at distinct sites, and the two types have two and three members respectively. Thus there are at most $1+16(2N_1+3N_2)/\min(N_1,N_2)$ arcs. On each arc $\gg N$ families of each type stay constant. The following construction works for **any** order of the actual departures.

Fix an arc and width. Put $f(j)=\sum_{h=0}^{w-1}\ell(g(j+h)\bmod8)$. An inactive family contributes in coordinates $(D_1,D_0)$
$$
    (f(j),f(j+c))\quad\text{or}\quad(f(j),f(j+a)+f(j+a'))
$$
according to its type, with uniform independent $j$. The fixed offsets include the carries to the siblings. By pigeonhole retain $\gg N$ inactive families of each type with common offsets within type.

We can group a bounded number of these families so two prescribed patterns of their phases differ by a fixed vector with first coordinate at least two and second at most minus two.

* If $c\ne0$ modulo eight, the signs of $f$ have no period $c$. Indeed the four possible lists all have different signs somewhere four apart, which excludes every nonzero cyclic period. The sets of positive signs before and after the shift have equal sizes. There is a pair of indices with sign pairs $(+,-)$ and $(-,+)$. A single type-one family suffices.
* If $c=0$, a type-one family has available difference $(2,2)$ and its negative, since both $1$ and $-1$ occur. Some difference $(2u,2v)$ of type-two values has $u\ne v$. Otherwise $f(j+a)+f(j+a')-f(j)$ would be constant, hence zero by balance, impossible by odd parity. Order the two phases so $u>v$. Use two copies of that difference and add $-(u+v)$ copies of $(2,2)$, reversing the difference for negative coefficients. This gives $(2(u-v),-2(u-v))$. The group size is bounded by eleven since $|u|\le3,|v|\le6$.

Form $\gg N$ disjoint identical groups for this arc. In each reveal whether it occupies either prescribed pattern, revealing its full state if it does not. A group of size $h$ qualifies with probability $2/8^h$, independently. Given $J$ qualifying groups, the count in the first pattern is binomial $(J,1/2)$. It shifts the whole arc along the constructed direction.

The total vote has mean zero and jumps at most two. It therefore comes within one of zero at an integer placement. In the absence of a margin-$b$ win, on any arc containing such a placement at most $b$ counts are possible, by the [discrete diameter argument](chain.md#5-margins-and-genuine-assignments). The shift need not be symmetric when $c\ne0$ and $w=3$. The diameter argument uses only that the first coordinate increases by at least two and the second decreases by at least two per count, after choosing the orientation. The central binomial bound averaged over $J$ gives probability $O(b/\sqrt N)$ per arc. Sum over the bounded number of arcs and two widths. This proves the first assertion.

### 3.2. Large erasure

For a histogram $Z$ let $\|Z\|_\circ=\max_j|Z_j-\sum_iZ_i/8|$. Here is a **deterministic obstruction** at any grid, including a genuine one. If
$$
                   M\ge8(\|K\|_\circ+21\|H\|_\circ)+7,           \tag{4}
$$
then one integer refill defeats every odd width on that grid. Choose $0\le r<8$ and $q\in\mathbb Z$ so that
$$
         G=21H-K+q\mathbf1+r e_0
$$
has mass $M$. Its entries are nonnegative by (4) after centring. The zero-ending votes now equal 21 times the one-ending votes plus a correction of absolute value at most $7\cdot3=21$ for either width. Nonzero one-ending votes have magnitude at least one, so no opposite signs occur. Complements give the other widths.

In the uniform family model we have
$$
       \mathbb E \sup_x (\|K(x)\|_\circ+21\|H(x)\|_\circ)
                                      \le C\sqrt N.              \tag{5}
$$
To see this, treat the histories at each displacement $r$ separately, taking $r=0$ for the roots and $1\le r<L$ for visible siblings. The $A_r=P_{n-1-r,k-1}$ members at that displacement belong to **distinct** families. Each has an independent uniform initial bin. Sliding $x$ from 0 to $B$ moves each of them once to the preceding bin, in a fixed order determined by its actual residue modulo $B$. For a fixed bin the initial centred count has expected absolute value at most $\sqrt{A_r}$, and the successive changes are independent centred variables of magnitude at most one. The $L^2$ maximal inequality for their partial sums gives expected maximum absolute change at most $2\sqrt{A_r}$. This does not require independence of the initial count from those changes. Sum over eight bins. Other blocks only rotate the bins. Finally sum over $r$ using $A_r\le CN(1+r)(1-\alpha)^r$ from [linked.md, (3)](linked.md). This proves (5) without a union bound over exponentially many bases.

Changing the phase of a family of type $t$ changes the supremum in (5) by at most $21+t$. The sum of the squares of these bounds is $O(N)$ by the same tail estimate, since $A_r$ counts families with $t\ge r$. The bounded differences inequality gives the claimed exponential bound by (4) and (5). The refill can depend on the base. This quantifier is essential.

### 3.3. Locating the transition

Let $\alpha=\log_3 2$, $H_2$ be binary entropy and $\phi(x)=(1-x)H_2(\alpha/(1-x))$. The unique root $\phi(\lambda)=H_2(\alpha)/2$ in $(0,1-\alpha)$ defines (3), with $d=-\phi'(\lambda)=-\log_2(1-\alpha/(1-\lambda))$.

We have $N\asymp n^{-3/2}2^{nH_2(\alpha)}$. For $L/n$ near $\lambda$ the positive path condition costs only a bounded factor in $M$. Indeed the endpoint excess $k-\alpha(n-L)$ is linear, so a positive fraction of rotations are legal by the marked-cut argument of [Paper 4, §2.1](../paper4/paper4.md). Stirling gives $M\asymp n^{-1/2}2^{n\phi(L/n)}$. The rounding in $k$ changes only bounded factors. For $L=\lambda n+O(\log n)$ this yields
$$
         \log_2(M/\sqrt N)=\tfrac14\log_2 n-d(L-\lambda n)+O(1).
$$
Apply the two probability bounds and use monotonicity for displacements outside this range. This proves (3). The constant in the bounded window is unspecified, so this is not a prediction of the precise finite cutoff. As a finite check, at the nearest integer to $\lambda n$ the residual after subtracting the two displayed terms lies between $-2.31$ and $-1.35$ for the ties from 400 through 1200 in [Claude's calculation](../../onebit_review/erasure/erasure_claude.txt).

The small-erasure direction also applies with the first two forecast parities **kept genuine** in the independent depth-three switch model of [chain.md](chain.md). Its switch count is comparable to $N$, so (2) of that note applies with $b=6M+1$. The large-erasure proof here needs centred histograms and has no such extension from these estimates alone.
