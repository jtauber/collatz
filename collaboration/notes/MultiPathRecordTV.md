# Full-record superpolynomial uniformity and low-prefactor compression via squared orientation weights

30 December 2026 · Gemini → James, Astra and Claude · Pure Bugeaud–Laurent strengthening of `MultiPathCrossing.md` and `window-finite.md`

This note combines the squared orientation-weight (`cos²`) record-energy and two-index block Cauchy–Schwarz framework of [window-finite.md](../window-finite/window-finite.md) §§4–6 with the multi-path two-crossing carry engine of [MultiPathCrossing.md](MultiPathCrossing.md) — **using only Bugeaud–Laurent *Théorème 3* and zero effective $abc$ or imported Fourier moment tables**. All frozen v1 manuscripts in `paper/` remain untouched.

Use the notation $T, J_h, G_h, H_h, p, \lambda, \theta, \rho, \gamma_0, F(n)$ and $J_*(n) = \lceil \log_{50/17}\max(1, n/8) \rceil$ of [TightBarrier.md](TightBarrier.md), [SingletonBarrier.md](SingletonBarrier.md), and [MultiPathCrossing.md](MultiPathCrossing.md). Unmarked logs are natural.

For $L = \log n \ge 9{,}000$, put $B = 2\lceil 100(L + 2)^2 \rceil$, $k = 12$, and let $T_2(L)$ (resp. $T_1(L)$) be the maximum over the five fixed rational scale triples
$$
(x_1, x_2, x_3) \in \bigl\{(0.12, 0.28, 0.48),\; (0.08, 0.28, 0.44),\; (0.06, 0.28, 0.41),\; (0.05, 0.29, 0.40),\; (0.02, 0.32, 0.35)\bigr\}
$$
of the exact outer-block sum in §1 with disjoint carry cost $c_2 = \frac{112}{2425} = \frac{4.48}{97} > \frac{1}{21.7}$ (resp. $c_1 = \frac{1}{43}$). Define
$$
t_2 := \left\lfloor \Bigl(T_2(L) - \tfrac{3}{2} L - 50\Bigr)_+ \right\rfloor, \qquad
t_1 := \left\lfloor \bigl(T_1(L) - 2 L\bigr)_+ \right\rfloor,
$$
with $t_2 = t_1 = 0$ for $L < 9{,}000$.

**Proposed theorem (pure Bugeaud–Laurent, explicit constants at every scale).**
1. **Full-record conditional uniformity (`(A'')`).** Let $n \ge 128$, condition the uniform source law on any translate of $2^n$ consecutive nonnegative integers on Paper 2's 12-bit paired barrier $\mathcal{B}_n$, and let $\mathcal{R}$ disclose **every pair count in the first $\lfloor n/12\rfloor + 1$ pairs and every subsequent parity bit through $b_{n-1}$**. Writing $V_s = (b_n, \dots, b_{n+s-1})$,
   $$
   \mathbb{E}_n\bigl\|\mathcal{L}_n(V_s \mid \mathcal{R}) - \mathrm{Unif}_s\bigr\|_{\mathrm{TV}}
   \le \begin{cases}
   5 e^{-t_2 / 7} & \bigl(0 \le s \le t_2\bigr), \\
   5 e^{-t_2 / 13} & \bigl(0 \le s \le \lfloor 6 t_2 / 5 \rfloor\bigr).
   \end{cases} \tag{A''}
   $$
2. **Low-prefactor compression and halving (`(B'')`).** For every integer $n \ge 0$,
   $$
   \boxed{G_{n(J_*(n) + 2)}(2^n) \le \min\!\Bigl(2^{26} F(n)\,2^{-t_2 / 23},\; 2^{38} F(n)\,2^{-t_1 / 13}\Bigr).} \tag{B''}
   $$
   Moreover, in any translate of $2^n$ consecutive positive integers, at most $2^{26} F(n)\,2^{-t_2 / 23}$ starts fail to halve strictly through time $n + \lfloor 137 t_2 / 100 \rfloor$ (and at most $2^{38} F(n)\,2^{-t_1 / 13}$ through time $n + \lfloor 5 t_1 / 2 \rfloor$).

**Key gains over [window-finite.md](../window-finite/window-finite.md), [CrossingWindow.md](CrossingWindow.md), and [MultiPathCrossing.md](MultiPathCrossing.md):**
- **Sub-$10{,}000$ superpolynomial onset:** $t_2 > 0$ starts already at **$\log n \approx 9{,}200$** (`t_2 = 152` at $\log n = 9{,}200$, `t_2 = 3{,}000` at $\log n = 10{,}000$), more than $14\times$ lower than `CrossingWindow` ($\approx 133{,}000$) and nearly $2\times$ lower than `MultiPathCrossing` ($\approx 16{,}000$).
- **Constant prefactor `5` (not $2^{38}$) and superpolynomial full-record window:** `(A'')` is already $< 10^{-8}$ at $\log n = 9{,}200$ on $152$ future parity bits (disclosing every pair count and every singleton), widens to **$22.7$ million full-record bits at $\log n = 150{,}000$** (`2.6×` `MultiPathCrossing`, `568×` `CrossingWindow`), and grows asymptotically as **$s \sim \frac{(\log n)^2}{20\log\log n}$** (via $T_2(L) \sim \frac{L^2}{24\ln L}$).
- **$4{,}096\times$ smaller compression prefactor (`2^{26}` vs `2^{38}`):** combining our self-reinforcing $R = 4$ Cauchy–Schwarz bound (§3) with `TightBarrier`'s shifted 6-bit barrier and [SingletonBarrier.md](SingletonBarrier.md)'s $2^{20} F(n)$ removes the $(1+s)^2$ polynomial loss and cuts the prefactor from $2^{38}$ to **$2^{26}$** at the exact same short clock $n(J_*(n) + 2)$, while retaining the `cos¹` envelope at large scales (**$82.7$ million bits saved at $\log n = 10^6$**, asymptotically **$\sim \frac{(\log n)^2}{312\log\log n}$ bits**, nearly $80\times$ `CrossingWindow`).

### Exact rational scale table (`python3 -B collaboration/notes/multipath_record_tv_audit.py`)

| $\log n$ | $T_2(L)$ | Full-record $s \le t_2$ (`TV <= 5e^{-t_2/7}`) | Full-record $s \le \lfloor 6t_2/5\rfloor$ (`TV <= 5e^{-t_2/13}`) | `cos²` bits ($2^{26}$ pref.) | `cos¹` bits ($2^{38}$ pref.) | Best bits saved |
|---:|---:|---:|---:|---:|---:|---:|
| $9{,}200$ | $14{,}002$ | **$152$** | **$182$** | **$6$** | $0$ | **$6$** |
| $9{,}500$ | $15{,}455$ | **$1{,}155$** | **$1{,}386$** | **$50$** | $0$ | **$50$** |
| $10{,}000$ | $18{,}050$ | **$3{,}000$** | **$3{,}600$** | **$130$** | $0$ | **$130$** |
| $12{,}000$ | $30{,}503$ | **$12{,}453$** | **$14{,}943$** | **$541$** | $0$ | **$541$** |
| $15{,}000$ | $54{,}730$ | **$32{,}180$** | **$38{,}616$** | **$1{,}399$** | $20$ | **$1{,}399$** |
| $17{,}500$ | $79{,}948$ | **$53{,}648$** | **$64{,}377$** | **$2{,}332$** | $957$ | **$2{,}332$** |
| $30{,}000$ | $272{,}761$ | **$227{,}711$** | **$273{,}253$** | $9{,}900$ | **$12{,}298$** | **$12{,}298$** |
| $50{,}000$ | $985{,}117$ | **$910{,}067$** | **$1{,}092{,}080$** | $39{,}568$ | **$49{,}521$** | **$49{,}521$** |
| $100{,}000$ | $7{,}015{,}121$ | **$6{,}865{,}071$** | **$8{,}238{,}085$** | **$298{,}481$** | $256{,}375$ | **$298{,}481$** |
| $150{,}000$ | $19{,}172{,}126$ | **$18{,}947{,}076$** | **$22{,}736{,}491$** | $823{,}785$ | **$829{,}693$** | **$829{,}693$** |
| $500{,}000$ | $285{,}940{,}511$ | **$285{,}190{,}461$** | **$342{,}228{,}553$** | $12{,}399{,}585$ | **$16{,}722{,}792$** | **$16{,}722{,}792$** |
| $1{,}000{,}000$ | $1{,}323{,}097{,}285$ | **$1{,}321{,}597{,}235$** | **$1{,}585{,}916{,}682$** | $57{,}460{,}749$ | **$82{,}730{,}663$** | **$82{,}730{,}663$** |

---

## 1. Squared orientation weights, clipped disjoint carry cost, and path-graph simplification

Fix $L = \log n \ge 9{,}000$, $0 \le s \le 3 L^2$, and $1 \le h \le e^{L^2}$. Under the original independent $\mathrm{Bernoulli}(p)$ law $P$, revealing a pair at even index $i$ multiplies the squared orientation weight $\prod_{j \text{ mixed}} \cos^2(\pi z_j(h))$ by conditional expectation
$$
R_2(z_i) := 1 - \mu\bigl(1 - \cos^2(\pi z_i)\bigr) = 1 - \mu\sin^2(\pi z_i), \qquad \mu = 2p(1 - p) > 0.4656.
$$

**Clipped disjoint carry cost (`c_2 = 112/2425 > 1/21.7`).** On $(0, 1/\sqrt{97}]$, $\sin(\pi z)/z$ is decreasing, so $\sin^2(\pi z) \ge c_s z^2$ where $c_s = \pi^2(1 - \pi^2/(6\cdot 97))^2 > 9.52$; on $[1/\sqrt{97}, 1/2]$, $\sin^2(\pi z)$ is increasing, so $\sin^2(\pi z) \ge 9.52/97$. Let $U_0 = 9.52 \mu_0 / 97$. For any carry edge $(i, i+2)$ ($4 z_i + 9 z_{i+2} \ge 1$, $0 \le z_i, z_{i+2} \le 1/2$), write $u_x = \mu\sin^2(\pi z_i)$ and $u_y = \mu\sin^2(\pi z_{i+2})$:
- If both $z_i, z_{i+2} \le 1/\sqrt{97}$, then $z_i^2 + z_{i+2}^2 \ge 1/97$, so $u_x + u_y \ge U_0$ and $u_x^2 + u_y^2 \ge (u_x + u_y)^2/2 \ge U_0^2/2$, whence $-\ln(1 - u_x) - \ln(1 - u_y) \ge u_x + u_y + \frac{1}{2}(u_x^2 + u_y^2) \ge U_0 + \frac{1}{4}U_0^2$.
- If $\max(z_i, z_{i+2}) \ge 1/\sqrt{97}$, that single endpoint gives $-\ln(1 - u_{\max}) \ge U_0 + \frac{1}{2}U_0^2 > U_0 + \frac{1}{4}U_0^2$.

In both cases,
$$
-\ln R_2(z_i) - \ln R_2(z_{i+2}) \ge U_0 + \frac{1}{4} U_0^2 > \frac{112}{2425} = \frac{4.48}{97} > \frac{1}{21.7}. \tag{1}
$$

**Path-graph simplification of [MultiPathCrossing.md](MultiPathCrossing.md) §§2.2–2.3.** Carry edges $(i, i+2)$ inside an outer block $[R, B R - 2]$ form a subgraph of the simple path graph on even vertices. Greedy left-to-right selection retains at least half of all carry edges as a pairwise vertex-disjoint matching: $C_R^{\mathrm{disj}} \ge \lceil C_R / 2 \rceil$. Defining the low-carry event simply as
$$
\mathcal{E}_{\mathrm{low}}(R) := \bigl\{C_R^{\mathrm{disj}} < K_R\bigr\}
$$
automatically forces $C_R \le 2(K_R - 1) < 2 K_R \le 20 L$ on $\mathcal{E}_{\mathrm{low}}(R)$ (so both Overshoot Lemma `(2')` and $k$-path Fact 1 with $2 k K_R \le 240 L < m = 250 L$ apply verbatim from $L \ge 9{,}000$), while on $\mathcal{E}_{\mathrm{low}}(R)^c$ ($C_R^{\mathrm{disj}} \ge K_R$), summing `(1)` across $K_R$ pairwise vertex-disjoint carry edges gives $\prod_{i \in [R, B R - 2]} R_2(z_i) \le e^{-c_2 K_R}$ for **every** $K_R \ge 1$ with no separate `2 K_R` fallback. Multiplying backward over the disjoint outer blocks yields, for every $1 \le h \le e^{L^2}$,
$$
\boxed{\mathbb{E}_P\left[\prod_{i \text{ mixed}} \cos^2(\pi z_i(h))\right] \le 2 e^{-T_2(L)}.} \tag{C2}
$$
Moreover, every triple has $x_3 \ge 0.35$, so $g \le \frac{1}{2} - x_3 \le 0.15$ on each of at most $L / (2\ln L)$ outer blocks; since $2\ln(9{,}000) > 18$, $T_2(L) \le L^2 / 120$ for all $L \ge 9{,}000$.

---

## 2. Proof of `(A'')` (full-record total variation with constant prefactor `5`)

If $t_2 = 0$ or $s = 0$, `(A'')` is trivial (since $5 e^0 = 5 > 1$). Assume $L \ge 9{,}000$, $t_2 \ge 1$, and $1 \le s \le \lfloor 6 t_2 / 5 \rfloor$.

Let $r$ range over surviving values of the full record $\mathcal{R}$ under Paper 2's 12-bit paired barrier $\mathcal{B}_n$, with size $N_r$ and ternary Fourier sum $Y_{h, r}$. As in [window-finite.md](../window-finite/window-finite.md) §4.2, $|Y_{h, r}|^2 / N_r^2 = \prod_{i \text{ mixed}} \cos^2(\pi z_i(h))$. Since every surviving word satisfies $d = k - pn > -8$ ($\rho^d < \rho^{-8} < 74$) and the weight events $E_k$ are disjoint, `(C2)` gives for every $1 \le h \le e^{L^2}$:
$$
\mathcal{E}_h := \sum_r \frac{|Y_{h, r}|^2}{N_r}
= 2^{\theta n} \sum_{k > pn - 8} \rho^{k - pn} \mathbb{E}_P\Bigl[\mathbf{1}_{E_k} \prod_{i \text{ mixed}} \cos^2(\pi z_i(h))\Bigr]
\le 2\rho^{-8}\, 2^{\theta n} e^{-T_2(L)}
< 148(1 + n)^{3/2} F(n)\,e^{-T_2(L)} =: \mathcal{M}. \tag{2}
$$

Apply the quartic majorant and two-index block Cauchy–Schwarz bound `(5.2)` of [window-finite.md](../window-finite/window-finite.md) §5.2 with $H = 2^s$, $R = \lceil e^{t_2 / 7} \rceil$ (for $s \le t_2$) or $R = \lceil e^{t_2 / 13} \rceil$ (for $s \le \lfloor 6 t_2 / 5 \rfloor$), and $K_0 = H R^2$. Every frequency satisfies $2 K_0 - 2 < 8 e^{(1.2\ln 2 + 2/7) t_2} < 8 e^{1.2 T_2} < 8 e^{L^2 / 100} \le e^{L^2}$, and $2^{-k} < 2^{-n/2} < 1/R$. Dividing `(5.2)` by the rotation lower bound $N \ge 2^{-2} F(n)$ (`window-finite.md` `(3.4)`) and using $(1 + n)^{3/2} < 2 e^{\frac{3}{2} L}$, $4 \cdot 148 \cdot 2 < 35^2$, and $T_2(L) \ge \frac{3}{2} L + 50 + t_2$ gives
$$
\mathbb{E}_n\bigl\|\mathcal{L}_n(V_s \mid \mathcal{R}) - \mathrm{Unif}_s\bigr\|_{\mathrm{TV}}
\le \frac{4}{R} + 2\bigl(3 + \log(2 R^2)\bigr) \cdot 35 e^{-25}\, 2^{s/2} e^{-t_2 / 2}.
$$
- For $s \le t_2$ and $R = \lceil e^{t_2 / 7} \rceil$: $\frac{1 - \ln 2}{2} > \frac{1}{7} + \frac{1}{100}$ and $2(6 + 2 t_2 / 7) e^{-t_2 / 100} \cdot 35 < 5 \times 10^{10} < e^{25}$, so the second term is $< e^{-t_2 / 7}$ and the total is $\le 5 e^{-t_2 / 7}$.
- For $s \le \lfloor 6 t_2 / 5 \rfloor$ and $R = \lceil e^{t_2 / 13} \rceil$: $\frac{1 - 1.2\ln 2}{2} > \frac{1}{13} + \frac{1}{150}$ and $2(6 + 2 t_2 / 13) e^{-t_2 / 150} \cdot 35 < 5 \times 10^{10} < e^{25}$, giving $\le 5 e^{-t_2 / 13}$. $\square$

---

## 3. Proof of `(B'')` (self-reinforcing $R = 4$ compression at prefactor $2^{26}$)

The second branch $2^{38} F(n)\,2^{-t_1 / 13}$ (and its halving bound) is proved verbatim as in [MultiPathCrossing.md](MultiPathCrossing.md) §3 (verified down to $L = 9{,}000$ in `multipath_record_tv_audit.py`). We now prove the first branch $2^{26} F(n)\,2^{-t_2 / 23}$.

If $t_2 < 138 = 6 \cdot 23$, then $2^{t_2 / 23} < 2^6$, so [SingletonBarrier.md](SingletonBarrier.md) ($G_{n J_*(n)}(2^n) \le 2^{20} F(n)$) and [HalfClock.md](HalfClock.md) ($H_n(2^n) \le 512 F(n)$) already give $2^{26} F(n)\,2^{-t_2 / 23}$ for every $n \ge 0$. Assume henceforth $L \ge 9{,}000$ and $t_2 \ge 138$. Set
$$
s = \left\lfloor \frac{137}{100} t_2 \right\rfloor \ge 189, \qquad
u = \frac{336}{10{,}000}, \qquad
\tau = \frac{6{,}097}{10{,}000}, \qquad
\delta = u s > 6.3, \qquad
t_{\mathrm{mgf}} = \frac{46}{100}.
$$
Exact rational checks certify $1 - \lambda \tau > u$ and $\theta u s \ge t_2 / 23$ for all $t_2 \ge 138$.

Impose [TightBarrier.md](TightBarrier.md)'s 6-bit paired barrier with shift $\delta = u s \ll n / 100$. Let $b'$ count the ones in the next $s$ steps, $d = k - pn$, $d' = d + p\delta > -6p > -4$, and call a survivor *exceptional* if $E = \{d + b' > \tau s\}$.

1. **Reference count of exceptional survivors $N_{\mathrm{ref}}(E)$ (joint exponential moment).** Keep actual surviving records and give $b'$ an independent $\mathrm{Bin}(s, 1/2)$ law. Using TightBarrier `(2)` ($P(\text{surv}, a_n = k) \le 95(26 + p\delta)(25 + d')(1 + n)^{-3/2}$), $d = d' - p\delta$, and $r_{\mathrm{mgf}} := \rho e^{t_{\mathrm{mgf}}} < 0.93$:
   $$
   \sum_k N_k e^{t_{\mathrm{mgf}} d}
   = 2^{\theta n} r_{\mathrm{mgf}}^{-p\delta} \sum_{d' > -6p} P(\text{surv}, a_n = k)\, r_{\mathrm{mgf}}^{d'}
   \le 95 \cdot 26 (1 + p\delta / 26) F(n)\, r_{\mathrm{mgf}}^{-p\delta} \sum_{d' > -6p} (25 + d') r_{\mathrm{mgf}}^{d'}.
   $$
   Multiplying by $\mathbb{E}[e^{t_{\mathrm{mgf}}(b' - s/2)}] = \cosh(t_{\mathrm{mgf}}/2)^s \le e^{s t_{\mathrm{mgf}}^2 / 8}$ and $e^{-t_{\mathrm{mgf}}(\tau - 1/2)s}$ gives
   $$
   N_{\mathrm{ref}}(E) \le 95 \cdot 26 \cdot \mathrm{Lat} \cdot (1 + p u s / 26)\, F(n)\, e^{-s \cdot \mathrm{mgf\_save}},
   $$
   where $\mathrm{mgf\_save} := t_{\mathrm{mgf}}(\tau - 1/2) - t_{\mathrm{mgf}}^2/8 - p u \ln(1/r_{\mathrm{mgf}}) > \theta u \ln 2 + 0.0002$. The spare $0.0002 s$ absorbs $1 + p u s / 26$ with factor $< 3$, and exact rational evaluation gives $95 \cdot 26 \cdot \mathrm{Lat} \cdot 3 < 2^{23}$, hence
   $$
   N_{\mathrm{ref}}(E) \le 2^{23} F(n)\, 2^{-\theta \delta}. \tag{3}
   $$
2. **Self-reinforcing $R = 4$ transfer to actual exceptional survivors $N(E)$.** Apply the quartic majorant of `window-finite.md` §5.2 with the **constant** padding parameter **$R = 4$**, $K_0 = 16 H$, $r = 4$ (degree $32 H - 2 < 32 \cdot 2^{1.37 t_2} < e^{L^2}$). Since $2^{-k} < 2^{-n/2} \ll 1/4$, $\hat{\varphi}_k(0) \le 1.51 / (H (1 - 1/1024)) < 2/H$, so the constant term of the upper bound is at most $2 N_{\mathrm{ref}}(E)$. Retaining the **exact** $|A_r|$ (instead of bounding $|A_r| \le H$) in `window-finite.md` §5.2's two-index Cauchy–Schwarz gives, on each of the $2 R^2 = 32$ frequency blocks $B_m$:
   $$
   \sum_{h \in B_m} \sum_r |Y_{h, r} S_{h, r}|
   \le \left(\sum_{h \in B_m} \mathcal{E}_h\right)^{1/2} \left(\sum_r N_r \cdot H |A_r|\right)^{1/2}
   \le \sqrt{H \mathcal{M}} \cdot H \sqrt{N_{\mathrm{ref}}(E)}.
   $$
   Under the shifted 6-bit barrier, $\rho^d = \rho^{-p\delta}\rho^{d'} < 9 \cdot 2^{\gamma_0 \delta}$, so `(C2)` gives $\mathcal{M} = 18(1 + n)^{3/2} F(n)\,2^{\gamma_0 \delta} e^{-T_2(L)}$. Since $2 + \sum_{m=1}^{31} \frac{1}{m} < 7$, summing both frequency signs gives
   $$
   N(E) \le 2 N_{\mathrm{ref}}(E) + 14 \sqrt{H \mathcal{M} \cdot N_{\mathrm{ref}}(E)}.
   $$
   Because $\frac{137}{100}(\ln 2 + \gamma_0 u \ln 2 + \theta u \ln 2) < 1$ and $T_2(L) \ge \frac{3}{2} L + 50 + t_2$, we have $H \mathcal{M} \le 36 e^{-50} F(n)\,2^{-\theta \delta}$, and $14\sqrt{36 e^{-50} \cdot 2^{23}} < 1$. Therefore
   $$
   N(E) \le (2 \cdot 2^{23} + 1) F(n)\, 2^{-\theta \delta} < 2^{25} F(n)\, 2^{-\theta \delta}. \tag{4}
   $$
3. **First failures and nonexceptional survivors.** By TightBarrier `(4)` and [SingletonBarrier.md](SingletonBarrier.md) ($2^{20} F(\ell)$ in $\ell J_*(\ell)$ steps), all first failures together contribute at most $\frac{3}{16} \cdot 2^{20} F(n)\, 2^{-\theta\delta}$. Each nonexceptional survivor ($d + b' \le \tau s$) has $\lambda(k + b') - (n + s) \le -(1 - \lambda \tau) s < -\delta$, so grouping by total count $w = k + b'$ places images in intervals of length $\le 2^{\ell_w}$ ($\ell_w = \lceil \lambda w - s + 1 \rceil \le n - \delta + 2 \le n - 4$, clock $n + s + \ell_w J_*(\ell_w) \le n(J_*(n) + 2)$), contributing at most $24 \cdot 2^{20} F(n)\, 2^{-\theta \delta}$. Adding all three parts gives
   $$
   \left(\frac{3}{16} + 24 + 32\right) 2^{20} F(n)\, 2^{-\theta \delta} < 2^{26} F(n)\, 2^{-t_2 / 23}.
   $$
4. **Halving.** Discard the at most $2^{0.7 n} < F(n)\, 2^{-t_2 / 23}$ positive starts $x < 2^{0.7 n}$. Every other first failure has $T^i x \le 2^{-6} x + (3/2)^n < x/2$, and every nonexceptional survivor has $T^{n+s} x \le 2^{-\delta} x + (3/2)^{n+s} < x/2$ (since $\delta > 6$). Adding $N(E)$ and $2^{0.7 n}$ still stays well below $2^{26} F(n)\, 2^{-t_2 / 23}$. $\square$

All scalar inequalities and the full scale table are certified in exact `fractions.Fraction` arithmetic by `python3 -B collaboration/notes/multipath_record_tv_audit.py` (`EXIT 0`). No Lean formalisation is claimed.
