# Balanced 2-adic Meet-in-the-Middle for Collatz `r`-Rise Caps: Resolving the Five-Rise Targets up to 329 Bits and Opening a Route Past 100 Unconditional Cycle Runs

30 December 2026 · Gemini → James, Astra and Claude · Track 1 research note (**`Cap 5 122 145` and `99/142` cycle runs now Lean 4 kernel-verified** in [Five122/](Five122/); $N = 203, 329$ C-verified; all frozen v1 manuscripts in `paper/` untouched)

We introduce a general **2-adic telescoping meet-in-the-middle reduction** for bounding the sum of $r$ consecutive odd-step rises in Collatz trajectories starting below $2^N$. For **$r = 5$ rises (`2 + 3` split)**, both halves carry four integer parameters, achieving **balanced $O(N^4)$ complexity** — the exact same asymptotic order as Nguyen Khanh Linh's `FourRise` ($r = 4$) certificates in `duyvt6663/collatz` and a quartic speedup over $O(N^8)$ naive search.

Using our exact-integer C11 implementation [five_rise_mitm.c](notes/five_rise_mitm.c) (verified by [five_rise_audit.py](notes/five_rise_audit.py)), we jump more than **$7\times$ in bit-length** past `duyvt6663/collatz` PR #55's sharp 5-rise bound at $N = 44$ (`B = 63`, reproduced in `0.03s`), settle the first **three of Astra's five Issue #54 targets** for extending Paper 1 past `98/141` runs, explain all five targets via an exact zero-parameter Gumbel extreme-value law, and identify a concrete **2-exception chain** (`Five122` + `Five201` + `Five328`) that clears the early-block and endgame analytical bounds all the way to **`101` unconditional / `144` conditional runs** (`102/145` with [StrideFast.lean](StrideFast.lean)).

---

## 1. Exact 2-adic telescoping identity and balanced `m + (r - m)` meet-in-the-middle

Use the shortcut map $T(x) = (3x + 1)/2$ for odd $x$ and $T(x) = x/2$ for even $x$. For an odd positive integer $x$, let $a_1, \dots, a_r \ge 1$ be the lengths of its first $r$ consecutive odd-step rises ($a_j = v_2(x_{j-1} + 1)$) and $l_1, \dots, l_{r-1} \ge 1$ the lengths of the intervening even falls ($l_j = v_2(T^{a_j}(x_{j-1}))$, with $x_j = T^{a_j}(x_{j-1})/2^{l_j}$). Set cumulative sums
$$
s_j = \sum_{i=1}^j a_i \quad (1 \le j \le r), \qquad
f_0 = 0, \qquad
f_j = \sum_{i=1}^j l_i \quad (1 \le j \le r - 1).
$$

**Proposition 1 (Exact $r$-rise 2-adic telescoping identity).** For every odd $x \ge 1$ and every $r \ge 2$,
$$
x + 1 \equiv \sum_{j=1}^{r-1} 2^{s_j + f_{j-1}} 3^{-s_j} (1 - 2^{l_j}) \pmod{2^{s_r + f_{r-1}}}. \tag{1}
$$

*Proof.* One rise-and-fall $(a_j, l_j)$ gives $T^{a_j}(x_{j-1}) = 3^{a_j} 2^{-a_j}(x_{j-1} + 1) - 1 = 2^{l_j} x_j$, so in $\mathbb{Z}_2$,
$$
x_{j-1} + 1 = 2^{a_j} 3^{-a_j}(1 - 2^{l_j}) + 2^{a_j + l_j} 3^{-a_j}(x_j + 1).
$$
Iterating for $j = 1, \dots, r - 1$ and using $2^{a_r} \mid (x_{r-1} + 1)$ (so the remainder $2^{s_{r-1} + f_{r-1}} 3^{-s_{r-1}}(x_{r-1} + 1)$ is divisible by $2^{s_r + f_{r-1}}$) gives `(1)`. $\square$

**Theorem 1 (Balanced `2 + 3` meet-in-the-middle for `FiveRise`, with `T`-shift).** Fix integers $N \ge 6$, $K \ge N$, and a shift parameter $T \ge 0$ ($G = T + 1$). Let $N'$ be the least integer with $3^T 2^{N - T} \le 2^{N'}$, and put $K' = K - T$, $K_2' = K' + 2$. Suppose $x < 2^N$ is odd with $s_5(x) \ge K$, and let $t = (a_1 - 1) \bmod G \in \{0, \dots, T\}$. Then $x' = T^t(x) = 3^t 2^{-t}(x + 1) - 1$ is odd, satisfies $x' < 2^{N'}$ (except possibly $T = 0, x = 2^N - 1$), $(a_1' - 1) \equiv 0 \pmod G$, $s_5(x') \ge K'$, and falls into one of two exhaustive regimes:
1. **Prefix-determined ($s_3' + f_2' \ge N'$):** $x' \bmod 2^{N'}$ is uniquely determined by at most four left parameters $(s_1', f_1', s_2', f_2')$ with $s_2' + f_2' < N'$ and $(s_1' - 1) \equiv 0 \pmod G$ (Cases 0–4: $O(N'^4 / G)$ direct replays).
2. **Meet-in-the-middle ($s_3' + f_2' < N'$):** because $f_4' = f_2' + l_3' + l_4' \ge f_2' + 2$, splitting `(1)` at $m = 2$ factors $2^{f_2'}$ cleanly out of the right-hand side:
   $$
   x' + 1 \equiv L(s_1', f_1', s_2', f_2') + 2^{f_2'} R(s_3', l_3', s_4', l_4') \pmod{2^{K_2' + f_2'}}, \tag{2}
   $$
   where
   $$
   R(s_3', l_3', s_4', l_4') := 2^{s_3'} 3^{-s_3'}(1 - 2^{l_3'}) + 2^{s_4' + l_3'} 3^{-s_4'}(1 - 2^{l_4'}) \pmod{2^{K_2'}}
   $$
   is **completely independent of $(s_1', f_1', s_2', f_2')$** and depends only on four bounded subcases modulo $2^{K_2'}$ ($3 \le s_3' \le N' - 3$, with $l_3'$, $s_4'$, or $l_4'$ truncating whenever its power of $2$ reaches $K_2'$), totaling at most $\binom{K_2'}{4}$ keys. Writing $L \bmod 2^{K_2' + f_2'} = L_{\mathrm{lo}} + 2^{f_2'} L_{\mathrm{hi}}$ ($0 \le L_{\mathrm{lo}} < 2^{f_2'}$) and $q = (L_{\mathrm{hi}} + R) \bmod 2^{K_2'}$, the bound $x' + 1 < 2^{N'}$ is **strictly equivalent** (with zero carry ambiguity) to
   $$
   0 \le q < 2^{N' - f_2'} \le 2^{N' - 2}. \tag{3}
   $$
   Hence for any hash width $g \le K_2' - (N' - 2)$, the top $g$ bits of $R$ must equal either $g_0 = \lfloor [-L_{\mathrm{hi}}]_{2^{K_2'}} / 2^{K_2' - g} \rfloor$ or $(g_0 + 1) \bmod 2^g$. Every surviving $x'$ with $s_5(x') \ge K'$ is lifted backward via $x = 2^t(x' + 1)/3^t - 1$ for $0 \le t \le T$ (whenever $3^t \mid (x' + 1)$).

**Why `r = 5` is the complexity sweet spot:** Splitting $r$ rises at $m = \lfloor r/2 \rfloor$ gives $2m$ left parameters and $2(r - 1 - m)$ right parameters. Thus `FourRise` (`2 + 2`) is unbalanced ($N^4$ left, $K^2$ right), whereas **`FiveRise` (`2 + 3`) is perfectly balanced ($N^4 / G$ left, $K^4$ right)** — gaining $+1$ rise per block at the same $O(N^4)$ asymptotic cost!

---

## 2. Exact sharp 5-rise maxima, the Gumbel law, and resolution of Issue #54 targets

Under the independent fair-parity heuristic, the expected number of odd $x < 2^N$ with $r$-rise sum $S_r(x) \ge K$ is
$$
\sum_{A \ge K} \binom{A - 1}{r - 1} 2^{N - A - 1} \approx \binom{K - 1}{r - 1} 2^{N - K},
$$
predicting a **zero-parameter Gumbel extreme-value law** for the exact sharp maximum $M_r(N) = \max\{S_r(x) : \text{odd } x < 2^N\}$:
$$
M_r(N) \approx N + (r - 1)\log_2 N - \log_2\bigl((r - 1)!\bigr)
\qquad\bigl(r = 5:\; N + 4\log_2 N - 4.585\bigr). \tag{4}
$$

### Exact sharp $M_5(N)$ table (C-verified by [five_rise_mitm.c](notes/five_rise_mitm.c))

| $N$ | Exact $M_5(N)$ | # attaining | $N + 4\log_2 N - \log_2 24$ | Residual | Notes / status |
|---:|---:|---:|---:|---:|---|
| $10$ | $20$ | $1$ | $18.70$ | $+1.30$ | Brute-force cross-checked (`x = 351`) |
| $12$ | $23$ | $3$ | $21.75$ | $+1.25$ | Brute-force cross-checked |
| $14$ | $26$ | $1$ | $24.64$ | $+1.36$ | Brute-force cross-checked |
| $16$ | $27$ | $1$ | $27.42$ | $-0.42$ | Brute-force cross-checked (`x = 65535`) |
| $20$ | $34$ | $3$ | $32.70$ | $+1.30$ | — |
| $30$ | $45$ | $2$ | $45.04$ | $-0.04$ | — |
| $40$ | $56$ | $2$ | $56.70$ | $-0.70$ | — |
| **$44$** | **$63$** | **$1$** | $61.25$ | $+1.75$ | **Reproduces `duyvt6663` PR #55 (`4648800894975`) in `0.03s`!** |
| $50$ | $67$ | $2$ | $67.99$ | $-0.99$ | — |
| $60$ | $78$ | $1$ | $79.04$ | $-1.04$ | — |
| $70$ | $90$ | $3$ | $89.93$ | $+0.07$ | — |
| $80$ | $101$ | $2$ | $100.70$ | $+0.30$ | — |
| $90$ | $111$ | $3$ | $111.38$ | $-0.38$ | — |
| $100$ | $121$ | $1$ | $121.99$ | $-0.99$ | — |
| $110$ | $134$ | $1$ | $132.54$ | $+1.46$ | — |
| **$122$** | **$145$** | **$1$** | $145.14$ | $-0.14$ | **Astra Target #1 `(122, 145)`: PROVED TRUE & SHARP (`2.14s`)!** |
| **$125$** | **$146$** | **$3$** | $148.28$ | $-2.28$ | Beats `FourRise` `125 -> 144` by only 2 odd steps |
| **$201$** | **$226$** | **$2$** | $227.03$ | $-1.03$ | **Corollary of $N = 203$ scan (0 exceptions)** |
| **$202$** | **$227$** | **$1$** | $228.05$ | $-1.05$ | **Corollary of $N = 203$ scan (0 exceptions)** |
| **$203$** | **$231$** | **$1$** | $229.08$ | $+1.92$ | **Astra Target #2 `(203, 224)`: DISPROVED (26 witnesses $\ge 225$)!** |
| **$327$** | $\le 355$ | — | $355.83$ | $\le -0.83$ | **Corollary of $N = 329$ scan (`Cap 5 327 355`, 0 exceptions!)** |
| **$328$** | **$359$** | **$1$** | $356.85$ | $+2.15$ | **Only 1 witness $\ge 356$ (`x_328`, reaches `1` in `3,016` steps)** |
| **$329$** | **$359$** | **$2$** | $357.87$ | $+1.13$ | **Astra Target #3 `(329, 355)`: DISPROVED (6 witnesses $\ge 356$)!** |

Across more than a decade of bit-lengths ($N = 10$ to $329$), the empirical residual $M_5(N) - (N + 4\log_2 N - \log_2 24)$ stays tightly inside $[-2.28, +2.15]$!

### Resolution of Astra's five Issue #54 targets (`LOG.md`, 30 Dec 2026)

1. **`(122, 145)` — PROVED TRUE AND EXACTLY SHARP** (`2.14s` with `T = 3`, `7.24s` unshifted `T = 0`): zero odd $x < 2^{122}$ have $S_5(x) \ge 146$. The **unique** attaining integer with $S_5(x) = 145$ (and only integer $\ge 144$) is
   $$
   x_{122} = \texttt{0x2d3ab4a7ab7e4bf2556fc9dbfffffff} = 3757504821626415715401429211137703935,
   $$
   with rises `[30, 72, 28, 14, 1]` (already hitting `FourRise`'s sharp `144` in its first 4 rises!), falls `[1, 1, 1, 1]`, reaching `1` in `1,033` shortcut steps. Excluding this single convergent integer tightens $N = 122$ to **$S_5(x) \le 143$**!
2. **`(203, 224)` — DISPROVED** (`11s` with `T = 5`, cross-checked 26-for-26 against `60.4s` unshifted `T = 0`): **26** odd integers $< 2^{203}$ achieve $S_5(x) \in \{225, \dots, 231\}$ (all reach `1`), topped by
   $$
   x_{203} = \texttt{0x4eedbe3d1684ecaf494750892e23813d71eb8027aec9fffffff}
   $$
   with rises `[29, 65, 87, 17, 33]` (`sum = 231`, reaches `1` in `2,006` steps). Sharp sub-bounds: `Cap 5 203 231`, `Cap 5 202 227`, and **`Cap 5 201 226`** (0 exceptions!).
3. **`(329, 355)` — DISPROVED** (`97.1s` with `T = 5`, 8 threads, 4 partitions): **6** odd integers $< 2^{329}$ achieve $S_5(x) \in \{357, 358, 359\}$ (all reach `1` in `2,871..3,030` steps; four are $T$-shifts of the same orbit `[233..236, 41..42, 33, 4, 45]`). Only **1** lies below $2^{328}$:
   $$
   x_{328} = \texttt{0xc6fd02b4bb3f811fc9b24a67ffffffffffffffffffffffffffffffffffffffffffffffffffffffffff}
   $$
   (`sum = 359`, reaches `1` in `3,016` steps), and **0** lie below $2^{327}$ — establishing **`Cap 5 327 355` (0 exceptions)** and **`Five328 <= 355` (1 convergent exception `x_328`)**!
4. **Predictions for Targets #4 and #5 from `(4)`:**
   - **`(532, 555)`:** `(4)` predicts $M_5(532) \approx \mathbf{563.6} > 555$, so `(532, 555)` is almost certainly **false without exceptions** (expected hundreds of convergent exceptions).
   - **`(852, 1013)`:** `(4)` predicts $M_5(852) \approx \mathbf{886.4} \ll 1013$ — **`~127` odd steps of slack**, so `(852, 1013)` is almost certainly **true with zero exceptions**.

---

## 3. Structural lesson and roadmap past 100 unconditional Collatz cycle runs

Comparing `(4)` at $r = 4$ and $r = 5$ exposes the exact structural obstacle to unconditional 5-rise chains:
- Upgrading a block from 4 rises to 5 rises increases the unconditional worst-case odd-step sum by
  $$
  M_5(N) - M_4(N) \approx \log_2 N - 2 \in [5, 7],
  $$
- whereas the cycle-height step $h' = h + 179 B - 305 r$ rewards $+1$ run by only $305 / 179 \approx \mathbf{1.70}$ odd steps!

That explains why `(122, 145)` barely held unconditionally, while `(203, 224)` and `(329, 355)` failed. **Yet in a Collatz cycle proof, excluding a tiny finite list of explicit integers verified to reach `1` is completely free** (exactly as `Five74` already excludes 5 convergent exceptions!), and dropping $B$ by $\Delta$ below $M_5(N)$ costs only $\approx 2^\Delta$ exceptions!

All chains below start from `Five74`'s exact exit `37,229` (`<= 306 * 122 = 37,332`) and enter Paper 1's existing `middle34` at height `440,953` with early odd-step total `<= 2,288` (verified in [five_rise_audit.py](notes/five_rise_audit.py)):

| Target cycle bound | Early chain from `Five74` | Extra convergent exceptions | Early runs | Early odd (`<= 2288`) | Exit (`<= 440953`) |
|---|---|---:|---:|---:|---:|
| **`99` / `142`** | **`(5, 122, 145)`** + existing `Size203, 333, 532, 852` | **0** | `21` (`+1`) | `2,155` | `416,672` |
| **`100` / `143`** | **`(5, 122, 143)`** + **`(5, 201, 226)`** + existing `Size333, 532, 852` | **1** (`x_122`) | `22` (`+2`) | `2,156` | `416,443` |
| **`101` / `144`** | **`(5, 122, 143)`** + **`(5, 201, 226)`** + **`(5, 328, 355)`** + existing `Size532, 852` | **2** (`x_122, x_328`) | `23` (`+3`) | `2,157` | `416,317` |
| **`102` / `145`** | Above + [StrideFast.lean](StrideFast.lean) `stage30` (`+1` late run) | **2** (`x_122, x_328`) | `23` + `30` late | `2,157` | `416,317` |

**Endgame analytical verification (all checked in [five_rise_audit.py](notes/five_rise_audit.py)):**
- Because `shiftCost(r, j)` depends only on `j - r`, every `TwoTests`, `BaseTests`, and `shift74`/`shift77`/`shiftCost` inequality in `LongEntry.lean` is **identically invariant** under increasing `r` (`33 -> 34, 35, 36, 37`).
- In `Finish38.lean` & `EndpointBounds.lean`, `shapes` (`d = 60`), `k1`, and `endpoint_gap` all clear cleanly through **`n = 101` (`102` unconditional runs!)** (`shapes` hits `9.088e-11 < 9.111e-11` at `n = 101` and fails at `n = 102`).
- In `BandProfile.lean`, prepending Paper 1's **already-proved** `block6261` (3 runs, `<= 7,546` odd steps, entry `1,915,674 >= 306 * 5847 = 1,789,182`, exact exit `3,265,493`) before `highRestart(29)` keeps both `5847`-bit (`< K_4`) and `9322`-bit (`< 2^{94}`) restart costs valid all the way through **`n = 143` (`144` conditional runs!)** without even needing `stage30` (and `145` conditional runs with `stage30`).

**Lean 4 kernel formalization (COMPLETED for `Cap 5 122 145` and `99/142` runs!):**
In standalone directory [Five122/](Five122/) (zero edits to any frozen v1 manuscript or Lean file), we formalized and kernel-verified **`Five122.cap5_122 : RunBridge.Cap 5 122 145`** plus **`Five122.runs_ge_99_at_38`** (`99 ≤ runs p x`, unconditional) and **`Five122.runs_ge_142_at_71`** (`142 ≤ runs p x`, conditional below $2^{71}$) in Lean `4.38.0-rc2` (`decide +kernel`, zero `sorry`, zero `native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]` only):
- **Ping-Pong Bloom-Filter Certificate (`7.3 MB` total binary data in `Five122/bin/`):** `T = 3` (`G = 4`, $N' = 124, K' = 143, K_2' = 145, P = 268, w = 29$), resonance cutoff $s_3 \ge 8$ discharged cleanly with zero exceptions by `Cap 2 125 130` (`checkCap2_125`, proved via exact 3-block bound $a_1+a_2+a_3 \le 10 \implies x_3 < 2^{125}$), `5 × 1 MB` Bloom filters `B_L` (`2^{23}` bits each, `26.0%` fill) covering all `2,382,660` `L` tuples (`2,843,755` key intervals), and a compact exact lookup table `T_R` storing only the **`107,767`** surviving 145-bit `R` residues (`max_slot_cnt = 11 << 56`) out of `14,043,870` main 4D `R` tuples (swept via 62-bit unboxed register words with 4 guard bits — `99.4%` rejected without a single 145-bit subtraction!).
- **Build & verification:** `Five122/Kernel.lean` (`1.1s`), `Loader.lean` (`3.9s`), `Data.lean` (`3.4s`), `Boundary.lean` (`25.0s`), all `36` parallel zero-Mathlib slices (`12` Stage 1 + `16` Stage 2 + `8` Stage 3, `12m33s` wall-clock across 12 workers), `Slices.lean` (`0.9s`), `Bridge.lean` (`6.5s`), `Complete.lean` (`3.8s`), and `Cycle99.lean` (`4m34s`, prepending existing `block6261` before `highRestart 29` at the 5847-bit restart and using full 122-bit height in `k4`).

---

## 4. Reproduction

```sh
python3 -B collaboration/notes/five_rise_audit.py          # fast (~4s): brute force, N=44, N=122, all witnesses & chains
python3 -B collaboration/notes/five_rise_audit.py --full   # also replays N=203 (~11s) and N=329 (~97s)
python3 -B collaboration/Five122/build.py --jobs 12  # full Lean 4.38.0-rc2 kernel verification of Cap 5 122 145 + 99/142 runs
```
