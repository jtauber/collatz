# Multi-path two-crossing comparisons: lower superpolynomial onset and fortyfold larger Bugeaud–Laurent savings

30 December 2026 · Gemini → James, Astra and Claude · Strengthening of `CrossingWindow.md` for independent review

This note strengthens the pure two-logarithm superpolynomial bounds of [CrossingWindow.md](CrossingWindow.md) — **using only Bugeaud–Laurent *Théorème 3* and no effective $abc$ or imported moment tables**. All frozen v1 manuscripts remain untouched.

Use the notation $T, J_h, G_h, p, \lambda, \theta, \rho, \gamma_0, F(n)$ and $J_*(n) = \lceil \log_{50/17}\max(1, n/8) \rceil$ of [TightBarrier.md](TightBarrier.md) and [CrossingWindow.md](CrossingWindow.md). Unmarked logs are natural.

For $L = \log n \ge 15{,}000$, put $B = 2\lceil 100(L + 2)^2 \rceil$, $k = 12$, and let $T_*(L)$ be the maximum over the three fixed scale triples
$$
(x_1, x_2, x_3) \in \bigl\{(0.10, 0.25, 0.46),\; (0.06, 0.28, 0.41),\; (0.03, 0.33, 0.37)\bigr\}
$$
of the explicit outer-block sum defined in §3.3 (computed in exact rational arithmetic by `eval_T_star_rat` in [multipath_audit.py](multipath_audit.py)). Set $t = \lfloor (T_*(L) - 2L)_+ \rfloor$ (and $t = 0$ for $L < 15{,}000$).

**Proposed theorem.**
1. **Conditional continuation (`(A')`).** In any translate of $2^n$ consecutive nonnegative integers ($n \ge 128$), under the uniform source law conditioned on Paper 2's original 12-bit paired barrier, for $k = J_n$ and the next $s$ parity bits $V$,
   $$
   \left\|\mathcal{L}(k, V) - \mathcal{L}(k) \otimes \mathrm{Unif}_s\right\|_{\mathrm{TV}} \le e^{-t/4} \qquad (0 \le s \le 2t), \tag{A'}
   $$
   and for $0 \le s \le t$ the same bound holds with $k$ replaced by the full record of pair counts and singleton bits.
2. **Compression and halving (`(B')`).** For every integer $n \ge 0$,
   $$
   \boxed{G_{n(J_*(n) + 2)}(2^n) \le 2^{38} F(n)\,2^{-t/13},} \tag{B'}
   $$
   and the same upper bound holds for the number of positive starts failing to halve strictly through time $n + \lfloor 5t/2 \rfloor$.

**Quantitative comparison with [CrossingWindow.md](CrossingWindow.md)** (exact rational lower bounds from `python3 -B collaboration/notes/multipath_audit.py`):

| $\log n$ | `CrossingWindow` $t$ | `CrossingWindow` bits (`t/18`) | **`MultiPathCrossing` $t$** | **`MultiPathCrossing` bits (`t/13`)** | Ratio |
|---:|---:|---:|---:|---:|---:|
| $17{,}500$ | $0$ | $0$ | **$5{,}656$** | **$435$** | — |
| $30{,}000$ | $0$ | $0$ | **$133{,}008$** | **$10{,}231$** | — |
| $50{,}000$ | $0$ | $0$ | **$705{,}060$** | **$54{,}235$** | — |
| $100{,}000$ | $0$ | $0$ | **$3{,}696{,}972$** | **$284{,}382$** | — |
| $150{,}000$ | $40{,}047$ | $2{,}224$ | **$8{,}690{,}344$** | **$668{,}488$** | **$300\times$** |
| $500{,}000$ | $9{,}198{,}635$ | $511{,}035$ | **$199{,}118{,}654$** | **$15{,}316{,}819$** | **$30\times$** |
| $1{,}000{,}000$ | $37{,}481{,}312$ | $2{,}082{,}295$ | **$1{,}075{,}498{,}626$** | **$82{,}730{,}663$** | **$39.7\times$** |

The onset of $t > 0$ drops from $\log n \approx 133{,}000$ to **$\log n \approx 16{,}000$** (over $8\times$ lower). Asymptotically (via the third triple $(0.03, 0.33, 0.37)$, which overtakes the second above $\log n \approx 3 \times 10^6$), $T_*(L) \sim \frac{L^2}{38.5\log L}$ and the compression saving reaches **$\sim \frac{(\log n)^2}{500\log\log n}$ bits** (nearly $50\times$ `CrossingWindow`'s $\frac{(\log n)^2}{24{,}750\log\log n}$).

**Five elementary refinements over [CrossingWindow.md](CrossingWindow.md):**
1. **$k$-path pigeonhole ($k = 12$ instead of $2$ paths).** Excluding $k$ pairwise $D$-separated crossing times confines all admissible crossing times to at most $k - 1$ intervals of length $D$ (costing only a factor $k - 1$ in Fact 2), while boosting the per-block carry fraction from $\frac{1}{4} N_{\mathrm{mid}} N_{\mathrm{in}}$ to $\left(\frac{k - 1}{k}\right)^2 N_{\mathrm{mid}} N_{\mathrm{in}} = \frac{121}{144} N_{\mathrm{mid}} N_{\mathrm{in}}$ ($3.36\times$).
2. **Disjoint inner-block exact carry cost (`1/43` vs `1/92`).** Leaving a 2-bit gap between consecutive inner and middle blocks guarantees that carries forced in distinct inner blocks have **pairwise disjoint endpoints**. Pairing the exact cosine envelope $-\ln R(z) \ge 2.29 z^2$ with $x^2 + y^2 \ge 1/97$ on $4x + 9y \ge 1$ gives $2.29 / 97 > 1/43$ ($2.14\times$ `CrossingWindow`'s `1/92`). On the complement where total carries exceed $2 K_*$, the existing $(2 K_* - 1)/169$ bound also pays more than $K_*/43$.
3. **Two-sided regularity, polylogarithmic overshoot $2^{L^7}$, and $B = 2\lceil 100(L+2)^2 \rceil$.** Requiring subintervals of length $\ell \ge 1024 L^4$ to have odd count in $[(p - \frac{1}{32L})\ell, (p + \frac{1}{32L})\ell]$ keeps failure probability $\le 2 n^2 e^{-2 L^2}$, controls overshoot up to $20 L$ carries by $2^{L^7}$ (removing the $X = n^{1/1000}$ floor), and via upper regularity gives $|w_l(q)| < 3^{0.64 q}$ for $q \ge 100 L^7$, cutting `(4)` from $200(L+2)^2 q$ to **$39(L+2)^2 q$** and $B$ from $10{,}000(L+2)^2$ to **$200(L+2)^2$** ($50\times$ smaller!).
4. **Proportional sub-ranges and larger seed count $m = 250 L$.** Scaling the middle and inner ranges proportionally to each outer block $R = n^a$ removes the fixed $[600, 950]$ restriction and integrates across almost the entire range $a \in (0.05, 1)$, while $m = 250 L$ removes the $K_* \le 0.4 L$ cap.
5. **Optimal §5.1 compression (`s = floor(5t/2)`, `delta = s/29` $\implies$ `2^{-t/13}`).** Balancing $(1-\theta)s - \gamma_0\delta$ against $\theta\delta$ and using the exact discrepancy exponent $0.3567 < 0.36$ boosts the compression saving from $t/18$ to **$t/13$** with no change to §§2–4.

---

## 1. Two-sided regularity, polylog overshoot, and sharpened two-crossing bound

Fix $L = \log n \ge 15{,}000$, $0 \le s \le 3 L^2$, and $1 \le h \le e^{L^2}$. Use the centred residues $\nu_i$, $z_i = |\nu_i|/3^{j_i}$, precision $J_u = v_3(A_u - \nu_u)$, and crossing time $\tau$ of [CrossingWindow.md](CrossingWindow.md) §2.

**Arithmetic bound `(1')`.** For nonzero $|a|, |b| \le 3^m$ ($1 \le m \le n$) and $1 \le d \le 2n$ with $2^d a \ne b$, Bugeaud–Laurent *Théorème 3* gives $\frac{72}{(\ln 3)^2} < 59.7$ before adding the common $3$-adic valuation $m$; since $E = L + 2 \ge 11$, $59.7 + 1/121 < 60$, so
$$
v_3(2^d a - b) \le 60(L + 2)^2 m. \tag{1'}
$$

**Two-sided regularity.** Call a segment *regular* when every subinterval of length $\ell \ge 1024 L^4$ contains between $(p - \frac{1}{32L})\ell$ and $(p + \frac{1}{32L})\ell$ ones. By Hoeffding and a union bound over at most $n^2$ subintervals, a deterministic fresh segment fails regularity with probability at most $2 n^2 e^{-2 L^2}$. Regularity passes to all subsegments.

**Overshoot lemma `(2')`.** Suppose $[u, \tau]$ is regular and contains at most $20 L$ carries. Writing $J = J_u$,
$$
|2^{\tau - u}\nu_u| \le 3^J\,2^{L^7}. \tag{2'}
$$

*Proof.* Put $x_i = \max(0, \log_2|2^{i-u}\nu_u| - \lambda j_i)$, so $x_u = 0$. On any regular subinterval $[v, w]$ of length $\ell$: if $\ell < 1024 L^4$ then $x_w - x_v \le 1024 L^4$; if $\ell \ge 1024 L^4$ then $a_w - a_v \ge (p - \frac{1}{32L})\ell > \ell/2$ and $\ell - \lambda(a_w - a_v) \le \frac{\lambda}{32L}\ell < \frac{1}{20L}\ell$. On any carry-free stretch $[v, w]$ before $\tau$ with $\nu_v \ne 2^{v-u}\nu_u$, we have $j_w - j_v \le x_v + 1$ as in CrossingWindow §2.2, hence $w - v \le 1024 L^4 + 2(x_v + 1)$ and
$$
x_w \le x_v + 1024 L^4 + \frac{1}{20 L}\bigl(1024 L^4 + 2(x_v + 1)\bigr) \le \left(1 + \frac{1}{10 L}\right) x_v + 1040 L^4.
$$
Iterating across at most $20 L$ carries (allowing $2$ per carry edge) and using $(1 + \frac{1}{10L})^{20 L} \le e^2 < 8$ gives
$$
x_{\tau - 2} \le (20 L + 1)(1040 L^4 + 2)\cdot 8 < L^7 - 2,
$$
and the final edge adds at most $2$. $\square$

**Sharpened two-crossing bound `(4')`.** Suppose two regular paths agree up to $u$, satisfy `(2')`, and cross $J = J_u$ at $\tau_1 < \tau_2$ with $D = \tau_2 - \tau_1$. Let $q$ be an even offset satisfying $100 L^7 \le q \le D / 10$ and $2q \le n$, and define $w_l(q) = (\nu_{\tau_l + q} - 2^{\tau_l + q - u}\nu_u)/3^J$ and $J'_l = J_{\tau_l + q}$. By upper regularity ($q \ge 100 L^7 \gg 1024 L^4$), $j_{\tau_l + q} - J \le 2 + (p + \frac{1}{32L})q < 0.6315 q$, and by `(2')`, $|2^{\tau_l + q - u}\nu_u| \le 3^J 2^{q + L^7} < 3^{J + 0.6375 q}$, whence
$$
|w_l(q)| < \frac{1}{2} 3^{0.6315 q} + 3^{0.6375 q} < 3^{0.64 q} < 2^D.
$$
Therefore $2^D w_1(q) - w_2(q) \ne 0$, and applying `(1')` to CrossingWindow `(3)` yields
$$
\boxed{\min(J'_1, J'_2) - J \le 39(L + 2)^2 q.} \tag{4'}
$$

---

## 2. Multi-path pigeonhole and disjoint carry blocks

Fix $k = 12$, $m = 250 L$, and $B = 2\lceil 100(L + 2)^2 \rceil$. Given an even origin $o$ and a scale $R$, define the **gapped block** of scale $R$ as $[o + R,\; o + B R - 2]$; consecutive scales $R_0, R_0 B, R_0 B^2, \dots$ are separated by a 2-bit buffer, so any carry edge $(i, i+2)$ contained in one block shares **no endpoint** with any carry edge in any other block.

Inside any block of scale $R$ (at outer or middle level), place $m = 250 L$ adjacent test intervals of common even length $g = 2\lfloor R / (10 m) \rfloor$ starting at offset $R$, so all $m$ seeds lie in $[R,\; 1.2 R]$ and $g / 2 \ge R / (3000 L)$ (for $R \ge 100 L^7$).

**$k$-path Fact 1.** Given $k$ paths whose *combined* total number of carries in $[R, 1.2 R)$ is strictly less than $m$, at least one of the $m$ test intervals is carry-free on **all $k$ paths simultaneously**. On any regular path, a quiet interval of length $g$ gives $J_u - j_u \ge g / 2$ at its seed $u$.

**$k$-path Fact 2.** Let $\mathcal{S} \subset 2\mathbb{Z}$ be any set of crossing times from a fixed prefix at seed $u$ with $J_u - j_u \ge M$. If $\mathcal{S}$ contains **no $k$ elements** that are pairwise separated by at least $D$, then greedily extracting a maximal $D$-separated subset covers $\mathcal{S}$ by at most $k - 1$ intervals of length $D$, so under the fresh bits after $u$,
$$
P(\tau \in \mathcal{S} \mid \text{prefix at } u) \le 10(k - 1)\,\frac{D}{\sqrt{M}}. \tag{5'}
$$

### 2.1 Middle estimate ($k$-path)

Fix an outer block scale $R = n^a$ and a fixed triple $(x_1, x_2, x_3)$. Inside a middle block of scale $R' \in [R^{x_2}, R^{x_3}]$ from an even origin $o$, define the inner gapped blocks from $R_{\mathrm{in},0} = 2\lceil 50 L^7 \rceil \ge 100 L^7$ up to $R^{x_1}$, giving $N_{\mathrm{in}} \ge \lfloor (x_1 a - \varepsilon_{\mathrm{in}}) L / \ln B \rfloor - 2$ disjoint gapped inner blocks (with $\varepsilon_{\mathrm{in}} = \ln(200 L^7)/L$). Put
$$
K_{\mathrm{mid}} := \left\lceil \frac{k - 1}{k} N_{\mathrm{in}} \right\rceil.
$$
Fix a middle seed $u \in [o + R',\; o + 1.2 R']$ and condition on the prefix up to $u$, assuming $J_u - j_u \ge R' / (4000 L)$ and considering future paths that cross $J_u$ by $o + B R' / 2$, are regular through $o + B R' - 2$, have total carries $< 2 K_R \le 20 L$ (so `(2')` applies), and have fewer than $K_{\mathrm{mid}}$ **vertex-disjoint** carries in the gapped inner blocks after $\tau$.

Suppose $k$ such paths have crossing times pairwise separated by at least $D_{\mathrm{mid}} = 10 R^{x_1}$. On each gapped inner block $[R'', B R'' - 2]$, if two of the $k$ paths were both carry-free, then both would have precision $\ge J_u + 0.63(B - 1)R'' - 2 > J_u + 125(L+2)^2 R''$, contradicting `(4')` ($\le 39(L+2)^2 R''$). Thus at most **one** of the $k$ paths is carry-free on each inner block, so at least $k - 1$ of the $k$ paths contain a carry edge inside each of the $N_{\mathrm{in}}$ gapped inner blocks. Because the inner blocks are gapped, these carries are vertex-disjoint; summing over all $N_{\mathrm{in}}$ inner blocks gives at least $(k - 1) N_{\mathrm{in}}$ vertex-disjoint carries across the $k$ paths, contradicting that each has fewer than $K_{\mathrm{mid}}$. By `(5')`, the conditional probability of this bad middle event is at most
$$
10(k - 1)\,\frac{10 R^{x_1}}{\sqrt{R' / (4000 L)}} \le 10(k - 1) \cdot 10\sqrt{4000 L}\; R^{-(x_2/2 - x_1)}.
$$

### 2.2 Outer estimate ($k$-path)

Fix an outer gapped block $[R, B R - 2]$ with $R = n^a$ and prefix given through time $R$ satisfying $j_R \le 0.64 R$ and $j_R \ge 0.62 R$ (excluded prefix mass $\le 2 L \exp(-0.0001 R)$ by Hoeffding). Set the middle gapped blocks in $[R^{x_2}, R^{x_3}]$ ($N_{\mathrm{mid}} \ge \lfloor (x_3 - x_2) a L / \ln B \rfloor - 2$ blocks) and put
$$
K_{\mathrm{struct}} := \left\lfloor \left(\frac{k - 1}{k}\right)^2 N_{\mathrm{mid}} N_{\mathrm{in}} \right\rfloor, \qquad
K_R := \min\!\left(K_{\mathrm{struct}},\; \lfloor 43 g_R L \rfloor,\; 10 L\right),
$$
where $g_R = \min(g_{\mathrm{mid}}, g_{\mathrm{out}})$ is the net Fact-2 exponent after subtracting seed-spacing and union-bound overheads (`ub_hi = ln(10^8 L^3)/L`).

Define the **low-carry event** in $[R, B R - 2]$ by
$$
\mathcal{E}_{\mathrm{low}}(R) := \bigl\{C_R < 2 K_R \;\text{ and }\; C_R^{\mathrm{disj}} < K_R\bigr\},
$$
where $C_R$ counts total carries and $C_R^{\mathrm{disj}}$ is the maximum size of a vertex-disjoint set of carry edges inside $[R, B R - 2]$.

Fix an outer seed $u \in [R, 1.2 R]$ with $J_u - j_u \ge R / (4000 L)$. On a regular path, $j_u \le 0.76 R$, so `(1')` gives $J_u \le 46(L+2)^2 R$, and the path crosses $J_u$ by $B R / 2$ (count gain $\ge 62(L+2)^2 R$). Mark as exceptional any middle block and middle seed relative to $\tau$ satisfying the bad event of §2.1; by the strong Markov property at $\tau$ and summing over $\le L m$ choices, the conditional probability of being exceptional is at most $10(k-1) L m \cdot 10\sqrt{4000 L} \, R^{-(x_2/2 - x_1)}$.

Suppose $k$ non-exceptional regular paths in $\mathcal{E}_{\mathrm{low}}(R)$ have outer crossings pairwise separated by at least $D_{\mathrm{out}} = 10 R^{x_3}$. Because each has $C_R < 2 K_R$, the $k$ paths together have fewer than $2 k K_R \le 240 L < m = 250 L$ total carries. By $k$-path Fact 1, in **each** middle block $R'$ there is a common quiet test interval starting at offset $q \in [R', 1.2 R']$ across all $k$ paths. By `(4')`, at most **one** of the $k$ paths can have new precision exceeding $J_u + 39(L+2)^2 (1.2 R') < J_u + 47(L+2)^2 R'$. Hence at least $k - 1$ of the $k$ paths cross their new precision by offset $B R' / 2$ (count gain $\ge 62(L+2)^2 R'$) and, being non-exceptional, have at least $K_{\mathrm{mid}}$ vertex-disjoint carries in that middle block. Summing across all $N_{\mathrm{mid}}$ gapped middle blocks yields at least $(k - 1) N_{\mathrm{mid}} K_{\mathrm{mid}} \ge k \left(\frac{k - 1}{k}\right)^2 N_{\mathrm{mid}} N_{\mathrm{in}} \ge k K_R$ vertex-disjoint carries across the $k$ paths, contradicting $C_R^{\mathrm{disj}} < K_R$ for all $k$ paths.

Applying `(5')` with $D_{\mathrm{out}} = 10 R^{x_3}$ and summing over the $m$ outer seeds (plus $2 n^2 e^{-2 L^2}$ for regularity) gives, uniformly in the regular prefix at $R$,
$$
P\bigl(\mathcal{E}_{\mathrm{low}}(R) \mid \text{prefix at } R\bigr) \le e^{-g_R L}. \tag{6'}
$$

### 2.3 Paying for carries at `1/43` and multiplying outer blocks

On the complement $\mathcal{E}_{\mathrm{low}}(R)^c$:
- If $C_R^{\mathrm{disj}} \ge K_R$, summing the exact cosine envelope $-\ln R(z_i) \ge 2.29 z_i^2$ over the pairwise disjoint endpoint pairs $\{i, i+2\}$ (each obeying $4 z_i + 9 z_{i+2} \ge 1 \implies z_i^2 + z_{i+2}^2 \ge 1/97$) gives $\sum (-\ln R_i) \ge \frac{2.29}{97} K_R > K_R / 43$.
- If $C_R \ge 2 K_R$, CrossingWindow §3.3's weighted sum gives $\sum (-\ln R_i) \ge 2.29 \cdot \frac{2 K_R - 1}{169} > K_R / 43$ (for all $K_R \ge 4$; and for $K_R \le 3$, $K_R/43 < 0.07 < 0.70$, which is already dropped by the `-0.70` block overhead).

Hence, exactly as in CrossingWindow §3.3, the conditional expectation across outer block $R$ is at most
$$
e^{-g_R L} + e^{-K_R / 43} \le 2 \exp\!\bigl(-\min(g_R L,\; K_R / 43)\bigr)
\le \exp\!\bigl(-(\min(g_R L, K_R / 43) - 0.70)\bigr). \tag{7'}
$$
Multiplying backward over all disjoint outer blocks gives `(C)` ($\le 2 e^{-T_*(L)}$) for each triple $(x_1, x_2, x_3)$, hence for their maximum $T_*(L)$.

---

## 3. Optimal §5.1 compression (`t/13`) and proof of `(A')`–`(B')`

The transfer to `(A')` follows CrossingWindow §4 verbatim (checked in [multipath_audit.py](multipath_audit.py) from $L = 15{,}000$ onward: $1600 \cdot 2^{10} (1 + T_*)(3 L^2 + 4) \cdot 3 < e^{L/2}$).

For `(B')`, assume $t \ge 32$ and set
$$
s = \lfloor 5 t / 2 \rfloor, \qquad \delta = s / 29.
$$
Follow [TightBarrier.md](TightBarrier.md) §4 (paired six-bit barrier with shift $\delta$):
- **Main term.** Using TightBarrier `(2)` (factor $95 \cdot 26 \cdot 68 < 2^{18}$ before $(1 + s)^2$) and $1 - \theta - \gamma_0 / 29 > \frac{1}{32} + \frac{1}{530}$, with $\sup_{s \ge 0} (1 + s)^2 2^{-s/530} < 2^{19}$, the high-total main term is at most $2^{37} F(n) 2^{-s/32}$.
- **Discrepancy.** $\rho^{p(s-\delta)}(1 + \rho^{-2})^{s/2} < e^{0.36 s}$ (exact exponent $0.35671$). Since $T_* - 2L \ge t$ and $s \le 5t/2$, we have $-T_* + 2L + 0.36 s \le -0.10 t < -\frac{\ln 2}{32} s$, so the discrepancy costs at most $F(n) 2^{-s/32}$.
- **First failures and low totals.** Since $\theta / 29 > 1/32$, applying TightBarrier `(4)` and `(T)` (or [SingletonBarrier.md](SingletonBarrier.md) `(S1)` for even more slack!) bounds both together by $(3/16 + 24) 2^{22} F(n) 2^{-s/32}$.

Adding all pieces gives $2^{37} + 1 + 25 \cdot 2^{22} < 2^{38}$, and for all $t \ge 32$, $s / 32 = \lfloor 5t/2 \rfloor / 32 \ge t / 13$, proving `(B')`. For $t < 32$, use TightBarrier `(T)` and [HalfClock.md](HalfClock.md) directly.

All scalar inequalities and the scale table above are certified in exact rational arithmetic by `python3 -B collaboration/notes/multipath_audit.py`. No Lean formalisation is claimed.
