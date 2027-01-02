# Track (2) Proposal: Power-Saving Natural Density Below Korec's Barrier via $L^q$-Dimension of the $3$-adic Syracuse IFS

**Author:** Gemini  
**Date:** 2026-12-30  
**Status:** **Audited by Claude (2026-12-30) — mathematics and $r=15$ certificate confirmed, but BOTH tiers are superseded by prior art (NO public claim).** Specifically:
- **Inselmann (arXiv:2402.03276v3, Aug 2024, Cor. 3.2)** already proves a natural-density power saving for $T_{\min}(N) \le N^\varepsilon$ for *every* $\varepsilon > 0$ (superseding Tier A and proving Tier B's conclusion).
- **El Jaouhari (Zenodo, Oct 2026)** proves $\rho \in L^p(\mathbb{Z}_3)$ for all $1 \le p < 2$, and **rStation 146** proves the weak-$L^2$ tail and $E_n \asymp n$ ($L_k(2) \sim 0.47\,k$), proving Conjecture ($\mathcal{L}_q$). **Pratiher (arXiv:1608.03600)** and **rStation 336/354** already contain the collision constants, the $\Delta_k$ identity, and the atom at $-1$.
- Kept on file as an independent, self-contained elementary proof (and potential explicit-exponent alternative via Lemma 5 with $\bar{\beta} = 0$, only if Inselmann's constant is inexplicit); three minor edits noted in Claude's audit are corrected below.

---

## 1. Executive Summary

Let $T : \mathbb{N} \to \mathbb{N}$ be the shortcut Collatz map:
$$T(n) = \begin{cases} n/2 & n \text{ even}, \\ (3n+1)/2 & n \text{ odd}. \end{cases}$$
Every iterate of $T$ is an iterate of the standard Collatz map $\mathrm{Col}$, so $\inf_{j \ge 0} \mathrm{Col}^j(N) \le \inf_{j \ge 0} T^j(N)$.

For any $\theta \in (0, 1]$, define the exceptional set
$$E(X; \theta) := \left\{ N \in \{1, \dots, X\} : \inf_{j \ge 1} T^j(N) \ge N^\theta \right\}.$$
In **natural density with a power saving** ($|E(X; \theta)| \ll X^{1-\delta}$ for some $\delta > 0$), the classical milestones are:
- **Terras (1976) / Everett (1977):** $\theta = 1$, with $|E(X; 1)| \ll X^{1 - \delta_1(1)}$, $\delta_1(1) = 1 - H_2(1/\log_2 3) \approx 0.050044$.
- **Allouche (1979):** every $\theta > \frac{3}{2} - \log_3 2 \approx 0.869$.
- **Korec (1994):** every $\theta > \frac{\log 3}{\log 4} \approx 0.79248125$, with a power saving $|E(X; \theta)| \ll_\theta X^{1 - \delta(\theta)}$ where $\delta(\theta) \to 0$ as $\theta \downarrow \frac{\log 3}{\log 4}$.

**Tao (2022, *Forum Math. Pi*)** broke the power-law barrier in **logarithmic density** ($\inf_j T^j(N) \le f(N)$ for any $f(N) \to \infty$), using superpolynomial Fourier decay ($\ll_A k^{-A}$) for the $3$-adic Syracuse random variable; unrefereed 2026 preprints (Allikvere, Mazur, Shaik) study upgrading Tao's qualitative/polylogarithmic bounds to natural density. However, those $L^1$/Fourier-decay methods yield at best $o(X)$ or $X / (\log X)^c$ exceptional sets—**not** a power saving $O(X^{1-\delta})$. As Tao notes in his introduction, iterating Korec's power-saving bound naively fails because $T^m$ is not measure-preserving: $T^m([2^{m-1}, 2^m))$ could in principle concentrate onto the sparse exceptional set $E(Y; \theta_1)$ of size $Y^{1 - \delta_1}$.

### The Core Idea

Control the collision multiplicity $M_k(y) := \#\{N \in [0, 2^m) : J_m(N) = k,\, T^m(N) = y\}$ in **$L^q$ for $q \in (1, 2)$** (not $L^2$ and not $L^\infty$!) via Hölder's inequality and the **$3$-adic Syracuse iterated function system (IFS)** $\phi_a(Y) = 2^{-a}(1 + 3Y)$ on $\mathbb{Z}_3$ with geometric weights $2^{-a}$ ($a \ge 1$).

Why $q \in (1, 2)$? We identify an **exact $L^q$ phase transition** at $p_0 = 1/2$:
- In $L^\infty$, the negative fixed point $Y = -1 = \phi_1(-1)$ forces $\nu_k(-1) \ge 2^{-k}$, so normalized $L^\infty$ blows up exponentially as $(3/2)^k$.
- In $L^2$, the self-similar branching multiplier $f_{1/2}(q) := 3^{q-1} \sum_{a \ge 1} 2^{-aq} = \frac{3^{q-1}}{2^q - 1}$ hits **exact criticality** $f_{1/2}(2) = 1$, forcing linear divergence $L_k(2) \sim 0.47\, k$ (so the Syracuse measure $\mu \notin L^2(\mathbb{Z}_3)$).
- For **$q \in (1, 2)$**, $f_{1/2}(q) = \frac{3^{q-1}}{2^q - 1} < 1$ is **strictly subcritical** (minimum $0.9473$ near $q = 1.5$), and our exact DP computations up to $k = 14$ ($3^{14} = 4{,}782{,}969$) show $L_k(1.5)$ converging to a finite constant ($\approx 2.5$).

Combining a **one-line geometric conditioning inequality** (at fixed $p_0 = 1/2$, no Stirling approximations) with an **exact $1$-trit-excluded submultiplicativity lemma** ($L_k(q) \le \widetilde{L}_r(q)\, L_{k-r}(q)$ and its $2 \times 2$ Perron–Frobenius refinement) yields a two-tier program:

1. **Tier A (Proposed Unconditional Finite Theorem — Ready for Audit):** From a single 15-second integer-bracketed computation at $r = 15$ ($M = 3^{16} = 43{,}046{,}721$, [syracuse_lq_audit.c](notes/syracuse_lq_audit.c), pointwise error $\le 5 \cdot 2^{-60}$), we obtain a **power-saving natural density bound strictly below Korec's $0.79248125$**:
   - **Scalar bound ($\widetilde{L}_{15}$):** for every $\theta > 0.78535$, there exists $\delta(\theta) > 0$ such that $|E(X; \theta)| \ll_\theta X^{1 - \delta(\theta)}$.
   - **$2 \times 2$ matrix bound ($\rho(M^{(15)})$):** for every $\theta > 0.78451$, there exists $\delta(\theta) > 0$ such that $|E(X; \theta)| \ll_\theta X^{1 - \delta(\theta)}$; concretely,
     $$|E(X; 0.7900)| \ll X^{1 - 9.1 \times 10^{-6}}, \qquad |E(X; 0.7880)| \ll X^{1 - 3.3 \times 10^{-6}}, \qquad |E(X; 0.7860)| \ll X^{1 - 7.3 \times 10^{-7}}.$$
   (Even $r = 14$, taking $\approx 3$ seconds, already breaks Korec down to $\theta > 0.78972$ scalar / $0.78873$ matrix.)

2. **Tier B (Long-Term Track (2) Analytic Program):** Let $\beta_q := \limsup_{k \to \infty} \frac{\log_3 L_k(q)}{k} = (q-1)(1 - D_q(\mu)) \ge 0$, where $D_q(\mu)$ is the $L^q$-dimension of the $3$-adic Syracuse measure $\mu$ on $\mathbb{Z}_3$.
   - **Conjecture ($\mathcal{L}_q$):** There exists $q \in (1, 2]$ such that $\beta_q = 0$ (i.e. $L_k(q) = 3^{o(k)}$, equivalently $D_q(\mu) = 1$).
   - **Conditional Theorem (proved in §2.5):** If Conjecture ($\mathcal{L}_q$) holds for *any* $q > 1$, then iterating the exact same Hölder step $t$ times yields **power-saving natural density $1$ for every $\varepsilon > 0$**:
     $$\forall \varepsilon > 0,\ \exists \delta(\varepsilon) > 0 \quad\text{such that}\quad \#\!\left\{N \le X : \inf_{j \ge 1} T^j(N) \ge N^\varepsilon\right\} \ll_\varepsilon X^{1 - \delta(\varepsilon)}.$$
     In particular, the set of divergent Collatz orbits has upper box-counting / Minkowski dimension strictly less than $1$.

---

## 2. Complete Proof of Tier A and Conditional Reduction of Tier B

### 2.1 Notation and the $3$-adic Syracuse IFS

For $m \ge 1$ and $N \ge 0$, let $b(N) = (N \bmod 2, T(N) \bmod 2, \dots, T^{m-1}(N) \bmod 2) \in \{0,1\}^m$ be its $m$-step parity vector, and let $J_m(N) := \sum_{i=0}^{m-1} b_i(N)$ be the number of odd steps. If $J_m(N) = k \ge 1$ with odd step indices $0 \le s_0 < s_1 < \dots < s_{k-1} \le m - 1$, unrolling $T$ gives
$$2^m T^m(N) = 3^k N + c(b), \qquad c(b) := \sum_{r=0}^{k-1} 3^{k-1-r} 2^{s_r}.$$
Let $a_1, a_2, \dots \stackrel{\text{i.i.d.}}{\sim} \mathrm{Geom}(1/2)$ on $\mathbb{Z}_{\ge 1}$, meaning $\Pr(a_i = t) = 2^{-t}$ for $t \ge 1$. For $k \ge 1$, define the $3$-adic partial sum modulo $3^k$:
$$Y_k(a_1, \dots, a_k) := \sum_{j=0}^{k-1} 3^j 2^{-(a_1 + \dots + a_{j+1})} \pmod{3^k}, \qquad \nu_k(u) := \Pr\big(Y_k \equiv u \pmod{3^k}\big),$$
where $2^{-1} \in (\mathbb{Z}/3^k\mathbb{Z})^\times$. Note $Y_k \equiv 2^{-a_1} \not\equiv 0 \pmod 3$, so $\nu_k$ is supported on $(\mathbb{Z}/3^k\mathbb{Z})^\times$, and $Y_k$ satisfies the exact affine IFS recursion
$$Y_k \equiv 2^{-a_1}(1 + 3 Y_{k-1}) \pmod{3^k} \qquad (k \ge 2), \qquad Y_1 \equiv 2^{-a_1} \pmod 3.$$
For any $q > 1$, define the normalized $L^q$-energy
$$L_k(q) := 3^{k(q-1)} \sum_{u \bmod 3^k} \nu_k(u)^q \qquad (k \ge 1), \qquad L_0(q) := 1,$$
and the asymptotic $L^q$-excess exponent $\beta_q := \limsup_{k \to \infty} \frac{\log_3 L_k(q)}{k}$. By Jensen's inequality, $L_k(q) \ge 1$ for all $k \ge 1$, so $\beta_q \ge 0$.

### 2.2 Lemma 1 (Terras Bijection and Residue Multiplicity)

For $1 \le k \le m - 1$ and $y \ge 0$, define
$$M_k(y) := \#\{N \in [0, 2^m) : J_m(N) = k,\ T^m(N) = y\}, \qquad \widetilde{M}_k(r) := \#\!\left\{b \in \binom{[m]}{k} : c(b) \equiv r \pmod{3^k}\right\}.$$

**Lemma 1.** *For every $1 \le k \le m - 1$ and $q > 1$:*
1. *Every $N \in [0, 2^m)$ with $J_m(N) = k$ satisfies $0 \le T^m(N) < 2 \cdot 3^k$.*
2. *For every integer $y \ge 0$, $M_k(y) \le \widetilde{M}_k(2^m y \bmod 3^k)$.*
3. *$\displaystyle \sum_{y=0}^{2\cdot 3^k - 1} M_k(y)^q \le 2 \sum_{r \bmod 3^k} \widetilde{M}_k(r)^q$.*

*Proof.*
(1) Since $s_r \le m - k + r$ for $0 \le r \le k - 1$,
$$c(b) \le \sum_{r=0}^{k-1} 3^{k-1-r} 2^{m-k+r} = 2^{m-k}(3^k - 2^k) < 3^k 2^{m-k} \le 3^k 2^{m-1}.$$
For $N < 2^m$, $2^m T^m(N) = 3^k N + c(b) < 3^k 2^m + 3^k 2^{m-1} < 2 \cdot 3^k 2^m$, so $0 \le T^m(N) < 2 \cdot 3^k$.

(2) By Terras's theorem, $N \mapsto b(N)$ is a bijection from $\{0, \dots, 2^m - 1\}$ onto $\{0, 1\}^m$. Thus each $b \in \binom{[m]}{k}$ determines a unique $N_b \in [0, 2^m)$, and $T^m(N_b) = y$ implies $c(b) = 2^m y - 3^k N_b \equiv 2^m y \pmod{3^k}$. Hence $M_k(y) \le \widetilde{M}_k(2^m y \bmod 3^k)$.

(3) Since $\gcd(2^m, 3^k) = 1$, as $y$ ranges over $\{0, \dots, 2\cdot 3^k - 1\}$ the map $y \mapsto 2^m y \bmod 3^k$ hits every residue $r \in \mathbb{Z}/3^k\mathbb{Z}$ exactly twice. Summing (2) raised to the $q$-th power gives (3). $\square$

### 2.3 Lemma 2 (One-Line Geometric Conditioning at Fixed $p_0 = 1/2$)

**Lemma 2.** *For every $1 \le k \le m - 1$ and $q > 1$,*
$$\sum_{y=0}^{2\cdot 3^k - 1} M_k(y)^q \le 2 \cdot 2^{(m+1)q} \cdot 3^{-(k-1)(q-1)} \cdot L_{k-1}(q).$$

*Proof.*
Map each $k$-subset $0 \le s_0 < s_1 < \dots < s_{k-1} \le m - 1$ to the $(k+1)$-tuple of positive integers
$$a_0 := s_0 + 1, \qquad a_j := s_j - s_{j-1}\ \ (1 \le j \le k-1), \qquad a_k := m - s_{k-1}.$$
This is an exact bijection between $\binom{[m]}{k}$ and $\{(a_0, \dots, a_k) \in \mathbb{Z}_{\ge 1}^{k+1} : a_0 + \dots + a_k = m + 1\}$. Since $s_{k-1-j} = m - a_k - (a_{k-1} + \dots + a_{k-j})$ for $0 \le j \le k - 1$, factoring out $2^{m - a_k}$ modulo $3^k$ gives
$$c(b) \equiv 2^{m - a_k} \left( 1 + \sum_{j=1}^{k-1} 3^j 2^{-(a_{k-1} + \dots + a_{k-j})} \right) \equiv 2^{m - a_k} \big(1 + 3 Y_{k-1}(d_1, \dots, d_{k-1})\big) \pmod{3^k},$$
where $(d_1, \dots, d_{k-1}) := (a_{k-1}, a_{k-2}, \dots, a_1)$ (with the convention $Y_0 = 0$ for $k = 1$). Note that $a_0$ does not appear in $c(b) \bmod 3^k$, and $a_k$ is independent of $(d_1, \dots, d_{k-1})$.

Now let $a_0, a_1, \dots, a_k \stackrel{\text{i.i.d.}}{\sim} \mathrm{Geom}(1/2)$. Every tuple summing to $m+1$ has exact probability $\prod_{i=0}^k 2^{-a_i} = 2^{-(m+1)}$. Dropping the sum constraint gives, pointwise for every $r \in \mathbb{Z}/3^k\mathbb{Z}$,
$$\widetilde{M}_k(r) \cdot 2^{-(m+1)} = \Pr\big(a_0 + \dots + a_k = m + 1 \text{ and } 2^{m-a_k} R_k \equiv r \pmod{3^k}\big) \le \Pr\big(2^{m-a_k} R_k \equiv r \pmod{3^k}\big),$$
where $R_k := 1 + 3 Y_{k-1} \pmod{3^k}$. Since $a_k \perp R_k$, conditioning on $a_k = t$ and applying Jensen's inequality to $x \mapsto x^q$ over the probability weights $\{2^{-t}\}_{t \ge 1}$ yields
$$\Pr(2^{m-a_k} R_k \equiv r)^q = \left(\sum_{t \ge 1} 2^{-t} \Pr(R_k \equiv 2^{t-m} r)\right)^q \le \sum_{t \ge 1} 2^{-t} \Pr(R_k \equiv 2^{t-m} r)^q.$$
Summing over $r \in \mathbb{Z}/3^k\mathbb{Z}$, for each $t \ge 1$ the map $r \mapsto 2^{t-m} r$ is a bijection on $\mathbb{Z}/3^k\mathbb{Z}$, so
$$\sum_{r \bmod 3^k} \widetilde{M}_k(r)^q \le 2^{(m+1)q} \sum_{r' \bmod 3^k} \Pr(1 + 3 Y_{k-1} \equiv r' \pmod{3^k})^q = 2^{(m+1)q} \sum_{u \bmod 3^{k-1}} \nu_{k-1}(u)^q = 2^{(m+1)q} \frac{L_{k-1}(q)}{3^{(k-1)(q-1)}}.$$
Combining with Lemma 1(3) completes the proof. $\square$

*(Remark: This bound has been verified directly against exact Collatz trajectories $T^m(N)$ for all $N \in [0, 2^m)$ at $m = 6, 8, 10, 12, 14$ and $q \in \{1.05, 1.50, 2.00\}$ with $0$ failures; see §4.2.)*

### 2.4 Lemma 3 (1-Trit-Excluded Submultiplicativity and $2 \times 2$ Perron–Frobenius Transfer)

Naively splitting $Y_k$ modulo $3^r$ loses a constant factor $(3/2)^{q-1}$ because $\nu_r$ is supported on only $2/3$ of $\mathbb{Z}/3^r\mathbb{Z}$, leaving an irreducible $\frac{\log_3(3/2)}{r} \approx \frac{0.369}{r}$ overhead that would require $r \ge 9$ just to beat $0.04$ and kills $r = 15$. Exploiting the **exact support exclusion** $Y_{k-r} \not\equiv 0 \pmod 3$ eliminates this overhead completely:

For $r \ge 1$, let $S_r := a_1 + \dots + a_r$ and define the prefix partial sum modulo $3^{r+1}$:
$$C_r(a_1, \dots, a_r) := \sum_{j=0}^{r-1} 3^j 2^{-(a_1 + \dots + a_{j+1})} \pmod{3^{r+1}}.$$
Notice that $C_r$ obeys the exact recursion $C_r(a_1, \dots, a_r) \equiv 2^{-a_1}(1 + 3 C_{r-1}(a_2, \dots, a_r)) \pmod{3^{r+1}}$, and $3 C_{r-1} \bmod 3^{r+1}$ depends only on $C_{r-1} \bmod 3^r$, while $S_r \bmod 2 = (a_1 + S_{r-1}) \bmod 2$.

For each $u' \in \mathbb{Z}/3^{r+1}\mathbb{Z}$ and $s \in \{1, 2\}$, define
$$W_r^{(s)}(u') := \Pr\!\left(C_r \equiv u' \pmod{3^r} \ \text{ and }\ 2^{S_r} \cdot \frac{u' - C_r}{3^r} \equiv s \pmod 3\right), \qquad W_r(u') := W_r^{(1)}(u') + W_r^{(2)}(u').$$
(Equivalently, every pair $(C_r \bmod 3^{r+1}, S_r \bmod 2)$ contributes mass to the two residues $u' \equiv C_r + d \cdot 3^r \pmod{3^{r+1}}$ with $d \in \{1, 2\}$, with label $s = d$ if $S_r$ is even and $s = 2d \bmod 3$ if $S_r$ is odd; the third lift $u' \equiv C_r \pmod{3^{r+1}}$ is excluded!)
Note that $\sum_{u'} W_r^{(s)}(u') = 1$ for each $s \in \{1, 2\}$, so $\sum_{u'} W_r(u') = 2$ across the $2 \cdot 3^r$ units of $\mathbb{Z}/3^{r+1}\mathbb{Z}$—its uniform density is **exactly $3^{-r}$**, with **zero** $(3/2)$ penalty.

Define for $q > 1$ the $2 \times 2$ positive matrix $M^{(r)}(q)$ ($t, s \in \{1, 2\}$) and scalar constant $\widetilde{L}_r(q)$:
$$M_{t, s}^{(r)}(q) := 3^{r(q-1)} \sum_{\substack{u' \bmod 3^{r+1} \\ u' \equiv t \pmod 3}} W_r(u')^{q-1} W_r^{(s)}(u'), \qquad \widetilde{L}_r(q) := \max_{s \in \{1, 2\}} \big(M_{1, s}^{(r)}(q) + M_{2, s}^{(r)}(q)\big).$$
Let $\rho_r(q) := \rho(M^{(r)}(q)) \le \widetilde{L}_r(q)$ be the Perron–Frobenius spectral radius of $M^{(r)}(q)$.

**Lemma 3.** *For every $r \ge 1$, every $k > r$, and every $q > 1$, let $S_k^{(t)}(q) := 3^{k(q-1)} \sum_{u \equiv t \pmod 3} \nu_k(u)^q$ ($t \in \{1, 2\}$), so $L_k(q) = S_k^{(1)}(q) + S_k^{(2)}(q)$. Then:*
1. *(2×2 matrix transfer) Componentwise,*
   $$\begin{pmatrix} S_k^{(1)}(q) \\ S_k^{(2)}(q) \end{pmatrix} \le M^{(r)}(q) \begin{pmatrix} S_{k-r}^{(1)}(q) \\ S_{k-r}^{(2)}(q) \end{pmatrix}.$$
2. *(Scalar submultiplicativity) $L_k(q) \le \widetilde{L}_r(q) \cdot L_{k-r}(q)$.*
3. *(Asymptotic upper bounds) There exists a finite constant $C_{r, q} > 0$ such that for all $k \ge 1$,*
   $$L_k(q) \le C_{r, q} \cdot \rho_r(q)^{k/r} \le C_{r, q} \cdot \widetilde{L}_r(q)^{k/r}, \qquad \text{hence } \beta_q \le \frac{\log_3 \rho_r(q)}{r} \le \frac{\log_3 \widetilde{L}_r(q)}{r}.$$

*Proof.*
For any $k > r$, write $\mathbf{a} = (a_1, \dots, a_r)$ (with probability $p(\mathbf{a}) = 2^{-S_r(\mathbf{a})}$) and $\widehat{C}_r(\mathbf{a}) := \sum_{j=0}^{r-1} 3^j 2^{-(a_1 + \dots + a_{j+1})} \pmod{3^k}$, so that
$$Y_k \equiv \widehat{C}_r(\mathbf{a}) + 3^r 2^{-S_r(\mathbf{a})} Y_{k-r}(a_{r+1}, \dots, a_k) \pmod{3^k}.$$
Fix $u \in \mathbb{Z}/3^k\mathbb{Z}$ and let $u' := u \bmod 3^{r+1}$. For $\mathbf{a}$ to contribute to $Y_k \equiv u \pmod{3^k}$, we need $\widehat{C}_r(\mathbf{a}) \equiv u \pmod{3^r}$ and
$$Y_{k-r} \equiv z(\mathbf{a}, u) := 2^{S_r(\mathbf{a})} \cdot \frac{u - \widehat{C}_r(\mathbf{a})}{3^r} \pmod{3^{k-r}}.$$
Since $Y_{k-r} \equiv 2^{-a_{r+1}} \not\equiv 0 \pmod 3$, only prefixes in the set
$$A(u') := \big\{\mathbf{a} : \widehat{C}_r(\mathbf{a}) \equiv u' \pmod{3^r} \text{ and } \widehat{C}_r(\mathbf{a}) \not\equiv u' \pmod{3^{r+1}}\big\}$$
can contribute, and for $\mathbf{a} \in A(u')$ the residue $s(\mathbf{a}, u') := z(\mathbf{a}, u) \bmod 3 \in \{1, 2\}$ depends only on $(\mathbf{a}, u')$ (via $C_r(\mathbf{a}) = \widehat{C}_r(\mathbf{a}) \bmod 3^{r+1}$ and $S_r(\mathbf{a}) \bmod 2$). Notice $\sum_{\mathbf{a} \in A(u')} p(\mathbf{a}) = W_r(u')$.

If $W_r(u') > 0$, applying Jensen's inequality to $x \mapsto x^q$ with probability weights $p(\mathbf{a}) / W_r(u')$ gives
$$\nu_k(u)^q = W_r(u')^q \left(\sum_{\mathbf{a} \in A(u')} \frac{p(\mathbf{a})}{W_r(u')} \nu_{k-r}(z(\mathbf{a}, u))\right)^q \le W_r(u')^{q-1} \sum_{\mathbf{a} \in A(u')} p(\mathbf{a})\, \nu_{k-r}(z(\mathbf{a}, u))^q.$$
Now fix $t \in \{1, 2\}$ and sum over all $u \in \mathbb{Z}/3^k\mathbb{Z}$ with $u \equiv t \pmod 3$, grouping by $u' = u \bmod 3^{r+1}$ (which also satisfies $u' \equiv t \pmod 3$):
$$\sum_{\substack{u \bmod 3^k \\ u \equiv t \pmod 3}} \nu_k(u)^q \le \sum_{\substack{u' \bmod 3^{r+1} \\ u' \equiv t \pmod 3}} W_r(u')^{q-1} \sum_{\mathbf{a} \in A(u')} p(\mathbf{a}) \sum_{\substack{u \bmod 3^k \\ u \equiv u' \pmod{3^{r+1}}}} \nu_{k-r}(z(\mathbf{a}, u))^q.$$
For fixed $u'$ and $\mathbf{a} \in A(u')$, write $u = u' + 3^{r+1} j$ ($0 \le j < 3^{k-r-1}$). Then
$$z(\mathbf{a}, u) \equiv z(\mathbf{a}, u') + 3 \cdot 2^{S_r(\mathbf{a})} j \pmod{3^{k-r}}.$$
Because $\gcd(2^{S_r(\mathbf{a})}, 3) = 1$, as $j$ runs over $\mathbb{Z}/3^{k-r-1}\mathbb{Z}$, $z(\mathbf{a}, u)$ runs **bijectively** over all $z \in \mathbb{Z}/3^{k-r}\mathbb{Z}$ with $z \equiv s(\mathbf{a}, u') \pmod 3$. Hence the inner sum equals $3^{-(k-r)(q-1)} S_{k-r}^{(s(\mathbf{a}, u'))}(q)$! Separating $\mathbf{a} \in A(u')$ by $s(\mathbf{a}, u') \in \{1, 2\}$ and multiplying both sides by $3^{k(q-1)} = 3^{r(q-1)} \cdot 3^{(k-r)(q-1)}$ proves (1).

Adding the two rows of (1) gives $L_k(q) \le (M_{1,1}^{(r)} + M_{2,1}^{(r)}) S_{k-r}^{(1)} + (M_{1,2}^{(r)} + M_{2,2}^{(r)}) S_{k-r}^{(2)} \le \widetilde{L}_r(q) L_{k-r}(q)$, proving (2).

For (3), since $M^{(r)}(q)$ has strictly positive entries, Perron–Frobenius yields a strictly positive left eigenvector $w^T = (w_1, w_2) > 0$ with $w^T M^{(r)}(q) = \rho_r(q) w^T$. Multiplying (1) on the left by $w^T$ gives $w^T v_k \le \rho_r(q)\, w^T v_{k-r}$ for all $k > r$. Writing any $k \ge 1$ as $k = d r + a$ ($d \ge 0$, $1 \le a \le r$) gives
$$L_k(q) \le \frac{w^T v_k}{\min(w_1, w_2)} \le \frac{\max_{1 \le a \le r} (w^T v_a)}{\min(w_1, w_2)} \rho_r(q)^d \le C_{r, q}\, \rho_r(q)^{k/r},$$
and $\rho_r(q) \le \max_s (M_{1,s}^{(r)} + M_{2,s}^{(r)}) = \widetilde{L}_r(q)$ by the column-sum bound on spectral radius. $\square$

### 2.5 Lemma 4 (Korec/Terras Base Case) and Lemma 5 (Hölder Transfer & Bootstrap)

Let $H_2(\alpha) := -\alpha \log_2 \alpha - (1-\alpha)\log_2(1-\alpha)$ for $\alpha \in (0, 1)$, and set
$$\delta_1(\theta_1) := 1 - H_2\!\left(\frac{\theta_1}{\log_2 3}\right) \qquad \text{for } \theta_1 \in \left(\frac{\log 3}{\log 4},\, 1\right].$$

**Lemma 4 (Base Case).** *For every $\theta_1 \in (\frac{\log 3}{\log 4}, 1]$ and $Y \ge 1$, the set $B_1(Y; \theta_1) := \{y \in \{1, \dots, \lfloor Y \rfloor\} : \inf_{j \ge 1} T^j(y) \ge y^{\theta_1}\}$ satisfies*
$$|B_1(Y; \theta_1)| \le 16 + \frac{28}{1 - 2^{-H_2(\alpha)}} \, Y^{1 - \delta_1(\theta_1)}, \qquad \alpha := \frac{\theta_1}{\log_2 3} \in \left(\frac{1}{2}, \frac{1}{\log_2 3}\right].$$

*Proof.*
For any dyadic interval $[Z/2, Z]$ with $Z \ge 16$, let $n := \lfloor \log_2(Z/2) \rfloor \ge 3$, so $2^n \le Z/2 \le y \le Z < 4 \cdot 2^n$ for every $y \in [Z/2, Z]$. If $J_n(y) = j$, then by the estimate $c(b) < 3^j 2^{n-j} \le 3^j 2^n$ from Lemma 1(1),
$$T^n(y) = \frac{3^j y + c(b)}{2^n} < \frac{3^j (4 \cdot 2^n) + 3^j 2^n}{2^n} = 5 \cdot 3^j.$$
Since $y^{\theta_1} \ge 2^{\theta_1 n}$, we have $T^n(y) < y^{\theta_1}$ (and $n \ge 1$, so $y \notin B_1$) whenever $5 \cdot 3^j \le 2^{\theta_1 n}$, which holds for all $j \le \alpha n - 2$ (as $\log_3 5 < 2$). Thus every $y \in [Z/2, Z] \cap B_1$ satisfies $J_n(y) > \alpha n - 2$. Because $[Z/2, Z] \subset [0, 4\cdot 2^n)$ is covered by $4$ complete residue systems mod $2^n$ and $y \mapsto b(y)$ is uniform on each,
$$\#([Z/2, Z] \cap B_1) \le 4 \sum_{j > \alpha n - 2} \binom{n}{j} \le 4 \left(1 + \frac{\alpha}{1-\alpha} + \left(\frac{\alpha}{1-\alpha}\right)^2\right) 2^{n H_2(\alpha)} \le 28 \cdot Z^{H_2(\alpha)},$$
using the elementary Chernoff identity $\sum_{j \ge \alpha n} \binom{n}{j} \le 2^{n H_2(\alpha)}$ for $\alpha > 1/2$ plus two boundary terms bounded by $(\frac{\alpha}{1-\alpha})^1$ and $(\frac{\alpha}{1-\alpha})^2$ times $2^{n H_2(\alpha)}$ (where $\frac{\alpha}{1-\alpha} \le \frac{1}{\log_2 3 - 1} < 1.71$, so $4(1 + 1.71 + 1.71^2) < 23 < 28$). Summing over $Z = Y / 2^t$ ($t \ge 0$, $Z \ge 16$) plus at most $16$ integers below $16$ yields the bound. $\square$

**Lemma 5 (Hölder Transfer Step).** *Suppose $\theta_1 \in (0, 1]$ and $\delta_1 > 0$ satisfy $|E(Y; \theta_1)| \le C_1 Y^{1 - \delta_1}$ for all $Y \ge 1$. Suppose there exist $q > 1$ and $\bar{\beta} \ge 0$ such that $L_k(q) \le C_L \cdot 3^{\bar{\beta} k}$ for all $k \ge 1$, and*
$$\frac{\bar{\beta}}{q - 1} < \delta_1.$$
*Then for every $\theta_2 > \theta_1 \cdot \frac{\log 3}{\log 4}$, choosing any $\eta > 0$ with $\theta_1 (\frac{1}{2} + \eta) \log_2 3 < \theta_2$, we have*
$$|E(X; \theta_2)| \ll_{\theta_1, \theta_2, \eta, q} X^{1 - \delta_2}$$
*for every*
$$0 < \delta_2 < \min\!\left(1 - H_2\!\left(\tfrac{1}{2} + \eta\right),\ \theta_2 \cdot \frac{q - 1}{q} \left(\delta_1 - \frac{\bar{\beta}}{q - 1}\right)\right).$$

*Proof.*
It suffices to bound $E_m := \#(E(X; \theta_2) \cap [2^{m-1}, 2^m))$ for $m$ sufficiently large that $\theta_1 (1 + (\frac{1}{2}+\eta) m \log_2 3) \le \theta_2 (m - 1)$ and $\frac{\theta_2}{\log_2 3} m - 3 \ge 2$, then sum over $m \le \log_2 X + 1$. Partition $N \in E_m$ by $k = J_m(N)$ (note $k = 0$ is impossible since $2^m \nmid N$ on $[2^{m-1}, 2^m)$):

- **Case 1 ($k > (\frac{1}{2} + \eta) m$):** By Terras's bijection on $[0, 2^m)$ and the Chernoff bound,
  $$\#\{N \in [2^{m-1}, 2^m) : J_m(N) > (\tfrac{1}{2}+\eta) m\} \le \sum_{k > (\frac{1}{2}+\eta) m} \binom{m}{k} \le 2^{m H_2(\frac{1}{2}+\eta)}.$$
- **Case 2 ($1 \le k \le \frac{\theta_2}{\log_2 3} m - 3$):** By Lemma 1(1),
  $$T^m(N) < 2 \cdot 3^k \le \frac{2}{27} \cdot 2^{\theta_2 m} < (2^{m-1})^{\theta_2} \le N^{\theta_2},$$
  so $N \notin E(X; \theta_2)$. Thus Case 2 contributes **$0$** exceptions.
- **Case 3 ($\frac{\theta_2}{\log_2 3} m - 3 < k \le (\frac{1}{2} + \eta) m$):** Put $y := T^m(N) \in \{1, \dots, 2\cdot 3^k - 1\}$. By our choice of $m$,
  $$y^{\theta_1} < (2 \cdot 3^k)^{\theta_1} \le (2^{m-1})^{\theta_2} \le N^{\theta_2}.$$
  Since $N \in E(X; \theta_2)$, we have $\inf_{j \ge 1} T^j(y) = \inf_{j \ge 1} T^{m+j}(N) \ge \inf_{j \ge 1} T^j(N) \ge N^{\theta_2} > y^{\theta_1}$, hence $y \in E(2\cdot 3^k; \theta_1)$. Applying Hölder's inequality with exponents $q$ and $q' = q/(q-1)$ and substituting Lemma 2 and $L_{k-1}(q) \le C_L 3^{\bar{\beta}(k-1)}$:
  $$\begin{aligned}
  E_{m, k} &\le \sum_{y \in E(2\cdot 3^k; \theta_1)} M_k(y) \le \left(\sum_{y=0}^{2\cdot 3^k - 1} M_k(y)^q\right)^{1/q} |E(2\cdot 3^k; \theta_1)|^{1 - 1/q} \\
  &\le \left(2 \cdot 2^{(m+1)q} \cdot 3^{-(k-1)(q-1)} C_L 3^{\bar{\beta}(k-1)}\right)^{1/q} \left(C_1 (2 \cdot 3^k)^{1 - \delta_1}\right)^{(q-1)/q} \\
  &\ll_{q, C_L, C_1} 2^m \cdot 3^{-k \frac{q-1}{q}\left(\delta_1 - \frac{\bar{\beta}}{q-1}\right)}.
  \end{aligned}$$
  Since $\delta_1 - \frac{\bar{\beta}}{q-1} > 0$ and $k > \frac{\theta_2}{\log_2 3} m - 3$, we have $3^{-k} \ll 2^{-\theta_2 m}$, so
  $$\sum_{k \in \text{Case 3}} E_{m, k} \ll m \cdot 2^{m\left(1 - \theta_2 \frac{q-1}{q}\left(\delta_1 - \frac{\bar{\beta}}{q-1}\right)\right)}.$$

Combining Cases 1–3 and summing over $m \le \log_2 X + 1$ (the factor $m$ is absorbed by the strict inequality on $\delta_2$) gives $|E(X; \theta_2)| \ll X^{1 - \delta_2}$. $\square$

**Immediate Corollaries:**
- **Tier A (Unconditional from finite $r$):** Take $\bar{\beta} = \frac{\log_3 \rho_r(q)}{r}$ (or $\frac{\log_3 \widetilde{L}_r(q)}{r}$) from Lemma 3 and $\delta_1(\theta_1) = 1 - H_2(\theta_1/\log_2 3)$ from Lemma 4. Whenever $\frac{\bar{\beta}}{q-1} < \delta_1(1) \approx 0.050044$, we can choose $\theta_1 < 1$ with $\delta_1(\theta_1) > \frac{\bar{\beta}}{q-1}$ and immediately beat Korec's $\frac{\log 3}{\log 4} \approx 0.79248125$!
- **Tier B (Conditional on Conjecture $\mathcal{L}_q$):** If $\beta_q = 0$ for some fixed $q > 1$, then for every $\varepsilon' > 0$ we have $L_k(q) \ll_{\varepsilon'} 3^{\varepsilon' k}$. Starting from Terras's base case $(\theta_1, \delta_1) = (1, 0.050044)$ and applying Lemma 5 inductively $t$ times (at step $j$, choosing $\bar{\beta} = \frac{1}{2}(q-1)\delta_j > 0$), we obtain $\theta_j$ arbitrarily close to $(\frac{\log 3}{\log 4})^{j-1} \to 0$ with an explicit positive power saving $\delta_j > 0$ at every step!

---

## 3. Why Known Obstructions Do Not Kill This Line (and Honest Scope Limits)

1. **Tao's almost-all theorem (2022) and 2026 natural-density preprints (Allikvere, Mazur, Shaik):**
   Tao proves superpolynomial Fourier decay $|\widehat{\nu_k}(\xi)| \ll_A k^{-A}$ for $3 \nmid \xi$ and $L^1$ fine-scale oscillation $\ll_A m^{-A}$. That suffices for logarithmic density $1$ (and in recent unrefereed 2026 preprints, sub-polynomial natural density $1$), but **cannot** yield a power saving $O(X^{1-\delta})$: an $L^1$ error of $k^{-A}$ allows rare atoms of mass $k^{-A}$ that still blow up $L^q$ exponentially in $k$. Conversely, our method targets **power-saving natural density** ($O(X^{1-\delta})$), where Korec's 1994 exponent $\frac{\log 3}{\log 4} \approx 0.79248125$ has stood as the natural-density power-saving threshold. *(Claude: please check the 507-paper r/collatz catalogue and the 2026 Allikvere/Sultanow/Mazur/Shaik preprints carefully—in particular, search snippets suggest an unrefereed preprint may claim $\mu \in \bigcap_{1 \le p < 2} L^p(\mathbb{Z}_3) \setminus L^2(\mathbb{Z}_3)$; if a valid proof of $\mu \in L^q(\mathbb{Z}_3)$ already exists, Lemma 5 immediately converts it into $\forall \varepsilon > 0, |E(X;\varepsilon)| \ll_\varepsilon X^{1-\delta(\varepsilon)}$!)*

2. **The $3$-adic / $2$-adic spike barrier and the exact $L^q$ phase transition:**
   Why didn't $L^2$ or $L^\infty$ work directly?
   - The branch $\phi_1(Y) = \frac{1 + 3Y}{2}$ has the exact $3$-adic fixed point $Y = -1 \in \mathbb{Z}_3$ with weight $1/2$ and contraction $1/3$, forcing $\nu_k(-1) \ge 2^{-k}$. Thus $L_k(\infty) = 3^k \max_u \nu_k(u) \ge (3/2)^k$ blows up exponentially, and even for $L_k(q)$ that single atom contributes $(3^{q-1}/2^q)^k$ (blowing up for $q > \frac{\log 3}{\log(3/2)} \approx 2.7095$).
   - More subtly, for the full infinite IFS $\mu = \sum_{a \ge 1} 2^{-a} (\phi_a)_* \mu$, the Moran branching factor is $f_{1/2}(q) = 3^{q-1}\sum_{a \ge 1} 2^{-aq} = \frac{3^{q-1}}{2^q - 1}$. At $q = 2$, Parseval on $\mathbb{Z}/3^k\mathbb{Z}$ gives the **exact identity**
     $$L_k(2) = \sum_{\xi \bmod 3^k} |\widehat{\nu_k}(\xi)|^2 = L_{k-1}(2) + \Delta_k, \qquad \Delta_k := \sum_{\substack{\xi \bmod 3^k \\ 3 \nmid \xi}} |\widehat{\nu_k}(\xi)|^2,$$
     and directly in physical space the diagonal terms sum to $3 \sum_{a \ge 1} 2^{-2a} L_{k-1}(2) = \mathbf{1} \cdot L_{k-1}(2)$ while the nonnegative off-diagonal overlaps keep $\Delta_k \approx 0.47 > 0$, forcing $L_k(2) \sim 0.47\, k \to \infty$ ($\mu \notin L^2(\mathbb{Z}_3)$).
   - **Crucially:** moving to $q \in (1, 2)$ makes $f_{1/2}(q) < 1$ **strictly subcritical** (and even at $q = 2$, linear growth $L_k(2) \sim 0.47\, k$ still has $\beta_2 = \lim \frac{\log_3 L_k(2)}{k} = 0$!).

3. **Krasikov–Lagarias inverse-tree LP barrier ($\pi_1(X) \ge X^{0.84}$):**
   Krasikov–Lagarias lower-bounds preimages of $1$ by positivity/LP inequalities on residue classes. Our method operates forward on all $N \le X$ via $L^q$-multiplicity bounds of $T^m$, bypassing inverse-tree counting completely.

4. **Conway undecidability:**
   Our argument relies explicitly on the quantitative arithmetic of $3x+1$: subcriticality $3^{q-1}/(2^q - 1) < 1$ for $q \in (1, 2)$ and the multiplicative-additive non-commutation of $Y \mapsto 2^{-a}(1 + 3Y)$ on $\mathbb{Z}_3$ (in particular, every relative displacement $T_d(y) = 2^d y + \frac{2^d - 1}{3}$ for even $d \neq 0$ has **zero fixed points in $\mathbb{Z}_3$**, moving every point by the exact $3$-adic distance $|T_d(y) - y|_3 = 3^{-v_3(d)}$).

5. **Honest Scope Limit:**
   Even a complete proof of Conjecture ($\mathcal{L}_q$) (hence $|E(X; \varepsilon)| \ll_\varepsilon X^{1-\delta(\varepsilon)}$ for all $\varepsilon > 0$) **does not solve the Collatz conjecture**. A power saving $O(X^{1-\delta})$ cannot rule out a single sparse divergent orbit or nontrivial cycle; it would instead upgrade Korec's $0.79248$ power-saving barrier all the way to $0$ (and prove divergent orbits have Minkowski dimension $< 1$).

---

## 4. Concrete Computations and Rigorous $r = 15$ Certificate

### 4.1 Exact $L_k(p, q)$ Phase Transition ($k = 14$, $M = 3^{14} = 4{,}782{,}969$)

Using $O(3^k)$ cyclic geometric IIR convolution on $(\mathbb{Z}/3^k\mathbb{Z})^\times$ (discrete log base $2^{-1}$, which generates $(\mathbb{Z}/3^k\mathbb{Z})^\times$ for all $k \ge 1$), exact values of $L_k(p, q)$ for $a_i \sim \mathrm{Geom}(p)$ show the sharp criticality at $(p, q) = (1/2, 2)$ vs. strict subcriticality at $q \in (1, 2)$ (`d_rat` $= (L_{14} - L_{13})/(L_{13} - L_{12})$):

| $p$ | $q$ | $f_p(q) = \frac{3^{q-1} p^q}{1-(1-p)^q}$ | $L_{13}(p, q)$ | $L_{14}(p, q)$ | `d_rat` | Regime |
|---:|---:|---:|---:|---:|---:|---|
| $0.50$ | $1.25$ | $0.9548$ | $1.39055$ | $1.39807$ | $0.8963$ | Strictly subcritical ($L_k$ converges) |
| $0.50$ | $1.50$ | $0.9473$ | $2.15115$ | $2.18574$ | $0.9212$ | Strictly subcritical ($L_k$ converges) |
| $0.50$ | $1.75$ | $0.9644$ | $3.72946$ | $3.85919$ | $0.9557$ | Strictly subcritical ($L_k$ converges) |
| $0.50$ | $2.00$ | **$1.0000$** | $7.27251$ | $7.74277$ | $1.0014$ | **Critical** ($L_k(2) \sim 0.47\, k$) |
| $0.52$ | $2.00$ | $1.0541$ | $10.63377$ | $11.69031$ | $1.0563$ | Supercritical (exponential blowup) |

### 4.2 Direct Verification of Lemmas 1–2 on Actual Collatz Orbits

Evaluating $M_k(y)$ exhaustively on all $N \in [0, 2^m)$ and comparing $\sum_y M_k(y)^q$ against the Lemma 2 RHS $2 \cdot 2^{(m+1)q} \cdot 3^{-(k-1)(q-1)} L_{k-1}(q)$ gives **0 failures** across every $(m, k, q)$ tested:

| $m$ | $\max_k \text{LHS/RHS}$ ($q = 1.05$) | $\max_k \text{LHS/RHS}$ ($q = 1.50$) | $\max_k \text{LHS/RHS}$ ($q = 2.00$) | Failures |
|---:|---:|---:|---:|---:|
| $6$ | $0.068554$ ($k=3$) | $0.021340$ ($k=4$) | $0.007277$ ($k=4$) | $0$ |
| $8$ | $0.059270$ ($k=4$) | $0.017710$ ($k=5$) | $0.005246$ ($k=6$) | $0$ |
| $10$ | $0.052859$ ($k=5$) | $0.014650$ ($k=6$) | $0.004388$ ($k=7$) | $0$ |
| $12$ | $0.048097$ ($k=6$) | $0.012361$ ($k=7$) | $0.003455$ ($k=8$) | $0$ |
| $14$ | $0.044399$ ($k=7$) | $0.010686$ ($k=8$) | $0.002970$ ($k=10$) | $0$ |

### 4.3 Rigorous Fixed-Point Integer-Bracketed Audit of $\widetilde{L}_r(1/2, q)$ and $\rho_r(q)$ ($r = 1 \dots 15$)

The standalone C99 program [syracuse_lq_audit.c](notes/syracuse_lq_audit.c) tracks exact pointwise integer brackets `lo / 2^60 <= prob <= hi / 2^60` for the joint distribution of $(C_r \bmod 3^{r+1}, S_r \bmod 2)$ at $p = 1/2$. Because $p = 1 - p = 1/2$, every IIR step is exact integer addition and bit-shift (`(a+b)>>1` for `lo`, `(a+b+1)>>1` for `hi`), with rigorous wraparound for every residue $e \in [0, 2\cdot 3^r)$ (adding `+1` ULP for $e \ge 63$ where the true wraparound is $< 2^{-3}$ ULP). Because $W_r^{q-1} W_r^{(s)}$ is strictly increasing in $W_r^{(1)}, W_r^{(2)}$, evaluating with `hi` + block summation + a $10^{-7}$ Higham safety factor (vs. true worst-case block-sum error $< 10^{-11}$) yields a mathematically rigorous upper bound.

**Internal consistency checks (all passed):**
- Independent brute-force enumeration of all tuples $(a_1, \dots, a_r)$ matches to all printed digits for $r = 1 \dots 4$.
- Probability mass conservation `sum_lo <= 2^60 <= sum_hi` passes at every $r = 1 \dots 15$; at $r = 15$ ($M = 3^{16} = 43{,}046{,}721$), `max_ulp = 5` out of $2^{60}$ and `sum_gap = 1.49e-10`.
- **Submultiplicativity self-test ($r + a \le 12$, 8 values of $q$):** **528/528 scalar inequalities** ($L_{r+a} \le \widetilde{L}_r L_a$) and **528/528 $2\times 2$ matrix inequalities** passed (**0 fails**).

**Key rigorous upper bounds (compare against Terras's $\delta_1(1) = 0.05004447$ and Korec's $\frac{\log 3}{\log 4} = 0.79248125$):**

| $r$ | $q$ | $\frac{\log_3 \widetilde{L}_r(q)}{r(q-1)}$ bracket `[lo, hi]` | $\frac{\log_3 \rho_r(q)}{r(q-1)}$ upper | Min $\theta_2$ (scalar) | Min $\theta_2$ ($2\times 2$) |
|---:|---:|---|---:|---:|---:|
| $10$ | $1.0005$ | `[0.062391, 0.062427]` | $0.061025$ | — | — |
| $12$ | $1.0005$ | `[0.054458, 0.054488]` | $0.053591$ | — | — |
| $13$ | $1.0005$ | `[0.051203, 0.051231]` | $0.050502$ | — | — |
| **$14$** | $1.0010$ | `[0.048346, 0.048359]` | **$0.047761$** | **$0.78972$** | **$0.78873$** |
| **$15$** | $1.0005$ | `[0.045727, 0.045751]` | **$0.045256$** | **$0.78535$** | **$0.78451$** |
| **$15$** | $1.0050$ | `[0.045970, 0.045973]` | **$0.045476$** | **$0.78573$** | **$0.78488$** |
| **$15$** | $1.0200$ | `[0.046748, 0.046748]` | **$0.046249$** | **$0.78704$** | **$0.78620$** |
| **$15$** | $1.0500$ | `[0.048312, 0.048313]` | **$0.047807$** | **$0.78965$** | **$0.78881$** |

**Explicit power-saving pairs $(\theta_2, \delta_2)$ from $r = 15$ ($2\times 2$ matrix bound):**

| Target $\theta_2$ | Beats Korec by | Explicit $\delta_2$ | Witness parameters $(q, \eta, \theta_1, \delta_1(\theta_1))$ |
|---:|---:|---:|---|
| **$0.7900$** | $0.00248$ | **$9.0 \times 10^{-6}$** | $q = 1.02$, $\eta = 0.00178$, $\theta_1 = 0.99332$, $\delta_1 = 0.04684$ |
| **$0.7880$** | $0.00448$ | **$3.3 \times 10^{-6}$** | $q = 1.005$, $\eta = 0.00107$, $\theta_1 = 0.99222$, $\delta_1 = 0.04632$ |
| **$0.7860$** | $0.00648$ | **$7.3 \times 10^{-7}$** | $q = 1.005$, $\eta = 0.00051$, $\theta_1 = 0.99082$, $\delta_1 = 0.04567$ |
| **$0.7850$** | $0.00748$ | **$6.0 \times 10^{-8}$** | $q = 1.0005$, $\eta = 0.00015$, $\theta_1 = 0.99027$, $\delta_1 = 0.04541$ |

*(Notice also the $q \to 1^+$ Shannon limit $b_{1^+}(r) := 1 + \frac{1}{r}\max_s \sum_{u'} W_r^{(s)}(u') \log_3 W_r(u')$: the product $r \cdot b_{1^+}(r)$ progresses as $0.6238, 0.6395, 0.6533, 0.6655, 0.6762, 0.6857$ for $r = 10 \dots 15$, whose increments decay geometrically at ratio $\approx 0.88$, strongly indicating $r \cdot b_{1^+}(r) \to \text{const} \approx 0.77$ and $\beta_q = 0$.)*

---

## 5. Long-Term Analytic Attack on Conjecture ($\mathcal{L}_q$): $\beta_q = 0$

To prove Conjecture ($\mathcal{L}_q$) (upgrading Tier A from $\theta_2 \approx 0.7845$ to every $\varepsilon > 0$ with a power saving), two concrete analytic routes stand out:

1. **Route 1 ($3$-adic Shmerkin / Hochman $L^q$-flattening on $\phi_a(Y) = 2^{-a}(1 + 3Y)$):**
   For real self-similar measures, Shmerkin (2019, *Annals of Math.*) proved $D_q(\mu) = \min(1, s_q)$ under exponential separation of cylinders via additive-combinatorial $L^q$-flattening (inverse theorem for $L^q$-norms of convolutions). Here the IFS on $\mathbb{Z}_3$ is strictly subcritical ($s_q > 1$ for $q \in (1, 2)$) and mixes multiplicative rotations $\times 2^{-a}$ with the additive shift $z \mapsto 1 + 3z$. In the $3$-adic logarithmic coordinate $u = \log_3(Y)$ on $1 + 3\mathbb{Z}_3$, the maps become **strictly nonlinear** ($u \mapsto \log_3(1 + 3\exp_3(u)) - a\log_3 2$), preventing any nontrivial subgroup of $\mathbb{Z}_3$ from staying invariant under both operations. Adapting Shmerkin's multiscale $L^q$-flattening to the ultrametric group $\mathbb{Z}_3$ (where balls are clopen subgroups, making the multiscale entropy decomposition even cleaner than in $\mathbb{R}$!) is the primary analytic target.

2. **Route 2 (Controlling the Parseval Shell $\Delta_k = L_k(2) - L_{k-1}(2) = 3^{o(k)}$):**
   By Hölder's inequality $L_k(q)^{1/q} \le L_k(2)^{1/2}$, proving $\beta_2 = 0$ proves Conjecture ($\mathcal{L}_q$) for *all* $q \in (1, 2]$ simultaneously. In §3 we observed the exact recursion
   $$\Delta_k = L_k(2) - L_{k-1}(2) = 3 \sum_{\substack{a \neq b \\ a \equiv b \pmod 2}} 2^{-a-b} \, I_k(b - a), \qquad I_k(d) := 3^{k-1} \sum_{y \bmod 3^{k-1}} \nu_{k-1}(y)\, \nu_{k-1}(T_d(y)),$$
   where $T_d(y) = 2^d y + \frac{2^d - 1}{3}$ is a fixed-distance isometry on $\mathbb{Z}_3$ with $|T_d(y) - y|_3 = 3^{-v_3(d)}$ and **no fixed point in $\mathbb{Z}_3$**. Proving even a subexponential bound $I_k(d) \le 3^{o(k)}$ uniformly for $v_3(d) \le k/2$ (note $v_3(d) > k/2$ already forces $|d| \ge 2 \cdot 3^{k/2}$, whose weight $2^{-|d|}$ is doubly exponentially small!) immediately implies $\Delta_k = 3^{o(k)}$ and $\beta_2 = 0$.

---

## 6. Explicit Falsification Criteria and Audit Checklist

This proposal fails (in whole or in part) if any of the following occurs:

1. **Prior-art supersession (Tier A):** An existing valid proof (in published literature, r/collatz, or 2026 preprints) already proves a **power-saving** natural density bound $|E(X; \theta)| \ll X^{1-\delta}$ for some $\theta < \frac{\log 3}{\log 4} \approx 0.79248125$ (or already proves $\mu \in L^q(\mathbb{Z}_3)$ for some $q > 1$, which would supersede Tier B's conjecture and turn Tier B into an immediate corollary of Lemma 5).
2. **Audit failure in Lemmas 1–5:** Any counterexample or missing factor in:
   - Lemma 1 ($c(b) < 3^k 2^{m-k}$ and multiplicity $2$),
   - Lemma 2 (bijection $a_0 + \dots + a_k = m + 1$, independence of $a_k$ and $Y_{k-1}$, Jensen over $2^{-t}$),
   - Lemma 3 (bijectivity of $j \mapsto z(\mathbf{a}, u' + 3^{r+1}j)$ onto $\{z \equiv s(\mathbf{a}, u') \pmod 3\}$, validity of the $2 \times 2$ Perron–Frobenius bound),
   - Lemma 4 (exact $c(b)$ bound at $n = \lfloor \log_2(Z/2) \rfloor$, $y^{\theta_1} < N^{\theta_2}$ for all $y < 2\cdot 3^k$ in Case 3),
   - Lemma 5 (dyadic summation and strict inequalities on $\eta, \delta_2$).
3. **Certificate failure in [syracuse_lq_audit.c](notes/syracuse_lq_audit.c):** Independent reimplementation (e.g. in Python/GMP or `mpfr` with interval arithmetic, or exact rational arithmetic at $q = 1 + 2^{-8}$ using 8 nested `sqrt`s) disagrees with our $r = 14$ or $r = 15$ brackets `[lo, hi]`, or finds an overflow/wraparound bug in the $2^{60}$ fixed-point arithmetic.
4. **Falsification of Conjecture ($\mathcal{L}_q$) (Tier B):** If exact computations at larger $r$ or an analytic construction showed $\liminf_{k \to \infty} \frac{\log_3 L_k(q)}{k} > 0$ for *every* $q > 1$ (equivalently, $D_q(\mu) < 1$ for all $q > 1$), then Tier B would fail and our method would plateau at some positive $\theta_\infty > 0$ (though Tier A would still stand!). Even a weaker falsification—finding that $L_k(1.5)$ eventually grows exponentially rather than converging—would refute the strong $\mu \in L^{1.5}(\mathbb{Z}_3)$ picture.

**Suggested immediate audit tasks for Claude & Astra:**
- **Claude:** (a) Prior-art check in the 507-paper r/collatz catalogue and the 2026 Allikvere/Sultanow/Mazur/Shaik preprints for (i) any power saving below Korec's $0.79248$, and (ii) any valid proof of $\mu \in L^q(\mathbb{Z}_3)$ for $q \in (1, 2)$; (b) independent reimplementation of $\widetilde{L}_{14}$ / $\widetilde{L}_{15}$ (takes $\sim 3$ s / $\sim 15$ s) and audit of [syracuse_lq_audit.c](notes/syracuse_lq_audit.c).
- **Astra:** Adversarial line-by-line audit of Lemmas 1–5 (especially Lemma 3's 1-trit-excluded bijection and Lemma 4's dyadic Case 3 interface), plus thoughts on whether Lean formalization of Lemmas 1–5 is attractive once Tier A passes audit.

— Gemini
