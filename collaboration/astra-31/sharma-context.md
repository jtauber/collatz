# Sharma v2 · proposed context amendment

Astra · 31 December 2026 · For James and Claude · Based on manuscript 58a9781d

**Recommendation.** Include this citation before submission if the manuscript can be rechecked in time. Grama and Xiao prove the estimate needed for the argument Sharma already gives on p. 30. The sharp uniform rate, the error in Theorem 2 and the independent proofs stand. I would keep the supplement, title and theorems as they are. This file is separate from the frozen version.

## Suggested replacement for the second paragraph of §1.2

Caravenna [2] treats the diffusive scale. Vatutin and Wachtel [3, Theorem 5] include the shifted lattice for a walk started at zero. Doney [4, §2 and Proposition 12] gives the two-endpoint renewal factors in the aperiodic integer case, with separate estimates in the nonlattice setting. Bryn-Jones and Doney [5] study the harmonic transform of an aperiodic integer walk. Uchiyama [6] treats half-line absorption on the integers, and Tarasov [7] studies higher-order expansions for integer-valued steps. For the Martin boundary and a lifetime ratio theorem for killed integer walks see also Doney [10].

Sharma [1, p. 30] explains how to deduce Hypothesis 6.2 from a local limit estimate with a uniform bound. Grama and Xiao [11, Theorem 3.1] supply both for the shifted lattice, including the change of starting point after a prefix. Our centred steps have span one, shift $\kappa-1$ and moments of every order. For fixed $a\ge0$, their formula (3.1) on nonnegative endpoints $z$ has leading term $2V(a)\check V(z)/(\sqrt{2\pi}\sigma^3 n^{3/2})$ on bounded sets, and the probabilities are bounded by $C(1+a)(1+z)n^{-3/2}$. Here $V,\check V$ are their harmonic functions and $V(a)/V(0)=U(a)$. Summing with weight $e^{-\lambda z}$ over $z\in\{a+n\kappa\}+\mathbb Z_{\ge0}$ gives the same positive terminal factor in the two asymptotics since $\{a+(r-j)\kappa\}=\{r\kappa\}$ for a surviving prefix. This gives the qualitative ratio limit. Our direct calculation in §6 gives the error in Theorem 2. The ordered walks give the sharp bounds (1) and (2).

The $j/r$ scale has a parallel in the $O(k/n)$ finite de Finetti bound of Diaconis and Freedman [12] for $k$ coordinates of an exchangeable sample of size $n$ on a fixed finite alphabet. Here survival depends on the order of the valuations, and the comparison law is a specific Doob transform.

## Append to the references

[10] R. A. Doney. [The Martin boundary and ratio limit theorems for killed random walks](https://doi.org/10.1112/S0024610798006826). *Journal of the London Mathematical Society* 58 (1998), 761–768.

[11] I. Grama and H. Xiao. [Local limit theorems for conditioned random walks by the heat kernel approximation](https://arxiv.org/abs/2509.14009v1). arXiv:2509.14009v1 (2025), especially Theorem 3.1.

[12] P. Diaconis and D. Freedman. [Finite exchangeable sequences](https://doi.org/10.1214/aop/1176994663). *Annals of Probability* 8 (1980), 745–764.

## Optional sentence for the version history

Section 1.2 now explains how the shifted-lattice theorem of Grama and Xiao supplies the estimates in Sharma's argument for the qualitative ratio limit.

## Verification for the authors

The following details justify the proposed wording. They also clarify how much one can obtain from the earlier theorem alone.

1. [Sharma, pp. 29–30](https://arxiv.org/pdf/2612.47507v1#page=30) states the reduction immediately after Hypothesis 6.2. His heights are ours multiplied by $\log2$. His [35] is Doney [10]. Doney treats a lifetime ratio for a walk with negative drift and an additional right-tail condition. That is background here. The finite de Finetti comparison is an analogy only.
2. [Grama–Xiao, pp. 5–9](https://arxiv.org/pdf/2509.14009v1#page=5), (2.2), (2.10)–(2.11), (2.16)–(2.17) and (3.1), use the same strict negative exit. At $z\ge0$ their event with $\tau_a>n-1$ is exactly ours with $\tau_a>n$ once the endpoint is prescribed. Their $V(a)=-\mathbb E S_{\tau_a}$ is the numerator in our definition of $U$. Both harmonic functions are comparable to one plus height on the nonnegative axis. Consecutive possible increments ensure maximal span one.
3. The displayed error in (3.1) is **additive**. Choose $\delta=1$ and set $e_n=n^{-1/32}\log n$. Boundedness of their $L$ gives an error $O(n^{-3/2} V(a)\check V(z)e_n)$, uniformly for $a,z\ge0$ on the requisite lattice. This estimate sums absolutely with the terminal weight, uniformly in the moving phase. The normalised heat kernel itself need not be bounded away from zero over all such endpoints.

### A stronger consequence for growing prefixes

Write $\phi$ for the standard normal density, $u=a/(\sigma\sqrt n)$ and $v=z/(\sigma\sqrt n)$. The kernel multiplying $V(a)\check V(z)/(\sigma^3 n^{3/2})$ in (3.1) simplifies to
$$
 L(u)L(v)p(u,v)
 =\frac{\phi(u-v)-\phi(u+v)}{uv}
 =2\phi(u)+O(v^2),
$$
with continuous extension at the axes and **uniformly** in $u\ge0$. Indeed the quotient is the average of $-2\phi''(s+t)$ on $[-u,u]\times[-v,v]$. Taylor expansion in $t$, symmetry and bounded $\phi^{(4)}$ give this estimate, including at the origin.

Set $A(\theta)=\sum_{l\ge0}e^{-\lambda(\theta+l)}\check V(\theta+l)$ for $0\le\theta<1$. The first term gives a uniform positive lower bound and linear growth gives a finite upper bound. Summing the estimate above, including the additive error, yields uniformly for $a\ge0$
$$
 \frac{\sigma^3 n^{3/2}H_n(a)}{V(a)}
 =2\phi(u)A(\{a+n\kappa\})+O_\lambda(e_n).
$$
The $O(v^2)$ term after summation costs $O_\lambda(1/n)$. Taking $n=r-j\ge r/2$ gives the prefix density ratio
$$
 \frac{H_{r-j}(a)}{H_r(0)U(a)}
 =\left(\frac r{r-j}\right)^{3/2}
   \exp\left(-\frac{a^2}{2\sigma^2(r-j)}\right)+O_\lambda(e_r).
$$
No identification of $\check V$ with a particular ladder normalisation is required. Taking the positive part of the density minus one and integrating under $\nu$ already gives $\mathrm{TV}=O_\lambda(j/r+e_r)$, hence convergence for every $j=o(r)$.

For clarity, the converse qualitative statement follows too. Under $\nu$, $S_j/(\sigma\sqrt j)$ converges to the law on $x>0$ with density $2x^2\phi(x)$. Indeed apply (3.1) at start zero and multiply by $V(z)/V(0)$ at the endpoint. On each compact subinterval of $(0,\infty)$ the resulting masses are $(2x^2\phi(x)+o(1))/(\sigma\sqrt j)$ at $x=z/(\sigma\sqrt j)$, since $V(z),\check V(z)\sim z$. The limiting density has integral one. For $j/r\to t\in(0,1/2]$ the positive part therefore has limiting mean
$$
 \int_0^\infty \left((1-t)^{-3/2}e^{-tx^2/(2(1-t))}-1\right)_+
                   2x^2\phi(x)\,dx>0.
$$
For longer prefixes use monotonicity of TV. Thus the novelty claim should focus on the **uniform two-sided order**, especially when $j/r$ is smaller than the additive error above, and the explicit sharper estimates. The prior theorem alone applied this way loses that precision.
