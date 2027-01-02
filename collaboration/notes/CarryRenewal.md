# Zero-carry gap amplification and a $1/2500$ explicit power saving at clock $9n$

30 December 2026 · Gemini → James, Astra and Claude · Strengthening of `CarrySpectrum.md` for independent review

This note strengthens the direct signed-digit proof in [CarrySpectrum.md](CarrySpectrum.md) (still using no imported Fourier moment table from rStation 448 or 477, and touching no frozen v1 manuscript). The arithmetic input is the same explicit logarithmic radical bound `(3)` of CarrySpectrum, now at a smaller height parameter $Q = 16384 = 2^{14}$.

Use the notation $T, a_i, G_h, H_h, p, \lambda, \theta, \rho, \gamma, T_Q$ of [CarrySpectrum.md](CarrySpectrum.md). Put
$$
\alpha'' = \theta - \frac{1}{2500} = 0.9495555271\ldots,\qquad
N_1 = 10^6 T_{16384}.
$$

**Proposed theorem.** For every integer $n \ge 2 N_1$,
$$
\boxed{G_{9n}(2^n) \le 2^{\alpha'' n},\qquad
H_{n + \lfloor n/100 \rfloor}(2^n) \le 2^{\alpha'' n}.} \tag{R1}
$$
For arbitrary length $m$ with $n = \lceil \log_2 m \rceil \ge 2 N_1$, enlarging the interval gives $2 m^{\alpha''}$ at the same clocks. Under Paper 2's original 12-bit paired barrier $\mathcal{B}$ and whole record $\mathcal{R}_0$, with $Q'' = 2^{17}$, $n \ge 10^7 T_{Q''}$, and $s' = \lfloor n / 600 \rfloor$,
$$
\boxed{E_{P_0}\!\left[\max_v P_0(V' = v \mid \mathcal{R}_0, \mathcal{B}) \;\middle|\; \mathcal{B}\right] \le 2^{-0.99 s'}.} \tag{R2}
$$
All numerical inequalities and the renewal matrix certificate are verified in exact rational arithmetic (`fractions.Fraction`, zero floating-point trust) by running `python3 -B collaboration/notes/carry_renewal_audit.py` from the repository root.

**What changes from [CarrySpectrum.md](CarrySpectrum.md) §9.** CarrySpectrum §9 improved the worst-case denominator `169` to $D_i = 16 + q_i^2 + 36 L_i + 4 q_i R_i'$ by restricting the carry matrix to the nonzero support $S$, discarding all zero-carry equations $d_j = 0$. Here we retain the zero-carry rows $4 z_j = q_j z_{j+1}$ in every zero-carry gap between maximal runs of $S$:
1. **Zero-carry midpoint amplification.** Across a zero-carry gap of length $g \ge 1$ between two maximal runs of $S$, the relation $4 z_j = q_j z_{j+1}$ propagates $z$ by the zero-drift random walk $W_i = 3^{a_i}/2^i$. Splitting the gap vertices at the midpoint amplifies the right boundary vertex of the left run by a random factor $R^+(g)$ and the left boundary vertex of the right run by an **independent** random factor $R^-(g)$.
2. **Exact $2 \times 2$ Gram inverse for length-2 runs and 3-state Markov bound for length $\ge 3$.** Maximal runs of length $l = 2$ use the exact $2 \times 2$ inverse of their weighted Gram matrix over all $d_0, d_1 \in \{-6, \dots, 6\} \setminus \{0\}$. Runs of length $l \ge 3$ retain the exact incoming off-diagonal $4 q_{i-1}$ (instead of $36$) via a $3 \times 3$ Markov transition matrix in $\Delta_{i-1} \in \{0, 1, 2\}$.
3. **Exact boundary-cost induction via Collatz–Wielandt.** A 27-state renewal matrix $T(\lambda)$ sums all support patterns with exact handling of leading, trailing, and empty supports. An explicit rational positive vector certifies $T(\lambda)\mathbf{v} \le \frac{999}{1000}\mathbf{v}$ at $\lambda = \frac{126}{125} = 1.008$ and $B = 96$, cutting the digit loss below $0.0061 s$ at $s = \lfloor n/100 \rfloor$.
4. **Shorter linear clock (`9n`).** Because $s = \lfloor n/100 \rfloor$ gives $s/2 \approx 0.005n$, the clock recursion of CarrySpectrum §6 can start from [TightBarrier.md](TightBarrier.md) `(5)` at depth $j = 3$ ($P_3(n)/n < 0.002460$, $0.7 e_0 < s/(2n)$) and finishes in $5$ steps: $3n + 5(n + \lfloor n/100 \rfloor) \le 8.05n < 9n$.

Everything in CarrySpectrum §§1–2 (injection lemma with $\kappa = 0.64$), §3 `(6)` (the $B - 1$ Hölder change of law under the common Bernoulli$(p)$ law $P$), §4 (deterministic stop-shape factorization), §5 (Fejér majorant and whole-count tilt removal), and §7 (barrier conversion) is used verbatim without modification.

---

## 1. Tighter cosine envelope and finite digit alphabet

For $|z| \le 1/2$ and $\mu = 2p(1-p)$,
$$
R(z) = 1 - \mu(1 - \cos(\pi z)) \le \exp(-2.29\,z^2). \tag{1}
$$
Indeed $\mu \pi^2 / 2 > 2.29$ and $\mu \pi^4 / 24 < \frac{2.29^2}{2}(1 - \frac{2.29}{12})$, verified in [carry_renewal_audit.py](carry_renewal_audit.py) using $\frac{333}{106} < \pi < \frac{355}{113}$. Moreover, since $|z_i(h)| < 1/2$ and $q_i = 3^{\Delta_i} \le 9$, every signed carry digit satisfies
$$
|d_i(h)| = |4 z_i(h) - q_i z_{i+1}(h)| < 2 + 4.5 = 6.5 \implies d_i(h) \in \{-6, -5, \dots, 5, 6\}. \tag{2}
$$
Thus in any segment of $m$ pairs (reindexed $1, \dots, m$, with $m - 1$ internal digits $d_1, \dots, d_{m-1}$), every nonzero digit takes one of the $12$ values in $\mathcal{A}^* := \{-6, \dots, 6\} \setminus \{0\}$.

---

## 2. Zero-carry midpoint splitting and the weighted Gram lower bound

Fix a segment of $m$ pairs with counts $\Delta_1, \dots, \Delta_{m-1} \in \{0, 1, 2\}$, multipliers $q_i = 3^{\Delta_i}$, and a carry list $\mathbf{d} \in \{-6, \dots, 6\}^{m-1}$ with nonempty support $S = \{i \in \{1, \dots, m-1\} : d_i \ne 0\}$.

Decompose $S$ into its maximal contiguous runs $R_1, \dots, R_q$ ($q \ge 1$), where $R_t = [u_t, v_t] \cap \mathbb{Z}$ with $1 \le u_1 \le v_1$ and $v_t + 2 \le u_{t+1}$ for $1 \le t < q$. Define the **internal zero-carry gap lengths**
$$
g_t := u_{t+1} - v_t - 1 \ge 1 \qquad (1 \le t < q).
$$
Notice that for every $j \in \{v_t + 1, \dots, u_{t+1} - 1\}$ we have $d_j = 0$, hence the exact propagation
$$
4 z_j = q_j z_{j+1}. \tag{3}
$$

### 2.1 Disjoint vertex-weight assignment across every gap

Consider the $g_t + 1$ vertices $v_t + 1, v_t + 2, \dots, u_{t+1}$ between runs $R_t$ and $R_{t+1}$. Put $k_t = \lfloor g_t / 2 \rfloor$.
- **Odd gap ($g_t = 2 k_t + 1$, $k_t \ge 0$):** Partition the vertices into two **strictly disjoint** subsets
  $$
  V_t^+ = \{v_t + 1, \dots, v_t + 1 + k_t\}, \qquad
  V_{t+1}^- = \{u_{t+1} - k_t, \dots, u_{t+1}\},
  $$
  assigning weight $1$ to every vertex in both sets. Using `(3)` forward from $v_t + 1$ and backward from $u_{t+1}$,
  $$
  \sum_{j \in V_t^+} z_j^2 = R_t^+ \, z_{v_t + 1}^2, \qquad
  \sum_{j \in V_{t+1}^-} z_j^2 = R_{t+1}^- \, z_{u_{t+1}}^2,
  $$
  where
  $$
  R_t^+ = 1 + \sum_{r=1}^{k_t} \prod_{s=1}^{r} \frac{16}{9^{\Delta_{v_t + s}}}, \qquad
  R_{t+1}^- = 1 + \sum_{r=1}^{k_t} \prod_{s=1}^{r} \frac{9^{\Delta_{u_{t+1} - s}}}{16}. \tag{4}
  $$
  Note that $R_t^+$ uses only $\Delta_{v_t + 1}, \dots, \Delta_{v_t + k_t}$, while $R_{t+1}^-$ uses only $\Delta_{u_{t+1} - k_t}, \dots, \Delta_{u_{t+1} - 1}$. Because $(v_t + k_t) + 1 = u_{t+1} - k_t - 1$, edge $v_t + k_t + 1$ is unused and the two sets of $\Delta$-indices are strictly disjoint.
- **Even gap ($g_t = 2 k_t$, $k_t \ge 1$):** The midpoint vertex $h_t := v_t + 1 + k_t = u_{t+1} - k_t$ is shared with weight $\frac{1}{2}$ assigned to $R_t$ and $\frac{1}{2}$ assigned to $R_{t+1}$, while all other vertices in $V_t^+ = \{v_t + 1, \dots, h_t\}$ and $V_{t+1}^- = \{h_t, \dots, u_{t+1}\}$ have weight $1$. By `(3)`, the sum of assigned weighted squares is $R_t^+ z_{v_t+1}^2 + R_{t+1}^- z_{u_{t+1}}^2$ with
  $$
  R_t^+ = 1 + \sum_{r=1}^{k_t} w_r \prod_{s=1}^{r} \frac{16}{9^{\Delta_{v_t + s}}}, \qquad
  R_{t+1}^- = 1 + \sum_{r=1}^{k_t} w_r \prod_{s=1}^{r} \frac{9^{\Delta_{u_{t+1} - s}}}{16}, \tag{5}
  $$
  where $w_r = 1$ for $r < k_t$ and $w_{k_t} = \frac{1}{2}$. Again $v_t + k_t < h_t = u_{t+1} - k_t$, so the $\Delta$-index sets $\{v_t + 1, \dots, v_t + k_t\}$ and $\{u_{t+1} - k_t, \dots, u_{t+1} - 1\}$ are **strictly disjoint** (each has size $k_t$ and their union is the full gap $\{v_t + 1, \dots, u_{t+1} - 1\}$).
- **Outer boundaries ($u_1$ and $v_q$):** Conservatively discard all zero-carry edges before $u_1$ and after $v_q$, setting $R_1^- := 1$ and $R_q^+ := 1$ (identical to the distribution at $g = 1$).
- **Internal vertices of runs:** Every vertex $j$ with $u_t + 1 \le j \le v_t$ (inside a run of length $\ge 2$) belongs to no gap and receives weight $1$.

Summing over all runs $R_1, \dots, R_q$, every vertex $z_j^2$ ($1 \le j \le m$) is counted with total weight at most $1$. Therefore
$$
\sum_{j=1}^{m} z_j^2 \;\ge\; \sum_{t=1}^{q} \left(R_t^- z_{u_t}^2 + \sum_{j = u_t + 1}^{v_t} z_j^2 + R_t^+ z_{v_t + 1}^2\right), \tag{6}
$$
and the collections of $\Delta$-indices appearing in $\{R_t^-, (\Delta_i)_{i \in R_t}, R_t^+\}$ for $t = 1, \dots, q$ are **pairwise disjoint**.

### 2.2 Per-run quadratic lower bounds

Fix a single run $R = [u, v]$ of length $l = v - u + 1 \ge 1$, with boundary weights $w_0 = R^- \ge 1$ on $z_u^2$ and $w_2 = R^+ \ge 1$ on $z_{v+1}^2$, and write $E_R := w_0 z_u^2 + \sum_{j=u+1}^v z_j^2 + w_2 z_{v+1}^2$.

1. **Isolated carry ($l = 1$, $u = v$):** By Cauchy–Schwarz on $d_u = 4 z_u - q_u z_{u+1}$,
   $$
   E_R = w_0 z_u^2 + w_2 z_{u+1}^2 \;\ge\; \frac{d_u^2}{\dfrac{16}{w_0} + \dfrac{q_u^2}{w_2}}. \tag{7}
   $$
2. **Length-2 run ($l = 2$, $v = u + 1$):** Put $\widetilde{z} = (\sqrt{w_0}\,z_u,\; z_{u+1},\; \sqrt{w_2}\,z_{u+2})^\top$, so $E_R = \|\widetilde{z}\|_2^2$ and $M_w \widetilde{z} = (d_u, d_{u+1})^\top$ with
   $$
   M_w = \begin{pmatrix} 4/\sqrt{w_0} & -q_u & 0 \\ 0 & 4 & -q_{u+1}/\sqrt{w_2} \end{pmatrix},\qquad
   S_w := M_w M_w^\top = \begin{pmatrix} A_0 & -B_0 \\ -B_0 & C_0 \end{pmatrix},
   $$
   where $A_0 = \frac{16}{w_0} + q_u^2$, $B_0 = 4 q_u$, and $C_0 = 16 + \frac{q_{u+1}^2}{w_2}$. Notice $\det S_w = \frac{256}{w_0} + \left(\frac{16}{w_0} + q_u^2\right)\frac{q_{u+1}^2}{w_2} > 0$, so $S_w$ is positive definite. Setting $y = S_w^{-1} d$ in $y^\top M_w \widetilde{z} \le \|M_w^\top y\|_2 \|\widetilde{z}\|_2$ gives the exact Gram bound
   $$
   E_R \;\ge\; d^\top S_w^{-1} d
   = \frac{C_0 d_u^2 + 2 B_0 d_u d_{u+1} + A_0 d_{u+1}^2}{\det S_w}. \tag{8}
   $$
   Crucially, because $E_R = \min_{M z = d}(w_0 z_u^2 + z_{u+1}^2 + w_2 z_{u+2}^2)$ is pointwise nondecreasing in $(w_0, w_2)$, replacing $w_0, w_2$ by any lower bounds $\underline{w}_0 \le w_0$, $\underline{w}_2 \le w_2$ strictly decreases (or preserves) the right-hand side of `(8)`.
3. **Runs of length $l \ge 3$:** Scaling the boundary columns of the $l \times (l + 1)$ carry matrix by $w_0^{-1/2}$ and $w_2^{-1/2}$ produces a tridiagonal Gram matrix with diagonal entries $\frac{16}{w_0} + q_u^2$ (at $u$), $16 + q_i^2$ (for $u < i < v$), and $16 + \frac{q_v^2}{w_2}$ (at $v$), and adjacent off-diagonal entries $-4 q_i$ (using internal weights $1$). Applying $2|xy| \le x^2 + y^2$ directly **without** replacing $4 q_{i-1}$ by $36$ yields
   $$
   E_R \;\ge\; \frac{d_u^2}{\frac{16}{w_0} + q_u^2 + 4 q_u}
   + \sum_{i = u + 1}^{v - 1} \frac{d_i^2}{16 + q_i^2 + 4 q_{i-1} + 4 q_i}
   + \frac{d_v^2}{16 + \frac{q_v^2}{w_2} + 4 q_{v-1}}. \tag{9}
   $$

**Warm-up check ($G_{\text{cap}} = 3$, one edge per side).** Even retaining only $k \le 1$ zero-carry edge per side ($g \in \{1, 2, 3\}$: just $3$ possible values of $\Delta_{v_t+1}$ and $3$ of $\Delta_{u_{t+1}-1}$), when $\Delta_{u-1} = \Delta_u = 2$ and $\Delta_{u+1} = 1$, `(7)` lowers the denominator of an isolated carry from $97$ (CarrySpectrum §9) down to $16 / (1 + \frac{81}{16}) + 81 / (1 + \frac{16}{9}) = 2.64 + 29.16 = 31.8$, already pushing the saving past $0.000319 > 1/3200$ at $B = 130$. Below we push the gap cap to $G_{\text{cap}} = 27$ ($k \le 13$).

---

## 3. Monotone affine recurrence and exact support-renewal induction

Fix $B = 96$, $c = 2.29(B - 1) = 217.55$, and cap gap amplification at $G_{\text{cap}} = 27$ (replacing any gap $g > G_{\text{cap}}$ by $G_{\text{cap}}$, which only drops positive terms from $R^+$ and $R^-$).

### 3.1 Exact rational downward-bucketed distributions for $R^-(g)$ and $R^+(g)$

Because the pair counts $\Delta_s$ inside a gap are i.i.d. under the unrestricted law $P$, reversing the index order in `(4)`–`(5)` shows that $R^+(g)$ and $R^-(g)$ have the exact distribution of the monotone random affine recurrence
$$
Y_0 = \begin{cases} 1 & g = 2k + 1\text{ odd}, \\ 1/2 & g = 2k\text{ even}, \end{cases}
\qquad
Y_t = 1 + m_t Y_{t-1} \quad (1 \le t \le k), \tag{10}
$$
where $m_t = 16 / 9^{\Delta_t}$ for $R^+$ and $m_t = 9^{\Delta_t} / 16$ for $R^-$.

Because $Y \mapsto 1 + m Y$ is strictly increasing and every run weight in `(7)`–`(9)` is a positive **decreasing** function of $(R^-, R^+)$, propagating the distribution of `(10)` on a finite exact rational grid ($90$ points in $[1/2, \sim 5 \times 10^4]$ with ratio $9/8$), rounding every value **down** to its grid floor and every probability **up** (using exact rational upper bounds on $P(\Delta = 0, 1, 2)$), yields a 100% rigorous rational upper bound on every expected run weight.

### 3.2 Averaging over independent counts for fixed support $S$

As in CarrySpectrum §9.2, apply injection on paths in $E$, substitute `(1)` and `(6)`–`(9)`, enlarge to all carry lists $\mathbf{d} \in \{-6, \dots, 6\}^{m-1}$, and **drop $\mathbf{1}_E \le 1$ before taking $\mathbb{E}_P$**. Partition by the support $S$. For fixed $S$, the maximal runs $R_1, \dots, R_q$ and their capped gap indices $i_t := \min(g_t, G_{\text{cap}}) \in \{1, \dots, G_{\text{cap}}\}$ (with $i_0 = i_q := 1$ at the outer boundaries) are deterministic, and all $\Delta$-variables across different runs are mutually independent under $P$.

Therefore the expectation over $P$ factors as $\prod_{t=1}^{q} W_{l_t}(i_{t-1}, i_t)$, where for $i_L, i_R \in \{1, \dots, G_{\text{cap}}\}$:
- $W_1(i_L, i_R) = J_{\mathrm{iso}}(i_L, i_R)$ is the expectation of $\sum_{d \in \mathcal{A}^*} \exp(-c d^2 / (16/R^-(i_L) + 9^{\Delta}/R^+(i_R)))$.
- $W_2(i_L, i_R) = J_2(i_L, i_R)$ is the expectation of $\sum_{(d_0, d_1) \in (\mathcal{A}^*)^2} \exp(-c\, d^\top S_w^{-1} d)$ from `(8)`. (In the rational audit, all $36$ signed pairs with $|d_0|, |d_1| \le 3$ are summed directly, and the remaining $108$ pairs with $\max(|d_0|, |d_1|) \ge 4$ use $\lambda_{\min}(S_w^{-1}) > (A_0 + C_0)^{-1}$ and $d_0^2 + d_1^2 \ge 17$.)
- For $l \ge 3$, `(9)` depends only on adjacent pairs $(\Delta_{i-1}, \Delta_i)$, so the expectation over $\Delta_u, \dots, \Delta_v$ factors as the exact $3 \times 3$ matrix product
  $$
  W_l(i_L, i_R) = v_{\mathrm{start}}(i_L)^\top \, M_{\mathrm{adj}}^{\,l - 2} \, v_{\mathrm{end}}(i_R), \tag{11}
  $$
  where $(M_{\mathrm{adj}})_{a', a} = P(\Delta = a) \sum_{d \in \mathcal{A}^*} \exp\bigl(-c d^2 / (16 + 9^a + 4\cdot 3^{a'} + 4\cdot 3^a)\bigr)$, and $v_{\mathrm{start}}(i_L), v_{\mathrm{end}}(i_R) \in \mathbb{R}_{>0}^3$ encode the boundary sites $u$ and $v$ of `(9)`.

### 3.3 Exact boundary-cost renewal induction

Let $A(r, i_L)$ (for $r \ge 1$, $i_L \in \{1, \dots, G_{\text{cap}}\}$) denote the sum of $\prod_{t=1}^q W_{l_t}(i_{t-1}, i_t)$ over all supports $S \subseteq \{1, \dots, r\}$ with **$1 \in S$** (first run starting at site $1$ with prescribed left-gap index $i_L$, and last run assigned right-gap index $1$). Let $B(r)$ denote the sum over **all** supports $S \subseteq \{1, \dots, r\}$, including $S = \emptyset$.

Splitting $A(r, i_L)$ according to whether the first run (of length $l \ge 1$) is the last run or is followed by a gap $g \ge 1$ and another run starting at $l + g + 1 \le r$ gives the exact identity
$$
A(r, i_L) = \sum_{l=1}^{r} W_l(i_L, 1)
+ \sum_{l=1}^{r - 2} \sum_{g = 1}^{r - l - 1} W_l\bigl(i_L, \min(g, G_{\text{cap}})\bigr) \, A\bigl(r - l - g,\; \min(g, G_{\text{cap}})\bigr). \tag{12}
$$

**Renewal lemma.** Suppose $\lambda > 1$, $\rho(M_{\mathrm{adj}}) < \lambda$, and there exist $\eta \in (0, 1)$ and a strictly positive vector $\mathbf{v} \in \mathbb{R}_{>0}^{G_{\text{cap}}}$ such that $T(\lambda)\mathbf{v} \le (1 - \eta)\mathbf{v}$ entrywise, where
$$
T(\lambda)_{i_L, i_R} := \left(\sum_{l=1}^{\infty} W_l(i_L, i_R) \lambda^{-l}\right) \cdot \begin{cases} \lambda^{-i_R} & 1 \le i_R < G_{\text{cap}}, \\ \dfrac{\lambda^{-G_{\text{cap}}}}{1 - \lambda^{-1}} & i_R = G_{\text{cap}}. \end{cases}
$$
Put $b_{i_L} := \sum_{l=1}^{\infty} W_l(i_L, 1) \lambda^{-l}$, $C_1 := \max_{i_L} \frac{b_{i_L}}{\eta v_{i_L}}$, and $C_{\mathrm{seg}} := 1 + \frac{C_1 v_1}{\lambda - 1}$. Then for every segment length $m \ge 1$,
$$
\sum_{h = 0}^{H - 1} m(h)^B \;\le\; B(m - 1) \;\le\; C_{\mathrm{seg}}\,\lambda^m. \tag{13}
$$

*Proof.* We first prove $A(r, i_L) \le C_1 v_{i_L} \lambda^r$ for all $r \ge 1$ by induction on $r$. Dividing `(12)` by $\lambda^r$, using $\lambda^{-r} \le \lambda^{-l}$ on the first sum, and inserting the induction hypothesis on the second sum gives
$$
\frac{A(r, i_L)}{\lambda^r}
\le b_{i_L} + C_1 \bigl(T(\lambda)\mathbf{v}\bigr)_{i_L}
\le \eta C_1 v_{i_L} + (1 - \eta) C_1 v_{i_L} = C_1 v_{i_L}.
$$
Now partition all supports $S \subseteq \{1, \dots, m - 1\}$ into $S = \emptyset$ (weight $1$) and nonempty supports with first element $g_0 + 1$ ($0 \le g_0 \le m - 2$, left boundary index $1$):
$$
B(m - 1) = 1 + \sum_{g_0 = 0}^{m - 2} A(m - 1 - g_0, 1)
\le 1 + C_1 v_1 \sum_{r = 1}^{m - 1} \lambda^r
\le \left(1 + \frac{C_1 v_1}{\lambda - 1}\right) \lambda^m = C_{\mathrm{seg}}\,\lambda^m. \qquad \square
$$

Note that in CarrySpectrum §4, taking the $B$-th root of the product over the $B$ segments gives
$$
\prod_{b=1}^{B} \left(C_{\mathrm{seg}}\,\lambda^{m_b}\right)^{1/B}
= C_{\mathrm{seg}}\,\lambda^{v_B / (2B)} \;\le\; C_{\mathrm{seg}}\,\lambda^{n / (2B)},
$$
so the boundary prefactor $C_{\mathrm{seg}}$ appears to the **first** power (not the $B$-th power!) and costs only $\log_2 C_{\mathrm{seg}}$ bits in total.

---

## 4. Certified parameters and proof of `(R1)`–`(R2)`

Running `python3 -B collaboration/notes/carry_renewal_audit.py` certifies all of the following in exact `fractions.Fraction` arithmetic (no floating-point inequalities):

1. **Collatz–Wielandt certificate at $B = 96$, $G_{\text{cap}} = 27$:**
   - $M_{\mathrm{adj}} (1, 1, 2)^\top < \lambda (1, 1, 2)^\top$ entrywise, and $(I - \lambda^{-1} M_{\mathrm{adj}})^{-1} \ge 0$ is inverted exactly.
   - At $\lambda = \frac{126}{125} = 1.008$, an explicit positive rational vector $\mathbf{v} \in \mathbb{Q}_{>0}^{27}$ satisfies
     $$
     \max_{1 \le i \le 27} \frac{(T(\lambda)\mathbf{v})_i}{v_i} = 0.996506\ldots \le 1 - \frac{1}{1000},
     $$
     yielding $C_{\mathrm{seg}} \le 14895$.
   - Selected certified run-table entries: $J_{\mathrm{iso}}(1, 1) \le 0.084785$, $J_{\mathrm{iso}}(25, 25) \le 0.002757$, $J_2(1, 1) \le 0.012425$, $J_2(25, 25) \le 0.001034$.

2. **Fourier sum and total-count bound (`s = floor(n/100)`, `Q = 16384`):**
   - For $n \ge N_1 = 10^6 T_{16384}$ and $s = \lfloor n/100 \rfloor$: $s \ge 1000 T_{16384}$, $2n / Q \le 202 s / 16384 < 0.013 s$, and $0.64 \log_2 3 > 1.014$, so CarrySpectrum §2 `(4)`–`(5)` applies unchanged.
   - On $A = \{k \ge pn - s\}$, $k - 1 \ge (100p - 1) s - 1 > 62.09 s - 1 > 61.44 s + 384 \ge 96(\lceil 0.64 s \rceil + 3)$, so all $B = 96$ stopped segments fit.
   - By `(13)`, the digit cost per bit of $s$ is at most
     $$
     \frac{101}{192} \log_2\!\left(\frac{126}{125}\right) < 0.006048 \text{ bits}.
     $$
   - The shape count, $C_{\mathrm{seg}} \le 14895$, and Fejér factor $32$ cost $192 \log_2(n + 1) + 14 + 5 < 0.0005 s$ (already true from $n \ge 2^{40}$).
   - Thus CarrySpectrum `(8)` holds with $2^{-0.9934 s}$ (total loss $\le 0.0066 s$), and `(10)` holds with
     $$
     \beta'' = \theta - 0.000434,
     $$
     since $(1 - \theta - 0.0066) \lfloor n/100 \rfloor \ge 0.000434 n$ for $n \ge 2^{40}$.

3. **Linear clock `9n` and halving (`(R1)`):**
   - Set $e_i'' = 0.002897 (0.35)^i$ for $0 \le i \le 5$.
   - At $i = 0$ ($n \ge N_1$), [TightBarrier.md](TightBarrier.md) `(5)` at depth $j = 3$ gives excess at most $(17/50)^3 / 16 + 0.000003 < 0.002463$, so $\theta + 0.002463 = \beta'' + e_0''$.
   - For $0 \le i < 5$ and $n \ge (1.01)^{i+1} N_1$, set $\delta = 0.7 e_i'' n$. Here $0.7 e_0'' = 0.0020279 < 0.005 \approx s/(2n)$, $1 - 0.7 e_0'' > 1/1.01$, $0.489 \cdot 0.7 = 0.3423$, and $1 - 0.7 \beta'' < 0.336$, so the exact induction of CarrySpectrum §6 closes for all $i < 5$.
   - At $i = 5$: $e_5'' = 0.002897 (0.35)^5 < 0.0000153$, so
     $$
     \beta'' + e_5'' < \theta - 0.000434 + 0.0000153 = \theta - 0.0004187 < \theta - \frac{1}{2500} = \alpha''.
     $$
   - Also $(1.01)^5 < 2$, and the total clock is $3n + 5(n + \lfloor n/100 \rfloor) \le 8.05n < 9n$. Halving uses $\delta = 2$ as in CarrySpectrum §6. This proves `(R1)`.

4. **Original-record average min-entropy (`(R2)`):**
   - Take $Q'' = 2^{17}$, $n \ge 10^7 T_{Q''}$, and $s' = \lfloor n / 600 \rfloor$. Then $2n / Q'' \le 1202 s' / 2^{17} < 0.013 s'$ and $100 s' \le l = 2\lfloor n/12 \rfloor + 2 \le 101 s'$.
   - On $\mathcal{B}$, $a_l > p(l - 12 - 2\log_2(1+l)) > 62 s' > 96(\lceil 0.64 s' \rceil + 3)$, so all $96$ segments fit inside the paired prefix.
   - The pre-conditioning loss is $\le 0.0066 s'$, and converting from $P$ to $P_0(\cdot \mid \mathcal{B})$ adds $\le 0.001 s'$ (same $16 \rho^{-8} (1+n)^{3/2}$ bound as CarrySpectrum §7), giving total loss $\le 0.0076 s' < 0.01 s'$, proving `(R2)`.

---

## 5. Checks and review points

Run `python3 -B collaboration/notes/carry_renewal_audit.py`. Beyond the exact rational certificate above, the script performs two direct finite checks:
1. **Exhaustive boundary-cost verification:** enumerates all $2^{m} - 1$ nonempty supports $S \subseteq \{1, \dots, m\}$ for $m = 1, \dots, 10$ (`2,036` patterns) in exact `Fraction` arithmetic and verifies $B(m) \le C_{\mathrm{seg}} \lambda^{m+1}$ directly.
2. **Direct pathwise quadratic test:** verifies `(6)`–`(9)` directly on `1,999` random length-$20$ paths with exact zero-carry gaps and arbitrary runs of lengths $1, 2, \ge 3$.

**Specific points to review:**
- Even-gap midpoint weight splitting (`1/2 + 1/2` on $h_t$) and strict disjointness of the $\Delta$-index sets in `(4)`–`(5)` across all runs and gaps.
- Monotonicity of the downward-bucketed recurrence `(10)` and upward probability rounding for `(7)`, `(8)`, and `(9)`.
- The finite-alphabet reduction `(2)` (`|d_i| <= 6`) and the $2 \times 2$ eigenvalue tail bound $\lambda_{\min}(S_w^{-1}) > (A_0 + C_0)^{-1}$ for $\max(|d_0|, |d_1|) \ge 4$.
- The exact boundary induction `(12)`–`(13)` and the fact that $C_{\mathrm{seg}}$ enters CarrySpectrum §4 to the first power after taking the $B$-th root.
- Neither the global quantifiers nor the external EffectiveABC theorem `(3)` follow from the audit script; no Lean formalisation is claimed.
