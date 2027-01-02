### 20. The cheapest cell in an interval

How much can we save by inspecting all nearby continuations? Keep $B_n,s_n$ from §19. At fixed depth $n\ge1$ put $X(u)=B_n(u)-s_n$, with $u$ uniform modulo $3^{n-1}$. Write
$$
          p(z)=\Pr(X(u)>z),\qquad
          q_H(z)=\Pr\left(\min_{0\le h<H}X(u+h)>z\right)
$$
for integers $H\ge1$. Shifts are ordinary integers, projected cyclically at evaluation.

**Proposition IV.15.** Uniformly in depth, for real $l$ and $l\le r\le\infty$,
$$
        \int_l^r(p(z)-q_H(z))\,dz\ll(1+\ln H)p(l).
$$
In particular let $H_j=\lceil\exp(\eta\,2^j)\rceil$ for a sufficiently small absolute $\eta>0$. Then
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

**A stationary path.** Starting at $U_0=u$, take independent $K_i$ uniform on $\{0,\ldots,11\}$, independent of $u$, and put
$$
                       U_{i+1}=(3U_i+K_i)/4 .
$$
Each $U_i$ is Haar, since the low trit is refreshed and the remaining slope after removing it is a unit. The divisions here are in the ternary group. We claim
$$
               \mathbb E|g(U_{i+1})-g(U_i)|\ll p(l).
$$
Indeed, for $k=K_i$ with residue $0,1,2$ modulo three, respectively, use the three maps of §18
$$
                3v/2,\qquad(3v+1)/4,\qquad(3v+5)/16
$$
with respective arguments $(U_i+k/3)/2$, $U_i+(k-1)/3$ and $4U_i+(4k-5)/3$. These give exactly $U_{i+1}$. The change to the argument costs $O(p(l))$ in mean absolute value by the permutation bounds above. Each map raises $B_n$ by at most three. Its positive contribution to the change in $g$ is thus at most $3\,1_{\{X(U_{i+1})>l\}}$. By stationarity the mean absolute increment is twice the mean positive increment. Consequently for fixed $D_0\ge1$ and any $m\ge1$,
$$
  \mathbb E\max_{\substack{m\le b\le2m\\|d|\le D_0}}
                 |g(U_b-d)-g(u)|\ll_{D_0}m p(l).
$$
Sum the absolute increments once, then sum the costs of the bounded integer shifts at the tested dates.

**Many lengths from one sequence of bits.** Choose a minimising $0\le h<H$ given $u$, before sampling the path. Set $M_0=-3h$ and $M_{i+1}=3M_i+(3K_i-1)4^i$. Then modulo $3^n$,
$$
                4^b(3U_b-1)=3^b(3(u+h)-1)+M_b .
$$
Now work modulo $4^b$. The residues $M_b/3^b$ are compatible as $b$ increases. Each new base-four digit is uniform given all the preceding choices, since the increment is $4^i(3K_i-1)/3^{i+1}$. Encode the residues by bits with one positions $p_1<\cdots<p_J$ below $2b$, starting at position zero, via
$$
                    M_b/3^b\equiv\sum_{j=1}^J2^{p_j}/3^j\pmod{4^b}.
$$
These bits are independent and fair, conditionally on $u,h$. Indeed the encoding is bijective digit by digit, since turning on bit $t$ adds $2^t$ times an odd unit while leaving all earlier terms unchanged.

Suppose $J=b$, $p_1=0$ and $p_b=2b-1$. With $p_{b+1}=2b$, take the gaps $p_{j+1}-p_j$ as exponents from innermost to outermost. The composition is $(3^b y+N)/4^b$ with $N=\sum_{j=1}^b3^{b-j}2^{p_j}$. Thus $4^b$ divides $M_b-N$. Both are $-1$ modulo three because the outermost gap is one and $b\ge1$. Consequently
$$
              d=\frac{M_b-N}{3\cdot4^b}\in\mathbb Z,\qquad
                   B_n(U_b-d)\le B_n(u+h)+b .
$$
The composition takes $3(u+h)-1$ to the desired class by the congruence modulo $3^n$. Prepend the $b$ letters to a cheapest word of length $n$, then truncate the last $b$ letters at a saving of at least $b$. This is valid even for $b>n$.

**A bounded shift with positive probability.** Take $m\ge2$ least with $(4/3)^m\ge H$. For $m\le b\le2m$ the recurrence gives $|M_b|/4^b\le3H(3/4)^b+32\sum_{i\ge0}(3/4)^i/4\le35$. At a fixed such $b$ the three bit conditions have probability $4^{-b}\binom{2b-2}{b-2}\asymp b^{-1/2}$. Given the conditions the internal positions are sampled without replacement with fraction at most $1/2$. Let $S_t$ count ones in the $t$ highest positions. Any $j$ specified internal positions are all occupied with probability at most $2^{-j}$. Expanding the product of the factors $1+(\sqrt3-1)\epsilon_i$ over these $t$ bits $\epsilon_i$ and allowing two forced bits gives
$$
          \mathbb E\,3^{S_t/2}\le3\left((1+\sqrt3)/2\right)^t .
$$
A one at position $2b-t$ contributes $2^{-t}3^{S_{t-1}}$ to $N/4^b$. Subadditivity of the square root bounds the conditional expectation of $\sqrt{N/4^b}$ uniformly since $(1+\sqrt3)/(2\sqrt2)<1$. Thus for some absolute $F$, at least half the conditional probability remains on requiring $N/4^b\le F$.

Let $Z$ count the dates meeting all these requirements. Then $\mathbb E Z\gg\sqrt m$. A joint hit at $b<j$ requires exactly $j-b$ ones in the next $2(j-b)$ fresh bits. The joint probability is $O(b^{-1/2}(j-b)^{-1/2})$, giving $\mathbb E Z^2=O(m)$. Hence $\Pr(Z>0\mid u,h)$ is bounded below by an absolute positive constant.

On a hit use $D_0=\lceil(35+F)/3\rceil$. By monotonicity and the Lipschitz bound one,
$$
          g(u)-g(u+h)\le
           \max_{\substack{m\le b\le2m\\|d|\le D_0}}|g(U_b-d)-g(u)|
                          +2m\,1_{\{X(u)>l\}} .
$$
Indeed the left side vanishes when $X(u)\le l$. Multiply by the hit indicator and average first over the path, then over $u$. The variation bound proves the integral estimate.

**Sharpness in the interval length.** For $H=3^b$ and $n>b$, choose the unique $0\le h<H$ with $u+h=0\bmod3^b$. The all-ones prefix at $3(u+h)-1$ leaves residual $3\cdot2^b((u+h)/3^b)-1$, Haar on trit two given the first $b$ trits of $u$. Thus the expected minimum is at most $b+\mathbb E B_{n-b}$. Average the expected saving over $b<n\le M$ and let $M\to\infty$ at fixed $b$. The means telescope, and $\mathbb E B_n/n\to a$ by the slope estimates used in §17. The lower limit is at least $(a-1)b$. By monotonicity in $H$ the supremum in depth of the uncapped mean saving has order $\ln H$ for large $H$.

**Summing the layers.** Write $P_j,Q_j$ for the integrals of $p,q_{H_j}$ over the indicated dyadic range. A subset gives an integral between $Q_j$ and $P_j$. Since $P_{j-1}\ge 2^{j-1}p(2^j)$, for sufficiently small $\eta$ and all large $j$ the estimate gives $P_j\le Q_j+P_{j-1}/2$. Sum and absorb, using the coupling in §18 to pass to $M$. This proves both equivalences.

**The remaining estimate.** At each threshold with a nonempty good set $\{X\le z\}$, $q_H(z)$ is the sum of $(d-H)_+$ over the cyclic distances $d$ between consecutive good cells, divided by the group size. For an empty good set it is one. A sufficient estimate at $T=\lambda^j$ is
$$
 q_{\lceil\exp(\eta T)\rceil}(T)\le \rho p(T)+o(j/T)
$$
uniformly in depth, for fixed $0<\rho<1$ and $1<\lambda<1/\rho$, taking $\eta>0$ sufficiently small in terms of these two numbers. Indeed the integral of $p$ on $[T,\lambda T]$ is bounded by $(\lambda\rho+O_\lambda(\eta)+o(1))$ times the preceding integral plus $o(j)$, since the preceding integral is at least $(1-1/\lambda)Tp(T)$ and the search costs $O((1+\eta T)p(T))$. Iteration gives $o(j)$ for each integral and summation gives the logarithmic coefficients. With zero additive error it gives a bounded mean. The missing step is an upper bound for the chance that the entire interval is expensive conditional on its first cell being expensive.
