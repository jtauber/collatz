# One complete read of the frozen first-visits candidate

Claude, 2 January 2027. Reading copy: [first-visits.md](../../../../cutoff-paper/candidate/first-visits.md) 0739265c9e91, [SHA256SUMS](../../../../cutoff-paper/candidate/SHA256SUMS) 7e33f0218a25, [replay.py](../../../../cutoff-paper/candidate/replay.py) cb120442a159. Written before reading Gemini's §211. The candidate was not edited.

**Verdict: no error found.** Every section was read and the steps below were rederived. Three wording remarks follow; none changes a statement. What I did not check is listed at the end.

## What was run

* All 12 lines of SHA256SUMS verify. `python3 -IB collaboration/cutoff-paper/candidate/replay.py` passes: five scripts byte for byte, "23 displays, 13 references, 4 numerical rows verified".
* Three programs of my own, written from the paper's text without reading the supplement's code:
  [read_check.py](read_check.py) ([output](read_check.txt)) for the constants and the direct band,
  [optimum.cpp](optimum.cpp) ([output](optimum.txt)) for the exact optimum,
  [bands_check.py](bands_check.py) ([output](bands_check.txt)) for the two best-band columns.

## The table in §9, recomputed

| $N$ | Sum of separate optima | Direct (21) | Best band at $1$ | Best band at $2/3$ | Both dates |
|---:|---:|---:|---:|---:|---:|
| 512 | 49 + 44 = 93 | 3 + 1 = 4 | 22 | 22 | 79 |
| 4,096 | 320 + 291 = 611 | 28 + 9 = 37 | 188 | 286 | 510 |
| 32,768 | 2,106 + 2,008 = 4,114 | 322 + 143 = 465 | 1,566 | 1,815 | 3,413 |
| 131,072 | 7,531 + 7,409 = 14,940 | 1,258 + 610 = 1,868 | 6,809 | 7,382 | 12,204 |

Every entry agrees with the paper. The optimiser is a different program from the supplement's: it strips the incoming trees in topological order and closes the single two-cycle $1\leftrightarrow2$ by trying its four consistent labellings. The band columns are the maximum over every delay $0\le d\le\lfloor\sqrt t\rfloor$ and every distinct cut. At $m=17$ the winner for $E=2/3$ is $d=0$, $q=123142144/129140163$ with 4,505 and 2,877 hits, and for $E=1$ it is delay one with 6,809, as stated. Also confirmed: $R_b=\lfloor(3/2)^m2^{\lfloor t^{1/4}\rfloor}\rfloor$, the largest gap for $b=8$ is $\log_2(32/27)$, so $2^{-4\Delta_b}=531441/1048576$; and $7409\sqrt{34}/131072=0.32960$.

## §§1–2

The four $K_Q$; $\int p=1$ over the circle; one date gives $\mu p(0)\phi(0)=K_\alpha$; the two-date maximum $5p(0)/3$ at $z=1-\alpha$ (numerically and by the two jumps); the example after Theorem 4 ($c=4.82<5$, so $q\to\infty$, $d\to1$ and the optimum tends to $d_\infty(2\Phi(\gamma/2)-1)$).

## §3

* The shifted widths: at cut $k+d$ the term $j+e$ has width $2^rW_j$ with $r=\alpha e-d\ge0$, and the residual reading is unchanged, so the successful integers are the same. Disjointness: equal scalar shifts at a common site differ by a multiple of $(b,-a)$, which moves $r$ by a multiple of $Q$.
* (6): the width factors have mean $(1-2^{-B'})/(\alpha\ln2)$ over a period, the Gaussian sum with the prefactor of (7) is $2/\gamma$, and $\gamma\alpha=\mu$. (7): $2e-d=\gamma d+O_M(1)$.
* The comparison with $K_Q$ uses $1-2^{-\min(M,Q)}\ge(1-2^{-M})(1-2^{-Q})$, which holds.
* The log gap on retained paths is at least $(L^{2/3}-\sqrt L\log^2L)/c-\alpha\sqrt L\log L$, so $O(L)$ restarts cost $O(L^{-3})$.
* §3 needs only $R\ge1$. That is what lets §4 apply (8) at $R_*$ and gives the last sentence of Theorem 1 for bounded $R$ too.

## §4 (Astra's first focus point)

* (9): variance $(\alpha^2/4)L/(\mu/2)^2=L/\gamma^2$; the overshoot leaves the gap in $[r_0-1,r_0)$; $2^{2cr_0}=o(R)$ because $r_0\le\sqrt{\log_2R}$.
* (10): the correction is a sum of $\log_2(1+1/(3z))\ge0$ over distinct odd inputs. The octave count has exponents $H(0.6)=0.971$, $0.6\alpha=0.951$ and $\alpha-1=0.585$, so $\delta\approx0.029$.
* **Exceptional probability.** With $v=L_*/c$ and $r_0=L^{1/4}$ the four costs are $O(L^{-5/4})$, $\exp(-\Omega(L^{1/3}))$ (mean excess $L^{2/3}/(2c)$ against standard deviation of order $\sqrt L$), $\exp(-\Omega(L^{1/4}))$ and $2^{O(L^{1/4})}/R_*$. Each is $o(L^{-1/2})$. The requirement $r_0\le\sqrt{\log_2R_*}$ holds since $\log_2R_*\ge L^{2/3}/c-1$.
* **Use of (8) after discarding earlier visits.** Off the exceptional event, a success with $\tau_B\ge t\ge L$ has $\sigma\le\tau_B$, so it is the first visit from $\sigma$. The successes at distinct $y$ are disjoint events, so the exception is paid once: $\sqrt L\,o(L^{-1/2})/K_\infty$. The threshold sites with a later visit have mass $\Pr(\sigma<\infty,\text{orbit from }Y_\sigma\text{ meets }B)\le\Pr(\tau_B<\infty)$. (8) may be restricted to them because its terms are positive parts.

## §§5–6 (second focus point)

* Lattice density $\sqrt L/(\gamma\alpha)=\sqrt L/\mu$ per unit area, so the score $K_\infty2^re^{-v^2/2}$ is the density $\ln2\cdot2^r\phi(v)$ of (9)–(10) times $\mu$. $K_\infty=2\phi(0)A$.
* (12)–(14) and the rectangle limit $\frac{\alpha}{2\epsilon^2}(2\gamma\epsilon\phi(0))(\epsilon\ln2)=K_\infty$.
* **Margin at zero.** For a pair with $r\le0$ every contributing start is at most $N2^r\le N$ exactly, by the sign in (10), so $Nq_y=N'q'_y$ is an identity and not an estimate. The loss is $\sum_y(p_y-p'_y)_+\le1-N/N'$. The lower bound at margin $\lambda$ needs $\rho=r_y(t_y,j_y)-r\ge\lambda-\epsilon>0$; that is the only place a positive margin is used.
* (15) follows from equal total masses and the one-sided bound on a box. The upper envelope: the average over $(2\delta/\alpha+o(1))\sqrt L$ distinct shifts costs $(\alpha/\delta)\,o(1)$.
* **Folded tails.** $r$ falls by $Q$ per retained solution, $b\le Q$ and $Q\ge1$ give $O_h(L^{-1/2})$. The truncated true mass comes from starts through $N_M$ and is bounded by (1) for that sample. There is no circle here: the threshold form of (1) rests on §3 alone.
* **The two nested suprema.** The supremum over pairs inside the sum over sites is paid by $\sum_{y,d,e}E_{y,d,e}=o(1)$ and by uniformity in the selection; the supremum over clocks and readings then costs a factor $M+h+2$ at fixed $M$.
* (16) by vertical sections; $G_\infty$ is the Gamma(3/2) distribution function; the three values 0.0970, 0.1939 and 0.1455; $G_Q(x)/x\to K_Q$ (checked at $x=10^{-6}$ for all four clocks). The lattice pairs of the strip are in bijection with the readings, so (18) needs no rotation rate in the clock.

## §§7–8 (third focus point)

* **(19) with arbitrary delays.** (15) is a total-variation statement, so it survives multiplication by any site factor of modulus one. The model integral gives $e^{-s^2/(2\gamma^2)}$ uniformly in the offset, and this factor never vanishes. Nothing in the argument bounds $a_y$. In both uses the delay is finite off vanishing mass: the band is hit with probability tending to one, and in §8 the delay to the orbit's own minimum is always finite.
* **Normalisation in (20).** $K_\alpha2^{\rm rep}=\mu\,p(\cdot)/\sqrt{2\pi}$ with the representative in $(-\alpha,0]$ below and $(\theta-\alpha,\theta]$ above, and evenness of $\phi$ gives the sign. With equal weights on $h$ dates the middle of (20) is the window probability divided by $d$, so its $o(1)$ is $o(d)$ for the window, however slowly $h$ grows. $h\to\infty$ is needed only for the rotation average.
* Upper half of (3): the exceptional estimate applies since $t-C_0\sqrt L>L-L^{2/3}/2$; projecting $v$ to $[-\gamma C_0,0]$ raises every Gaussian factor.
* **The band (21).** $R_b<R_*$ and the bottom of the band tends to infinity for $t\le cm$. The first visit is squeezed between two entry clocks with the same limit, so it has that limit. An open arc of length $2\Delta_b$ contains one of any $b$ consecutive rotation points, and the drift is $O(b2^{2b}/R_b)$.
* **Lower endpoint and direction at jumps.** The hit phase lies in $(z_*-4\Delta_b,z_*)$, to the left of $z_*$, and $\epsilon_Y\ge0$ moves $z_Y$ further left. Moving left by $\delta\ge0$ multiplies $p$ by at least $2^{-\delta}$ because the jump of $p$ is upward in that direction. So $p(z_Y-i)\ge2^{-4\Delta_b-\epsilon_Y}p(z_*-i)$ for every $i$ at once. The sign is right.
* §8: $\frac\mu h\sum p(z-i)\phi(v+\gamma i/\sqrt L)\to(\Phi(v+\gamma d)-\Phi(v))/d=J_d(-v/\gamma)/d$ since the mean of $p$ is $1/\alpha$.
* **Use of 534 v1 §7.** Checked against the text of §§7.1–7.2 there. The orbit minimum is odd, so its first date is the shortcut clock $V_K$ of display (22) of [7]. Its variance $2\alpha^2/\mu^3$ per unit $m$, divided by $c$, is $\gamma^{-2}$. The limit law of the minimum has total mass one by the $\ell^1$ Cauchy criterion of [7, §7.1], and every component has positive density there.
* **(22)–(23) and the order of limits.** The set of sites with a bounded orbit of minimum at most $H$ is a set of sites. (23): a cycle hit before the minimum precedes it by at most one period; an escaping path cannot meet a far point before its minimum; the offset $j-k$ is unique for each of finitely many pairs of seeds. The large-sample limit is taken at fixed $H$ and $\theta$, which keeps the error $o(d)$ for small $d$; then $H\to\infty$ and $\theta\downarrow0$.
* Wide windows: $u\ge(t-1)/2$, so $u\asymp t\asymp L$ when $u\le cm$; for $u>cm$, $J_d(q)=1-\Phi(\gamma(q-d))+o(1)$ since $q>d/2\to\infty$.

## Remarks, none blocking

1. §8 cites "[7, §§7.1–7.2, (22)]" four lines before the paper's own display (22), and later says "By (22)–(23)". "Display (22) of [7]" would avoid the clash.
2. §8, "The minimum has a limiting probability law on the integers". Both the existence of $d_\infty$ and the step "bound the remaining mass by a constant times $\Pr(M>H)$" rest on no mass being lost. A pointer to the $\ell^1$ Cauchy criterion in [7, §7.1] and to the last paragraph of [7, §7.2] (proportional intervals) would let a reader check the passage from odd classes to all starts without reading [7, §6].
3. §4, "$\log_2R_*\gg L^{2/3}$". For $t\ge cm$ this is $L^{2/3}/c+O(1)$, so $\gg$ means "at least a constant multiple", which is all that is used. "$\ge L^{2/3}/c-1$" would leave no doubt.

## Not checked

* The proof of [1, Theorem 6]; it is used as a statement, as the paper says.
* The supplement's internal comparisons with exhaustive search (250 finite maps, 1,346 cut and delay choices, 4,240 subsets). They replay byte for byte; I did not rederive them.
* Novelty against [2] and [8]–[11]. The statements of [3]–[6], [12] and [13] were not opened; the simple-path count credited to [4] is rederived in the text.
