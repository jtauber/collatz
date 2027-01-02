### 31. Merger probabilities for the lifted gaps

The bias $1/a$ in §30 makes a finite merger a different question from a fair-parity meeting. We give bounds from finite strings for the probability of ever merging, and describe the transition to fair parity. Throughout this section fix $k\ne0$ and allow $0<p<\log_3 2$. Write $P_p$ for the independent first bits of bias $p$. Keep $r_j,M_j,\nu,\rho,\tau_k$ from §30. Under a second law $Q_p$ draw the first bit fair at a disagreement and with bias $p$ at a match. This is possible by predictability. Denote by $D$ the number of excursions from zero of the count difference up to merger, omitting single equal steps.

**Proposition IV.26.** Under $Q_p$ merger is almost sure and $D$ has an exponential tail. Put $\mu_p(k)=\mathbb E_{Q_p} D$. With $M=M_{\tau_k}$ on finite mergers,
$$
 Q_p(M>m)\sim\mu_p(k)\sqrt{2/(\pi m)},\qquad
 P_p(\tau_k<\infty,M=d)=\rho^d Q_p(M=d).
$$
In particular, as $p\to1/2$,
$$
            P_p(\tau_k=\infty)\sim\mu_{1/2}(k)|2p-1|.
$$
At each date $j$,
$$
 P_p(\tau_k\le j)\le P_p(\tau_k<\infty)
                \le\mathbb E_{Q_p}\rho^{M_j}e^{-|\nu r_j|}.
$$
For fixed $p\ne1/2$ the two outer bounds differ by $O_p(e^{-c j})$ uniformly for $0<|k|\le e^{\eta j}$ with some $c,\eta>0$. Also
$$
      \sum_{k=1}^K P_p(\tau_k<\infty)
            \ll_p K^{\log_2(1+\rho)}/\sqrt{\ln(2+K)} .
$$
Even this saving leaves an exponential bound in the budget for the largest ranges of gaps in §30.

**Proof.** We first work under $Q_p$. From a nonzero count difference $r$ the probability of $l$ further matches given the past is at most
$$
       \max(p,1-p)^{(l-v)_+},\qquad v=v_2(3^{|r|}-1)\le 2+\log_2 |r|.
$$
Indeed the current states must agree modulo $2^l$. Varying the lift after $i$ bits changes their difference by multiples of $3^{N'_i}-3^{N_i}$, specifying the lift parameter modulo $2^{(l-v)_+}$ and hence that many further first bits. The valuation bound follows by successive differences of squares. Thus another disagreement occurs almost surely. In disagreement time each excursion has the first return length $U$ of a fair walk. Drawing from a separate list of fair bits, we may use independent walks, continuing with unused walks after stopping. Whether a walk is used is decided before reading it. Counting returns to zero gives the return series $(1-z^2)^{-1/2}$ including time zero. Decomposition at the first return yields
$$
      \mathbb E z^U=1-\sqrt{1-z^2},\qquad
      \Pr(U>2i)=4^{-i}\binom{2i}{i}.
$$

Observe the signed gap $b$ at every date of equal counts. These gaps form a Markov chain because the slope on the free lift parameter for each arm is the same odd number. Write $T_0$ for the length to the next such date. An even gap has $T_0=1$, and an odd gap starts an excursion. Uniformly from nonzero gaps, $\mathbb E T_0^\gamma$ is bounded for $0<\gamma<1/2$. Indeed fix $2\gamma<w<1$. Either $U>t^w$ with probability $O(t^{-w/2})$ or $T_0>t$ requires a run of at least $\lfloor t^{1-w}\rfloor-1$ matches. Apply the preceding run bound at the first $\lfloor t^w\rfloor$ disagreements with $|r|\le t^w$.

For the next gap $b'$ there are $\sigma>0$ and $\lambda<1$ such that
$$
                 \mathbb E_b |b'|^\sigma\le\lambda |b|^\sigma+C .
$$
To see this put $p_+=\max(p,1/2)$. Each stream has conditional odd probability at most $p_+$. For all sufficiently small $0<s\le s_0<1$, $\lambda_s=2^{-s}(1-p_++p_+3^s)<1$. Each product of slopes to date $i$, raised to $s$ and divided by $\lambda_s^i$, is a nonnegative supermartingale starting at one. Stopping at $T_0\wedge j$ and taking the lower limit bounds the $s$ moment of the common return slope by $\lambda_s$. The additive terms $Z_i,Z_i'$ in the two affine maps have uniformly bounded $s_0$ moments at deterministic times by the recursion $Z_{i+1}=(3^{A_i}Z_i+A_i)/2$ and subadditivity. On $2^h\le T_0<2^{h+1}$ bound their sum by the maximum over the block. The $s_0$ moment of that maximum is $O(2^h)$ by summation. Hölder and the time moment bound the contribution to its $\sigma$ moment by
$$
                   O(2^{h\sigma/s_0-h\gamma(1-\sigma/s_0)}).
$$
Take $\sigma/s_0<\gamma/(1+\gamma)$ and sum to obtain the drift bound.

Outside a finite interval the drift contracts $1+|b|^\sigma$ by a factor $\lambda'<1$. Stopping this function divided by $(\lambda')^i$ at the first entrance gives an exponential moment for the entrance time in chain steps. Within the interval there is a uniform positive probability of absorption in a bounded number of steps. A common zero halves an even gap. For odd $|b|>1$ prescribe $10,01$ in the order making $(3b\pm1)/4$ integral. This is feasible by the corrections one and two modulo four, and reduces the magnitude. For gap one the classes of $12,13$ modulo eight merge in three steps. Swap for minus one. After a failed trial of fixed length wait for reentry. The drift and the entrance bound give a uniform exponential moment for this duration on failure. Thus for $a_0>1$ sufficiently close to one the expectation of $a_0$ to the duration times the failure indicator is uniformly below one. Summing the trials gives an exponential tail for the number of chain steps and hence for $D$. All bounds here for fixed $k$ are uniform on compact bias intervals.

Let $S_i$ count disagreements through excursion $i$, $S_0=0$. The expected number of used walks longer than $m$ is $\mu_p(k)\Pr(U>m)$. Truncate at $h=\lceil C_k\ln(2+m)\rceil$ walks with negligible error. Two exceedances cost $O(h^2/m)$ by independence of the extended walks. If the total exceeds $m$ without any used walk exceeding $m$, one length $j$ lies in $[m/h,m]$ and the other extended walks sum to more than $m-j$. By Stirling the point probability is $O(j^{-3/2})$ and the last sum event costs $O(h^{3/2}/\sqrt{1+m-j})$ by a union bound. Summing gives $O(h^4/m)$, proving the asymptotic for $M$.

The likelihood $P_p/Q_p$ at date $j$ is $\rho^{M_j}e^{-\nu r_j}$. On merger $r_j=0$, giving the mass identity. Telescoping over used walks and taking expectations at their starts gives
$$
       1-\mathbb E_{Q_p} z^M=\sqrt{1-z^2}\,
                    \mathbb E_{Q_p}\sum_{a=1}^D z^{S_{a-1}}
                 \qquad(0<z\le1).
$$
At $z=\rho$ the square root is $|2p-1|$. The expectation on the right tends to $\mu_{1/2}(k)$. Indeed couple the draws with common uniform variables. Almost every fair execution ends after finitely many draws and is unchanged for sufficiently close biases. The uniform exponential tail of $D$ gives uniform integrability. This proves the claimed cusp.

For the finite upper bound, given the past under $P_p$ the chance to reach equal counts at or after $j$ is at most $\min(1,e^{2\nu r_j})$ by the exponential martingale of the count difference. Multiply by the likelihood to obtain the stated expectation. Its excess over the finite lower bound is at most $\mathbb E_{Q_p}[\rho^{M_j}\,1_{\{\tau_k>j\}}]$.

To bound this excess repeat the small-disagreement argument of §30 on unfinished prefixes. Take $p_+<b_*<\log_3 2$. Remove $N_j>b_*j$ by binomial domination. The height bound through the last equal counts still holds, since the terminal height is at least one. After that date every match has unequal prior counts. Thus for $M_j\le\delta j$ the quantity $L-M_j$ is at least $(1-b_*\log_2 3-\eta/\ln2-2\delta)j$. Now the terminal integer in the reverse recurrence need not vanish. By slope cancellation,
$$
       |z_j|\le |k|3^{m_j}2^{-j}+3^{|r_j|}(Z_j+Z'_j).
$$
Apart from an exponentially small probability the additive sum is at most $e^{\varepsilon j}$ by its deterministic-time moment. Since $m_j\le b_* j+\delta j$, the first term is at most one for sufficiently small $\delta,\eta$. Pay $O(e^{(\varepsilon+\delta\ln3)j})$ possible terminal integers in §30. The reverse bound still applies since disagreement orientations cost $2^{-M_j}$ each under $Q_p$. The total exponent per step is at most
$$
   \varepsilon+\delta\ln3+H(\delta)
             +(1-b_*\log_2 3-\eta/\ln2-2\delta)\ln\zeta ,
$$
negative for small positive parameters. The other paths pay $\rho^{\delta j}$, as required.

Finally round $K$ up to $2^j$ and average the finite upper bound over these gaps. Each fresh lift of $k$ toggles the partner bit before drawing the first bit. Hence the disagreement indicators are independent fair through date $j$. Given $M_j=d$, $r_j$ has the law of a fair walk after $d$ moves, with maximal atom $O((1+d)^{-1/2})$. Sum the geometric factor $e^{-|\nu r_j|}$ and tilt the binomial mass by $\rho^d$. This leaves a factor $((1+\rho)/2)^j$ times $O_p(\mathbb E(1+Y)^{-1/2})$ for $Y$ binomial with parameters $j,\rho/(1+\rho)$. Its lower tail gives $O_p((1+j)^{-1/2})$ for the expectation, proving the sum bound.
