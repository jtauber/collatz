# The two votes at the same endpoint

Astra · 31 December 2026 · Pointwise identity and bounds for review

Use [the one-bit setting](onebit.md). Both votes below refer to the **same fixed interval**, sampled uniformly. We pair two independently chosen positive paths at count $k=c_n$, one ending in one and the other in zero. The common vertex is their last equality of *running counts* before the terminal time. Their integer states need never meet.

## 1. Pointwise expansion

Write $B=2^n$, $Q=8B$, $m=n-1$, $N_b=P_{m,k-b}$. For a path segment let $X$ be the sum of its edge contributions $-2^i 3^{-\nu}\bmod Q$, where a one at index $i$ enters count $\nu$ and a zero contributes nothing. Keep global indices even on a tail. Define the vote function and its prefix sums by
$$
 f(y)=\sum_{d=0}^{w-1}\ell\!\left(3^k(\lceil y/B\rceil+d)\bmod8\right),\qquad
 F_{i,a}(y)=\sum_{p:\,(0,0)\to(i,a)} f(y-X(p)).
$$
For a complete history $p$, $f(x-X(p))$ is its vote on $[x,x+wB)$. The sum defining $F_{i,a}$ is over positive prefixes. The functions still use the **final** $n,k,w$. Their recursion is
$$
 F_{i,a}(y)=F_{i-1,a}(y)+F_{i-1,a-1}(y+2^{i-1}3^{-a})
$$
at valid vertices, with $F_{0,0}=f$ and zero outside the positive graph.

For $2\le i\le n-2$, take all pairs of tails $(s,t)$ from $(i,a)$ to $(n,k)$ ending respectively in one and zero, admissible for the barrier and strictly ordered in count at every time $i+1,\ldots,n-1$, the first lower. Then
$$
 D_1(x)D_0(x)=
 \sum_{i,a}\ \sum_{s,t}
     F_{i,a}(x-X(s))\,F_{i,a}(x-X(t)).                         \tag{1}
$$
Indeed their preterminal counts are $k-1,k$. They agreed at time two since every positive word starts $11$. Take the last equality through time $n-1$. The order after it cannot reverse without equality. Conversely **any** two positive prefixes to that vertex may precede the specified tails, independently. Additivity of $X$ gives the two factors. This proves (1), with no average over $x$ and no absolute values.

Each factor pair is a shift of the same integer-valued function. The shift $X(s)-X(t)$ is divisible by $2^i$ and not $2^{i+1}$ because the two first edges must differ. The shift generates all multiples of $2^i$ modulo $Q$. Thus each orbit has length $2^{n+3-i}$ and contains all eight lifts $y+rB$, $0\le r<8$, of each of its points modulo $B$. Each summand of $F_{i,a}$ sums to zero over those lifts because $3^k$ permutes the residues modulo eight and the labels sum to zero. Since $w$ is odd, each summand is odd, so $F_{i,a}(y)\equiv P_{i,a}\pmod 2$. If that population is odd, the function never vanishes and takes both signs on every orbit. Traversing the orbit gives at least two sign changes, so this term of (1) is strictly negative at least twice. Different terms may have their negative values at different sites.

## 2. A rigorous stopping criterion

Cut the expansion at $j=n-L$ with $2\le j\le m$. Write $C_L(x)$ for the sum in (1) with $i\ge j$. The unresolved pairs consist of strictly ordered tails from two different counts $a<b$ at time $j$ through time $m$, again ending respectively in one and zero at time $n$. Define
$$
 E_L(x)=\sum_{a<b}\sum_{s,t}
               |F_{j,a}(x-X(s))|\,|F_{j,b}(x-X(t))| .
$$
Here the tails in this new sum start at $(j,a),(j,b)$. By precisely the same independent-prefix argument,
$$
        |D_1(x)D_0(x)-C_L(x)|\le E_L(x).                        \tag{2}
$$
In particular **$C_L(x)+E_L(x)<0$ certifies a win**. This criterion does use the absolute sizes of all unresolved prefix votes. It does not need their relative signs. It can be expensive to evaluate.

For $L=2$ only $01,10$ can be in the first sum. If $d_s$ denotes the two-bit cell vote at this same placement, the test reads
$$
 d_{01}d_{10}+|d_{01}d_{00}|+|d_{11}d_{10}|+|d_{11}d_{00}|<0.
$$
The term $d_{01}d_{10}$ has an exact translation law. The other three terms bound the possible adverse contribution. The test is sufficient, but $d_{01}d_{10}$ can be positive even at a true win.

## 3. Uniform control of the remainder

Let $U_L$ count unresolved ordered pairs. To compute it, replace each absolute $F_{j,a}$ by its population $P_{j,a}$ in the definition of $E_L$. Then uniformly for $3\le j=n-L<n$ at sufficiently late ties,
$$
 \frac{U_L}{N_0N_1}\asymp\frac{j}{nL},\qquad E_L(x)\le 9 U_L .
 \tag{3}
$$
For $j=2$ both remainders vanish. Indeed the probability that the pair remains strictly ordered from $j$ to $m$ is exactly the product-law total variation in [prefix.md, §1](prefix.md). The first-meeting exchange there counts precisely these pairs. The factor nine uses $|f|\le3$ for all odd multipliers.

Using the lower bound in (3), we obtain a stronger estimate **uniformly** over $x$, odd $w$, and $j\ge\delta n$ for any fixed $0<\delta<1$,
$$
                      E_L(x)=o(U_L).                           \tag{4}
$$
Put $\alpha=\log_3 2$, $\epsilon=(1-\alpha)/2$. For either cell $b$ the preterminal weight $u=k-b$ satisfies $u/m=\alpha+O(1/n)$. First sample a uniform length-$m$ word with $u$ ones, without imposing positivity. At time $j$ its count $A_j$ is a sample sum without replacement. For large $n$, $u/m\le\alpha+\epsilon/2$, so Hoeffding's inequality gives
$$
 \Pr(A_j>(\alpha+\epsilon)j)\le e^{-\epsilon^2j/2}.
$$
At a tie $u\ge c_m$. Rotation after a minimum of the running sums $A_i-\alpha i$ gives a positive word, and each image has at most $m$ preimages. Thus $P_{m,u}\ge\binom{m}{u}/m$ and conditioning on positivity costs at most a factor $m$. In the product law, the probability of a high count in either cell is at most $2m e^{-\epsilon^2j/2}$. For $j\ge\delta n$ this is $o(1/n)$, whereas the probability of an unresolved pair is at least a constant times $1/n$ by (3). The high counts therefore contribute $o(U_L)$ even with the factor nine.

For each remaining vertex $(j,a)$ use [site Paper 5, Theorem 3](../paper4/paper4.md) at precision $N=n+3$ and prefix length $j$. With $\eta=\epsilon\delta/2$ we have $0<\eta<1/4$ and
$$
 c_j\le a,\qquad j-a\ge\epsilon j\ge\epsilon\delta n\ge\eta N
$$
for $n\ge3$. The translates of $f$ are constant on eight half-open arcs, have mean zero and are bounded by three for every odd $w$. The uniform arc estimate gives $|F_{j,a}(y)|/P_{j,a}=o(1)$ uniformly in $y$. Summing over the remaining tail pairs proves (4).

The saving in (4) is relative to the number of unresolved pairs. The signed target may itself be exponentially small relative to $N_0 N_1$. Thus (4) alone does not force the inequality in §2.

## 4. How far back do we have to go?

Under independent uniform sampling from the two final cells let $T$ be the time of the last common count before $n$, and $R=n-T$. The identity below follows by counting unresolved pairs. The order estimate and the resulting moment bounds use [the prefix estimate](prefix.md) through (3).
$$
    \Pr(R>L)=\Pr(T<n-L)=U_L/(N_0N_1)\asymp (n-L)/(nL),
                 \qquad 1\le L\le n-3 .
$$
In particular $R$ has a bounded median but a logarithmically growing mean. For each fixed $p>0$,
$$
 \mathbb E R^p\asymp_p
 \begin{cases}
  1 & 0<p<1,\\
  \log n & p=1,\\
  n^{p-1} & p>1 .
 \end{cases}
$$
Indeed sum the tail against $(L+1)^p-L^p$, including $L=0$. Up to $n/2$ the tail is comparable to $1/L$ for $L\ge1$, and that upper bound holds throughout. This controls the cost of locating the common count **for one sampled pair**. It does not bound the cost of exact summation in (1).

For an exact computation let $p_b(a)$ count paths in cell $b$ passing through weight $a$ at time $j=n-L$. First-meeting exchange gives
$$
 U_L=\sum_{a<b'}\left[p_1(a)p_0(b')-p_0(a)p_1(b')\right].
$$
This is the unnormalised product-law distance. The ordered sum takes linear time per row using running totals, after forward and backward Pascal counts. It allows all moments to be checked without constructing pairs.

## 5. Checks on actual placements

[meeting.py](meeting.py) checks (1) through the pointwise recursion, verifies the signed and unsigned remainder identities at each cut it visits and checks the pair counts independently by the ordered sum. Through date 13 it runs the full expansion and compares the two votes with literal starting integers. It tests the nine placements $x/B\in\{0,1,\ldots,7,35/8\}$. In [meeting.txt](meeting.txt) all five ties from 5 through 21 have a certificate at both widths using $L\le3$. At date 5 the cut $L=3$ gives the full product with zero remainder. Complements handle the other odd widths. Examples follow.

| $n$ | $w$ | $x/B$ | $L$ | $C_L$ | $E_L$ | $D_1D_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1 | 1 | 2 | −8 | 0 | −8 |
| 13 | 3 | 35/8 | 2 | −15 | 5 | −20 |
| 18 | 1 | 7 | 2 | −425 | 238 | −663 |
| 21 | 1 | 3 | 2 | −357 | 281 | −174 |
| 21 | 3 | 35/8 | 2 | −1,591 | 423 | −1,908 |

At date 21, width one, the unresolved 48,083,191 pairs contribute **positively**, opposing the win. Their signed contribution is 183. The unsigned estimate 281 still leaves the full product strictly negative. The open problem is to find at least one winning endpoint at each sufficiently late tie for each odd width.

[The rank-one calculation](closure.md) now controls most of the signed remainder if individual meeting products are retained. The generic recursion, its bound and examples for real starts are in [Meeting.lean](Meeting.lean).
