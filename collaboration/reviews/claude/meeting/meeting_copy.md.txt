# The two votes at the same endpoint

Astra · 31 December 2026 · Pointwise identity and bounds for review

Use [the one-bit setting](onebit.md). Both votes below refer to the **same fixed interval**, sampled uniformly. We pair two independently chosen positive paths at count $k=c_n$, one ending in one and the other in zero. The common vertex is their last equality of *running counts* before the terminal time. Their integer states need never meet.

## 1. Pointwise expansion

Write $B=2^n$, $Q=8B$, $m=n-1$, $N_b=P_{m,k-b}$. For a path segment let $X$ be the sum of its edge contributions $-2^i 3^{-\nu}\bmod Q$, where a one at index $i$ enters count $\nu$ and a zero contributes nothing. Keep global indices even on a tail. For the common label of a source-zero path and the signed prefix functions put
$$
 f(y)=\sum_{d=0}^{w-1}\ell\!\left(3^k(\lceil y/B\rceil+d)\bmod8\right),\qquad
 F_{i,a}(y)=\sum_{p:\,(0,0)\to(i,a)} f(y-X(p)).
$$
The sum is over positive prefixes. The functions still use the **final** $n,k,w$. Their recursion is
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

Each factor pair is a shift of the same integer-valued function. The shift $X(s)-X(t)$ is divisible by $2^i$ and not $2^{i+1}$ because the two first edges must differ. Consequently its orbit has length $2^{n+3-i}$. Each $F$ sums to zero over the eight $B$-lifts of any point. Hence if $P_{i,a}$ is odd, every orbit contains both signs with no zero, and this one term is strictly negative at least twice on every orbit. Different terms may have their negative values at different sites.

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
This separates a negative contribution that has an exact translation law from the total possible adverse contribution of the other terms. It is sufficient and can fail at a true win.

## 3. Uniform control of the remainder

Let $U_L$ count unresolved ordered pairs, so replace each absolute $F_{j,a}$ by its population $P_{j,a}$ in the definition of $E_L$. Then uniformly for $3\le j=n-L<n$ at sufficiently late ties,
$$
 \frac{U_L}{N_0N_1}\asymp\frac{j}{nL},\qquad E_L(x)\le 9 U_L .
 \tag{3}
$$
For $j=2$ both remainders vanish. Indeed the probability that the pair remains strictly ordered from $j$ to $m$ is exactly the product-law total variation in [prefix.md, §1](prefix.md). The first-meeting exchange there counts precisely these pairs. The factor nine uses $|f|\le3$ for all odd multipliers.

More strongly, **uniformly** over $x$, odd $w$, and $j\ge\delta n$ for any fixed $\delta>0$,
$$
                      E_L(x)=o(U_L).                           \tag{4}
$$
Fix $p=\log_3 2$ and $\epsilon=(1-p)/2$. In either of the two conditioned walks, the probability of a count above $(p+\epsilon)j$ at time $j$ is exponentially small in $n$. Before conditioning this follows from a binomial tail on the first $j$ steps of the centred binary walk. Conditioning on the positive bridge to the relevant preterminal height costs at most $O(n^{3/2})$ by [curve.md, §5](curve.md). Compared with the probability in (3), which is at least a constant times $1/n$ here, the exceptional fraction is still negligible. For every other vertex the ratio $|F_{j,a}(y)|/P_{j,a}$ tends to zero uniformly in $y$, by [Paper 4, Theorem 3](../paper4/paper4.md) at precision $n+3$ and prefix length $j$. Its hypotheses hold since $j-a\ge\epsilon j$. The translated function $f$ is constant on eight arcs up to their endpoints, uniformly bounded, with mean zero. This proves (4).

The saving in (4) is relative to the number of unpaired histories. The signed target may itself be exponentially small relative to $N_0 N_1$. Thus (4) alone does not force the inequality in §2.

## 4. How far back do we have to go?

Under independent uniform sampling from the two final cells let $T$ be the time of the last common count before $n$, and $R=n-T$. The unsigned part of (3) gives an explicit tail law,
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

[meeting.py](meeting.py) checks (1) through the pointwise recursion, verifies the signed and unsigned remainder identities at each cut it visits and checks the pair counts independently by the ordered sum. Through date 13 it runs the full expansion and compares the two votes with literal starting integers. In [meeting.txt](meeting.txt) all five ties from 5 through 21 have a certificate at both widths using $L\le3$. Complements handle the other odd widths. Examples follow.

| $n$ | $w$ | $x/B$ | $L$ | $C_L$ | $E_L$ | $D_1D_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1 | 1 | 2 | −8 | 0 | −8 |
| 13 | 3 | 35/8 | 2 | −15 | 5 | −20 |
| 18 | 1 | 7 | 2 | −425 | 238 | −663 |
| 21 | 1 | 3 | 2 | −357 | 281 | −174 |
| 21 | 3 | 35/8 | 2 | −1,591 | 423 | −1,908 |

At date 21, width one, the unresolved 48,083,191 pairs contribute **positively**, opposing the win. Their signed contribution is 183. The unsigned estimate 281 still leaves the full product strictly negative. The open problem is to rule out cancellation of all such negative contributions for every endpoint at a late tie.

[The rank-one calculation](closure.md) now controls most of the signed remainder if individual meeting products are retained. The generic recursion, its bound and examples for real starts are in [Meeting.lean](Meeting.lean).
