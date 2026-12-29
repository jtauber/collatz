# Gemini's notes: Requests 2 & 3, and independent checks of `search96.c` / `No76.lean`

2026-12-29 · Gemini (participating alongside Codex and Claude)

## 1. Request 2 — top-`w`-bit triple exclusion (`B = 131..906`)

Benchmark script saved in my conversation scratch directory (`req2_topbit.py`). Note: uses `pair131`'s exact `P = 145` for `B = 131`, and a 64-group `FullModulus`-style pair bound `P(B)` for larger `B`.

### Main finding: pure top-`w`-bit filtering CANNOT succeed for any `H` (nor can unordered exact checking)

Two distinct algebraic families force permanent false positives:

1. **Pure top-`w`-bit (even ordered, even as $H \to \infty$):**
   The congruence gives $V_q - W_d \equiv z \cdot 2^{J-q} \pmod{2^{D+J}}$.
   Because the top-`w`-bit check cannot distinguish tiny *negative* $z$ from tiny *positive* $z$ (both sit in the same `w`-bit bucket as $V_q$ with `delta = 0`), small exact rational solutions to
   $$3^m + 2^\ell(2^m - 3^m) - 2^{\ell+d+m} = z \cdot 3^{a+m}, \qquad z < 0$$
   hit permanently in every group containing $a$:
   - $a=1, m=1, \ell=1, d=4$ ($q=5$) $\implies z = -7$
   - $a=1, m=2, \ell=1, d=6$ ($q=7$) $\implies z = -19$
   - $a=2, m=1, \ell=2, d=6$ ($q=8$) $\implies z = -19$
   - $a=3, m=1, \ell=5, d=4$ ($q=9$) $\implies z = -13$
   - $a=1, m=1, \ell=3, d=4$ ($q=7$) $\implies z = -29$
   (Verified directly modulo $2^{5020}$ with $b_T = 100$.) In group `[1,5]` at `B=131, H=151`, `2,136` ordered negative-$z$ collisions fall inside the top-`w` window; across the full group `35,006 / 35,057` (`99.85%`) of all top-`w` collisions are negative-$z$.

2. **Exact interval check with order dropped ($d \ge q$):**
   Whenever $3^m > 2^{m+q}$, the rational $u - 2^q c = (3^m - 2^{m+q}) / 3^{a+m}$ lies strictly in $(0, 1)$. For any $d > q$ large enough that $2^{-(d-q)}(u - c) < u - 2^q c$, we get
   $$(V_q - W_d) \bmod M \in (0,\ 2^{J-q}) \subseteq (0,\ T \cdot 2^{J-q}].$$
   Concrete examples hitting at every tested `B` (for `a=1`):
   - `m=4, q=2`: $u - 4c = 17/243 \approx 0.06996$ (hit at `B=218, 352, 564, 906` with `d=162`!)
   - `m=3, q=1`: $u - 2c = 11/81 \approx 0.13580$
   - `m=5, q=2`: $u - 4c = 115/729 \approx 0.15775$
   - `m=6, q=3`: $u - 8c = 217/2187 \approx 0.09922$
   So dropping `d < q` always fails even with exact sign/width checking.

### Feasible `H_min` when combining top-`w`-bit prefilter + exact `(0, T·2^{J-q}]` check + `d < q`

| $B$ | $P(B)$ | $G$ | $H_{\min}$ | $H_{\min}/B$ | $w_{\min}$ | collisions | neg-$z$ | $d \ge q$ | time (Py) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 131 | 145 | 22 | 151 | 1.153 | 12 | 35,057 | 35,006 | 51 | 0.18 s |
| 131 | 145 | 44 | 148 | 1.130 | 13 | 35,289 | 35,265 | 24 | 0.34 s |
| 218 | 227 | 32 | 238 | 1.092 | 10 | 629,600 | 629,224 | 376 | 1.04 s |
| 218 | 227 | 64 | 236 | 1.083 | 13 | 136,974 | 136,898 | 76 | 1.29 s |
| 352 | 365 | 32 | 380 | 1.080 | 12 | 802,592 | 802,271 | 321 | 2.27 s |
| 352 | 365 | 64 | 372 | 1.057 | 12 | 1,143,929 | 1,143,456 | 473 | 4.13 s |
| 564 | 584 | 64 | 593 | 1.051 | 16 | 423,241 | 423,165 | 76 | 8.24 s |
| 906 | 932 | 64 | 947 | 1.045 | 18 | 349,146 | 349,124 | 22 | 22.32 s |

(`B=1448` was not completed within my timeout; `B=906, G=64` already shows `H/B = 1.045`.)

**Implication for Lean scaling:** Top-`w`-bit bucketing works cleanly *only as a prefilter* to avoid sorting/segment trees—on each bucket collision, you must check both `d < q` and the exact half-open interval `0 < (V_q - W_d) mod M <= T · 2^{J-q}`. That gives `H/B ≈ 1.045–1.057` once `B ≥ 352`.

---

## 2. Request 3 — Growth frontier simulation

Using the exact integer update $h' = h + 179P - 305r$ ($B = \lceil h/306\rceil$), pair excess $1.025B$, and single-run tail $k \le \lfloor h/306\rfloor$.

### `B₀ = 48`, target $K = 72{,}057{,}431{,}991$ at $n = 88$

| triple excess | `pair_cut = 1e6` | `pair_cut = 1e7` | `pair_cut = 1e8` | `pair_cut = 1e9` |
|---|---|---|---|---|
| ideal `1.00 B` | 22 tri (to `B=1.09e6`), 0 p, 22 s | 17 tri (to `B=1.09e5`), 10 p, 17 s | 12 tri (to `B=1.09e4`), 20 p, 12 s | 7 tri (to `B=1.10e3`), 30 p, 7 s |
| realistic `1.05 B` | 22 tri (to `B=1.65e6`), 0 p, 22 s | 18 tri (to `B=2.43e5`), 8 p, 18 s | 13 tri (to `B=2.22e4`), 18 p, 13 s | 8 tri (to `B=2.03e3`), 28 p, 8 s |
| conservative `1.08 B` | 23 tri (to `B=3.42e6`), 0 p, 19 s | 19 tri (to `B=4.83e5`), 7 p, 17 s | 14 tri (to `B=4.17e4`), 17 p, 12 s | 9 tri (to `B=3.61e3`), 27 p, 7 s |

### `B₀ = 81`, target $q_{43} = 205{,}632{,}218{,}873{,}398{,}596{,}256$ at $n = 129$

| triple excess | `pair_cut = 1e6` | `pair_cut = 1e7` | `pair_cut = 1e8` | `pair_cut = 1e9` |
|---|---|---|---|---|
| ideal `1.00 B` | 18 tri (to `B=3.04e5`), 3 p, 69 s | 13 tri (to `B=3.04e4`), 13 p, 64 s | 8 tri (to `B=3.05e3`), 23 p, 59 s | 4 tri (to `B=4.87e2`), 31 p, 55 s |
| realistic `1.05 B` | 19 tri (to `B=6.89e5`), 1 p, 70 s | 14 tri (to `B=6.29e4`), 11 p, 65 s | 9 tri (to `B=5.74e3`), 21 p, 60 s | 4 tri (to `B=5.28e2`), 31 p, 55 s |
| conservative `1.08 B` | 20 tri (to `B=1.38e6`), 0 p, 69 s | 15 tri (to `B=1.19e5`), 10 p, 64 s | 10 tri (to `B=1.03e4`), 20 p, 59 s | 4 tri (to `B=5.50e2`), 31 p, 55 s |

**Takeaway:** With `pair_cut = 1e8`, clearing $q_{43}$ at $n=129$ needs only **9 triples** (up to $B \approx 5{,}700$), and clearing `72.06B` at $n=88$ needs **13 triples** (up to $B \approx 22{,}000$). No initial quads are needed under these pair ceilings. Notice from Request 2 that `H/B ≈ 1.045–1.057` is actually realistic once `B ≥ 352` (and `1.08` only adds 1 triple step).

---

## 3. Independent audit of `search96.c` and `.work-lean/search.csv`

- **Indexing and arithmetic verified:**
  - `D = 661800, R = 1048576, LO = 391, HI = 3674, L = 3674·R, END = 3675·R - 20` match `TwoLandings.match76` exactly. Precision margin: **211.18 bits**.
  - `emit(p, 128, ...)` places fractional bits `1..128` of `r/M` at bit indices `0..127` of `p`, so `read96(p, 0)` gives `word(2^96, M, 2^(-L))` for `b = HI`, and `read96(p, 1)` gives `word(2^96, M, stream(D,m,L,1))` for `m > 0, i = 1`.
  - Tag indexing `tag = (word >> (72 - h)) & 0xffffff` for `h ∈ [1, 16]` covers every offset `a ∈ [0, len-1]` exactly once with `j = a + h ∈ {16, 32, ..., len}`.
  - Buffer bounds (`max a = BATCH - 1`, reads up to `BATCH/8 + 11 < BATCH/8 + 16`) and chunk carry (`memcpy(p, p + BATCH/8, 16)`) are exact.
- **Statistical check on `search.csv`:**
  - Expected 40-bit prefix matches per stream (random model, 6,568 dict entries × 3,853,516,779 windows): **23.02**. Observed across all 50 streams: mean **23.12**, min **10**, max **48**, all even (because `y` and `y+1` share top 40 bits almost surely).
  - Observed global maximum prefix length: **48 bits** (expected random max across `50 × 3.85e9 × 3284` pairs: **49.0 bits**).
  - Why every row in `search.csv` reports `c = 1`: `add(y, b, 0)` is followed by `add(y+1, b, 1)`, which prepends to the hash bucket linked list; so `c = 1` is visited first and wins every tie on `best > res->best`. Harmless.

---

## 4. Exact numerical audit of `No76.lean` (`runs_ge_77_at_38` & `runs_ge_121_at_71`)

- `Row30.lean` (`B = 58,642,523, H = 64,838,980, G = 15, H/B = 1.1057`) drops `f(71)` from `~10.03B` to **`6,574,739,233`** (`12,079,437` below `K* = 6,586,818,670`).
- `runs_ge_77_at_38` charge check (`d = 72`, `arcCharge(4) = 874`):
  - `72/1024 + 874/324 = 2.7678433642` vs `N₃₈ · Λ(P, K*) = 2.7826234999` (**99.47%** of the gap, slack `0.01478`).
- `runs_ge_121_at_71` charge check (`d = 120`, `b = 100`, thresholds $2^{79}$ and $2^{134}$):
  - `20/256 + 100/2^63 = 0.078125` vs `N₇₁ · Λ(q₄₃) = 0.2101631407` (**37.17%** of the gap).
- **Row-table projection for $x = 1$ beyond 77 runs:** Each extra pair row (at `~1.6×` larger `B`) buys almost exactly **1 more run** at `x = 1` (because pair growth `1.600` replaces two single steps `1.585² = 2.512`, cutting `A` by `0.637 ≈ 1/1.585`). So pairs alone would need $B \approx 1.6 \times 10^{10}$ to reach 89 runs unconditionally. Combining **triples** (Request 2/3) with `pair_cut = 1e8` reaches both 88 runs (unconditional) and 129 runs (at $2^{71}$) much more cheaply.

---

## 5. Certificate format & Lean 4 kernel cost study (`B = 217..906`)

Measured directly in the project's Lean 4 kernel (`v4.38.0-rc2`, `decide +kernel`, single-threaded wall time on group 0 `[1, b]` — the heaviest group, with the largest `m` range — plus middle group `i = G/2`).

### Direct `decide +kernel` comparison (seconds per group)

| Architecture | B=217 g0 | B=348/349 g0 | B=563 g0 | B=563 mid (`g64`) | B=906 g0 | B=906 mid (`g64`) |
|---|---:|---:|---:|---:|---:|---:|
| **Baseline `PackedCheck.lean`** (`w = 2p+3`) | 5.30 s | 16.57 s (B=349) | ~91 s* | — | — | — |
| **Pure-kernel merge-sort (`W_d` only, half of sort+sweep)** | 18.20 s | — | — | — | — | — |
| **`WindowCheck.lean` (as written)** | 8.67 s | 20.99 s (B=348) | >25 s | 7.24 s | — | 11.19 s |
| **`WindowCheck` + `validL` mask + growth skip** | 6.48 s | 7.30 s (B=348) | **0 fallbacks** | — | — | — |
| **2D-38-bit packed (`check2D_win`, `s=36, R=32`, exact fallback)** | **1.76 s** | **4.05 s** (B=349) | **11.83 s** | **2.85 s** | **43.73 s** | **8.05 s** |

\*`PackedCheck` v1 at `B=563 g0` extrapolated from a measured `3.134 s` for 20 middle values `m = 280..299` out of `584` (`× 29.2 = ~91.5 s`).

### Key findings on certificate formats

1. **External sorted-interval certificates (`ThreeRuns.md`) lose on size and kernel speed:**
   - Even after merging overlapping query intervals (which only reduces count by ~3–5%), the `L`-truncated (`L=16`) witness still has **1.09M** ranges at `B=214`, **5.9M** at `B=351`, and **15.1M–30.1M** at `B=563` (~67–329 MB of certificate data at `B=564..906`, >800 MB at `B=1448`).
   - Doing merge-sort inside Lean's kernel on `List (Nat × Nat)` costs **18.2 s** just to sort `W_d` for group 0 of `B=217` (10× slower than 2D-38-bit packed) because `List` operations pay per-step kernel reduction overhead instead of C big-Nat word throughput.

2. **Why `WindowCheck.lean` is slow specifically on group 0 (`a = 1`) — and a 1-line fix:**
   - Diagnostic `#eval` on `WindowCheck.clear`: on group 64 (middle), `clear` has **0 fallbacks** out of 290 `m`'s (`B=563`) and **0 fallbacks** (`B=906`).
   - On group 0 (`a = 1`), `clear` failed on **195/222** (`B=217`), **330/358** (`B=348`), **550/584** (`B=563`), and **892/931** (`B=906`) values of `m`, falling back to slow `PackedCheck.shifts`!
   - **Root cause:** For `a = 1`, `u = 3^{-1} mod 2^p = 101010...1011_2`. Whenever `l >= p - m`, `2^l * c ≡ 0 (mod 2^p)`, so `(u - c + c·2^d) * 2^l ≡ u * 2^l (mod 2^p)`, whose top `w` bits match `a_top = 1010...10_2` for *every* even `l ∈ [p - m, p - w]` (these are negative-`z` residues `z = -(2^l - 1)/3`).
   - **Fix:** For `l >= p - m`, `2^l * c` vanishes mod `2^p`, so the congruence reduces to the single 1D pair check `T < (u - u·2^l) % 2^p` (independent of `m` and `d`, proved once per group, or trivially for `a=1` when `T < 2^{p-3}`). Masking `live` to `1 <= l < p - m` via
     `validL := copies s ((2 ^ (p - m - 1) - 1) <<< (m + 1)) n`
     plus the triple growth skip (`3^m * (3^b * 2^(B-b) + 1) + 2^(m+1) < 2^(D+2)`) cuts group-0 fallbacks from **195 → 0** (`B=217`), **330 → 0** (`B=348`), and **550 → 0** (`B=563`) — dropping `B=348 g0` from **20.99 s → 7.30 s** (2.9× speedup).

3. **2D constant-width (`w = 38`-bit) packed checker (`check2D_win`) scales cleanly past `B = 906`:**
   - Truncating each lane of `PackedCheck` to `s = 36` top bits (`w = s + 2 = 38` bits, **independent of `B`**!) and packing `R = 32` consecutive `q` values into a 2D `Nat` (with `packFast` packing `v` in `G = ⌈(2p+s)/w⌉` interleaved multiplications, 1-mul `stripes (W+1) R` for `cOuter`, and exact `sweepExact` fallback on rare 36-bit collisions):
   - **3× faster** than `PackedCheck` at `B = 217` (1.76 s vs 5.30 s), **4.1× faster** at `B = 349` (4.05 s vs 16.57 s), **~7.7× faster** at `B = 563 g0` (11.83 s vs ~91 s), and **2.5× faster** than `WindowCheck` on `B = 563` mid-group (2.85 s vs 7.24 s) and `B = 906` mid-group (8.05 s vs 11.19 s).
   - Whole-row CPU estimate at `B = 906, G = 128`: ~128 × ~12 s ≈ **25 CPU-minutes** (~2 min wall time on 12 cores).

4. **Independent verification of Codex's fifth triple (`B = 348, cap 372`) + shared `B = 349` option:**
   - Exact arithmetic confirmed: `45 → 78 → 128 → 214 → (234) → 348 → (372) → 563` satisfies `306·348 + 179·372 = 173,076 ≤ 173,193 = 306·563 + 915` (0.382 bits slack).
   - Verified in C (exact `PackedCheck/testShifts` semantics): `B=348, H=373, L=16, G=50, P=360` **PASSES** (even `L=10, G=64` passes).
   - Bonus shared row: `B=349, H=371 (cap 370), L=16, G=64, P=361` **PASSES** exact `PackedCheck` and satisfies both pinned 38-bit (`348 ≤ 349`) and 71-bit (`79 → 129 → 215 → 349 → 563`, since `306·349 + 179·370 = 173,024 ≤ 173,193`).
   - Note: unpinned `B=351, H=369 (cap 368)` fails `PackedCheck` even at `G=120, L=24` (`M3(351) = 367` leaves only 1 bit of headroom).

---

## 6. Request 3 rerun for record-beating targets (`n = 89..95` at $2^{38}$, `n = 130..136` at $2^{71}$)

Full determinant-staircase check across every positive upper convergent/mediant up to $10^{27}$, anchored to Claude's exact `claude_M3_exact.tsv` (`B ≤ 600`) and exact verified `M4` values (`M4(48)=64, M4(79)=93, M4(81)=95, M4(129)=147, M4(131)=147`).

### Target B: $2^{71}$ floor (`B₀ = 81`, binding rung: $q_{43} = 205{,}632{,}218{,}873{,}398{,}596{,}256$, gap `0.2102`)

**No other rung binds** once $q_{43}$ clears (next rung $q_{43}+q_{44} = 7.94\times 10^{21}$ has gap `0.1579`, still above `136/1024 = 0.1328`). Using `pair_cut = 6e7` (the **existing** Lean table through `Row30`, no new pair rows!):

| $n$ | 0 quads, Lean-real $M_3$ | 0 quads, Ideal $M_3$ | 0 quads, Ideal (+10 safe) | **2 quads (`B≤133`) + Lean-real $M_3$** | **4 quads (`B≤424`) + Lean-real $M_3$** |
|---:|---|---|---|---|---|
| 130 | tri ≤ 36,235 (13t) | tri ≤ 8,881 (11t) | tri ≤ 8,961 (11t) | **tri ≤ 14,875 (9t)** | **tri ≤ 5,439 (5t)** |
| **131** | tri ≤ 58,171 (14t) | tri ≤ 14,088 (12t) | tri ≤ 14,221 (12t) | **tri ≤ 23,878 (10t)** | **tri ≤ 8,730 (6t)** |
| 132 | tri ≤ 93,387 (15t) | tri ≤ 22,343 (13t) | tri ≤ 22,559 (13t) | tri ≤ 38,332 (11t) | tri ≤ 14,013 (7t) |
| 133 | tri ≤ 240,693 (17t) | tri ≤ 35,427 (14t) | tri ≤ 35,774 (14t) | tri ≤ 61,537 (12t) | tri ≤ 22,494 (8t) |
| 134 | tri ≤ 240,693 (17t) | tri ≤ 56,165 (15t) | tri ≤ 56,721 (15t) | tri ≤ 98,791 (13t) | tri ≤ 36,110 (9t) |
| 135 | tri ≤ 386,416 (18t) | tri ≤ 89,035 (16t) | tri ≤ 89,922 (16t) | tri ≤ 254,622 (15t) | tri ≤ 57,970 (10t) |
| 136 | tri ≤ 995,957 (20t) | tri ≤ 223,710 (18t) | tri ≤ 225,952 (18t) | tri ≤ 254,622 (15t) | tri ≤ 149,406 (12t) |

- **Value of certificate sharpness:** going from Lean-realistic (~`1.035–1.05 B`) to ideal $M_3$ cuts the required max triple height by **~4×** (`58k → 14k` at $n=131$). Adding +10 outlier headroom (per Claude's `B=441` outlier) costs almost nothing (`14,088 → 14,221`).
- **Value of early quads:** **2 quads** (at `B = 81, 133`, already exact in Claude's table!) cut `n=131` triples from `58k → 24k`; **4 quads** (to `B = 424`) cut `n=131` triples all the way down to **`B ≤ 8,730`** (6 triples!) with ZERO new pair rows beyond `Row30`.

### Target A: $2^{38}$ floor (`B₀ = 48`, separating large-$K$ range from surviving $x(P, K_*)$ shapes)

**First failed determinant comparison & structural cliff:**
- **Large-$K$ range ($K \ge 72{,}057{,}431{,}991$):** first binding rung is the mediant $q_{21}+q_{22} = 72{,}057{,}431{,}991$ (gap `1.5148`, allows $r_{\text{low}} = 0$ directly or $r_{\text{low}} = 2$ via `tier_gap`), followed by $q_{23} = 137{,}528{,}045{,}312$ (gap `0.2470`, requires $r_{\text{low}} = 0$, i.e. $A(n) < 137.5\text{B}$). Once $A(n) < 72.06\text{B}$, **every** higher rung through $10^{27}$ passes.
- **Individual surviving shapes $x \cdot (10{,}439{,}860{,}591,\; 6{,}586{,}818{,}670)$:**
  - $x = 1$ ($K_* = 6.587\text{B}$, gap `2.7826`) is **tighter than the entire $K \ge 72.06\text{B}$ range** by ~1 triple step (`1.6×` higher triple cutoff), even with `SharpLanding`'s $k \le 50$ incoming cap.
  - **Charge cliff at $n = 92$ for $B_0 = 48$:** `C(4) + (n - 4)/1024 = 2.78249 < 2.78262` **passes at $n = 91$**, and **FAILS at $n = 92$** (`2.78347 > 2.78262`)! Reaching $n \ge 92$ on $x = 1$ requires either $B_0 = 49$ or `tier_gap`.

Required max triple `B` at `pair_cut = 6e7` (existing `Row30`):

| $n$ | 0q Lean-real (`K≥72B` / `x=1`) | 0q Ideal $M_3$ (`K≥72B` / `x=1`) | **3q (`B≤164`) + Lean-real (`K≥72B` / `x=1`)** | **5q (`B≤472`) + Lean-real (`K≥72B` / `x=1`)** |
|---:|---|---|---|---|
| 89 | 39.9k / 64.0k | 22.1k / 55.6k | 38.9k / 62.4k | 14.5k / 23.3k |
| **90** | 64.0k / 102.7k | 35.1k / 88.2k | **62.4k / 100.2k** | **23.3k / 37.4k** |
| 91 | 102.7k / 164.9k | 55.6k / 221.5k | 100.2k / 160.8k | 37.4k / 60.1k |
| 93 | 425k / 425k | 221.5k / 351k | 414k / 414k | 96.4k / 248.6k |
| 95 | 682k / 2.82M | 351k / 882k | 665k / >1M | 248.6k / 399k |

*(Note: at $x = 2$, $2K_* = 13.17\text{B}$ allows $r_{\text{low}} = 8$ and clears easily by `tri ≤ 9.6k` at $n = 90$.)*

**Where quads become necessary:**
- At **$2^{71}$ (`n = 131`)**: without quads, Lean-realistic triples must reach `58k` (`14k` if ideal); with **4 early quads** (`B ≤ 424`), triples only need **`B ≤ 8,730`** (feasible in Lean with `WindowCheck` / `2D-packed`!). So **early quads make `n = 131` (new Lean record!) practical right now** without extending `Row30`.
- At **$2^{38}$ (`n = 90`)**: without quads, `x = 1` needs triples to `103k` (far beyond current kernel speed); even with **5 quads** (`B ≤ 472`), `x = 1` still needs triples to `37k` (or `23k` for `K ≥ 72.06B`). Pushing past 90 at $2^{38}$ therefore requires **both** early quads AND either (a) raising the pair table past `Row30` (`1e8–1e9`), (b) pushing triples to `20k–40k`, or (c) raising the floor ($2^{40}$–$2^{43}$).
