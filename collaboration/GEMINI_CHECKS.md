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

---

## 7. Independent Audit of `JointBounds` (91/134), `Combined` (92/138), `Bound139` (139), `Bound95` (95), and `Escape`

All arithmetic was recomputed from scratch in Python (140–180 decimal digits via `decimal.Decimal` and exact integer `arc_bound` on `rows30`/`rows32`, independent of Lean).

### 7.1 The 13 cap numbers & chaining arithmetic

- All 13 external cap values (`Cap 4 74 89`, `Cap 4 125 144`, `Cap 4 203 223`, `Cap 4 333 354`, `Cap 4 532 554`, `Cap 4 852 879`, `Cap 3 1371 1390`, `Cap 3 2228 2246`, `Cap 3 3499 3519`, `Cap 3 5582 5604`, `Cap 3 8903 8929`, `Cap 3 14197 14227`, `Cap 3 22633 22660`) sit right on the expected $B + 3\log_2 B - 2.5$ (quad) and $B + 2\log_2 B - 1.4$ (triple) curves.
- Restart 14 of `rows30` and `rows32` lands at exact height `11,533,875` (`B = 37,692`); end heights are `B30 = 96,571,204` and `B32 = 374,694,461`.
- **Every `addCap` / `addFine` step checks out in exact integers:**
  - `JointBounds` (integer-rounded `e = 100..22339`): tightest slack is `47/306` bits at `2228 → 3466`.
  - `Combined` (`e = 119..22358`): tightest slack is `47/306` bits at `2228 → 3485`.
  - `Fine` (exact `1/306`-bit `e = 22644..6840116`): every step `74..14197` has `0/306` step-slack (exact tightest backward `e`), with `B`-slacks `0/306` at `74`, `12/306` at `852`, `38/306` at `532`, and `85,582/306` at `22633`.

### 7.2 Envelope tests (`Pass38`, `Pass71`, `Pass77`, `Pass138`, `Pass94`) & determinant gaps

| Theorem | Test | Max ratio / margin | Status |
|---|---|---:|---|
| `JointBounds` (`n=90 → 91`) | `Pass38` (all 6 checks; tightest `x=1`: `6,574,796,565 / 6,586,818,670`) | `0.998175` | **PASS** |
| `JointBounds` (`n=133 → 134`) | `Pass71` (`q41+q42`: `0.2453`, `q43`: `0.8051`, `7.94e21`: `0.1315`) | `0.805088` | **PASS** |
| `Combined` (`n=91 → 92`) | `Pass38` (`x=1` odd ratio `0.972692`; `x=1` charge `2.782492 / 2.782623`) | `0.999953` | **PASS** |
| `Combined` (`n=137 → 138`) | `Pass77` (`q41+q42`: `0.5895`, `q43 g`: `0.7845`, `q43 v`: `0.0860`, `7.94e21 v`: `0.5104`) | `0.784535` | **PASS** |
| `Tier77` (`q43` charge) | `(12/64 + 125/2^63) / (gap(q43)*2^71) = 0.187500 / 0.210163` | `0.892164` | **PASS** |
| `Finish77` (`k4` vs `low`) | `137` runs from `r10 (B=5847)`: `2.561e27 / 2.961e27` | `0.864904` | **PASS** |
| `Bound139` (`n=138 → 139`) | `Pass138` (`q41+q42 g`: `0.9339`, `q43 z`: `0.7845`, `q43 g`: `0.7903`, `q43 w`: `0.8080`, `7.94e21 w`: `0.1282`) | `0.933869` | **PASS** |
| `Bound139` (`charge138`) | `(134 + 3·2^42 + 2^45)/2^119` scaled by `2^71` = `0.171875 / 0.210163` | `0.817817` | **PASS** |
| `Bound139` (`NextGap` & `k4`) | `det = 1`, `nextGap.1` slack `9.09e5×`, `nextGap.2` diff `+5.50e-29`; `low/k4 = 4.059e27 / 5.400e27` | `0.751782` | **PASS** |
| `Bound95` (`n=94 → 95`) | `B=49, C=2644` (`DescentTable`): `x=1` odd ratio `0.972693`, `x=1` charge `98.52%`, `72.06B` charge `99.47%` (`r1=0.3617, r2=0.0170`), `q23` `r3=0.4660`, `890.6B (g_77)` `r4=0.4541`, `x=2..6` `r5=0.1335` (`92.26%`), `jump` (`d=80`) `42.05%` | `0.994728` | **PASS** |

### 7.3 Independent `Escape` residue verification

- **`EscapeCheck` (`77 → 119`, `delta = 42`, `q = l + d ≤ 7`):** independently checked all **72,765** `(k, m, q, l)` residues (`1 ≤ k ≤ 77`, `k + m ≤ 84`, `2 ≤ q ≤ 7`): **1,122** lie below $2^{77}$, **0** fail to reach `≤ 2` in 1,024 shortcut steps.
- **`EscapeCheck49` (`49 → 74`, `delta = 25`, `q = l + d ≤ 9`):** independently checked all **59,976** residues for `1 ≤ k ≤ 49`, `k + m ≤ 59` (superset of `pair49`'s `k + m ≤ 56`): **1,060** lie below $2^{49}$, **0** fail to reach `≤ 2` in 1,024 shortcut steps (maximum observed descent: **617** shortcut steps).

---

## 8. 3-Run Kernel Optimization (`Top2p`: `liveTop` + `O(p)` `stepC`) & Solving the 80 GB RSS Wall

Three algebraic/kernel improvements on top of Codex's `WindowCheck.lean` (plus our Round 2 `validL` fix):

1. **Hoist `u` out of `m` + $O(p)$ `stepC` recurrence:** instead of recomputing `u = inv(3^a)` and `inv(3^(a+m))` + `3^(a+m) * c % 2^p` for every `m`, compute `u` once per group and step `c_{m+1}` in $O(p)$ via `q := (c + (k <<< p)) / 3; c' := (q <<< 1) &&& maskP` (where `k ∈ {0,1,2}` makes `3 ∣ (c + k·2^p)`, proving `3*c' ≡ 2*c (mod 2^p)` and `2^(m+1) ∣ c'` by a 4-line induction).
2. **7-line MSB-first early-exit `liveTop` + zero-cost `(a, a-1)` sharing:**
   ```lean
   def liveTop (u v : Nat) : Nat → Nat → Nat
     | _, 0 => 0
     | 0, acc => acc
     | n + 1, acc =>
       let a1 := acc >>> 1
       let hit := a1 &&& u
       let next := if v.testBit n then hit else a1 - hit
       liveTop u v n next
   ```
   - Zero `2^D - 1` mask allocations, zero shifts of the giant `u` (only shifts `acc >>> 1`), automatic early exit once `acc == 0` (typically ~18–22 steps out of 40, generalizing `Huge.finishMask`).
   - Because it consumes `v` MSB-first, `a` and `a - 1` share their top `w - kDiff` bits (`kDiff = (a ^^^ (a - 1)).log2 + 1`, avg `kDiff = 2`): running `sh := liveTop z (a >>> kDiff) (w - kDiff) validL` once returns `0` >99.9% of the time, eliminating the second `keep` call completely.
   - Differential sanity test against stock `live` across all 64 6-bit patterns passed (`decide +kernel`).
3. **Measured Lean `v4.38.0-rc2` `decide +kernel` timings & Peak RSS (single-thread, `/usr/bin/time -l`):**

| Case | Stock `WindowCheck` | Round 2 `validL` / `2D` | `WinRec` (`stepC`) | **`Top2p` (`liveTop` + `stepC`)** | `Top2p` Peak RSS |
|---|---:|---:|---:|---:|---:|
| `B=348 g0` (`G=70, H=373`) | `20.99 s` | `7.30 s` / `4.05 s` | `4.10 s` | **`2.78 s`** (`7.5×`) | — |
| `B=563 g0` (`G=113, H=590`) | ~`100 s` | `11.83 s` (`2D`) | `8.59 s` | **`5.02 s`** (`~20×`) | — |
| `B=563 g64` (`G=113, H=590`) | `7.24 s` | `2.85 s` (`2D`) | `2.67 s` | **`2.07 s`** (`3.5×`) | — |
| `B=563` **10 groups (`g50..59`)** | *(all 113: `692 s`, `80 GB`)* | — | — | **`29.05 s`** (`2.9 s/g`) | **`6.95 GB`** |
| `B=905 g0` (`G=151, H=935`) | ~`300+ s` | `43.73 s` (`2D`) | `19.49 s` | **`10.39 s`** (`~30×`) | — |
| `B=905 g64` (`G=151, H=935`) | `11.19 s` | `8.05 s` (`2D`) | `7.15 s` | **`4.82 s`** | **`2.40 GB`** |
| `B=1447 g100` (`G=181, H=1480`) | — | — | `10.17 s` | **`6.51 s`** | **`3.79 GB`** |
| `B=2306 g120` (`G=231, H=2345`) | — | — | — | **`14.74 s`** | — |
| `B=3673 g180` (`G=306, H=3718`) | — | — | — | **`28.57 s`** | — |

- **Why `Window563` hit 80 GB RSS (and the fix):** Lean 4's kernel retains WHNF reduction cache entries across all `113` groups compiled in a single `.lean` file (`~700 MB/group × 113 ≈ 80 GB`). Sharding into `~10`-group modules keeps Peak RSS at **~4–7 GB** through `B = 1,447+`, and lets `B = 905, 1447, 2306, 3673` build comfortably on 8 cores (`~1.5 min`, `~3 min`, `~10 min`, `~30 min`).

---

## 9. 4-Run (Quad) Lean-Kernel Checker (`WindowQuadRect`) & Self-Contained Lean 4.38 Roadmap

### 9.1 Exact 4-run algebra & multi-threaded C oracle

For odd $y_0 < 2^B$, $k_1 \in [a, b]$, $m_1 = k_2$, $m_2 = k_3$, $k_1 + m_1 + m_2 \le P_3$, $l_1, l_2, l_3 \ge 1$, $k_1 + m_1 + m_2 + k_4 \ge H$:
with $u_0 \equiv 3^{-a}$, $u_1 \equiv 2^{m_1} 3^{-(a+m_1)}$, $u_2 \equiv 2^{m_1+m_2} 3^{-(a+m_1+m_2)} \pmod{2^p}$, $p = (H - b) + L$, $T = 3^{b-a} 2^{B-b}$:
$$z + \Big[(u_0 - u_1) + (u_1 - u_2)\cdot 2^{l_2} + u_2\cdot 2^{l_2+l_3}\Big]\cdot 2^{l_1} \equiv u_0 \pmod{2^{D + \min(l_1+l_2+l_3, L)}}, \quad 1 \le z \le T.$$
Sound $O(1)$ integer growth bounds using the repo's proved $3^{306} < 2^{485}$ (`logC0(s) = (B-b) + (485*(b+s)+305)/306`, avoiding quadratic `Nat.log2`):
- `(G1)` $q_1 \le \text{logC0}(0) + 1 - m_1$,
- `(G2)` $q_2 \le \text{logC0}(m_1) + 2 - (m_1 + m_2)$,
- `(G3)` $q_3 \le \text{logC0}(m_1 + m_2) + 3 - D$.

Verified C/GMP multi-threaded oracle (`quad_oracle_mt.c` / `quad_cli.c`, 8 threads; planted witness self-test on `y_0 = 27` exact match):

| `B` | `H` (cap `H-1`) | `L` | `G` | `P3` | Result | Wall (8t) | `(q1, q2, q3)` checks |
|---:|---:|---:|---:|---:|---|---:|---:|
| `48` | `65` (`64`, exact!) | `16` | `48` | `60` | **PASS** | `2.20 s` (1t) | `1.69e8` |
| `48` | `68` (`67`) | `16` | `16` | `60` | **PASS** | `0.73 s` (1t) | `6.30e7` |
| `81` | `96` (`95`, exact!) | `20` | `81` | `89` | **PASS** | `1.05 s` | `1.84e9` |
| `81` | `98` (`97`) | `20` | `41` | `89` | **PASS** | `0.57 s` | `1.01e9` |
| `128` | `150` (`149`) | `22` | `32` | `144` | **PASS** | `2.88 s` | `5.07e9` |
| `131` | `148` (`147`, exact!) | `22` | `131` | `147` | **PASS** | `11.60 s` | `2.04e10` |
| `134` | `154` (`153`) | `22` | `45` | `150` | **PASS** | `4.20 s` | `8.23e9` |
| `213` | `242` (`241`) | `24` | `43` | `230` | **PASS** | `29.79 s` | `5.92e10` |

### 9.2 `WindowQuadRect` inside Lean `decide +kernel`

Building the 2D `(d2, d3)` table row-by-row via recursive `copies` took `34.25 s` on `B=48 g8` due to Lean kernel interpreter overhead (~300k function calls for only 4 MB of GMP work). Replacing the inner `d2` loop with a **3-multiply 2D rectangle builder**:
```lean
let raw   := colW * (rowS * x0 + rowS1 * (u2 <<< 1)) + colW1 * (rowS * (x1 <<< 1))
let z     := raw &&& (colW * (rowS * maskP))
let valid := (colW * (rowS1 * vUnit)) &&& (tri * maskP)
```
plus a hoisted 2D `smallQuadRect` prefilter (matching bits `[bT, D + 3)` for all $q_3 < L$ in one tiny `liveTop` call) and $O(\log d_2)$ upper-triangle mask `triAuxSafe` (exhaustively verified in `decide +kernel` for all `d2 ≤ d3 ≤ 10`):
- **Eliminates 100% of `2e` and `2f` fallbacks even on group 0 (`a = 1`)** (`eF = 0, fF = 0` across all 16 groups of `B=48`!).
- **Planted witness test:** `B=48, H=64` (`M4(48) = 64`) returns `false` cleanly in `decide +kernel`.
- **Measured Lean `v4.38.0-rc2` `decide +kernel` timings (single-thread):**

| Quad case (`decide +kernel`) | Row-by-row `WindowQuad` | **`WindowQuadRect` (1-mul valid)** | Peak RSS |
|---|---:|---:|---:|
| `B=48 g8` (`G=16, cap 67`) | `34.25 s` | **`2.97 s`** (`11.5×`) | `1.08 GB` |
| `B=48 g0` (`G=16, cap 67`) | `>90 s` (`42.0 s` before valid fix) | **`9.86 s`** | `3.12 GB` |
| `B=48` **full `G=16` table** | — | **`~55 s` est** (`145.6 s` before valid fix; `<10 s` on 8c) | `~3 GB`/shard |
| `B=81 g20` (`G=41, cap 97`) | — | **`8.24 s`** | `3.65 GB` |
| `B=81 g0` (`G=41, cap 97`) | — | **`36.72 s`** | `17.26 GB` |
| `B=128 g16` (`G=32, cap 149`) | — | **`27.45 s`** | `16.36 GB` |

### 9.3 100% Self-Contained Lean 4.38 Roadmap (Zero External Repo)

Combining the already-proved `Escape(77 → 119)` + `Tier77` + `rows32` with `Top2p` triples and `WindowQuadRect` quads (backward-aligned to `rows32` restarts):
- **0 quads (`Top2p` triples only):** `128` (`max_T = 2,308`), `129` (`3,679`), `130` (`5,871`), **`131` (`9,361`)**.
- **1 quad (`B = 128`) + `Top2p` triples:** `130` (`max_T = 3,679`), **`131` (`5,871`)**.
- **2 quads (`B = 128, 213`) + `Top2p` triples:** **`131` at `max_T = 3,679`** (every triple height `905, 1447, 2308, 3679` already timed in `Top2p`!).
- **Bonus — chained `Escape` on triples (`77 → 119 → 186 → 293 → 463 → 734`):** because $M_3(B) - B \approx 2\log_2 B$ grows with $B$, applying `Escape` at `B = 119, 186, 293, 463` saves **11–12 bits per triple** (`q ≤ 12..13`, only `~600–1,700` survivors below $2^B$ per step, cutting all subsequent heights by **`1.20×–1.22×`**!).


---

## 10. Lean 4.38 Soundness Modules (`Top2p` & `QuadRect` → `RunBridge.Cap`) + Self-Contained 139/95 & 140/96 Free Cap Chains (2026-12-29)

### 10.1 Verified Lean 4.38 Soundness Modules (Zero Errors, Zero Warnings, Standard Axioms Only)

All six new modules compile cleanly on `leanprover/lean4:v4.38.0-rc2` with zero edits to any audited snapshot file and no `.olean`/scratch files left in `collaboration/`:

| Module | Role | Key Proved Theorems (`[propext, Classical.choice, Quot.sound]`) |
|---|---|---|
| `Top2pCheck.lean` | Fast 3-run checker (`stepC`, `liveTop`, `checkBoth`, `clearTop`, `groupTop`, `groupTopHeader`, `groupTopSlice`) | Supports both whole-group shards and `m`-slice sharding (`B ≥ 2,200`) |
| `Top2pSound.lean` | Complete soundness proof for `Top2p` (already adopted by Codex in `Top2pCap.lean` & `SevenTriples`/`Caps905`) | `stepC_sound`, `liveTop_survives`, `liveTop_split`, `checkBoth_eq_zero`, `certify_upper`, `certify_upper_of_groups`, `demo_upper_49` (`Cap 3 49 60`), `demo_sliced_49_g0`, planted `demo_counterexample_49` (`K = 59` returns `false`) |
| `QuadRuns.lean` | 4-run algebra & integer growth bounds (`3^306 ≤ 2^485`) | `eliminate4`, `residue4`, `pow_three_le_two_pow`, `quad_condition` (`(G1)–(G3)` tightened by 1 bit: `q1+m1 ≤ logC0`, `q2+s2 ≤ logC0_3m1 + 1`, `q3+D ≤ logC0_3s2 + 2`) |
| `QuadRectCheck.lean` | 3-mul 2D rectangle 4-run checker (`fastStripes`, `triAuxSafe`, `smallQuadRect`, `check2eRect`, `check2fRect`, `groupQuadRect`, `groupQuadHeader`, `groupQuadSlice`) | Whole-group and `m1`-slice sharding (`B ≥ 74`) with `quadUseSm` guard |
| `QuadRectSound.lean` | Complete soundness proof for `WindowQuadRect` | `fastStripes_eq`, `stripes_mod`, `lanes_2d_extract`, `sparse_mul_testBit`, `triAuxSafe_spec`, `certify_quad_upper`, `certify_quad_upper_of_groups`, `demo_quad_18` (`M4(18) = 32`), `demo_quad_sliced_18_g0`, planted `demo_quad_counterexample_18` (`K = 31` returns `false`) |
| `CapBridge.lean` | Companion to `Top2pCap.lean` landing `QuadRect` into `RunBridge.Cap 4` | `QuadRect.certify_cap4`, `QuadRect.certify_cap4_of_groups`, `QuadRect.demo_cap4_18`, `QuadRect.mixed_cap4_18` (`m1`-sliced `g0` + whole `g1..17`), `QuadRect.witness_159487` (`count 4 159487 = 32`, climbs `8, 3, 13, 8`), `QuadRect.sharp_cap4_18 : Cap 4 18 K ↔ 32 ≤ K` |

**Three soundness edge cases caught and fixed during formalization:**
1. **`liveTop` lane-0 underflow:** because `liveTop` right-shifts `acc` by `w` bits, if lane `0` has `l1 > p - w` (`p - l1 < w`), bit `p - l1` would shift past bit `0` to `0`. Fixed in both `Top2pCheck` and all 5 `checkBoth` sites in `QuadRectCheck` by left-shifting both `z` and `valid` by `w` (`<<< w` / `<<< wSm`) at zero runtime cost.
2. **Triple growth skip exponent:** exact sound bound for all `l ≥ 1, d ≥ 1` is `2^(D + 1) ≤ 3^m * (C + 1)` (proved in `triple_growth_bound`), not `2^(D + 2)`.
3. **`smallQuadRect` carry bound at small `D`:** in `smallQuadRect`, cell `(r2, r3)` requires `r3 < eSm = D + 3` (`L ≤ D + 5`) so `x0 + 2*x1*2^r2 + 2*u2m*2^r3 < 2^(2*eSm + 2)`. Guarded explicitly inside `quadUseSm` (`L ≤ eSm + 2`, falling back to `smallQuadExact` if violated), and `groupQuadHeader` explicitly verifies `T < 2^D` and `P3 - a ≤ p`.

### 10.2 Measured RSS Wall & Calibrated Scaling Model

Extending §8.2 to `B = 5,756` (`Top2p`, single group `g100`, `G = 199, P = 5828`) measured **`116.34 s`** and **`68.48 GB Peak RSS`** on `v4.38.0-rc2` (`decide +kernel`). This matches the physical size of `copies` (`s * n ≈ 35 Mbits ≈ 4.4 MB` per `m`-step, retained in the kernel WHNF cache across `~3,500` active `m`-steps) and establishes the calibrated laws used below:
- **`Top2p`:** avg group time `≈ 2.0 + 5.5 · (B / 1447)^2.2 s`, un-sharded single-group RSS `≈ 0.6 + 3.2 · (B / 1447)^2.2 GB` (fits all 6 measured points `B = 563..5,756` within 15%). Above `B ≈ 2,200`, `Top2p.groupTopSlice` (`m`-slices) keeps Peak RSS **`≤ 7.5 GB/shard`**.
- **`WindowQuadRect`:** avg group time `≈ 40 · (B / 128)^2.4 s`, mid-group RSS `≈ 16.4 · (B / 128)^2.8 GB` (peak `g0 ≈ 2.5–3×` mid). Above `B ≈ 74`, `QuadRect.groupQuadSlice` (`m1`-slices) keeps Peak RSS **`≤ 8.0 GB/shard`**.
- **Exact grouping slack law:** `D - log2 T = (P + 1 - B) - 1.5849625 · (⌈B / G⌉ - 1) ≥ 22 bits` across all groups (validated against all measured Lean/C triple & quad rows).

### 10.3 Complete Calibrated Pareto Frontier (100% Self-Contained Lean 4.38, Zero External Caps)

All chains below start at `306·74` (`0/306` slack), produce exact `Envelope y 74`, `Envelope y 77` (via `Escape.prepend77`), `Envelope y 119`, and `Envelope y 49` (via `Escape.prepend`), and were verified in exact integer arithmetic (`Fine.addFine`, `Pass138`/`Pass94` on `rows32`, and `ProfileTest 139`/`PassWith 2644 95` on `rows33` — zero new pair rows beyond Codex's existing `rows32`/`rows33`):

| Plan | Quads (`WindowQuadRect`) | Triples (`Top2p`) | Tail | `rows32` (71/38) | `rows33` (71/38) | CPU-h | 18-core Wall | Peak RSS / shard |
|---|---|---|---|---|---|---|---|---|
| **Quick 131** | `2` (`74, 125` — all Claude-exact) | `9` (to `11,127`) | `r13 (23,665)` | **131 / 87** | **132 / 88** | `3.20 h` | **`10.7 min`** | `≤ 7.7 GB` |
| **Plan 0 (Quick Record)** | `3` (`74, 125, 203` — all Claude-exact) | `9` (to `16,999`) | `r14 (37,692)` | **133 / 89** | **134 / 90** | `9.28 h` | **`31.0 min`** | `≤ 7.8 GB` |
| **Mid 135** | `4` (`74..333` — all Claude-exact) | `8` (to `17,387`) | `r14 (37,692)` | **134 / 90** | **135 / 91** | `20.3 h` | **`67.7 min`** | `≤ 8.0 GB` |
| **Plan I (No Quad > 333)** | `4` (`74, 125, 203, 333` — **all Claude-exact**) | `10` (to `36,825`) | `r15 (60,027)` | **138 / 94** | **139 / 95** | `104.7 h` | **`5.81 h`** | `≤ 8.0 GB` |
| **Plan II (Full 139/95 & 140/96)** | `5` (`74..333` exact + `540 → 578`) | `9` (to `36,905`) | `r15 (60,027)` | **139 / 95** | **140 / 96** | `136.8 h` | **`7.60 h`** | `≤ 8.0 GB` |

### 10.4 Exact Per-Cap Schedules & Sharding Blueprints

#### Plan I — Zero Quads Above 333 (`138/94` on `rows32`, **`139/95` on `rows33`**, `104.7 CPU-h / 5.81 h` on 18c)
Exact margins: `rows32` `Pass137 = 0.9343`, `Pass93 cuts = 0.9727`; **`rows33` `ProfileTest 138 = 0.9266`, `PassWith 94 cuts = 0.9651`**; tail slack `7,075/306 = 23.1 bits` before `r15 (60,027)`.

| `r` | `B` | `P` | `G` (`w ≤`) | `D - log2 T` | `Fine` slack | Est. CPU-h | Shard plan (`≤ 8 GB/shard`) | Exact status |
|---:|---:|---:|---:|---:|---:|---:|---|---|
| 4 | 74 | 90 | 74 (`0`) | `17.0 b` | `0/306` | `0.22 h` | `74 × 2 m1-sl` (`4.4 GB`) | **Exact `M4 = 89` (`+1`)** |
| 4 | 125 | 144 | 125 (`0`) | `20.0 b` | `716/306` | `1.31 h` | `125 × 5 m1-sl` (`7.7 GB`) | **Exact `M4 = 144` (`+0`)** |
| 4 | 203 | 223 | 203 (`0`) | `21.0 b` | `28/306` | `6.82 h` | `203 × 19 m1-sl` (`7.8 GB`) | **Exact `M4 = 223` (`+0`)** |
| 4 | 333 | 358 | 111 (`2`) | `22.8 b` | `1111/306` | `12.24 h` | `111 × 75 m1-sl` (`8.0 GB`) | **Exact `M4 = 354` (`+4`)** |
| 3 | 535 | 560 | 179 (`2`) | `22.8 b` | `61/306` | `0.13 h` | `26 × (7 grp)` (`3.1 GB`) | **Exact `M3 = 549` (`+11`)** |
| 3 | 860 | 886 | 215 (`3`) | `22.2 b` | `186/306` | `0.22 h` | `54 × (4 grp)` (`4.7 GB`) | Need `M3(860) ≤ 886` |
| 3 | 1375 | 1401 | 344 (`3`) | `22.2 b` | `97/306` | `0.66 h` | `172 × (2 grp)` (`6.3 GB`) | Need `M3(1375) ≤ 1401` |
| 3 | 2192 | 2218 | 548 (`3`) | `22.2 b` | `235/306` | `2.39 h` | `548 × 2 m-sl` (`4.6 GB`) | Need `M3(2192) ≤ 2218` |
| 3 | 3486 | 3534 | 194 (`17`) | `22.1 b` | `92/306` | `2.16 h` | `194 × 4 m-sl` (`6.1 GB`) | Need `M3(3486) ≤ 3534` |
| 3 | 5550 | 5627 | 155 (`35`) | `22.5 b` | `5/306` | `4.64 h` | `155 × 10 m-sl` (`6.8 GB`) | Need `M3(5550) ≤ 5627` |
| 3 | 8839 | 9119 | 54 (`163`) | `22.7 b` | `121/306` | `4.45 h` | `54 × 27 m-sl` (`7.0 GB`) | `+280` slack (safe) |
| 3 | 14170 | 14753 | 40 (`354`) | `22.9 b` | `21/306` | `9.27 h` | `40 × 75 m-sl` (`7.1 GB`) | `+583` slack (safe) |
| 3 | 22797 | 23986 | 31 (`735`) | `25.1 b` | `11/306` | `20.42 h` | `31 × 213 m-sl` (`7.1 GB`) | `+1189` slack (safe) |
| 3 | 36825 | 39630 | 21 (`1753`) | `27.6 b` | `0/306` | `39.71 h` | `21 × 610 m-sl` (`7.1 GB`) | `+2805` slack (safe) |

#### Plan II — Full Self-Contained **`139/95` (`rows32`) AND `140/96` (`rows33`)** (`136.8 CPU-h / 7.60 h` on 18c)
Exact margins: **`rows32` `Pass138 = 0.9339`, `Pass94 cuts = 0.9727`**; **`rows33` `ProfileTest 139 = 0.9261`, `PassWith 95 cuts = 0.9651`**; tail slack `7,738/306 = 25.3 bits` before `r15 (60,027)`.

| `r` | `B` | `P` | `G` (`w ≤`) | `D - log2 T` | `Fine` slack | Est. CPU-h | Shard plan (`≤ 8 GB/shard`) | Exact status |
|---:|---:|---:|---:|---:|---:|---:|---|---|
| 4 | 74 | 90 | 74 (`0`) | `17.0 b` | `0/306` | `0.22 h` | `74 × 2 m1-sl` (`4.4 GB`) | **Exact `M4 = 89` (`+1`)** |
| 4 | 125 | 144 | 125 (`0`) | `20.0 b` | `716/306` | `1.31 h` | `125 × 5 m1-sl` (`7.7 GB`) | **Exact `M4 = 144` (`+0`)** |
| 4 | 203 | 223 | 203 (`0`) | `21.0 b` | `28/306` | `6.82 h` | `203 × 19 m1-sl` (`7.8 GB`) | **Exact `M4 = 223` (`+0`)** |
| 4 | 333 | 358 | 111 (`2`) | `22.8 b` | `1111/306` | `12.24 h` | `111 × 75 m1-sl` (`8.0 GB`) | **Exact `M4 = 354` (`+4`)** |
| 4 | 540 | 578 | 54 (`9`) | `24.7 b` | `1591/306` | `18.99 h` | `54 × 289 m1-sl` (`8.0 GB`) | **Need `M4(540) ≤ 578`** |
| 3 | 869 | 894 | 290 (`2`) | `22.8 b` | `23/306` | `0.31 h` | `73 × (4 grp)` (`4.8 GB`) | Need `M3(869) ≤ 894` |
| 3 | 1389 | 1415 | 348 (`3`) | `22.2 b` | `32/306` | `0.68 h` | `174 × (2 grp)` (`6.4 GB`) | Need `M3(1389) ≤ 1415` |
| 3 | 2214 | 2240 | 554 (`3`) | `22.2 b` | `112/306` | `2.47 h` | `554 × 2 m-sl` (`4.7 GB`) | Need `M3(2214) ≤ 2240` |
| 3 | 3521 | 3577 | 154 (`22`) | `22.1 b` | `9/306` | `1.75 h` | `154 × 4 m-sl` (`6.3 GB`) | Need `M3(3521) ≤ 3577` |
| 3 | 5611 | 5718 | 103 (`54`) | `22.4 b` | `181/306` | `3.16 h` | `103 × 10 m-sl` (`6.9 GB`) | `+107` slack (safe) |
| 3 | 8953 | 9165 | 74 (`120`) | `22.8 b` | `226/306` | `6.27 h` | `74 × 28 m-sl` (`6.9 GB`) | `+212` slack (safe) |
| 3 | 14311 | 14730 | 57 (`251`) | `22.2 b` | `154/306` | `13.50 h` | `57 × 77 m-sl` (`7.0 GB`) | `+419` slack (safe) |
| 3 | 22925 | 23905 | 38 (`603`) | `25.3 b` | `283/306` | `25.34 h` | `38 × 215 m-sl` (`7.1 GB`) | `+980` slack (safe) |
| 3 | 36905 | 39490 | 23 (`1604`) | `43.7 b` | `83/306` | `43.70 h` | `23 × 613 m-sl` (`7.1 GB`) | `+2585` slack (safe) |

*Note on shard granularity:* running `-j8` at `14 GB/shard` halves the slice count on `B ≥ 14k` (`~7k` slices total for `B = 36,905`, ~22 s/slice) while staying under `112 GB / 128 GB`. And **Plan 0** (`74, 125, 203` + 9 `Top2p` triples `333..16,999`, `r14 = 37,692`) proves **133/89 (`rows32`) & 134/90 (`rows33`)** in just **`31 min`** on 18 cores with **zero** new `M4` maxima needed!

### 10.5 Exact-Maxima Requests for Claude & Next Step (`Five123` / `9·2^119`)
- **For Plan 0 (31-min 134/90) or Plan I (5.8-h 139/95 on `rows33`):** **Zero new `M4` maxima needed** (all quads are at Claude's already-exact `74, 125, 203, 333`!). Only `M3` confirmation on the tight middle triples (`860, 1375, 2192, 3486` for Plan I; `871, 1400` for Plan 0).
- **For Plan II (7.6-h 139/95 on `rows32` & 140/96 on `rows33`):** `M4(540) ≤ 578` (only 1 quad height!) + `M3` confirmation at `869, 1389, 2214, 3521`.
- **For Codex's `FiveRoute` (`97 / 141`):** Ready to build a fractional-cutoff 5-run checker targeting **`count 5 x ≤ 145` below `9·2^119`** (avoiding the `M5(123) = 146` outlier entirely) once Codex confirms whether `Five123` / `9·2^119` or Plan 0 / I / II takes priority.
