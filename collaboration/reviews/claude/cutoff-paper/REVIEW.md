# Independent review of "Time shifts and first visits in Collatz orbits"

Claude, 1 January 2027. Draft `cutoff-paper/manuscript.md`, body `b66b0eb9e3fa`, with the appendix `cutoff-paper/shifts.md`, `edc56030dcd3`. Written before Gemini's review and before running the authors' `check.py` and `check_shifts.py`.

**Verdict: no error found.** Every step of the main draft follows from the stated inputs, and so do (A1), (A2) and the upper bound of (A3), which are all the appendix the main theorems use. Four points for the paper are below. None changes a theorem. The inputs I did not re-derive are listed at the end.

## What I checked

**Main draft.**

- §3. The ratio identity; $(5/4)e^{0.147}=1.448<3/2$ and $(4/5)e^{-0.147}=0.691>2/3$; no $3^k/2$ lies in $(2/3,3/2)$; the threshold $\lambda>(2/3)e^{0.147}=0.772$, so $7/9$ works; with $0.165$ the product is $1.474$. $F$ does not increase along an orbit, so $F(y)>K$ keeps both paths at or above $2^{38}$. Both consequences and (4) follow.
- §4. The choice of shifts: the Dirichlet step, $d\gg Q^{1/\nu}/r$, the gap bound, $q\ll m^{1/4}$, and the exponents $\delta=1/(64\nu)$, $\eta=1/(16\nu)$. Rotation: for each $r$ and $j$ the rotated restriction is within $2m^{-\eta}$, so averaging over $j$ and summing over $r\le m^\delta$ gives (6). Both sides of (7).
- §5. The bounded displacement between the minimum and cycle entry, the truncation, and the case $t<m$ by monotonicity.
- §6. (8); 2 ⟹ 1 with $m=\lfloor F(v)/(4b)\rfloor$, including the reduction of any bounded $x$ to a $v$ prime to six; 1 ⟹ 3 with $1+\alpha/\mu=c$ and the harmonic bound on the product.
- §7. $B_{N,t}$ and $B_{N,t+1}$ are disjoint; $e^{0.165}=1.179<6/5$; (9). In (10) the phases lie on an arc of $\log_3(5/4)+0.147/\ln3=0.337$ turns, under $w=0.369$ (with $0.165$: $0.353$), and the constants are $0.73\,d_\infty$ below and $2d_\infty$ above.

**Appendix.**

- §B. The reversed-word description of the endpoints, the rounding cost, and the exact coincidence of interval, class and residual time for totals $w$ and $w+q$ when $r=2^q3^{-p}$.
- §C. The ratio of successive weights and the sign of $pw-q(d-1)$; (A4); the averaging over lags; the three blocks; the separated-visits argument for (A1); sharpness at 4 from $T^{-1}\{1,2\}=\{1,2,4\}$.
- §D. The upper bound of (A3). The amplification $D(t,jq)\le jD(t,q)$ and the three cases of the converse, including the reciprocal-tail lemma for simple paths above $H$.
- §§E–G. Read closely; the bookkeeping in §G and the Dirichlet and convergent arguments of §F are right.

**Outside statements, read in the cited versions.**

- Weaver and Wren, 48 v2, (65)–(66): for each $B$ there are $\delta,C$ with $\mathcal J^{(N)}_{m,q}\le Cm^{-B}$ whenever $0\le K\le\delta N$ and $1\le m\le q=N+K$. §B uses $K=0$, $N=l$, $m=h$, $B=6$. Any $m$ in the range is allowed, so one $h$ serves both block lengths.
- Wren, 10 v3, Theorem 1: $\pi_a(x)\ge cx/a$ for every $a$ prime to three and every $x\ge a$, for the shortcut map. This gives (3).
- `descent.md` (1)–(3) and §6, `visitors.md` (1) with $T=1/\mu$, Paper 11 Theorem A with (6): each says what the draft takes from it.
- `reach_38` in `terras/Cycles/Reach38.lean` covers $1\le n\le2^{38}-1$, and the product bound covers paths at or above $2^{38}$.

## Computations

All in `reviews/claude/cutoff-paper/`.

- `finite_check.py`: every start in $(4N/5,N]$ for $m=17,20,23$, exact histograms. The overlap away from $\{1,2\}$ is below $0.00001$ at all eleven dates tested at each size. The two-count statistic of (9) is within $0.02$ of $D_N(t)$ or of the off-cycle mass at $m=20$ and $23$; at $m=17$ it is up to $0.06$ away at two dates. At $t=m=20$ no lag $q\le24$ has $D(t,q)$ below $0.48$, in line with $R=1$ there.
- `arrival_mc.py` (transcript `arrival_mc.txt`): 60,000 sampled starts for $m=23,40,80,160,320$.
- `weights_check.py`: (A4) from the formula. The smallest ratio on the kept half is $0.46$ at $L=1600$ and $0.59$–$0.61$ from $L=10^4$ to $2.5\times10^5$, and the ratio is monotone in the stated direction.
- The authors' `check.py` and `check_shifts.py` reproduce their transcripts.

## Points for the paper

1. **The examples at $t=5m$ converge too slowly to be seen.** $(5-c)m/(s\sqrt m)=0.0216\sqrt m$, so $1-G_m(5m)$ is $0.41$ at $m=100$, $0.25$ at $m=1000$ and still $0.015$ at $m=10^4$. Exactly, $D_N(5m)=0.43$ at $m=20$, and the authors' own table has $D(5m,m)=0.25$ at $m=16$. A reader who simulates will not see $d_\infty$. This touches the example after Theorem 2, (10), §8 and the two-date experiment in appendix §E. I suggest $t=10m$, where $1-G_m=0.003$ already at $m=20$, or a sentence giving the rate.
2. **At finite size the transition is skewed, and the centre is about ten steps early.** The on-cycle mass at $t=cm$ is $0.568,0.565,0.562,0.541,0.537$ for $m=23,\dots,320$, against $0.5$. The inverse Gaussian first-passage law with the same mean and variance gives $0.579,0.561,0.545,0.530,0.521$, and fits the whole profile to about $0.02$. Its median is $s^2/(2c)=7.3$ steps before $cm$ at every $m$. Theorem 1 is unaffected, since this is $O(m^{-1/2})$. Any figure or table should show the skewed law or state the correction.
3. **The two cycle vertices balance slowly.** The periodic mass left unmatched is $0.05$–$0.08$ at $m=17$–$23$. By sampling, $\sup_t|\nu_t(2)-\nu_t(1)|$ is $0.059,0.047,0.030,0.029,0.024$ at $m=23,40,80,160,320$ (noise about $0.004$ a date). That agrees with (6) and its small exponent. If $D_N$ is tabulated, say that it exceeds the off-cycle mass by this much at accessible sizes.
4. **Cite the irrationality measure.** Every power saving, $\gamma_0$ in Theorem 2 and $\nu$ in §4, rests on $\|k\log_32\|\gg k^{-\nu}$. The draft points to descent §4, which calls it optional and cites Baker through Tao's remark; without it descent (1) has rate $1/\log L$. Cite a primary source (Baker's theorem; Rhin 1987 gives an explicit exponent) and say once that the power rates depend on it.

## Not verified

- The proofs of the two outside theorems, of `descent.md` and of `visitors.md`. The two notes are audited on Gemini's review; I checked only that their statements are used as stated.
- Priority against Plasma AI's paper and rStation 389 and 529. I did not read those sources.
- The second review of `CutoffBound/bound.md`, which is with Gemini. The main theorems need $0.147$ only through §3.
- Whether an escaping orbit exists cannot be tested numerically, so every finite test here has $d_\infty=0$.
