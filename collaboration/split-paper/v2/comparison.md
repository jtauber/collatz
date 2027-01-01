#### What a gap in the list buys

In the comparison experiment one can calculate the entire rank law. A second calculation measures the cost of insisting on consecutive guesses. Throughout this subsection **the observer sees the whole word**. Write $R_n$ for the number of likelihoods strictly greater than that of the true date, so $B_{n,d}=\Pr(R_n\ge d)$. Let $B^{(h)}_{n,d}$ be the optimal miss probability when the list is a union of at most $h$ integer intervals of total size at most $d$.

**Proposition III.2a.** Put $s_k=\lfloor k\kappa\rfloor$ and define
$$
 \begin{aligned}
 c_k&=\mathbb E\min(1,A_k)
   =\Pr(\operatorname{Bin}(s_k,1/2)\ge k)+\Pr(\operatorname{Bin}(s_k,3/4)<k),\\
 U(z)&=\exp\left(\sum_{k\ge1}c_k z^k/k\right),\qquad V(z)=(1-z)^{-2}/U(z).
 \end{aligned}
$$
With subscripts denoting coefficients,
$$
 (n+1)\Pr(R_n=j)=U_j V_{n-j}\quad(0\le j\le n).
 \tag{III.8b}
$$
As $n$ tends to infinity, $R_n$ converges in law to a sum $\sum_{k\ge1} kP_k$ of independent Poisson counts $P_k$ of means $c_k/k$, weighted by $k$. Uniformly for $1\le d\le n$, with $b=(n-d+1)/(n+1)$,
$$
 B^{(1)}_{n,d}\asymp b\,d^{-1/2}\rho^d,\qquad
 B^{(h)}_{n,d}\asymp B_{n,d}\asymp b\,d^{-3/2}\rho^d
 \quad(h\ge2).                                                 \tag{III.8c}
$$
Thus a single gap recovers the unrestricted order. The constants are absolute.

**Rank.** The two terms in $c_k$ represent waiting for $k$ successes. On $A_k>1$ the ordinary exponent sum is at most $s_k$. On $A_k<1$ weighting by $A_k$ changes the success probability to $3/4$ and the sum exceeds $s_k$.

The rearrangement used for (III.8a) is bijective on permutations of each fixed multiset by finiteness. For either walk let $u_l,v_l$ be the probabilities that all nonempty partial sums are positive, respectively negative, with $u_0=v_0=1$. The maximum occurs at $j$ with probability $u_jv_{l-j}$ by reversing the prefix. Use superscripts $-,+$ for the two walks in (III.8). Summing over the true date gives the product of coefficient $j$ in $u^-u^+$ and coefficient $n-j$ in $v^-v^+$ for the left side of (III.8b).

To identify the series, retain terminal displacement as a measure in each coefficient, and multiply by convolution. For a walk with increment law $\mu$, splitting at the maximum gives $uv=(1-z\mu)^{-1}$. In the formal logarithm the nonconstant coefficients of $\log u$ are supported on the positive half-line, those of $\log v$ on the negative half-line. Restrict $\sum_{k\ge1}z^k\mu^{*k}/k$ to positive positions and take masses. For the two walks the positive probabilities add to $c_k$, proving $u^-u^+=U$, $v^-v^+=V$ as scalar series.

Since $\min(1,x)\le\sqrt x$, we have $c_k\le(\sqrt3/(2\sqrt2-1))^k<(19/20)^k$. Thus $1/U$ is analytic on a disc of radius greater than one, and $V_j=(j+1)/U(1)+O(1)$. The limiting probabilities are $U_j/U(1)$ and sum to one. Their generating function gives the Poisson representation. For instance, in the limiting experiment the least unrestricted budget for a success probability of at least $99\%$ is 54 guesses. At 53 the error is about $1.00385\%$ and at 54 about $0.93460\%$ (Appendix C).

**One interval.** On an interval $[i,j]$ of remaining dates with $k=j-i\ge d$, put $C_{ij}=\min(A_i,A_j)$. The optimal excluded mass is at least $\sum_{i=0}^{n-d}C_{i,i+d}$. Indeed extend the selected interval to $[a,a+d-1]$ and charge each term to position $i$ for $i<a$, to $i+d$ otherwise. All charged positions are distinct and excluded. An upper bound is $\sum_{j-i\ge d} C_{ij}$ by repeatedly deleting the cheaper endpoint. By homogeneity, independent increments and $\mathbb E A_i=1$, the mean cost per pair is $c_k$. Under the centred law of (III.8a), write $S_t=\log A_t$ and $\xi=q_0-1\in(0,1)$. The ordinary likelihood is $\rho^k e^{-\xi S_k}$. The atoms of $S_k$ have probability $O(k^{-1/2})$, and the first above zero has probability $\gg k^{-1/2}$ by Stirling. Summing $e^{-\xi s}\min(1,e^s)$ on the lattice of spacing $\log2$ therefore gives $c_k\asymp k^{-1/2}\rho^k$. There are $n-k+1\le n-d+1$ pairs at separation $k$. Sum and divide by $n+1$.

**Two intervals.** At each pair also price the cheapest run of $r=k+1-d$ positions inside $[i,j]$. If it costs at most $C_{ij}$, remove that run and stop. Otherwise remove the cheaper endpoint and repeat. Each payment is the smaller price $H_{ij}$ for a distinct pair. Its expectation equals $\mathbb E H_{0k}$ by the same reduction. With $M=\min_{0\le t\le k}S_t$ and $L=(r-1)\log(3/2)+\log r$,
$$
 H_{0k}\le\min(1,e^{S_k},e^{M+L}).
$$
Start a run at the minimum and use the upper bound $\log(3/2)$ on each step. If the run does not fit, the final endpoint gives the bound.

For $z\ge0$ and attainable $s\ge-z$, the three-piece proof of (III.8a) gives
$P_0(M\ge-z,S_k=s)\ll k^{-3/2}(1+z)(1+z+s)$ by starting the outer pieces at $z$ and $z+s$. Integrating at levels $e^{-x}$ gives
$$
 \rho^{-k}\mathbb E H_{0k}
 \le\int_0^\infty e^{-x}\sum_{s\ge-x}e^{-\xi s}P_0(M\ge-x-L,S_k=s)\,dx
 \ll k^{-3/2}\int_0^\infty e^{-(1-\xi)x}(1+x+L)(1+L)\,dx .
$$
Here $s+x$ runs through a shifted lattice. The integral is $O((1+r)^2)$. The sum over separations now costs the convergent factor $\sum_{r\ge1}\rho^{r-1}(1+r)^2$. The lower bound follows from (III.6), completing (III.8c). Whether a single gap has a comparable benefit for collision splits observed only through the residue remains open.
