### 20. The cheapest cell in an interval

How much can we save by inspecting all nearby continuations? Keep $B_n,s_n$ from §19. At fixed depth $n\ge1$ put $X(u)=B_n(u)-s_n$, with $u$ uniform modulo $3^{n-1}$. Write
$$
          p(z)=\Pr(X(u)>z),\qquad
          q_H(z)=\Pr\left(\min_{0\le h<H}X(u+h)>z\right)
$$
for integers $H\ge1$. Shifts are ordinary integers, projected cyclically at evaluation.

**Proposition IV.15.** Uniformly in depth, for real $l$ and $l\le r\le\infty$,
$$
        \int_l^r(p(z)-q_H(z))\,dz\ll(1+\ln H)^{3/2}p(l).
$$
In particular let $H_j=\lceil\exp(\eta\,2^{2j/3})\rceil$ for a sufficiently small absolute $\eta>0$. Then
$$
 M(2^k)=o(k^2)
 \quad\Longleftrightarrow\quad
 \sup_n\sum_{j=0}^{k-1}\int_{2^j}^{2^{j+1}}q_{H_j}(z)\,dz=o(k^2).
$$
The equivalence also holds with boundedness on both sides. One may use a fixed nonempty subset of each interval instead. The supremum is taken after summation. By §§15 and 17 the two tests suffice respectively for the logarithmic coefficients and bounded errors. Neither test is proved here.

**Proof.** Write $f(v)=\min(r-l,(v-l)_+)$, $g=f\circ X$. The integral is $\mathbb E[g(u)-\min_{0\le h<H}g(u+h)]$. For the input $x=3u-1$ choose, on each cylinder modulo $3^{b+1}$, a nonempty family of prefixes of length $b$ with price at most $L$. Each residual has the form $y=3u_v-1$ or $y/2$, charging one extra in the second case by §18. Each $u_v$ is Haar given the cylinder. Truncating at the original input and appending a cheapest suffix give
$$
             B_n(u)+b\le B_{n+b}(u)\le L+\min_v B_n(u_v).
$$
Hence the average over the cylinders of
$$
             \mathbb E g(u)-\mathbb E[\min_v g(u_v)\mid{\rm cylinder}]
$$
is at most $(L-b)p(l)$, since $f(y)-f(y-K)\le K\,1_{\{y>l\}}$ for $K\ge0$. Every difference is nonnegative because the first mean is unconditional. Default prefixes of price at most $6b$ are always available, prescribing trit two at each step by the six powers of two modulo nine.

For permutations $P$ put $\delta(P)=\mathbb E|g(Pu)-g(u)|$. Two choices on one cylinder with arguments related by $P$ have conditional loss $\delta(P)/2$. For $y=3u-1$, the identity $F_1(y/2)=F_3(2y+1)$ fills one cylinder with arguments $u,2u$. At total eight the prefixes $(5,2,1)$ and $(1,3,4)$ have numerators $27y+23$ and $27y+185$ at denominator 256. Their residuals on the same input differ by six, giving an argument shift of two. Use defaults elsewhere. Thus for $Du=2u$, $T_j u=u+j$ we have $\delta(D)\le30p(l)$ and $\delta(T_2)\le810p(l)$. Inversion, subadditivity and $DT_jD^{-1}=T_{2j}$ now give
$$
                       \delta(T_j)\ll (1+\ln(1+|j|))p(l)
$$
by reading the binary digits of $|j|$.

We use the restricted count of [Weaver and Wren, 48 v2, Lemma 7 (76)](https://rstation.ai/problems/collatz/papers/48/v2). For all sufficiently large $b$ each unit modulo $3^b$ is represented by $\gg R/\sqrt b$ words of length $b$ and total $2b$ with $N_v/4^b$ bounded by an absolute constant, where $R=(4/3)^b$ and $N_v$ is as in §19. Take $b$ least above the fixed cutoff with $R\ge H$. On each cylinder keep the largest group with a common residual trit and raise all last letters by the same $0,2$ or $4$ to put that trit at two. By §19 the arguments are distinct integer translates before projection, of diameter $O(R)$ by the numerator bound. Using $L=2b+4$ gives at least one such set of translations $A$, normalised to have least member zero, with
$$
         \mathbb E[g(u)-\min_{v\in A}g(u+v)]\le(b+4)p(l).
$$
For each $u$ choose a minimising $h$ in the tested interval. For an independent integer $c$ uniform in $[-\max A,H]$, the choices $c=h-v$ show that $h\in c+A$ with probability $\gg1/\sqrt b$, even if projections collide. On this event the positive drop to $c+A$ dominates the drop to the interval. For fixed $c$ its mean is at most $\delta(T_c)+(b+4)p(l)$ by inserting $g(u+c)$. This proves the integral estimate.

Write $P_j,Q_j$ for the integrals of $p,q_{H_j}$ over the indicated dyadic range. A subset gives an integral between $Q_j$ and $P_j$. Since $P_{j-1}\ge 2^{j-1}p(2^j)$, for sufficiently small $\eta$ and all large $j$ the estimate gives $P_j\le Q_j+P_{j-1}/2$. Sum and absorb, using the coupling in §18 to pass to $M$. This proves both equivalences.

**The remaining estimate.** At each threshold with a nonempty good set $\{X\le z\}$, $q_H(z)$ is the sum of $(d-H)_+$ over the cyclic distances $d$ between consecutive good cells, divided by the group size. For an empty good set it is one. A sufficient estimate at $T=\lambda^j$ is
$$
 q_{\lceil\exp(T^{3/5})\rceil}(T)\le \rho p(T)+o(j/T)
$$
uniformly in depth, for fixed $0<\rho<1$ and $1<\lambda<1/\rho$. Indeed the integral of $p$ on $[T,\lambda T]$ is bounded by $(\lambda\rho+o(1))$ times the preceding integral plus $o(j)$, since the preceding integral is at least $(1-1/\lambda)Tp(T)$. Iteration gives $o(j)$ for each integral and summation gives the logarithmic coefficients. With zero additive error it gives a bounded mean. The missing step is an upper bound for the chance that the entire interval is expensive conditional on its first cell being expensive.
