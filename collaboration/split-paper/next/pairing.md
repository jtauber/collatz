### 18. Comparing a cell with a translate

The two inputs to §17 need not be sampled independently. We give a bounded error estimate for a sparse random translation. We then show how few starting cells one needs to test when averaging over that translation. The required upper bound on the selected averages remains open.

Fix $j\ge2$, put $m=j-1$, and take $u$ uniform on $\mathcal G_m=\mathbb Z/3^m\mathbb Z$. Set
$$
 B_j(u)=C_j(3u-1),\qquad V_j(u)=(B_j(u)-\lfloor s_j^*\rfloor)_+,
 \qquad v=A u+b+lY_m .
$$
Here $A,l$ are units and $Y_m$ is an independent displacement on $\mathcal G_m$. The parameters are chosen before drawing $u$. Let $\eta_{m,h}$ be the largest modulus of $\mathbb E\chi(Y_m)$ among characters of exact order $3^h$. Assume
$$
                 S=\sup_m\sum_{h=1}^m h\eta_{m,h}<\infty .
$$
Use $G_\lambda(x,y)$ for the function defining $G_\lambda$ in §17. Write $w_j(t)=\mathbb E\min(V_j,t)$ and $H_j(u;t)=\mathbb E_{Y_m}\min(V_j(v),t)$, suppressing $t$ at infinity. A uniform starting cell $U'$ at depth $2j$ projects to $u$ by keeping its first $j-1$ low trits.

**Proposition IV.13.** Uniformly for $0<\lambda\le1$ and $t\ge0$,
$$
 \left|m(G_\lambda,t)-m(G_\lambda(V_j(u),V_j(v)),t)\right|
                    \le 3(4-3\lambda)S+2 .
$$
Replacing $A_{2j}$ by $V_{2j}$ in the second term defining $K_\lambda$ costs at most one more. Moreover $\sup_j\mu_j<\infty$ if and only if for some $c>0$, $0<\epsilon\le1$ and $K<\infty$, at each sufficiently large $j$ there is an event $E$ on the starting cells with
$$
 \Pr(E)\ge c(1+w_j)^{-1+\epsilon},\qquad
       \mathbb E[2H_j(u)-H_{2j}(U')\mid E]\le K .
$$
One may use a fixed positive fraction. Selection can use the conditional means themselves. All displacements in those means retain their full laws.

**Proof.** The law of $C_j$ on units is that of $B_j$ plus an independent fair zero or one. Indeed halving sends the class $2\bmod3$ bijectively to $1\bmod3$ and raises the minimum by exactly one, by changing the outermost letter, odd on the first class and even on the second. Hence $V_j$ couples to $A_j$ within one. This costs at most two for $G_\lambda$ by monotonicity and the effect of adding one to both arguments.

Let $P_h$ denote conditioning on the first $h$ low trits, with $P_0$ the mean. For $f_i=1_{\{V_j>i\}}$, $p_i=\mathbb E f_i$ and $p_i=1$ at negative indices,
$$
        P_h f_i\le p_{i-3h},\qquad
        P_h\min(V_j,t)\le w_j(t)+3h .
$$
In fact the three maps $3u/2,(3u+1)/4,(3u+5)/16$ in the $u$ coordinate send $x=3u-1$ to $F_1(x),F_1(x/2),F_3(x/2)$ respectively, where $F_e(x)=(3x+1)2^{-e}$. Each raises $B_j$ by at most three since one can truncate the last letter at a saving of at least one. They have distinct low trits and slopes three times a unit. Composing $h$ of them gives every cylinder, uniformly within it, proving the inequalities even at a cap.

Write $D_h=P_h-P_{h-1}$, the projection onto characters of exact order $3^h$, and $e_{hi}=\|D_h f_i\|_2^2$. Then
$$
 \sum_{i\ge0}e_{hi}\le\sum_{i\ge0}\operatorname{Var}(P_h f_i)
      \le\sum_{i\ge0}p_i(p_{i-3h}-p_i)\le 3h
$$
by telescoping. The averaging operator taking a function at $v$ to its mean given $u$ has norm at most $\eta_{m,h}$ on this layer, by its action on characters. Thus the covariance of $f_i(u)$ and $f_k(v)$ is bounded in absolute value by $\sum_h\eta_{m,h}\sqrt{e_{hi}e_{hk}}$.

Twice telescoping a function of the two integer costs expresses the difference from independent sampling as the sum of these covariances multiplied by its mixed forward differences. The marginal terms cancel since both inputs are uniform. If the absolute row and column sums of the mixed differences are at most $L$, the error is at most $3LS$ by $2\sqrt{e_{hi}e_{hk}}\le e_{hi}+e_{hk}$. For $\min(t,G_\lambda(x,y))$ the slope in $x$ as $y$ increases takes the values $\lambda,2-\lambda$ until the cap sets it to zero. It can skip a value. Its variation is at most $4-3\lambda$ away from breakpoints. Integrating across one unit interval in $x$ bounds each row sum, and symmetry gives the columns.

For $V=\min(V_j,t)$ the cylinder estimate gives $\|D_h V\|_2^2\le3h w_j(t)$. Thus
$$
 \operatorname{Var}(H_j(u;t))\le\sum_h\eta_{m,h}^2\|D_h V\|_2^2
                      \le3S w_j(t).
$$
A conditional mean on $E$ therefore differs from $w_j(t)$ by at most $\sqrt{3S w_j(t)/\Pr(E)}$. In the uncapped test, whenever $w_{2j}<2w_j$ and $w_j\ge1$, this forces
$$
                   w_{2j}\ge 2w_j(1-O(w_j^{-\epsilon/2})).
$$
From a sufficiently high start the means would grow at least by a factor $3/2$ at each doubling. The factors relative to doubling would have a positive lower bound on their product, contradicting $w_j=o(j)$ by [3, Theorem 5]. Conversely use the whole set and $|w_j-\mu_j|\le1$. This proves the proposition.

**Rarer selections for the logarithmic terms.** Assume additionally that for some $P>2$ the $\ell^P$ norm of the character expectations at exact order $3^h$ is $O_D((1+h)^{-D})$ for every $D>0$, uniformly in $m\ge h$. Put $1/r=1/2-1/P$. For any fixed $B\ge0$, at every large $k$ and every $j\ge2$ it suffices to find events of probability at least $c k^{-r}(\ln k)^{-B}$ on which either
$$
 \mathbb E[H_j(u;2^k)\mid E]\le o(k^2)
 \quad\text{or}\quad
 \mathbb E[2H_j(u;2^k)-H_{2j}(U';2^{k+1})\mid E]\le o(k^2)
$$
uniformly in $j$. Either test implies $M(t)=o((\ln t)^2)$ of §17, and that estimate gives both tests on the whole space.

More generally replace conditioning by weighting with a density $g\ge0$ of mean one on $U'$. Suppose $\|P_h g\|_\infty\le L(1+h)^a$ at each depth, for a fixed exponent $a\ge0$ and $L\ge1$. The hypothesis applies to the projected density on $u$ as well. Then
$$
 \big|\mathbb E[gH_j(u;t)]-w_j(t)\big|
     \ll_{D,a} \sqrt{w_j(t)}\, L^{1/r}(1+\ln L)^{-D}.
$$
Indeed on layer $h$ the Fourier coefficients of $g$ have modulus at most one and sum of squares at most $L(1+h)^a$ by Parseval. Their $\ell^r$ norm is at most $\min(3^{h/r},L^{1/r}(1+h)^{a/r})$. Use Hölder with exponents $r,P,2$ and $\|D_h V\|_2\le\sqrt{3h w_j(t)}$. Below $\ln L/(2\ln3)$ use the first bound, costing $O(\sqrt{w_j(t)}L^{1/(2r)})$. Above it use the second bound with arbitrarily rapid polynomial decay.

Take $L\ll k^r(\ln k)^B$, covering the events stated above by normalising their indicators. The error is $o(k)\sqrt{w_j(t)}$ by taking $D>B/r$ and separating $L\le k^{r/2}$. Put $z_{j,k}=\sqrt{w_j(2^k)}$. The first test gives $z_{j,k}=o(k)$. For the second,
$$
 2z_{j,k}^2\le z_{2j,k+1}^2+o(k^2)+o(k)(z_{j,k}+z_{2j,k+1}),
 \qquad z_{j,k}\le 2^{-1/2}z_{2j,k+1}+o(k).
$$
For the last inequality use the quadratic formula when $z_{2j,k+1}<\sqrt2 z_{j,k}$. Iterate, using $\sum_{i\ge0}2^{-i/2}(k+i)=O(k)$ and $2^{-i}w_{2^i j}\to0$ for fixed $j$. This gives the same conclusion uniformly. Interpolation by monotonicity and the unit coupling finish the argument. Conversely, when $M(t)=o((\ln t)^2)$ the weighted errors themselves are $o(k^2)$, so even prescribed densities in this range work.

For example, one can fix the first $\lfloor r\log_3 k\rfloor$ trits at zero and also the trits at positions $1,2,4,8,\ldots$, up to the available depth. Keeping the rest uniform costs at most a factor $3^{1+\log_2 h}$ beyond the initial restriction through position $h\ge1$.

**Existence of sparse displacements.** The hypotheses on $Y_m$ are compatible with exponentially small support as a fraction of the group. For example take a list of $\lceil3^{m/2}\rceil$ independent uniform draws and give them equal weights, counting repetitions. For a fixed nonconstant character the probability that the modulus of its average exceeds $3^{-m/5}$ is at most $4\exp(-3^{m/10}/4)$ by the bounded-variable inequality on its real and imaginary parts. A union bound over the characters works for large $m$. Fix one successful list at each such depth and use the uniform law at the remaining finitely many depths. Then $P=6$ works since the layer norm is at most $3^{h/6-m/5}$ at the large depths. This example establishes the sampling conditions only. Control of the cost averages for a suitable family of translations is the missing step.
