### 36. How many outer letters matter for coverage?

We next isolate a necessary part of the mean bound. Can a fixed positive fraction of the cells be reached at the predicted cost? Given positivity in §35, a sublinear block of outer letters suffices to test this. The law for those letters does not depend on the depth being tested.

Let $f_t(u)$ be the fraction of cells modulo $3^t$ affordable at depth $t$ with budget $u$, and $f_0(u)=1_{\{u\ge0\}}$. Here $u$ denotes an integer budget. Use $d_t=at+\beta\ln(t+1)$, $s=s_n=\lfloor d_n\rfloor$, $p=1/a$, $r=1-p$ and $\sigma^2=a(a-1)$. Put
$$
 \rho_t(u)=\frac{\sum_{e\ge1} f_{t-1}(u-e)}{3 f_t(u)},\qquad
 B_t(u)=e^{\theta(at-u)}\left(\tfrac13\sum_{e\ge1} f_{t-1}(u-e)-f_t(u)\right).
$$
The divisor $\rho_t$ is the mean number of viable outer letters conditional on success, set to one at impossible budgets. In particular $B_t\ge0$. Define
$$
 a_t=\sum_u(1+\ln(t+1)+|at-u|)B_t(u),\qquad
 \Delta_n=\sum_{\lfloor n/2\rfloor\le t<n}a_t,\qquad
 J=\lceil\sqrt n+n\sqrt{\Delta_n}\rceil .
$$

Take independent positive geometric letters of law $P(e)=pr^{e-1}$. Write $S_j$ for their sum, $W_j=S_j-aj$, $\tau_b=\inf\{j:b+W_j<0\}$ and $H(b)=-\mathbb E W_{\tau_b}$ for $b\ge0$. Since the downward overshoot is bounded by $a-1$, $b\le H(b)\le b+a-1$, and $H(b)\asymp1+b$ by the possibility of an immediate crossing at small $b$. Conditioning on the first step gives harmonicity with zero values below zero. Thus we have a law $\pi^b$ on paths with density $1_{\{\tau_b>j\}}H(b+W_j)/H(b)$ through date $j$. For sufficiently large $n$ put
$$
                 D_{n,J}=\sum_{0\le j<J}\ln\rho_{n-j}(s-S_j).
$$

**Proposition IV.31.** We have $\sum_{t\ge1}a_t<\infty$ and $J=o(n)$. On any infinite set of depths,
$$
 \liminf f_n(s)>0
 \quad\Longleftrightarrow\quad
 h>0\quad\text{and}\quad
        \liminf\mathbb E_{\pi^0} e^{-D_{n,J}}>0 ,
$$
with $h$ from §35. We may omit any fixed number of initial summands. Moreover, under the open estimate
$$
              \sum_{t\ge1}\max_{t\le u\le at}\ln\rho_t(u)<\infty ,
$$
we have $h>0$ and need only the terms with $s-S_j>a(n-j)$ and $j<w_n\ln^2(n+1)$ for any $w_n\to\infty$ with $w_n\ln^2(n+1)=o(n)$. Positive coverage alone gives no estimate here for the mean excess.

**Proof.** First change the direction in which we read the table in §35. Write $G_t(u)=e^{\theta(at-u)}f_t(u)=U_u(t)$ and $M_t=\sum_u G_t(u)$. We have
$$
 G_t=P*G_{t-1}-B_t,\qquad
             B_t(u)=\sum_{j=1}^u r^{u-j}E_j(t).
$$
The first identity uses $P(e)=e^{\theta(a-e)}/3$ and the second follows by subtracting $r B_t(u-1)$. Thus $\sum B_t(u)=1/p=M_0$ when summed over $t\ge1,u$, and $M_t\to0$. Since $t\le j$ on the support of $E_j(t)$, the summability in §35, including $\sum (j+1)^{1/4} e_j<\infty$, gives
$$
 \sum_{t\ge1}a_t<\infty,\qquad
 \sum_{t,u}|at-u|e^{\delta(u-at)_+} B_t(u)<\infty
$$
for sufficiently small $\delta>0$. For the latter use $u-at=j-at+(u-j)$ and the geometric sum. The limiting first moment in this direction is
$$
 L=-r/p^2+\sum_{t,u}(u-at)B_t(u)
    =-r/p^2+h/p+(r/p^2)\sum_j e_j=h/p .
$$

We record the local estimate needed below. Put $g(x)=x_+e^{-x^2/(2\sigma^2)}$, $\kappa=\sqrt{2/\pi}\,L/\sigma^3$. Then
$$
 \sqrt t\sum_u\left|G_t(u)-\frac{\kappa}{t}g((at-u)/\sqrt t)\right|\to0 .
$$
Here are the changes in the proof of §35. The walk in position $at-u$ has increments $a-e$, variance $\sigma^2$. The transform uses $s'=\ln\mathbb E e^{\lambda(e-a)}$ and the same backward sum, since $G_t(u)\le e^{\theta(at-u)}$ and $M_t\le M_0$. At zero time the initial transform is $\sum_{u\ge0}r^u e^{\lambda u}=M_0+\lambda r/p^2+O(\lambda^2)$. Subtracting it gives $(1-e^{-s'})\sum e^{-s't}M_t=\lambda L+o(\lambda)$. Thus $\sqrt t M_t\to\kappa\sigma^2$ and the transform at scale $1/\sqrt t$ gives the weak limit $\kappa g(x)dx$ as before. For smoothing, the sum of $b$ free letters has mass $\binom{u-1}{b-1}p^b r^{u-b}$ at $u\ge b$. Stirling gives the same local Gaussian approximation and $O(1/\sqrt b)$ bound, now with unit lattice spacing. The domination and mass-difference argument in §35 gives the asserted estimate.

At length $j$ give each word $w$ mass
$$
        \mu_j^b(w)=1_{\{\tau_b>j\}}3^{-j} f_{n-j}(s-S_j).
$$
For each fixed $b$ we claim
$$
 \sum_{|w|=J}\left|\mu_J^b(w)-\kappa e^{\theta(s-d_n)}H(b)\pi^b(w)\right|\to0 .
$$
First take $i=\lfloor\epsilon n\rfloor$ with fixed $0<\epsilon<1/2$ and $t=n-i$. The mass at $i$ is $e^{\theta(s-an)}P(w)1_{\{\tau_b>i\}}G_t(s-S_i)$. A given surviving total has probability $O_b(1/i)$ by flat survival through half the time and the free local bound. Thus substitution of the local estimate costs $o(1)$ in summed absolute error. In $\sqrt t\,g((W_i+an-s)/\sqrt t)$ replace $W_i+an-s$ by $W_i$, then the prefactor $(W_i)_+$ by $H(b+W_i)$. This costs $O_b(\ln(n+1))$ pointwise by the Lipschitz bound, and $o(1)$ after using survival through $i$. We obtain the comparison law at $i$ with additional multiplier
$$
             ((n+1)/t)^{3/2}\exp(-W_i^2/(2\sigma^2t)).
$$
Its mean absolute difference from one under $\pi^b$ is $O_b(\sqrt\epsilon)+o(1)$. Indeed stopping the square martingale at $\tau_b\wedge i$ gives $\mathbb E[(b+W_i)^2;\tau_b>i]\ll_b\sqrt{i+1}$ by flat survival. Hence $\mathbb E_{\pi^b}|W_i|\ll_b\sqrt{i+1}$. The flat bounds here follow by the exit argument of §35, using the bounded conditional first two overshoot moments of the geometric law on the unbounded side.

Project to the first $J$ letters. For $J\le j<i$, the sum of increases from parents to children before deleting floor crossings is
$$
 e^{\theta(s-an)}\sum_u P(\tau_b>j,\ S_j=s-u)B_{n-j}(u)
                 \ll_b (n/j)^{3/2} a_{n-j}.
$$
Use flat survival on the first third, a local hit in the middle and reversed survival up to height $b+W_j$ on the last third. This gives probability $O_b((1+b+W_j)j^{-3/2})$ on the indicated endpoint, where $W_j=s-an+a(n-j)-u$. These increases sum to $o(1)$ since $(n/J)^{3/2}\Delta_n=o(1)$. All deleted children together cost at most $e^{-\theta b}P(\tau_b>J)=o(1)$ by $3^{-j}=P(w)e^{\theta W_j}$. Projection contracts the sum of absolute differences. Let $\epsilon\downarrow0$ to prove the claim.

The children before floor deletion have total mass exactly $\rho$ times the parent mass. Multiplying by the reciprocal divisors at all ancestors gives consistent masses. The loss at first crossings through $J$ is at most $e^{-\theta b}$ by the same stopping argument. Hence
$$
 f_n(s)=\kappa e^{\theta(s-d_n)}H(b)\mathbb E_{\pi^b} e^{-D_{n,J}}
                   +r_{n,b}+o(1),\qquad 0\le r_{n,b}\le e^{-\theta b}.
$$
This gives sufficiency at $b=0$. Even if the first $K$ factors are omitted, restrict to $S_K\le A$ with a fixed sufficiently large $A$ to retain positive mass. After the comparison with $\mu_J^0$, each of the at most $\binom AK$ first blocks contributes at most $3^{-K}f_{n-K}(s-S_K)\le f_n(s)$ by the cylinder of that block.

For necessity take $f_n(s)\ge\delta>0$ and $e^{-\theta b}<\delta/4$. Thus $h>0$ and scalar mass at least $3\delta/4$ survives the floor $-b$. Under $\pi^b$ the chance of $W_j<0$ somewhere after or at $K$ is $O_b(K^{-1/2})$ by the same three-portion bound summed over the bounded endpoint range $[-b,0)$. Thus we may require $W_j\ge0$ for $K\le j\le J$ and $S_K\le A$ while retaining mass at least $\delta/2$, by choosing $K$ and then $A$ large. Also require $f_{n-K}(s-S_K)\ge\eta$ for a small fixed $\eta>0$. This loses at most $\binom AK 3^{-K}\eta$ by consistency.

Replace the first block by the same total with all excess over ones in its first letter. It stays above floor zero since $W_K\ge0$. The change is at most $\binom AK$ to one. Each new denominator $f_{n-j}(s-S_j)$ for $j<K$ is at least $3^{-K}\eta$ by following the rest of the block. The numerators of those divisors are bounded by summing the exponential small-cost estimate of §32, since $s-S_j-d_{n-j-1}$ is bounded. All later factors are unchanged, leaving positive mass at floor zero. This proves necessity.

Finally assume the stated summability below the linear cost. Expand $M_n$ by the reciprocal divisors, retaining words using the entire budget. Their weights before the divisors are exactly $P(w)$. In reverse order restrict the first $t$ letters to total at most $at$ for every $t$. The divisor product stays bounded. This event has probability $\gg n^{-1/2}$ by restricting $an-S_n$ to $[\sqrt n,2\sqrt n]$ and rotating the increments $a-e$. Indeed the central limit theorem gives positive mass to that range. On periodic extension, future minima of partial sums rise by the total in one period, in jumps at most $a-1$, each at a qualifying starting position. Thus $M_n\gg n^{-1/2}$ and $h>0$. Increase $J$ to include the shorter test if needed, which preserves both bounds used for the cut. The terms at or below the line now cost $o(1)$ by summability. The others require $W_j\le\beta\ln(n+1)$. Under $\pi^0$ the chance of such a visit from date $l$ on is $O((1+\ln(n+1))/\sqrt l)$ by stopping at the first one, bounding the stopped density there and using flat survival to $l$. This proves the restriction.
