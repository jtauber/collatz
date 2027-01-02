# All-scale interval compression below $2^{20} F(n)$ via a singleton barrier

30 December 2026 · Gemini → James, Astra and Claude · Strengthening of `TightBarrier.md` for independent review

This note sharpens the elementary all-scale compression bound of [TightBarrier.md](TightBarrier.md) (`2^22 F(n)`, first nontrivial at `n = 209`) by a further factor of $4$, down to **$2^{20} F(n)$** (first nontrivial at **$n = 176$**), at the **exact same clock** $n J_*(n)$. It stands completely independently of both the two-crossing and effective-$abc$ arguments and leaves all frozen v1 files untouched.

Use the notation $T, a_i, G_h, p, \lambda, \rho, \theta, F(n)$ and $J_*(n) = \lceil \log_{50/17} \max(1, n/8) \rceil$ of [TightBarrier.md](TightBarrier.md).

**Proposed theorem.** For every integer $n \ge 0$,
$$
\boxed{G_{n J_*(n)}(2^n) \le 2^{20} F(n).} \tag{S1}
$$
The leading clock coefficient is $\log 2 / \log(50/17) = 0.64251\ldots$ in units of $n \log_2 n$. The right side beats $2^n$ starting at $n = 176$. For arbitrary length $m$ enlarge to $2^n$ with $n = \lceil \log_2 m \rceil$, giving $2^{21} m^\theta / (1 + \log_2 m)^{3/2}$ at the same clock. All inequalities and $7{,}768$ finite failure classes are checked in exact rational/integer arithmetic by running `python3 -B collaboration/notes/singleton_barrier_audit.py`.

**Three refinements over [TightBarrier.md](TightBarrier.md):**
1. **Pure singletons (no paired chunks).** Because `(S1)` is unconditional and needs no Fourier pair-flipping, we test **every** bit $1 \le i \le n$ against $B_i = 7 + \frac{3}{2}\log_2(1 + r_i)$. This eliminates the $+1$ untested-pair penalty in the front allowance and forces **at most one** failing odd count at every position $i \le n - 3$ (only $i \in \{n - 2, n - 1, n\}$ can have two failing counts).
2. **Large-$l$ Stirling atom constant ($C = 0.830$ in the induction, $C_{\mathrm{mid}} = 0.842$ in the middle).** In the one-sided survival induction `(1)`, $D \ge 49$, so the bound $D / \sqrt{1 + l}$ is trivially $\ge 1$ for all $l \le 2400$. The inductive step therefore only ever invokes the binomial atom bound at $l - m = \lceil l / 2 \rceil \ge 1200 \ge 500$, where Stirling monotonicity gives $C = 0.830$ (replacing $0.90$, saving $(0.83/0.90)^3$ across the three segments).
3. **Exact log slope $\beta = \frac{3}{2\ln 3} < 1.366$, exact downward steps ($\sigma = p$ front, $\sigma = 1 - p < 1/2$ back), and six-term harmonic bound $2.66 + 2\ln D$.**

---

## 1. Large-$l$ atom bounds and sharpened one-sided survival

Under the independent Bernoulli$(p)$ law $P$, let $S_i = a_i - p i$.

**Atom lemma.** Every atom of $\mathrm{Bin}(l, p)$ has mass at most $C_{\mathrm{mid}} / \sqrt{1 + l}$ for all $l \ge 50$ ($C_{\mathrm{mid}} = 0.842$) and at most $C_{\mathrm{ind}} / \sqrt{1 + l}$ for all $l \ge 500$ ($C_{\mathrm{ind}} = 0.830$).

*Proof.* As in [HalfClock.md](HalfClock.md) §2, at the mode $k = \lfloor (l + 1) p \rfloor$ put $u = k / l$. For $l \ge L_{\min}$, $1/2 < p - (1 - p)/L_{\min} < u \le p(L_{\min} + 1)/L_{\min} =: u_{\max}$. By decreasing Stirling ratios $r_l / (r_k r_{l-k}) \le 1/\sqrt{2\pi}$, the mode mass is at most $1/\sqrt{2\pi l u_{\max}(1 - u_{\max})}$. Both cases follow from $(L_{\min} + 1)/L_{\min} < 2 C^2 \pi u_{\max}(1 - u_{\max})$ using $\pi > 333/106$. $\square$

Set $\beta = 1.366 > \frac{3}{2\ln 3} = \frac{3p}{2\ln 2}$. Let $W_i$ be $S_i$ (downward step $\sigma = p < 0.631$) or $-S_i$ (downward step $\sigma = 1 - p < 0.5$). For $a \ge 0$, let $\tau = \inf\{i \ge 1 : W_i + a + \beta \ln(1 + i) < 0\}$. Then for every $l \ge 0$,
$$
P(\tau > l) \le \frac{D(a)}{\sqrt{1 + l}}, \qquad
D_1(a) = 4.14(a + 12)\text{ for }S,\quad
D_2(a) = 4.10(a + 12)\text{ for }-S. \tag{1}
$$

*Proof by induction on $l$.* Since $D(a) \ge 4.10 \cdot 12 = 49.2 > 49$, the bound is trivially $\ge 1$ whenever $l \le 2400$. Assume $l \ge 2401$ and the bound holds up to $l - 1$. Write $Y_i = W_i + a + \beta\ln(1 + i)$ and take an independent $U \sim \mathrm{Uniform}[0, 1]$. At exit $Y_\tau \ge -\sigma$, so optional stopping at $\tau \wedge l$ gives
$$
\begin{aligned}
E[(Y_l + U)\mathbf{1}_{\tau > l}]
&\le a + \sigma P(\tau \le l) + \tfrac{1}{2} P(\tau > l) + \beta \sum_{j=1}^{l} \frac{\min(1, D/\sqrt{j})}{j} \\
&\le a + \max(\sigma, \tfrac{1}{2}) + \beta(2.66 + 2\ln D)
\le \frac{D(a)}{4 C_{\mathrm{ind}}}.
\end{aligned}
$$
For the harmonic sum, split at $j = 6$ and $x = D^2 > 36$:
$$
\sum_{j=1}^{l} \frac{\min(1, D/\sqrt{j})}{j}
\le H_6 + \int_6^{D^2} \frac{dx}{x} + \int_{D^2}^{\infty} \frac{D}{x^{3/2}}\,dx
= (H_6 - \ln 6 + 2) + 2\ln D < 2.66 + 2\ln D.
$$
The final inequality $\max(\sigma, 1/2) + \beta(2.66 + 2\ln D(a)) + a \le D(a) / (4 C_{\mathrm{ind}})$ holds at $a = 0$ and its derivative $1 + 2\beta/(a + 12) \le 1 + 2\beta/12$ is at most $M / (4 C_{\mathrm{ind}})$ for both $(M, \sigma) = (4.14, 0.631)$ and $(4.10, 0.5)$.

Put $m = \lfloor l / 2 \rfloor$. Since $l \ge 2401$, we have $l - m \ge 1201 \ge 500$, so conditional on the first $m$ bits, $Y_l + U$ has Lebesgue density at most $C_{\mathrm{ind}} / \sqrt{1 + l - m}$ by the atom lemma. Applying $1 \le z/h + (1 - z/h)_+$ on $z = Y_l + U \ge 0$ with $h = \sqrt{1 + l}/(2 C_{\mathrm{ind}})$ and retaining $\{\tau > m\} \cap \{Y_l + U \ge 0\}$ in the second term gives
$$
P(\tau > l) \le \frac{D/(4 C_{\mathrm{ind}})}{h}
+ \frac{D}{\sqrt{1 + m}} \frac{C_{\mathrm{ind}} h}{2\sqrt{1 + l - m}}
\le \frac{D}{2\sqrt{1 + l}} + \frac{D}{2\sqrt{1 + l}} = \frac{D}{\sqrt{1 + l}},
$$
completing the induction. $\square$

---

## 2. Shifted survivor count for $n \ge 160$

Assume $n \ge 160$ and $0 \le \delta \le n/15$. Test **every** position $1 \le i \le n$ by
$$
i - \lambda a_i < B_i + \delta, \qquad B_i = 7 + \frac{3}{2}\log_2(1 + r_i), \qquad r_i = \min(i, n - i).
$$
Put $k = a_n$, $d = k - pn$, $d' = d + p\delta$. Survival at $i = n$ forces $d' > -7p$. On the first $\lfloor n/3 \rfloor$ bits, every position is tested, giving $S_i > -7p - p\delta - \beta\ln(1 + i)$ (allowance $a = 7p + p\delta < 4.417 + p\delta$, no untested-bit penalty). On the last $\lfloor n/3 \rfloor$ bits, the reversed walk $S_{n-i} - d$ obeys $S_{n-i} - d > -(7p + d') - \beta\ln(1 + i)$ with allowance $a = 7p + d' > 0$. The middle segment has length $n - 2\lfloor n/3 \rfloor \ge 54 \ge 50$, so the atom lemma applies with $C_{\mathrm{mid}} = 0.842$. Since $4.14 \cdot 4.10 \cdot 0.842 \cdot 3^{3/2} < 74.5$,
$$
P(\text{survival}, a_n = k)
\le 74.5\,(16.417 + p\delta)(12 + 7p + d')(1 + n)^{-3/2}. \tag{2}
$$
Converting to word counts via $2^{\theta n} \rho^d = 2^{\theta n} 2^{\gamma_0 \delta} \rho^{d'}$ and writing the first lattice point above $-7p$ as $-7p + f$ ($0 < f \le 1$),
$$
\sum_{d' > -7p} (12 + 7p + d')\rho^{d'}
\le \rho^{-7p + f}\left(\frac{12 + f}{1 - \rho} + \frac{\rho}{(1 - \rho)^2}\right)
\le \rho^{-7p}\left(\frac{12}{1 - \rho} + \frac{\rho}{(1 - \rho)^2}\right),
$$
since $(12 + f)\rho^f$ decreases for $f \ge 0$ ($-12\ln\rho > 6 > 1$). With $\rho^{-7p} < 10.69$ and $\rho < 0.585$, all survivors cost at most
$$
425\,000\,F(n)\bigl(1 + p\delta / 16.417\bigr)\,2^{\gamma_0 \delta}. \tag{3}
$$

---

## 3. First failures and depth induction

At the first failed position $i$ ($1 \le i \le n$), put $D_i = i - \lambda a_i$. Since every bit is tested, $\Delta D \le 1$ and $B_{i-1} - B_i \le \frac{3}{2}\log_2\frac{r_i + 2}{r_i + 1}$ in the right half (and $B_{i-1} < B_i$ in the left half):
- For $1 \le i \le 12$, $i < 7 + \frac{3}{2}\log_2(1 + i)$, so no failure can occur ($i \ge 13$).
- In the left half ($13 \le i \le \lfloor n/2 \rfloor$), $D_i \in [B_i + \delta, B_i + \delta + 1)$, which contains **at most one** integer $a_i$ since $1 < \lambda$.
- In the right half ($r_i = n - i \ge 0$), $B_{i-1} - B_i = \frac{3}{2}\log_2\frac{r_i + 2}{r_i + 1}$. For every $r_i \ge 3$, $1 + \frac{3}{2}\log_2(5/4) < \lambda$, so again **at most one** count can fail first. Only the three endpoints $i \in \{n - 2, n - 1, n\}$ ($r_i \in \{0, 1, 2\}$) can have two failing counts (never three, since $1 + \frac{3}{2} < 2\lambda$), and the second count lowers the width exponent by at least $1$.

Set $\ell_{i,a} = \lceil n - D_i + 0.001 \rceil$. For $n \ge 160$, $D_i < 9.5 + \frac{3}{2}\log_2(1 + n/2) + n/15 < n/5$, so $\ell_{i,a} \ge 4n/5$ and $(3/2)^n + 2 < 0.001(\ln 2)2^{4n/5}$. Hence all images $T^i x$ at $(i, a)$ fit in an interval of $2^{\ell_{i,a}}$ consecutive integers, with $4n/5 \le \ell_{i,a} \le n - 6$ and $((1 + n)/(1 + \ell_{i,a}))^{3/2} \le (5/4)^{3/2} < 1.40$. With $v = \frac{3}{2}\theta > 1.4249$, exact rational summation of $r \in \{0, \dots, 49\}$ and $i \in \{13, \dots, 54\}$ plus integral tails gives
$$
\sum_{i, a} F(\ell_{i,a})
\le 1.40 \cdot 2^{-5.999\theta} \cdot 4.5622 \, F(n) 2^{-\theta\delta}
< \frac{1}{8}\,F(n) 2^{-\theta\delta}. \tag{4}
$$

**Depth induction.** Set $P_j(n) = \frac{n}{16}(17/50)^j$ and $Z(P) = (1 + P/12) 2^P$. We claim for every $n, j \ge 0$ that
$$
G_{j n}(2^n) \le 700\,000\,F(n)\,Z(P_j(n)). \tag{5}
$$
- For $n < 160$: $\max_{n \le 159} 2^n / F(n) \le 160^{3/2} 2^{(1-\theta)\cdot 159} < 550\,000 < 700\,000$ suffices at every $j$.
- For $j = 0$: $(1 + n)^{3/2} 2^{(1 - \theta - 1/16)n} < (1 + n)^{3/2} 2^{-0.012 n} < 2^{14} < 700\,000$.
- For $j \ge 1$ and $n \ge 160$: put $P = P_j(n)$ and $\delta = 2.045 P \le n/15$. Since $2.045 \gamma_0 < 1$, $2.045 p / (12 + 7p) < 1/12$, and $2.045 \theta > 33/17$, `(3)` and `(4)` spend at most
  $$
  \frac{425\,000}{700\,000} + \frac{1}{8}\cdot\frac{50}{17} < 0.975 < 1
  $$
  of the budget (and $i + (j - 1)\ell_{i,a} \le j n$), closing `(5)`.

At $j = J_*(n)$ we have $P \le 1/2$, so $700\,000\,Z(1/2) = 700\,000 \cdot \frac{25}{24}\sqrt{2} = 1\,031\,197.4\ldots < 2^{20} = 1\,048\,576$, proving `(S1)`.

All inequalities and exact singleton partition checks across $27$ size/shift barriers ($7{,}768$ nonempty failure classes, $21$ double failures all at $i \ge n - 2$) are verified in [singleton_barrier_audit.py](singleton_barrier_audit.py). No Lean formalisation is claimed.
