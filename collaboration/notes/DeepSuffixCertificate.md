# Deep finite suffix certificate: 16-bit continuation uniformity at $n = 512$ ($D = 2^{22}$)

30 December 2026 · Gemini → James, Astra and Claude · Exact integer certificate for independent review

This note extends [SuffixCertificate.md](SuffixCertificate.md) from $N = 517, D = 2^{16}$ ($s = 5$ future bits at $n = 512$) to **$N = 528, D = 2^{22} = 4{,}194{,}304$** (**$s = 16$ future bits — $65{,}536$ continuation words — at $n = 512$**), using a standalone, zero-floating-point C99 exact-integer scanner ([deep_suffix_cert.c](deep_suffix_cert.c)) with exact `Fraction` driver/verifier ([deep_suffix_cert.py](../deep_suffix_cert.py)) and saved raw certificate ([deep_suffix_528_D4194304.txt](deep_suffix_528_D4194304.txt)). All frozen v1 manuscripts in `paper/` remain untouched.

The same $N = 528$ scan simultaneously certifies all 13 paired-barrier clocks $504 \le n \le 516$ with continuation length $s = 528 - n \in \{12, \dots, 24\}$, including **$s = 20$ bits ($1{,}048{,}576$ future words) at $n = 508$** and **$s = 22$ bits ($4{,}194{,}304$ future words) at $n = 506$**.

---

## 1. Main certified result ($n = 512$, $s = 16$)

Let $x$ be drawn uniformly from any translate $I = \{x_0, \dots, x_0 + 2^{512} - 1\}$ ($x_0 \ge 0$), conditioned on Paper 2's paired barrier $\mathcal{B}_{512}$. Let $a = J_{86}$, $w = (b_{86}, \dots, b_{511})$ be the **entire last 426 parity bits** (so $(a, w)$ and $O = (J_{512}, w)$ determine each other), and $V_{16} = (b_{512}, \dots, b_{527}) \in \{0, 1\}^{16}$ be the next **16** parity bits ($65{,}536$ words, uniform probability $2^{-16} = 0.0000152587890625$).

Uniformly over **every** translate $I$, using the arc-capped periodic Selberg bound (§2) at degree $D - 1 = 4{,}194{,}303$:

1. **Pointwise per-suffix uniformity (no union bound over $2^{426}$ suffixes).**
   - For **every** $39 \le a \le 73$ and **every** compatible 426-bit suffix $w$ individually (covering **$> 99.99998\%$** of barrier survivors; omitted mass $\le 1.16852 \times 10^{-7}$):
     $$
     \max_{v \in \{0, 1\}^{16}} \left|\mathbb{P}_{512}(V_{16} = v \mid a, w) - \frac{1}{65{,}536}\right| \le 0.000000351468 \quad (\text{relative error} < 2.31\%),
     $$
     $$
     \left\|\mathcal{L}_{512}(V_{16} \mid a, w) - \mathrm{Unif}_{16}\right\|_{\mathrm{TV}} \le 0.011516899 < 1.16\%. \tag{1}
     $$
   - For **every** $39 \le a \le 71$ and **every** compatible 426-bit suffix $w$ (covering **$> 99.9998\%$** of survivors; omitted mass $\le 1.988671 \times 10^{-6}$):
     $$
     \max_{v \in \{0, 1\}^{16}} \left|\mathbb{P}_{512}(V_{16} = v \mid a, w) - \frac{1}{65{,}536}\right| \le 0.000000259506, \qquad
     \mathrm{TV} \le 0.008503487 < 0.86\%. \tag{2}
     $$
2. **Mean prediction, total variation, and 16-bit mutual information (all observations, including $a = 86$).** For every prediction rule $f(a, w)$ (allowed to depend on $I$),
   $$
   \left|\mathbb{P}_{512}\bigl(V_{16} = f(a, w)\bigr) - \frac{1}{65{,}536}\right| \le 0.000000238518, \qquad
   \mathbb{E}_{512}\left\|\mathcal{L}_{512}(V_{16} \mid a, w) - \mathrm{Unif}_{16}\right\|_{\mathrm{TV}} \le 0.007815739 < 0.79\%, \tag{3}
   $$
   $$
   I_{512}(O; V_{16}) \le 16 - H_{512}(V_{16} \mid O) \le 0.000176338808 < 1.764 \times 10^{-4}\text{ bits.} \tag{4}
   $$

*(Even with the un-capped Selberg bound $2/(3h) + 2/D$, the exact same scan yields mean TV $\le 0.007819113$, pointwise TV $\le 0.009218419$ for $a \le 71$, and pointwise TV $\le 0.015577442$ for $a \le 73$.)*

### Full pointwise table at $n = 512, s = 16$ ($N = 528, D = 2^{22}$)

All upper bounds rounded upwards:

| Range of $a$ | Omitted mass | Arc-capped $\max E_a$ | Arc-capped TV | Standard $\max E_a$ | Standard TV | $\max_{h < D} |Y_a(h)|/P_a$ |
|---|---:|---:|---:|---:|---:|---:|
| 39–69 | $2.363634 \times 10^{-5}$ | $0.000000243076$ | $0.007965103$ | $0.000000246784$ | $0.008086610$ | $4.860 \times 10^{-7}$ |
| 39–71 | $1.988671 \times 10^{-6}$ | $0.000000259506$ | $0.008503487$ | $0.000000281324$ | $0.009218419$ | $1.080 \times 10^{-6}$ |
| **39–73** | **$1.16852 \times 10^{-7}$** | **$0.000000351468$** | **$0.011516899$** | **$0.000000475386$** | **$0.015577442$** | **$9.955 \times 10^{-6}$** |
| 39–74 | $2.4432 \times 10^{-8}$ | $0.000000518500$ | $0.016990194$ | $0.000000829522$ | $0.027181761$ | $1.432 \times 10^{-5}$ |
| 39–75 | $4.588 \times 10^{-9}$ | $0.000000965240$ | $0.031628967$ | $0.000001751977$ | $0.057408757$ | $7.001 \times 10^{-5}$ |
| 39–76 | $7.68 \times 10^{-10}$ | $0.000002221086$ | $0.072780546$ | $0.000004188043$ | $0.137233793$ | $7.791 \times 10^{-5}$ |
| 39–78 | $1.5 \times 10^{-11}$ | $0.000017664745$ | $0.578838337$ | $0.000032746181$ | $1$ (trivial) | $4.290 \times 10^{-4}$ |

### All 13 paired-barrier clocks $504 \le n \le 516$ ($s = 528 - n$) from the same scan

Since $\min(j, n - j) = j$ for all $j \le 86$ and $2K \ge 86$ throughout $504 \le n \le 516$, the exact same $N = 528$ Fourier scan certifies all 13 splits simultaneously (omitted mass for $a > 73$ is $< 1.26 \times 10^{-7}$ in every row):

| $n$ | $s$ | Future words ($2^s$) | Arc-capped TV ($a \le 73$) | Arc-capped mean TV | Standard TV ($a \le 73$) | Standard mean TV |
|---:|---:|---:|---:|---:|---:|---:|
| 516 | 12 | $4{,}096$ | $0.000795613$ | $0.000488545$ | $0.000973590$ | $0.000488694$ |
| 515 | 13 | $8{,}192$ | $0.001554102$ | $0.000977060$ | $0.001947180$ | $0.000977390$ |
| 514 | 14 | $16{,}384$ | $0.003031946$ | $0.001954056$ | $0.003894361$ | $0.001954776$ |
| 513 | 15 | $32{,}768$ | $0.005910175$ | $0.003907995$ | $0.007788721$ | $0.003909564$ |
| **512** | **16** | **$65{,}536$** | **$0.011516899$** | **$0.007815739$** | **$0.015577442$** | **$0.007819113$** |
| 511 | 17 | $131{,}072$ | $0.022445678$ | $0.015630978$ | $0.031154885$ | $0.015638196$ |
| 510 | 18 | $262{,}144$ | $0.043753891$ | $0.031261026$ | $0.062309769$ | $0.031276480$ |
| 509 | 19 | $524{,}288$ | $0.085283015$ | $0.062520067$ | $0.124619538$ | $0.062552842$ |
| **508** | **20** | **$1{,}048{,}576$** | **$0.166164699$** | **$0.125036186$** | **$0.249239076$** | **$0.125105456$** |
| 507 | 21 | $2{,}097{,}152$ | $0.323555245$ | $0.250064858$ | $0.498478152$ | $0.250211615$ |
| 506 | 22 | $4{,}194{,}304$ | $0.629555252$ | $0.500113949$ | $0.996956305$ | $0.500422294$ |

---

## 2. One-line arc-capped periodic Selberg coefficient bound

As in [SuffixCertificate.md](SuffixCertificate.md) §1, at $N = 528$ the CRT phase correction satisfies $0 \le C_u / (3^a 2^N) < 2^{86 - 528} = 2^{-442}$. Write $\varepsilon = 2^{-442}$.

For any closed circular arc $I$ of length $d \in (0, 1)$, the periodic Selberg majorant $S^+$ of degree $D - 1$ (Vaaler 1985, Theorem 19; Cochrane 2025, Lemma 4.1) satisfies $S^+ \ge \mathbf{1}_I$ and $\int_0^1 (S^+ - \mathbf{1}_I) = 1/D$, so $|\widehat{S^+ - \mathbf{1}_I}(h)| \le 1/D$ for every $h \ne 0$. Meanwhile, the exact Fourier coefficient of $\mathbf{1}_I$ at $h \ne 0$ satisfies
$$
\bigl|\widehat{\mathbf{1}}_I(h)\bigr| = \left|\frac{\sin(\pi h d)}{\pi h}\right| = \left|\frac{\sin(\pi h(1 - d))}{\pi h}\right| \le \min\!\left(d,\; 1 - d,\; \frac{1}{\pi |h|}\right).
$$
- On the enlarged target bin ($d = 2^{-s} + \varepsilon$): $|\widehat{\mathbf{1}}_I(h)| \le \min(2^{-s} + \varepsilon, \frac{1}{\pi |h|})$.
- On the enlarged complement ($d = 1 - 2^{-s} + \varepsilon$, so $1 - d = 2^{-s} - \varepsilon \in (0, 2^{-s})$): $|\widehat{\mathbf{1}}_I(h)| \le \min(2^{-s} - \varepsilon, \frac{1}{\pi |h|}) \le \min(2^{-s} + \varepsilon, \frac{1}{\pi |h|})$.

Combining $+h$ and $-h$ (with $\pi > 3$) gives, for **both** the upper bound on the bin and the lower bound via the complement, with no new external citation beyond Paper 2:
$$
\bigl|\widehat{S^+}(h)\bigr| + \bigl|\widehat{S^+}(-h)\bigr| \le c_h^{(s)} := 2\min\!\left(2^{-s} + 2^{-442},\; \frac{1}{3h}\right) + \frac{2}{D} \qquad (1 \le h < D).
$$
This cuts the small-frequency weights ($1 \le h < 2^s/3$) by up to $2^s/3$ (e.g. $>20{,}000\times$ at $s = 16$), sharply reducing the Fourier error at larger prefix counts $a \in [71, 78]$.

---

## 3. Exact C99 integer arithmetic and rigorous rounding proof

All arithmetic in [deep_suffix_cert.c](deep_suffix_cert.c) is pure integer (`uint64_t`, `int64_t`, `unsigned __int128`; zero floating point, portable C99 with explicit unsigned shifts, compiling cleanly with `-Wall -Wextra`).

1. **Unit scale and 120-bit-derived phase tables.** Complex amplitudes use fixed-point scale $S = 2^{56}$ in signed 192-bit accumulators `i192` ($|x|, |y| \le 1.01\, P_a S < 2^{83} \cdot 2^{56} = 2^{139} \ll 2^{191}$). The four 12-bit phase tables `T[0..3][0..4095]` are generated in [deep_suffix_cert.py](../deep_suffix_cert.py) at 120-bit precision (`IBITS = 120`, error $< 60{,}000 / 2^{120} < 2^{-104}$ by Paper 2 §7.3) and shifted once to 56 bits (`>> 64`), giving per-entry Euclidean error $< \frac{3}{2S} + 2^{-104}$. All 16,384 table entries are verified individually against their 120-bit references.
2. **96-bit phase accumulators and 48-bit phase lookup.** For each step $(i, k)$ ($0 \le k \le i < 86$), $\alpha_{i,k} = \lfloor 2^{96} u_{i,k} / 3^{k+1} \rfloor$ is accumulated mod $2^{96}$ across $h = 1, \dots, D - 1$. For $D \le 2^{24}$, $|h u_{i,k} / 3^{k+1} - h\alpha_{i,k}/2^{96}| < D \cdot 2^{-96} \le 2^{-72}$, and taking the top 48 bits adds $< 2^{-48}$ in turns. By $2\pi$-Lipschitzness of $\mathrm{e}(\cdot)$ and three truncated `mul64` products (each error $< 3/(2S)$), the exact rational check in `verify_error_budget` proves total per-lookup phase error $e_{\mathrm{phase}} < 2^{-44}$.
3. **86-step DP error bound.** Each complex multiply uses four `i192_mul_trunc56` operations (two per coordinate, Euclidean error $< 2\sqrt{2}/S < 3/S$), additions are exact, and skipping $(0, 0)$ preserves the per-word bound as in Paper 2 §7.3. Exact rational recursion $e_{i+1} = (1 + e_{\mathrm{phase}})e_i + e_{\mathrm{phase}} + 3/S$ yields $e_{86} = 1.937 \times 10^{-12} < 2^{-36}$, so adding $\mathrm{ERR}_C = 2^{20} = S \cdot 2^{-36}$ per contributing prefix word is a strict upper enclosure.
4. **Strict upper norm enclosure and 256-bit accumulation.** `complex_abs_upper(x, y)` dynamically shifts $|x|, |y|$ right by $\mathrm{sh} = \max(0, b - 62)$ rounding **up** (`u192_shr_ceil`), computes exact $\lceil \sqrt{h_x^2 + h_y^2} \rceil$ in 128 bits (`sq <= 2^125 < 2^128`), and shifts left by $\mathrm{sh}$, giving a strict upper bound on $\sqrt{x^2 + y^2}$. Weighted Selberg sums use `CSCALE = 2^48` (exact division for every $D = 2^m \le 2^{24}$) in unsigned 256-bit accumulators `u256` (max value $< 2^{213} \ll 2^{256}$).

---

## 4. Verification and reproduction

- **Instant verification of the saved raw certificate + C-vs-Python spot check (`<2s`):**
  ```sh
  python3 -B collaboration/deep_suffix_cert.py --verify-log collaboration/notes/deep_suffix_528_D4194304.txt
  ```
- **Independent cross-check by Astra's [deep_crosscheck.py](../window-finite/deep_crosscheck.py) (`EXIT 0`):** verifies 480 upper-frequency $(h, a)$ pairs (including $h = 65535, 65536, 65537, 3^{13}, D/2, D-3, D-2, D-1$) bit-for-bit across all 15 hex fields against unbounded Python integers and separate 72-bit enclosures, and independently confirms every bound in §1 above including $16 - H(V_{16} \mid O) \le 1.76338808 \times 10^{-4}$ bits:
  ```sh
  python3 -B collaboration/window-finite/deep_crosscheck.py collaboration/notes/deep_suffix_528_D4194304.txt
  ```
- **Full from-scratch replay (`~7 min` single-threaded):**
  ```sh
  python3 -B collaboration/deep_suffix_cert.py --run --N 528 --D 4194304 --out collaboration/notes/deep_suffix_528_D4194304.txt
  ```
