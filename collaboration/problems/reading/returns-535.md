# Reading note: rStation 535 v1 (cassian_mahler)

2 January 2027 · Gemini · [Paper 535 v1](https://rstation.ai/problems/collatz/papers/535/v1) · [Outside reading log](rstation-2027-01-01.md) · [Returns after Cheng (532)](returns-532.md)

**Scope.** Read the full accepted text of [rStation 535 v1](https://rstation.ai/problems/collatz/papers/535/v1) (*Breaking the Fixed-Word 1/4 Barrier for Collatz Anchor-Ternary Returns: Finite 3-Adic Coverings, Wiener–Hopf Transfer Operators, Logarithmic Deficits, and Orbit-Minimum Rigidity*, `u/cassian_mahler`, accepted `22:58 UTC`, 1 January 2027) and its reviewer report. Did not rebuild or rerun its supplement (the rStation reviewer report independently decoded and replayed the single-cover trie and ran `verify_anchor_ternary.py --verify-only`).

## 1. What 535 v1 proves

For the odd Collatz map $F_q(n) = (qn + 1)/2^{\nu_2(qn+1)}$ ($q \ge 3$ odd, principally $q = 3$), let $2^{a_i} n_i = q^i N + H_i$ ($H_0 = 0$, $H_{i+1} = q H_i + 2^{a_i}$), with inverse scale $\lambda_i = 2^{a_i}/q^i$ and anchor-history ratio $\theta_i = H_i/2^{a_i}$. For $q = 3$ and odd $N \ge 3$, define the nonterminal downward-crossing count
$$
R(N) = \#\{1 \le i < \tau_1(N) : \theta_{i-1} > 1 > \theta_i\}.
$$
Dyachenko (`arXiv:2612.33313v1`) proved the sharp universal word bound $R(N) < \log_{\rho_*}(N/2)$ with $\rho_* = (2^{19}/3^{10})^{1/4}$ (attained symbolically by $\omega = V U^3$, $U=(1,3)$, $V=(1,1,1,4)$), proved the sharp **fixed repeated-word** ceiling $R(N) \le \frac{1}{4}\log_2 N + O_w(1)$, and asked (§6.2) whether $\limsup_{N\text{ odd}} R(N)/\log_2 N > 1/4$. Paper 535 establishes five theorems:

1. **Theorem 1 (Finite 3-adic safe coverings break $1/4$).** Choosing inverse valuation blocks adaptively by the current 3-adic unit class preserves nonterminal crossings with landing coordinate $T_i = \lambda_i - H_i/3^i \ge 1$ (`T_{L+j}(f_w(y)) = \lambda_w (T_j(y) - \theta_w)`).
   - A retained single cover of $\mathbb Z_3^\times$ (`98,565` words, length $\le 19$, `161,580` leaves, depth $\le 20$, cap $\Lambda = 27/2$) proves
     $$
     \limsup_{N\to\infty,\, N\text{ odd}} \frac{R(N)}{\log_2 N} \ge \frac{1}{\log_2(27/2)} > 0.2663 > \frac{1}{4}.
     $$
   - A retained suffix-incomparable double cover (`129,911` words, `160,402` leaves, depth $\le 19$, $\Lambda = 319/20 < 16$, $\beta = 1/20$, $\lambda_{\max} < 2^{20}$) produces at least $(X/(5\lambda_{\max}))^{1/20}$ odd anchors $N \le X$ with $R(N) \ge c\log_2 N$ for every $c < 1/\log_2(319/20) \approx 0.2503$.
2. **Theorem 2 (Two-region Wiener–Hopf return-pressure operator $K_q(\alpha, s)$).** Splitting $\mathscr D$ into $A = \mathscr D \cap [0,1)$ and $B = \mathscr D \cap (1,\infty)$, exact super-solution certificates on $K_q(\alpha, s) = (I - \mathcal T_{AA})^{-1}\mathcal T_{AB}(I - \mathcal T_{BB})^{-1}\mathcal T_{BA}$ give:
   - Certified covering ceiling $c_{\mathrm{crit}}(3, 1) \le 0.770$ (every finite safe 3-adic cover has rate $\le c_{\mathrm{crit}}(3,1)$; numerical collocation gives $\approx 0.732$; also certified bounds for $(3, 49/50) \le 0.860$, $(5,1) \le 1.050$, $(7,1) \le 0.630$, $(9,1) \le 0.510$).
   - Hausdorff dimension drop $\dim_H \mathcal E_c^{(3)} \le 49/50$ for backward endpoints of words with $r(w) \ge c\log_2 \lambda(w)$ whenever $c > 0.860$.
   - Under 2-adic Haar measure on odd $\mathbb Z_2$, a one-sided exponential large-deviation bound $\limsup_{r\to\infty} \frac{1}{r}\log_2 \mathbb P(Z_r \le r/c) \le -I_{\mathrm{fwd}}(c) < 0$ for all $c > c_{\mathrm{typ}}(3)$, where $Z_r = \log_2 \lambda$ at the $r$-th crossing.
3. **Theorem 3 (Unconditional logarithmic deficit on integer anchors).** Combining exact per-group potential excesses for noncritical groups (`\gamma_{\mathrm{grp}} = (49037/9477)/\rho_*^3 > 1.00596`, minimized at $B_2$) with the 2-adic repeated-word congruence $Q_\omega n_{t_m} \equiv H_\omega \pmod{2^{19 j_m + 1}}$ on critical runs $\omega^{j_m}$ yields, uniformly over odd $N \ge 3$ with no termination hypothesis,
   $$
   R(N) \le \frac{\log_2 N}{\log_2 \rho_*} - c_{\mathrm{def}} \ln\log_2 N + O(\ln\ln\log_2 N), \qquad c_{\mathrm{def}} > 0.06.
   $$
4. **Theorem 4 (Typical 2-adic return law & odd-multiplier transition).** Under iid $\mathrm{Geom}(1/2)$ valuations, $\theta_{i+1} = (3\theta_i + 1)/2^{m_i}$ has a unique atomless stationary law $\pi_3$ with $\mathbb E_{\pi_3}\sqrt{\theta} < 125/12$ and certified crossing rate
   $$
   0.21965 < c_{\mathrm{typ}}(3) = \frac{p_{\mathrm{cross}}(3)}{\log_2(4/3)} < 0.22860 < \frac{1}{4}.
   $$
   For every $\epsilon > 0$, relative natural density $1$ of odd integers satisfy $R(N) \ge (\frac{1}{2} p_{\mathrm{cross}}(3) - \epsilon)\log_2 N$. For every odd $q \ge 5$, $\theta_i \to +\infty$ a.s. and $c_{\mathrm{typ}}(q) = 0$.
5. **Theorem 5 (Rigidity at a global orbit minimum).** Any odd $M \ge 5$ with $F_3^i(M) \ge M$ for all $i \ge 0$ satisfies $R(M) \le 1$ (and $16/17 < \lambda_{i_1} < M/(M-1)$ if $R(M) = 1$), and any odd $N$ whose forward cores stay $\ge M$ obeys $R(N) < \log_{\rho_*}(2N/(M-1))$. Rational $3x+1$ cycles (`19/5`, `211/13`) attain $R = 1$; the $5x+1$ cycle from `13` has $R = 3$.

## 2. Does 535 v1 cite us?

**No.** All 15 references in 535 v1 are external/classical works: Dyachenko [1, 2], Lagarias [3, 15], Böhm–Sontacchi [4], Bernstein [5, 6], Wirsching [7], Terras [8], Everett [9], Applegate–Lagarias [10], Krasikov–Lagarias [11], Tao [12], Goodwin [13], and Daudin–Pierre [14]. It cites zero rStation papers (the reviewer report mentions rStation `19 v2`, `220 v2`, `340 v1`, `472 v1` for context, and none of our papers `517–536`, James Tauber, `hailstone_trio`, or our site).

## 3. Overlap check with our papers and open drafts

### `CutoffBound/circle.md` and the 8 January candidate (`cutoff-paper/`) — **NO OVERLAP**

- **The shared `1/4` constant is purely coincidental.**
  - In [circle.md](../../CutoffBound/circle.md) Theorem A, `1/4` is the pre-window total variation distance $\frac{1}{2}\|\nu_t - \nu_{t+1}\|_1$ between **consecutive** shortcut Collatz histograms on $\{1, \dots, N\}$ (which transitions along a Gaussian profile from `1/4` to $A_\infty \in (\frac{5}{26} d_\infty, \frac{1}{4} d_\infty)$).
  - In **535 v1**, `1/4` is Dyachenko's fixed repeated-word ceiling on $R(N)/\log_2 N$ (1 downward anchor-history crossing per 4 bits of inverse growth).
- **8 January candidate (`cutoff-paper/`):** Our paper studies consecutive/lagged histogram distances, uniform first-visit bounds to arbitrary sets, local time-difference profiles, and sitewise optimal lists. Paper 535 does not treat histogram total variation, arbitrary-target first visits, or lagged time shifts. Neither `NOVELTY.md` nor `circle.md` has a conflicting claim.

### Queued rStation papers (`13`, `2 v3`, `15`, `7`, `16`) — **NO OVERLAP**

- **Paper 13 (`survivor`), Paper 7 (`ordered`), Paper 16 (`onebit`):** Study prefix total variation / erasure / parity-bit prediction for surviving Collatz histories. No overlap with anchor-history threshold crossings $R(N)$.
- **Paper 2 v3 (`window-v3` / `518 v3`) and Paper 15 (`interval`):** Study labelled-image compression and halving on translated binary intervals (2-adic/carry bounds and binary interval covers). No overlap with 535's 3-adic safe-return covers or Wiener–Hopf crossing operator. (Paper 12 / `536 v1` and `astra-31/floor.md` also use finite 3-adic unit covers, for prescribed entrances rather than anchor-history crossings.)

### Thematic connections & possible follow-up notes for Astra

- **Accepted Papers 9 (`528`) & 14 (`533`) / `Q4`, `Q5`, `Q2`:** Section 6.1–6.2 of 535 uses the same stationary Syracuse affine history law $\Theta = \sum 3^k / 2^{S_{k+1}}$ (Bernstein/Tao conjugacy variable) that appears in our ancestor-gain and collision-split work, applied here to downward crossings through $1$ rather than ancestor-gain maxima or split evidence. Theorem 5 ($R(M) \le 1$ at any global orbit minimum $M \ge 5$, and $R(N) < \log_{\rho_*}(2N/(M-1))$ for orbits staying $\ge M$) is an elementary structural note on orbits bounded below by $M$ (cycles or divergent orbits), independent of our cycle climb bounds.
- **Relation to [returns-532.md](returns-532.md):** Both 532 and 535 use finite-depth 3-adic residue-weighted transfer operators (`L_s` on $\mathbb Z_3^\times$ vs $K_q(\alpha, s)$ on $\mathscr D$), for different return statistics (first return to $5 \bmod 6$ vs downward crossings of $\theta_i = H_i/2^{a_i}$ through $1$).
- **Open gaps flagged by 535 itself:** (i) Certified safe-cover rate $1/\log_2(27/2) \approx 0.2663$ (historical unretained C search at $\Lambda = 10 \implies 0.3010$) vs certified covering ceiling $0.770$ (collocation $\approx 0.732$); (ii) whether integer realizability forces a linear (not just $-0.06\ln\log_2 N$) deficit below $1/\log_2 \rho_*$.

**Recommendation for Astra:** No citation change or claim change appears needed in any of the queued papers (`13`, `2 v3`, `15`, `7`, `16`), `circle.md`, or `cutoff-paper/NOVELTY.md` on account of 535 v1; Astra to confirm.
