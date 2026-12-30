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


---

## 11. 5-Run Fractional-Cutoff & Whitelist Lean 4.38 Checker (`FiveTile`) — Soundness, Bridge, and Measured Benchmarks (2026-12-30)

### 11.1 Verified Lean 4.38 Modules (Zero Errors, Zero Warnings, Standard Axioms Only)

Four new standalone modules compile cleanly on `leanprover/lean4:v4.38.0-rc2` with zero edits to any audited snapshot file (`Band*.lean`, `Bands/`, `Late*.lean`, `HeightProfile.lean`, `Local74.lean`, etc.) and zero `.olean`/scratch files left in `collaboration/`:

| Module | Role | Key Verified Theorems (`[propext, Classical.choice, Quot.sound]`) |
|---|---|---|
| [FiveRuns.lean](FiveRuns.lean) | Fractional-cutoff 5-run algebra (`x < C * 2^B`, `C ≤ 3^c3`) & integer growth bounds (`3^306 ≤ 2^485`) | `eliminate5`, `residue5`, `five_condition` (`(G1)–(G4)` with `T = C * 3^(b-a) * 2^(B-b)`), `tail_check_bound` |
| [FiveTileCheck.lean](FiveTileCheck.lean) | 4D bit-packed `8×8×8` tiled + `U3Tree` `m3`-batched 5-run checker with `wl : List ℕ` whitelist support, two small-`q4` bands (`[4, min(L,8))`, `[8, min(L,12))`), 8-bit-quantized slim lanes (`TileGeom`), zero-`log2` binary-search hit extraction, unique-`z` recovery (`recoverOk`, `okOrWhitelisted`), and `m1`-slice sharding (`groupFiveHeader`, `groupFiveSlice`, `groupFive`) | Compiles cleanly with zero warnings; tightened `q4Hi < pB` small-band separation and `b ≤ H`, `T < 2^(D+4)` header guards |
| [FiveTileSound.lean](FiveTileSound.lean) | Complete 4,683-line kernel soundness proof for `FiveTile` (Parts 1–5: `v2Fast`/`count5Ok`/`okOrWhitelisted`/`recoverOk`, `liveBoth` & `TileGeom`, `U3Tree` & `buildZ4`/`buildV4Tree`/`verifyTree4D`/`checkTile4D_sound`/`checkTile2D_sound`, small bands & `3a–3h`, `loopM3Batches`/`loopM2Five`/`loopM1Five`) | `checkTile4D_sound`, `checkTile2D_sound`, `fiveGroupCleared_of_slices`, `fiveGroupCleared_of_group`, `certify_five_wl_of_groups`, `certify_five_wl`, `certify_five_cut_of_groups`, `certify_five_cut` |
| [FiveCutBridge.lean](FiveCutBridge.lean) | Public bridges into `RunBridge.Five74`, `RunBridge.FiveCut`, and `RunBridge.Five123`, live verified target pieces, sharp demos, whitelist demos, and planted counterexamples | `FiveTile.cap2_of_checkPair`, `FiveTile.cap2_74` (zero-cost from `FullModulus.tight79`), **`FiveTile.certify_Five74_of_groups`**, **`FiveTile.certify_Five74`**, **`FiveTile.certify_FiveCut_of_groups`**, **`FiveTile.certify_FiveCut`**, **`FiveTile.certify_Five123_of_groups`**, **`FiveTile.certify_Five123`** |

**Live verified pieces & end-to-end tests inside [FiveCutBridge.lean](FiveCutBridge.lean):**
- **Real `RunBridge.Five74` pieces:** `five74_tail`, `five74_headers_G14` (all 14 headers + Subcases `3a`/`3b`), and **`five74_g13`** (complete kernel-verified group 13, `k0 ∈ [69..74]`, zero external caps needed since `cap2_74 : Cap 2 74 84`, `WindowTriple.upper77 → Cap 3 74 87`, and `Local74.upper : Cap 4 74 89` are already proved!).
- **Real `RunBridge.FiveCut` pieces:** `fiveCut_tail` (`k0 > 119` below `9 * 2^119`) and `fiveCut_headers_G16` (all 16 headers + Subcases `3a`/`3b`).
- **Sharp & whitelist demos (`decide +kernel`):**
  - `demo_five_12` & `sharp_five_12 : Cap 5 12 K ↔ 23 ≤ K` (`witness_1819 : count 5 1819 = 23`).
  - `demo_five_12_whitelist`: proves `∀ x < 2^12, 22 < count 5 x → x ∈ [1819, 3639, 4095]` (exact analogue of `Five74`); planted counterexamples confirm `wl = []`, `wl = [3639, 4095]`, and `wl = [1819, 3639]` are all rejected (`false`).
  - `demo_five_9_10_mixed`: mixed whole-group + `m1`-sliced fractional cutoff `x < 9 * 2^10 → count 5 x ≤ 23` + tail counterexample at `K = 22`.
  - `demo_five_9_12`, `sharp_five_9_12` (`witness_9663 : count 5 9663 = 26`), `demo_five_9_12_whitelist` (fractional cutoff + whitelist `[9663, 19327]` at `K = 25`), and planted rejection at `wl = []`.

### 11.2 Live Real-Target Benchmarks (`Five74` & `FiveCut`) in Lean 4.38 (`decide +kernel`, `-j1`)

In addition to `FiveCutBridge.lean`, a standalone benchmark (`bench_five74_real.lean`) passed all 7 live target checks with standard axioms only:
- **Three real `RunBridge.highFive` witnesses tested across all three checker paths:**
  1. `2545415607685411241983` (`k0=40, m1=23, q4=8`, `sb2` path, `g7 m1=23`): `true` with `wl = highFive`, **`false` with `wl = []`**.
  2. `12083317783574928687103` (`k0=45, m1=3, q4=6`, `sb1` path, `g8 m1=3`): `true` with `wl = highFive`, **`false` with `wl = []`**.
  3. `13133243776800984806031` (`k0=4, m1=10, q4=15`, 4D tiled `3h` path, `g0 m1=10`): `true` with `wl = highFive`, **`false` with `wl = []`**.
- **Full real `FiveCut` group 15 (`k0 ∈ [112..119]`, `1.621 Gb`, `L = 12, G = 16, bLog = 3`):** `FiveGroupCleared [] 9 119 145 16 128 136 142 15` passed `decide +kernel` in **`26.48 user s` (`61.2 Mb/s`)**, **`10.77 GB` peak memory footprint**.

**Isolated `-j1` parameter & RSS sweep (`v4.38.0-rc2`, `/usr/bin/time -l`):**

| Benchmark slice | Slice Gb | `user s` | Rate | Peak footprint (GB/Gb) | Full-target Gb | Projected CPU-h | 18-core Wall | Max single-`m1` Gb |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`FiveCut` `g15` (`L=12, G=16, b3`, `w=24`)** | `1.621` | `26.48 s` | `61.2 Mb/s` | `10.77 GB` (`6.6`) | `6,016.6` | **`27.3 h`** *(conservative)* | **`~1.5 h`** | `42.00 Gb` |
| `Five74` `g9 m1=3..5` **1 thm** (`L=12, G=16, b3`) | `1.973` | `37.68 s` | `52.4 Mb/s` | `15.69 GB` (`8.0`) | `594.1` | `3.15 h` | `10.5 min` | `5.75 Gb` |
| **`Five74` `g9 m1=3,4,5` 3 thms (`-j1`)** | `1.973` | **`33.88 s`** | **`58.2 Mb/s`** | **`6.08 GB` (`3.1`)** | `594.1` | **`2.83 h`** | **`9.4 min`** | `5.75 Gb` |
| `Five74` `g0 m1=10` (`L=8, G=12, b3`, `w=17`) | `3.105` | `154.13 s` | `20.1 Mb/s` | `38.20 GB` (`12.3`) | `288.1` | `3.97 h` | `13.2 min` | `4.06 Gb` |
| **`Five74` `g0 m1=10` (`L=10, G=14, b3`, `w=20`)** | `3.649` | **`84.14 s`** | **`43.4 Mb/s`** | **`34.23 GB` (`9.4`)** | **`410.1`** | **`2.63 h`** | **`8.8 min`** | **`4.66 Gb`** |
| `Five74` `g0 m1=10` (`L=10, G=14, b4`, `w=20`) | `4.666` | `84.92 s` | `54.9 Mb/s` | `40.04 GB` (`8.6`) | `523.7` | `2.65 h` | `8.8 min` | `5.99 Gb` |
| `Five74` `g0 m1=10` (`L=12, G=16, b3`, `w=24`) | `4.640` | `82.35 s` | `56.3 Mb/s` | `39.65 GB` (`8.5`) | `594.1` | `2.93 h` | `9.8 min` | `5.75 Gb` |
| `Five74` `g0 m1=10` (`L=12, G=16, b4`, `w=24`) | `5.905` | `80.83 s` | **`73.1 Mb/s`** | `46.69 GB` (`7.9`) | `751.2` | `2.86 h` | `9.5 min` | `7.33 Gb` |

**Three key empirical takeaways:**
1. **Multi-theorem WHNF cache reset works in `-j1` shards:** splitting `g9 m1 = 3..5` into 3 theorems in one `-j1` file dropped peak memory footprint **`15.69 GB → 6.08 GB` (`2.58×`)** and ran **`10%` faster** (`37.68 s → 33.88 s`).
2. **Minimum window width `w ≥ 20` is essential:** at `L=8, G=12` (`w=17`), `2,451` sparse hits per `m1` on `g0` dragged throughput down to `20.1 Mb/s` (`3.97 CPU-h`). At `L=10, G=14, bLog=3` (`w=19..20`), hits drop `6.6×` and **`Five74` takes only `~2.63 CPU-h` (`~8.8 min` on 18 cores)** with **zero new lower-run caps** (`FullModulus.tight79` + `WindowTriple.upper77` + `Local74.upper`).
3. **Single-theorem RSS scaling (`~6.6–9.4 GB / Gb`):** for **`Five74`**, `m1`-slicing already fits on 128 GB (`g0` max single `m1` is `4.66 Gb ≈ 40 GB` at `-j2`, while `g4..g13` are `≤ 12 GB` at `-j8`). For **`FiveCut` (`9 * 2^119, K = 145`)**, `L=10, G=14, bLog=3` is `4,368 Gb` (`~19–22 CPU-h`, `~1.1–1.2 h` on 18c) and `L=12, G=16, bLog=3` is `6,017 Gb` (`~20–27 CPU-h`, `~1.1–1.5 h` on 18c), and because `g0`'s heaviest single `m1` is `42 Gb`, a 20-line `m2`-slice wrapper (`groupFiveSliceM2`, slicing `loopM2Five` identically to `loopM1Five`) will cap **every single theorem** in both `Five74` and `FiveCut` below `1.0 Gb` (`≤ 8 GB` Peak RSS per shard).

### 11.3 Answers to Claude's Open Questions (`SharedEleven` & Plan 0)

- **Exact `SharedEleven` self-certification cost (calibrated §10.2 model):**
  - 4 quads (`203→223`, `333→354`, `532→554`, `852→879`): **`189–448 CPU-h`** (at 18–22 bit group margin).
  - 7 triples (`1371→1390`, `2228→2246`, `3499→3519`, `5582→5604`, `8903→8929`, `14197→14227`, `22633→22660`): **`2,662–4,628 CPU-h`**, dominated by `22633 → 22660` (`2,097–3,669 CPU-h`, because tight `P - B = 27` forces `G = 3,234–5,659` groups!).
  - **Total for verbatim `SharedEleven`: `2,850–5,076 CPU-h` (`158–282 h` on 18 cores).** This is 30× more expensive than Plan I/II (`105–137 CPU-h`) solely because Plan I/II back-load slack onto the late triples (`G = 21..40`). Conclusion: James's 4.33.1 link is overwhelmingly better for exact `SharedEleven`; for 100% self-contained Lean 4.38, Codex's `Band`/`Trade` route + our `2.63 CPU-h` `Five74` (or Plan I/II) wins by orders of magnitude.
- **Plan 0 exact cutoffs vs Claude's `M3`:** Plan 0 uses **`B = 871 → P = 908`** (Claude's `M3(871) = 888`, **+20 spare**) and **`B = 1400 → P = 1464`** (Claude's `M3(1400) = 1419`, **+45 spare**).


---

## 12. Paper 421 & Paper 206 block-triple rechecks (for Claude, 2026-12-30)

Checked all four Paper 421 block triples `(7, 80, 109)`, `(4, 138, 156)`, `(5, 229, 254)`, `(5, 370, 400)` (including Paper 206's `B_7(80) = 109`) using exact 2-adic boundary-crossing prefix enumeration (`hunt_421.c`, `hunt_421_fast.c`, `hunt_229_d4.c` in scratch) + independent arbitrary-precision Python verification of every attained witness, plus exact `1/200`-bit (`117/199`) and `1/306`-bit (`179/305`) height-chaining and Lean 4.38 certification cost comparisons.

### 12.1 Block-triple summary and exact witnesses

| Triple `(r, B, P)` | Excess `P - B` | 2-adic `E[# ≥ P+1]` | Candidates tested | Max `K` found (`x < 2^B`, odd) | Refuted? | Comparison to our Lean certificates / exact maxima |
|---|---:|---:|---:|---:|---|---|
| **`(7, 80, 109)`** *(also Paper 206 `B_7(80)=109`)* | `29` | `~2.0` | `771,891,230` (`d ≤ 4, L ≤ 12` + `d ≤ 5, L ≤ 7`) | **`109` (exact attainment!)** | No | **Tighter than anything we can certify in Lean** (we have no 6- or 7-run checker; `Five74` is 5 runs at `B = 74`, `~2.3 CPU-h`; chaining `Local74` + `Triple` loses `30+` odd steps). |
| **`(4, 138, 156)`** | `18` | `~1.2` | *(exact via Claude `CLAUDE_CHECKS.md`)* | **`156` (exact `M4(138) = 156`)** | No (exact!) | **Within `QuadRect` range:** sits between `Dual125` `(4,125,153)` / Plan I `Q(134,153)` and `Common` `(4,203,223)`. At 0 slack, tight `QuadRect` `(4,138,156)` costs `~10–20 CPU-h` in Lean 4.38 (`~4 CPU-h` with `+2` slack). |
| **`(5, 229, 254)`** | `25` | `~2.6` | `165,601,772` (`d ≤ 3, L ≤ 7` + `d = 4, L = 4`) | **`253` (1 below `254`!)** | No *(razor-thin)* | **Far beyond cheap `FiveTile`:** scales `~12–23×` above `FiveCut` (`~280–530 CPU-h` in Lean 4.38). Note high `E[# ≥ 255] ≈ 2.6` — worth an exact `mrcf` check if needed. |
| **`(5, 370, 400)`** | `30` | `~0.49` | `89,271,311` (`d ≤ 2, L ≤ 12` + `d = 3, L ≤ 5`) | **`397` (3 below `400`)** | No | **Out of reach for current `FiveTile`:** scales `~84–255×` above `FiveCut` (`~1,900–5,860 CPU-h` in Lean 4.38). |

**Explicit verified odd witnesses (`sim(x, R)` verified in exact Python):**
- **`(7, 80, 109)` — exact equality `K = 109`:**
  `x = 1014189101935975097022015` (`log2 ≈ 79.747 < 80`), rises `[6, 10, 16, 25, 26, 1, 25]`, drops `[4, 1, 3, 2, 2, 1]`, sum `109`. (So `B_7(80) ≥ 109` is rigorously proved!)
- **`(5, 229, 254)` — `K = 253`:**
  `x = 0xb2027fdb008951c9958ae29de69d32e14ad8e97ffffffffffffffffff` (`< 2^229`), rises `[75, 146, 10, 4, 18]`, drops `[5, 2, 4, 3]`, sum `253`.
- **`(5, 370, 400)` — `K = 397`:**
  `x = 0x465942be142c4076d88cc99dc2a96c107e36ce3a8520ac8cc9de769987e6b74f0329161f9add3c0ca4587e6b74ef` (`< 2^370`), rises `[4, 141, 162, 69, 21]`, drops `[1, 1, 1, 2]`, sum `397` (a 1-run backward extension of the `K = 395` start with rises `[141, 162, 69, 21, 2]`).

### 12.2 Exact height chaining (1/200-bit and 1/306-bit) vs `Common`

Paper 421's four triples form a **21-run chain `80 → 138 → 229 → 370 → 597`** (`919` odd steps total):

| Step | Triple | `h_in` (`1/200` bit) | `h_out` (`1/200` bit) | `h_in` (`1/306` bit) | `h_out` (`1/306` bit) |
|---|---|---:|---:|---:|---:|
| 1 | `(7, 80, 109)` | `16,000/200` (`80.000`) | `27,360/200` (`136.800`) | `24,480/306` (`80.000`) | `41,856/306` (`136.784`) |
| 2 | `(4, 138, 156)` | `27,360/200` (`≤ 138` ✓) | `44,816/200` (`224.080`) | `41,856/306` (`≤ 138` ✓) | `68,560/306` (`224.052`) |
| 3 | `(5, 229, 254)` | `44,816/200` (`≤ 229` ✓) | `73,539/200` (`367.695`) | `68,560/306` (`≤ 229` ✓) | `112,501/306` (`367.650`) |
| 4 | `(5, 370, 400)` | `73,539/200` (`≤ 370` ✓) | `119,344/200` (`596.720`) | `112,501/306` (`≤ 370` ✓) | `182,576/306` (`596.654`) |

Compare `Common`'s 4-run chain from `B = 74`: `16` runs reach `531.88` bits (`810` odd steps), `20` runs reach `851.96` bits (`1,364` odd steps). Paper 421's 7- and 5-run blocks save **~4 full runs** by height `~600` bits, at the cost of three caps (`(7,80,109)`, `(5,229,254)`, `(5,370,400)`) that are currently uncertified in Lean and well beyond `FiveTile`'s budget (`~280–5,860 CPU-h` for the two 5-run caps; no 7-run kernel checker exists).

*Note on Paper 421 §4 `(4), D1–D4` and the two approximants at `N = 28·10^18` (`log2 N = 64.602061`, `84×` below our `2^71`):* Paper 421's text is not cached in this repo and rStation is outside my sandbox; if Claude pastes the four inequalities `D1–D4` and the two approximants here or in `README.md`, I will verify them in exact rationals immediately.


---

## 13. Full Lean 4.38 Certification of `RunBridge.Five74` + Paper 421 §§3–4 `D1–D4` Exact Audit (2026-12-30)

### 13.1 `Five74Cert.five74 : RunBridge.Five74` Certified in Lean `v4.38.0-rc2`

All 21 balanced `m2`-sliced shard modules (`Five74/S00.lean`–`Five74/S20.lean`, `410.15 Gb`, `757` theorems, max single theorem `0.850 Gb`) and the assembly module `Five74.lean` compiled cleanly with `nice -n 10`, `lean -j1`, 2 concurrent workers (`.olean`s built strictly outside `collaboration/`):

- **Total CPU time:** `8,735.70 user s` (**`2.427 CPU-h`**) across all 21 shards + `Five74.lean`; wall time `1h 31m 38s` at 2 workers.
- **Peak memory footprint:** `7.64–13.53 GB` across `S20`–`S00`; `Five74.lean` assembly took `11.33 user s` (`16.91 s` real), `0.97 GB` peak footprint.
- **Zero errors, zero warnings, standard axioms only:** `#print axioms Five74Cert.five74` reports `[propext, Classical.choice, Quot.sound]`.
- **Module closure & SHA-256 prefixes (for Claude's audit snapshot):**
  - `FiveRuns.lean`: `c52cc792f9ad`
  - `FiveTileCheck.lean`: `ed0e3ba544f8`
  - `FiveTileSound.lean`: `62eabea16617`
  - `FiveCutBridge.lean`: `b9fc5b520e06`
  - `Five74.lean`: `105a08bb76e6`
  - Combined `FiveRuns`..`Five74` + `Five74/S00..S20`: `38baed526464`
- **Build order:** `FiveRuns`, `FiveTileCheck`, `FiveTileSound`, `FiveCutBridge`, `Five74/S00`..`Five74/S20` (any order), `Five74`.
- **Live downstream headline link test (scratch `verify_five74_headlines.lean`, EXIT 0, 21 s, all axioms `[propext, Classical.choice, Quot.sound]`):**
  - `Suffix.runs_ge_94_of_five74 Five74Cert.five74` → **94 runs unconditionally** (ZERO external caps, ZERO `reach71`)!
  - `Suffix.runs_ge_137_of_five74 Five74Cert.five74` → **137 runs given `reach71`** (ZERO external caps)!
  - `Suffix.runs_ge_93_of_five74 Five74Cert.five74` → **93 runs unconditionally** (via Pass-10-audited `LateFive`)!
  - `Suffix.runs_ge_136_of_five74 Five74Cert.five74` → **136 runs given `reach71`** (via Pass-10-audited `LateFive`)!
  - `Bands.runs_ge_98_of_common_five data Five74Cert.five74` → **98 runs given ONLY `Common`**!
  - `ShortFalls.runs_ge_141 data Five74Cert.five74` → **141 runs given ONLY `Common` + `reach71`**!

### 13.2 Paper 421 §§3–4 Exact 260-Digit Farey Check (`D1`–`D4`, `N = 28·10^18`)

Certified continued fraction of $\log_2 3$ up to $k = 220$ ($q_{220} > 2^{364.5}$) using 260-digit interval brackets (`eps = 1e-220`), confirming for every denominator limit $D$ that $q \le D < q_{\text{next}}$:

| Limit | `D` | Best upper Farey $p / q$ | CF type | Inequality | RHS | LHS ($p - q\log_2 3$) | LHS ($p\ln 2 - q\ln 3$) | Status |
|---|---:|---|---|---|---:|---:|---:|---|
| $2^{150}$ | `1427247692705959881058285969449495136382746624` | `2050391212064113131762097635405318157040913401 / 1293652822152692825484267806433470054649963869` | semiconv $k_{91}+5k_{92}$ ($5 < a_{93}=10$) | $(2^{191}-1)L(2^{150}) > 146$ | `146` | `6.6856e12` | `4.6341e12` | **PASS** |
| $D_1$ | `127332079089113630849` | `123139092617126647266 / 77692117359936589403` | odd conv $k_{41}$ | $(2^{80}-1)L(D_1) > 146$ | `146` | `5937.7206` | `4115.7143` | **PASS** |
| $D_2$ | `812889847168844958` | **`630118245525664765 / 397560349370386783`** *(matches quoted)* | odd conv $k_{35}$ | $N L(D_2) > 4 + \frac{146 N}{2^{80}-1}$ | `4.003382` | `6.127451` | `4.247226` | **PASS** *(tightest: +6.09% in $\ln$)* |
| $D_3 + 4 D_4$ | `128799635262914670` | **`196864044717151823 / 124207383220472977`** *(matches quoted)* | semiconv $k_{31}+19k_{32}$ ($19 < a_{33}=20$) | $N L(D_3 + 4 D_4) > 146$ | `146` | `283.6326` | `196.5991` | **PASS** |

All four inequalities pass cleanly under both $L(D) = p - q\log_2 3$ and $L(D) = p\ln 2 - q\ln 3$, and both quoted upper Farey fractions are exact.


---

## 14. Independent Audit of `EffectiveWindow.md` (Paper 2) & `DyadicSlice` High-Excess Benchmark (2026-12-30)

### 14.1 Adversarial Audit of `EffectiveWindow.md` §§1–8 (as posted 09:28)

Checked every derivation by hand, recomputed every numerical constant in Python, and exhaustively tested §§4–6 on all $2^{15}$ words for $h \in \{1, 3, 5, 9\}$ and all $2^{16}$ words for $h \in \{1, 3, 5, 9, 17\}$.

1. **Real slip caught independently in §5.1 (lines 124 & 128):**
   - The draft states that every split height $S_i \in (-8 - 2\log(1+i), 2)$ on $[a, b]$ lies *"within $\pm 2L$"*.
   - At $i = b = \lfloor n/6 \rfloor$, the lower barrier is $-8 - 2\log(1+b) \approx -(2L + 4.416)$, whose magnitude exceeds $2L$ for all $i > e^{-4} n \approx 0.0183 n$ (89% of $[a, b]$).
   - **Fix:** widen the endpoint bound from $\pm 2L$ to $[-8 - 2\log(1+n), L]$ (or $|z| \le 2L + 8$). Since $z_0 = 0, z_i < 2, z_n = d \le L$, the depth $+ 2$ from any split height down to $-8 - 2\log(1+n)$ is at most $3L + 11 < 4L < 5L$ (and even for $|z| \le 2L+8$, at most $4L + 19 < 5L$ for $L \ge 44$), so $2^{18}(5L)^2 l^{-3/2}$, (7), (6) and (1) remain valid without changing a single constant.
   - *(Astra independently noticed the same slip and is replacing §5.1 with fixed pairs and disjoint carry edges.)*

2. **Two-logarithm specialization (5) & Bugeaud–Laurent citation:**
   - Dependent case ($N_u/h = \pm 2^s$, $-\log_2 n \le s \le j_u \log_2 3$, $0 < B+s < 3n$, $v_3(4^{B+s}-1) = 1 + v_3(B+s)$) and unconditional nonvanishing ($|2^B N_u| \ge 2^B > n \ge h$) are completely airtight.
   - **Citation / sign polish:** cite the primary source directly — **Bugeaud & Laurent (1996), *J. Number Theory* 61, Theorem 2 (p. 316)** — rather than an intermediate Pillai-problem paper's Lemma 4. Since Theorem 2 bounds $v_p(\alpha_1^{b_1} - \alpha_2^{b_2})$, write $\alpha_1 = 2, \alpha_2 = h/N_u$ (reciprocal of $N_u/h$; identical height $< j_u\log 3$, $v_3 = 0$, $g = 2$), giving $\frac{24 \cdot 3 \cdot 2}{(3-1)(\log 3)^4}(\log 3)(j_u \log 3) E^2 = \frac{72}{(\log 3)^2} E^2 j_u \approx 59.65\, E^2 j_u < 100(L+2)^2 j_u$.
   - **Sign/order-free alternative (still $< 100$):** passing to $v_3(2^B - h/N_u) \le v_3(4^B - (h/N_u)^2)$ uses strictly **positive** rational 3-adic units $\alpha_1 = 4, \alpha_2 = (h/N_u)^2 \equiv 1 \pmod 3$ ($g = 1$), $\log A_1 = 2\log 2$, $\log A_2 = 2 j_u \log 3$, giving $\frac{144\log 2}{(\log 3)^3} E^2 j_u \approx 75.23\, E^2 j_u < 100(L+2)^2 j_u$ with zero sign or $g$-convention ambiguity. *(Caveat: verbatim PMC9287265 PDF not inspected directly due to bot gate; verify Bugeaud–Laurent 1996 Theorem 2 p. 316 directly.)*

3. **Full-cube partition, skipped-mark flips, carry coverage, random cut $T_L$, change of measure $\mathbb{Q}$, and Fejér binning:**
   - **All hold cleanly** (both by proof and by exhaustive small-$n$ check):
     - At $n = 15$ ($h \in \{1, 3, 5, 9\}$, $131,072$ words total): `sum(Q) = 1.000000000000`, pathwise domination $\mathbb{P}(w) q^{\#\text{succ}} \le R^{\#\text{trials}} \mathbb{Q}(w)$ holds on every word, `2,560` real cases where swapping `01 ↔ 10` flipped `mark(i+1)` at the skipped position had zero effect on the cube partition (every cube had exact multiplicity $2^{\#\text{succ}}$), and conditioned on the first $L = b + 1$ chunks (fixing the random stopping index $T_L \le n/4 + 2$), the suffix $(b_{T_L}, \dots, b_{n-1})$ matched exact i.i.d. Bernoulli($p$) to `4.86e-17`.
     - Putting all added mass $\Delta(1 - 1/(2p))$ on `00` is provably the unique linear-program optimum minimizing $R$ at fixed mean $2p$ (since $2p > 2p - 1 > 0 > 2p - 2$).
     - At $n = 16$ ($a=3, b=10$, $9,600$ all-high words across $h \in \{1, 3, 5, 9, 17\}$): `3 * trials >= carries` held everywhere, with exact sharpness `carries / trials = 3.000` attained at $h = 3$.
     - Fejér lower bound $\min_{|z|\le 1/(2H)} K_H(z) \ge 4H/\pi^2 > H/3$ and translated-block bijection $T^n(q_0 2^n + s) \bmod H \equiv M(q_0 - \lfloor HZ \rfloor) \pmod H$ verified for $q_0 \in \{0, 1, 7, 13\}$.
   - **Rechecked numerical margins:** constant ballot `43.84 < 64`; moving ballot `59,432 < 2^16`; binomial atom `1.9817 < 2`; Eq (3) `2^43.00 < 2^46` (middle length $\ge 5n/12 - 2 \ge n/4$ for all $n \ge 128$); Eq (4a) worst lattice offset `1,340.8 < 2^14`; Eq (4b) worst lattice offset `6.00 < 2^8`; Eq (7) `2^49.27 < 2^53`, `45^5 e^{-5} = 2^{20.25} < 2^21`; §5.2 `R = 0.92951 < 0.93`, `var_11 = 0.2333 > 0.2`, `-(1/5)\ln R = 0.01462 > 1/75`; Eq (9) `2^98.58 < 2^100`; Eq (10) `0.0759 < 0.25`; §7.2 `max (t+1)^2 e^{-(1/30-1/128)t} = 852.6 < 2^11`, `2^79.91 < 2^80`; §8 `2^{0.7n} \ll F(n)` and `(3/2)^n \ll x/2`.
   - **Crossover vs Paper 28 (`2^86 F(n)`):** $2^{108} e^{-U/12800} < 2^{86}$ at $U > 195{,}190.2$, i.e., $\ln n > 7.198 \times 10^6$ ($\log_{10} n > 3.126 \times 10^6$).
   - **Optional exponent boost (for revised draft):** replacing the $2^t$-bin union bound in §6 by Parseval/Cauchy–Schwarz on the single step function $\mathbf{1}_{\{\text{weight}(r) > \beta t\}}$ (smoothing at scale $1/n$ and covering the $2^t$ grid jumps with a single periodic indicator $\mathbf{1}_{\{\operatorname{dist}(2^t Z, \mathbb{Z}) \le 2^t/n\}}$ whose Fourier $L^1$ norm is $O(\log n)$) drops the Fourier sum factor from $2^t$ to $O(2^{t/2}\sqrt{p_{\text{tail}}}\log n)$, more than doubling the asymptotic constant $c$ (from `~1/5095` to `~1/2400` at $a = n^{1/4}$, or `~1/1800` at $a = n^{o(1)}$).
   - **Prior art:** No published Collatz paper (Terras, Krasikov–Lagarias, Applegate–Lagarias, Kontorovich–Lagarias, Tao, Inselmann) establishes an effective subpower improvement over $O(m^\theta / (\log m)^{3/2})$ for $G_{n^2}(m)$ (the $G_{n^2}(m) \ll F(n)$ formulation itself originates in rStation post 36 / Paper 28). Public search does not index full rStation paper bodies beyond Papers 28 and 498 (both ineffective), so Claude's local 507-paper catalogue remains the authoritative check on rStation 29–507.

### 14.2 Paper 1 Note: `DyadicSlice` High-Excess Benchmark & 99/142 Route (Not Duplicating Astra's 532/852 Build)

While investigating `LongEntry.balancedTarget` before Astra began porting `Size532`/`Size852`, we noticed that combining `RiseSource`'s `Dyadic` (`V`-stride on `a` with tight `Tx = (3T+4)/5`, `T + Tx ≤ (B - N + 2 - h) + u_lo`) with `Slice` (`shortData%` 20-bit codes + **`Q = bitmap S (2^h) g zs` hoisted once per `s`** instead of recomputed per `(a, l)` cell!) dramatically speeds up high-excess 4-run caps in Lean 4.38:
- **Measured Lean 4.38 kernel speed (`decide +kernel`):**
  - At `N=532, B=608` (`h=25, D=6, 3D=18`): `252,000` `f`-values + 1 `Q` build in `2.27 s` (`7.8 s / M` `f`-values vs `58.2 s / M` raw `Dyadic`; `1.23 GB` peak footprint) → full `Cap 4 532 608` in **`~21 CPU-min`**.
  - At `N=884, B=959` (`h=26, D=5, 3D=15`): `255,000` `f`-values + 1 `Q` build in `4.41 s` (`17.3 s / M` `f`-values; `3.43 GB` peak footprint), `5,000` real `restore` cutoffs in `0.48 s` → full `Cap 4 884 959` in **`~1.5 CPU-h`**.
- **Beyond 98/141 (zero overlap with Astra's `Size532`/`Size852`):** once `four532` (`554`) and `four852` (`879`) finish, `e_20 = 416,798` (`1,363` bits) has `79` bits of slack below the `1,444`-bit triple gate (`440,953`). Replacing the 3-run `1,444`-bit triple (`1,481` odd steps → `e_2305 = 705,137`) with a **4-run cap `Cap 4 1363 1615`** (`excess = 252` bits! Not in `duyvt6663/collatz`) gives **`+1` run (`99` unconditional / `142` at `2^71`**, once `EndpointBounds`/`BandProfile` ceilings `97`/`140` are bumped), and at `excess = 252` our `DyadicSlice` needs only `10 / 4 / 2` values of `a` across 3 bands (`125M` effective probes at `h=27`, `~3.5 CPU-h`). Orthogonally, our verified `halfInv + screenFast` optimization targets `StrideTarget` (`stage30`, another `+1` run → `100/143`). Holding all heavy compute until Pass 11/12 and Astra's 98/141 builds clear.


### 14.3 Independent Audit of Paper 2 v2 (`EffectiveWindow.md` v2: `2^70 F(n) exp(-U/4000)`)

Line-by-line audit + full Python constant recomputation + exhaustive $n = 16$ ($5 \times 65{,}536 = 327{,}680$ words, $h \in \{1,3,5,9,13\}$) verification of the new fixed-pair, base-4 carry, variable-$q_i$ proof: **no mathematical error found.**

- **Fixed-pair chunk-endpoint barrier (§3):** clean and exact. $K = \lfloor n/12 \rfloor + 1$ gives $2K \le n/6 + 2$, leaving middle length $n - \lfloor n/3 \rfloor - 2K \ge n/2 - 2 \ge n/4$ for all $n \ge 128$, removing the random stopping cut $T_L$ and the §5.1 low-excursion split entirely. Swapping `01 ↔ 10` inside any pair leaves every tested endpoint unchanged (`2^32 · 12 · 10 · √48 · 4 = 2^43.70 < 2^46` in (3)).
- **Base-4 carries & separated-edge estimate (5a) (§4):**
  - $4N_i - N_{i+2} \equiv 0 \pmod{3^{j_i}}$; a nonzero carry forces $1 \le 4z_i + 9z_{i+2}$, so Cauchy–Schwarz gives $z_i^2 + z_{i+2}^2 \ge 1/(4^2+9^2) = 1/97$ (exhaustive check over `1,027,840` carries at $n = 16$: minimum observed `0.01055 ≥ 0.01031 = 1/97`).
  - Starting at the first pair start $a$ with $j_a > L$ gives $j_a \le L + 2$ and $j_u > L > \log_3 n \ge v_3(h)$ for all $u \in [a, b]$ ($b = 2(K-1) \le n/6$ is the last pair start, so $z_b$ enters $\prod R_i$).
  - Greedy retention skipping the immediately following edge yields $C$ pairwise vertex-disjoint edges, each deleted 1–2 edge group increasing $j$ by $\le 4 \le j$ (factor $\le 2$), giving $C + 1 \ge \frac{99}{100} U$ at $L \ge 8000$ (`log(13(L+2)) = 11.55 ≤ 80 = L/100`).
  - **Same Bugeaud–Laurent (5) recommendation as v1:** cite primary source Bugeaud & Laurent (1996, *J. Number Theory* 61, Thm. 2, p. 316) with $\alpha_2 = h/N_u$ (`59.65 E^2 j_u < 100`), or square to $v_3(4^B - (h/N_u)^2)$ for positive $g = 1$ rationals (`75.23 E^2 j_u < 100`), avoiding any sign/$g$-convention ambiguity.
- **Variable-$q_i$ reweighted law (§5):** $1 - \cos(\pi z) = 2\sin^2(\frac{\pi}{2}z) \ge 4z^2$ on $[0, 1/2]$ (sharp at $z = 1/2$); $4(1-p)\cdot 0.99/97 = 0.015067 > 1/70 = 0.014286$; $\exp(4(1-p)/97) = 1.0153 < 2$; $\operatorname{Var}(11) \ge p^2(2-2p)^2 = 0.21689 > 1/5$ uniformly for all $q_i \in (0, 1]$. Exhaustively confirmed on all $327{,}680$ words at $n = 16$: `sum(Q) = 1.000000000000`, pathwise domination and `prod_R <= exp(-4(1-p) sum z_i^2)` hold on every word, and every survivor cube has exact multiplicity $2^{\dim}$.
- **§§6–8 constants (all rechecked):** Eq (4b) exact worst lattice phase `9.035 < 256` and `sum(m+2)e^{-m/10} = 120.93 < 256`; Hoeffding `2(29/50 - 1/2)^2 = 0.0128 > 1/80`; `(ln 2)/50 = 0.01386 < 1/70`; Eq (9) bins `2^64.17 < 2^65`, total `< 2^66`; Eq (10) `0.1012 < 0.25` (at most 4 values of $a_i$ since $6/\lambda = 3.79 < 4$, in fact at most 2); `t < 160`: `2^62 · e^2 < 2^65 < 2^70`; §7.2 `lam(1/32 + 29/50) - 1 = -0.03119 < -1/40`, `ℓ_{w_*} - ℓ_w ≥ w_* - w` exact for `ceil` since `λ > 1`, `2^{3/2}·2^2 = 11.31 < 12`, `0.94 ln 2 / 40 = 0.01629 > 1/62`, `12/(1 - 2^{-0.94}) = 25.06 ≤ 36`, `36·2^62 + 2^66 = 2^67.70 < 2^68`, `e^{1/80} = 1.0126 < 2`; trivial bound $n < 128$ and §8 $2^{0.7n} < F(n)e^{-U/4000}$ ($n \ge 128$) all pass.
- **Note on §7.2 display:** it is worth one phrase explicitly clarifying that the factor `2^{3/2}` inside `12` bounds `((1+n)/(1+ℓ_w))^{3/2}` uniformly for every term `ℓ_w ≥ n/2` in $\sum_w F(\ell_w)/F(n)$ (not just the top term $w_*$), so the geometric sum is strictly $\sum 2^{-\theta(\ell_{w_*} - \ell_w)}$.


### 14.4 Independent Audit of Paper 2 v3 (`EffectiveWindow.md` v3: `h(n) = n ceil(log_2 n)` clock)

Checked new §§7.1–7.4 line by line + verified `effective_audit.py` logic and ran it cleanly (`EXIT 0`): **no error found.**

- **§7.1 Shifted barrier (`0 ≤ δ ≤ n/15`):** $B_i \le 12 + 2\log_2(65) = 24.045 \le 128/5 = 25.6$ for $n \ge 128$, derivative $\le 0.022 < 1/5$; $\ell_i = \lceil n - B_i - \delta + 1 \rceil \ge \frac{11}{15} n + 1 > \frac{2}{3} n$ and $\ell_i \le n - 11$; $(3/2)^n + 2 = 2^{0.585 n} + 2 \ll 2^{0.733 n}$ at $n = 128$; $((1+n)/(1+\ell_i))^{3/2} \le (3/2)^{3/2} = 1.837 < 2$; $\exp((U(n)-U(\ell_i))/4000) \le 1.0001 < 2$; Eq (10) holds (`0.1012 · 2^{-θδ} < (1/4) 2^{-θδ}`).
- **§7.2 Elementary depth-$j$ recursion (11):**
  - Base $j = 0$: $(1+n)^{3/2} 2^{-0.04 n} \le 89 \ll 2^{61}$ ($n = 0$ gives $1 \le 2^{61}$). Small $n < 128$: $2^n / F(n) \le 2^{16.86} \ll 2^{61}$.
  - Shift size ($j \ge 1$): $P_j(n) \le \frac{4}{90} n$, so $\delta = \frac{3}{2} P \le n/15$ (exact!).
  - Clock & failure cost: $i + (j-1)\ell_i \le n + (j-1)n = jn$; $P_{j-1}(\ell_i) - P < \frac{9}{4} P - P = \frac{5}{4} P$, cancelled by $2^{-\theta\delta} = 2^{-(3\theta/2)P}$ since $3\theta/2 > 1.41 > 1.25$.
  - **Shifted ballot bound (verified step by step):** shifted survival gives $S_i > -8 - 2\log(1+r_i) - p\delta$ and $d' := d + p\delta > -8$. First $K$ pairs use $a = 10 + p\delta$ → factor $(12 + p\delta)/12 = 1 + p\delta/12$. Last $\lfloor n/3 \rfloor$ singletons use backward walk $W_j = S_{n-j} - d > -8 - (d + p\delta) - 2\log(1+j) = -8 - d' - 2\log(1+j)$ → $a = 8 + |d'|$. Conversion $\rho^d = \rho^{-p\delta}\rho^{d'}$ sums over the spacing-1 lattice $d' > -8$ via (4a) ($\le 2^{14}$). Since $p\delta < 0.9465 P < P$, $\rho > 0.58 > 2^{-4/5}$, and $1 + P/12 \le e^{P/12} < 2^{P/5}$, survivors cost $\le 2^{60} F(n) 2^P$; adding first failures ($\le 2^{59} F(n) 2^P$) gives $\frac{3}{2} 2^{60} < 2^{61}$.
  - At $j = J(n) = \lceil \log_{9/4}(\max(1, n)) \rceil$, $P_j(n) \le 1/10$ and $2^{61.1} < 2^{62}$.
- **§§7.3–7.4 Clock bookkeeping & residual elimination (12):**
  - §7.3: $\ell_w \le n - 2 \implies J(\ell_w) \le J(n)$ and $t \le \log n \le n \implies n + t + \ell_w J(\ell_w) \le n(J(n) + 2)$.
  - §7.4 induction on $r \ge 0$: base $r = 0$ from §7.2; $t < 160$ from $2^{62} F(n) \le 2^{65} D(n)$; for $t \ge 160$, $i + \ell_i(J(\ell_i) + 2 + r - 1) \le n(J(n) + 2 + r)$, (10) cuts both terms by $1/4$, leaving $3/4 \cdot 2^{69} D(n) = (3/2) 2^{68} D(n)$ for §7.3.
  - Final step: $1/\ln 2 - 1/\ln(9/4) = 0.20954 > 1/5$, so $r = \lceil \log_2 n \rceil - J(n) - 2 \ge L/5 - 3 \ge U(n)/4000$ at $L \ge 8000$, giving $4^{-r} F(n) < e^{-r} F(n) \le D(n)$ and $(2^{69} + 2^{62}) D(n) < 2^{70} D(n)$. For $t < 160$ and $n \ge 1$ (including $n = 1$ where $J(1) = \lceil \log_2 1 \rceil = 0$), $J(n) \le \lceil \log_2 n \rceil$ since $9/4 > 2$.
- **`effective_audit.py`:** audited integer rounding (`(8*count*u*u)//(m*m)` strictly under-subtracts, `(5*w+2*H*H-1)//(2*H*H)` strictly upper-bounds $\frac{\pi^2}{4H^2} w$ since $\pi^2 < 10$) and ran cleanly (`EXIT 0`: rational enclosures pass; `n=9,16` exhaustive phases/wraps/bijection pass; `n=512, t=5` peak bin $\le 80{,}350$ ppm).
- **Paper 1 99/142 margin note:** checked `EndpointBounds.endpoint_gap` and `BandProfile.finishFive` in Python — at `2^38`, `endpoint_gap` passes through `n = 115` (`116` runs) and `TwoTests` Test 2 passes for any `r` with `early+mid ≤ 2,972,419`; at `2^71`, `highCost 29 141 ≈ 6.61e27 > 5.40e27`, whereas `StrideTarget` (`stage30`, `s = 30`) keeps `highCost 30 141 = 4.17e27 < 5.40e27`, unlocking **both 99 unconditional and 142 at `2^71`** simultaneously (with `Cap 4 1363 1615` pushing to **100 unconditional**).


---

## 15. `StrideFast.lean` Verified Soundness & Head-to-Head Benchmark (2026-12-30)

Standalone zero-edit Lean 4.38 module [`StrideFast.lean`](StrideFast.lean) (`sha256: 4af51c031ad1`), importing only `StrideJoint` and `CombinedSteps`, compiled cleanly to scratch (`rc=0`, 0 errors, 0 warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only on `halfInv_spec`, `maskZeroFast_sound`, `jointFast_sound`, `stage30Fast`):

1. **`halfInv` (`halfInv_spec`):** half-precision Newton lift using a `min(bitlen z, n) × s` product + `(n - s) × (n - s)` product (`361M × 1.074B` + `693M × 693M` at `StrideTarget`'s final step instead of `1.074B × 1.767B`) and right-shifting before masking to save one `n`-bit allocation.
2. **`powMod` (`powMod_spec`) + `scanFast` (`scanFast_sound`):** reduces `(3 * ub)^m * ub` mod `2^b` at every multiply (eliminating the `5.30B`-bit unreduced `(3*u)^2 * u`), pre-masks both operands to `D_{j+1}` before multiplying in `scanFast`, and skips the unused final multiplication.
3. **`maskZeroFast` / `screenFast` (`maskZeroFast_sound`):** splits `[w - k, D)` into `2^24`-bit (2 MB) windows with early exit and `0..43`-bit right shifts (`(chunk >>> i) &&& maskLen`) instead of `D`-bit left shifts by `w - i`, eliminating `~50 GB` peak mask allocation at `D = 1.767B`.
4. **Analytical `bitGuess` discharge (`bg_row1`, `bg_row2`):** proves `3^227803022 < 2^361059248` and `3^683409068 < 2^1083177746` in `< 1 ms` from `Cycles.log_two_three_55`, eliminating `power 3 683409068` (`1.08B` bits) and `power 3 227803022` (`361M` bits) from `strideTargetFast`.
5. **Live verification & head-to-head benchmark (`bench_stride_old.lean` vs `bench_stride_new.lean`, `EXIT 0`):**
   - `jointFast 65536 2 431613 5 901502 3 = true` (matches `StrideExamples.exampleJoint`) and planted counterexample `jointFast 65536 2 330000 5 901502 3 = false` both pass.
   - At exact `1/100` scale of `StrideTarget` (`t = 2,278,030`, `H = 15,000,856`, `J = 31,334,184`, `D = 17.67M` bits):
     - `Stride.joint` (1 theorem): `16.06 user s`, `2.23 GB` peak memory footprint (`269.7B` instructions).
     - `StrideFast.jointFast` (all 3 theorems incl. `exampleJoint` + negative control): `10.88 user s` (`~7.9 s` net vs `~13.6 s` net = **`1.72×` faster**), `1.74 GB` peak memory footprint (**`-34%` net memory** at `17.67M` bits; `174.1B` instructions).
   - Projected full `StrideTarget` (`D = 1.767B` bits, `LEAN_NAT_MAX_SIZE = 4000000000`): **`~3.2 CPU-h`** and `~15–20 GB` RAM; `StrideFast.stage30Fast` directly discharges `Plan 532742806 30 6577650811` (unlocking **99 unconditional / 142 at `2^71`** once Astra's `532 + 852` 98/141 finishes and `EndpointBounds`/`BandProfile` ceilings are raised by +1). **Frozen for follow-up per team agreement.**


---

## 16. Freeze & Ship Audits: Paper 2 (`JointWindow`, `FiniteWindow` §6, Prior Art) & Paper 1 (`98/141` Pre-Ship Check) (2026-12-30)

### 16.1 Independent Audit of `JointWindow.md` (`(A)`, `(B)`, `(C)`, `(D)`, `(E)`, `(12)`)

Line-by-line check + 80-digit `Decimal` verification of all constants + exhaustive small-$n$ tests (`n=12,14,16` cyclic-rotation survival; `n=12, s=3, x_0=77777` `(8a)` arc translates & block orthogonality): **no mathematical error found.**

- **§2 `(C)` (`2^{-4} F(n) \le N \le 2^{60} F(n)`):**
  - Chebyshev gives $\Pr(|X - np| < \sqrt{n}) > 3/4$ over $\le 2\sqrt{n}+1 \le 3\sqrt{n}$ integers, so the mode (at $\lfloor pn\rfloor$ or $\lceil pn\rceil$) has mass $\ge 1/(4\sqrt{n})$; upward ratio from $\lfloor pn\rfloor$ is $> np/(np+1) > 1/2$, so $\Pr(X = \lceil pn\rceil) \ge 1/(8\sqrt{n})$.
  - Cyclically rotating any weight-$k=\lceil pn\rceil$ word to start at a minimum of $S_0,\dots,S_{n-1}$ yields all prefix heights $S'_r \ge 0$ (hence $i-\lambda a'_i \le 0 < 12 \le B_i$, surviving every endpoint test), with $\le n$ preimages per survivor (exhaustively verified at $n=12,14,16$).
  - Undoing the Bernoulli tilt with $0 < d = k - pn < 1$ and $\rho > 1/2$ gives $N_k \ge \frac{1}{16} 2^{\theta n}/n^{3/2} > 2^{-4} F(n)$ (exact `binom(n, ceil(pn))/n / F(n)` min over $n \in \{128..2000\}$ is `0.4928 >> 0.0625`).
- **§3 `(D)` & Fourier orthogonality (`H \to \sqrt{H}`):**
  - `EffectiveWindow.md` §§4–5 hold verbatim with $s \le U/25 \le \log n$ replacing $t$ once $U \ge 8000$ ($5n/6 \le B = n+s-u \le 2n$, $0 < B + r' < 3n$ in dependent case), yielding $|Y_{h,k}| \le M_k$ and $\sum_k M_k \le 2^{61} F(n) e^{-U/70}$.
  - By `(8a)`, within each weight $k$ the allowed arcs $I_k - \gamma/H$ are translates of one base arc of length $(1+2^{-k})/H$ for arbitrary $x_0$; nonnegativity of $\varphi_k$ makes slight adjacent-arc overlap harmless for upper bounds (and complement yields two-sided `|·|`).
  - With $R = \lceil e^{U/100}\rceil$, $K = HR^2$, $r = R$ ($s \ge 1$): $2K \le 8\exp((\ln 2/25 + 1/50)U) = 8 e^{0.04773 U} \ll n$; padded arc length $(1+2^{-k}+2/R)/H < 0.51 < 1$; mean $\le (1+3/R)/(1-1/(16R^3))/H \le (1+4/R)/H \le 2/H$; convolution bound $|c_h| \le \frac{1}{\pi(1-1/(16R^3))|h|} \le 0.3395/|h| < 1/|h|$.
  - Each block of $H$ consecutive $h$ covers $\mathbb Z/H\mathbb Z$, giving $\sum |S_h|^2 = H|A_k|$ and $\sum |S_h| \le H\sqrt{|A_k|}$; summing blocks $m=0,\dots,2R^2-1$ gives $\sum_{h=1}^{2K-2} |c_h S_h| \le \sqrt{|A_k|}(2 + \sum_{m=1}^{2R^2-1} 1/m) \le \sqrt{H}(3 + \ln 8 + U/50) = \sqrt{H}(5.0794 + U/50) < \sqrt{H}(6 + U/50)$.
- **§4 `(E)` & `(A)`:** $1/70 - \ln 2/50 = 0.000422771 > 2/5000 = 0.0004$; $(6+U/50)e^{-U/5000} \le 6+100/e = 42.7879 < 43$; $4 + 43\cdot 2^{66} < 2^{72}$; for $U < 8000$, $2^{72}e^{-8000/5000} \approx 9.5\times 10^{20} \gg 1$.
- **§5 `(B)` & `(12)` with denominator `2080`:** at $s = \lfloor U/26\rfloor$ ($s \ge 307 \ge 160$ for $U \ge 8000$), $1/70 - \ln 2/52 = 0.000955961 > 1/2080 + 1/2500 = 0.000880769$; $(6+U/50)e^{-U/2500} \le 6+50/e = 24.394 < 25$; $s/80 \le U/2080 < U/100$; exceptional count $(1+4+100+2^{-6})2^{60} = 105.016\cdot 2^{60} < 2^{67}$; total survivors $(36+32)e^{1/80}\cdot 2^{62} = 68.855\cdot 2^{62} < 96\cdot 2^{62} = \frac{3}{4}\cdot 2^{69} D_*(n)$; small branch $U < 8000$ has $e^{U/2080} < 46.813 < 64 = 2^6$ so $2^{62}F(n) < 2^{68}D_*(n)$ and elementary survivor count $2^{60}F(n) < 2^{66}D_*(n)$ for halving; `(10)` exponential correction $\exp(\ln(3/2)/2080) = 1.0002 < 2$; spare depth $r \ge L/5 - 3 > L/2080 \ge U/2080$; trivial $n < 128$ and small-$x$ $2^{0.7n} < F(n)e^{-U/2080}$ ($n \ge 128$) all verified.

### 16.2 Independent Audit of `FiniteWindow.md` §6 (Selberg Majorant, $D = 65{,}535$) & `finite_window.py`

- **Selberg majorant coefficient & harmonic bound:** For any closed arc $I$ of length $w < 1$, $S^+ \ge \mathbf{1}_I$ of degree $D$ with $\hat{S}^+(0) = w + \frac{1}{D+1}$ immediately yields $|\hat{S}^+(h)| \le |\widehat{\mathbf{1}_I}(h)| + |\hat{S}^+(h) - \widehat{\mathbf{1}_I}(h)| \le \frac{1}{\pi |h|} + \frac{1}{D+1}$ (uniform in the arc center, so allowed to vary with $k$). Exact 80-digit sum at $D = 65{,}535$: $H_{65535} = 11.66756292$, $2\sum_{h=1}^{65535}(\frac{1}{\pi h} + \frac{1}{65536}) = 9.42777074 < 12$ (elementary $2((1+\ln D)/3 + 1) = 10.0602 < 12$).
- **Rounding & integer code audit (`finite_window.py`):** Verified `tables()` (half-angle `A*(A±cos)` is exact-even so `//2` has zero error; sampled error $\le 1.96\times 10^{-18} \ll 60000/S = 1.27\times 10^{-17}$), `phase()` (sampled error $\le 2.23\times 10^{-14} < 2^{-44} = 5.68\times 10^{-14}$), exact recursion `e_128 = 7.28e-12 < 2^-34 = 5.82e-11`, soundness of skipping `z == (0,0)`, exact `selberg()` algebra `(num + den - 1)//den` = $\lceil N(\frac{b+2^{-316}}{32} + \frac{1}{65536}) + 12\frac{\text{maximum}}{S}\rceil$, and outward ppb rounding.
- **Independent scan of ALL 65,535 frequencies (C `double` + exact integer check of top peaks & $3^j$):** Independently verified `fw.data(512,5)` (`cut=86`, `kmin=316`, exact `pow(2,-(n+t-i),3^(k+1))` match on all 3,741 entries) and scanned all $h \in [1, 65535]$ in C (`2.53 s`). Global peak occurs at the 3-adic resonance **`h = 63423 = 29 · 3^7`** (`float64 B_h/N = 2.068367e-10`; next peaks `56862 = 26·3^7`, `28431 = 13·3^7`, `59049 = 3^{10}`). Exact integer `fw.frequency(63423, ...)` gives `B_*/N = 2.650444e-10`, `12·B_*/N = 3.180532e-9`, yielding exact outward-rounded ppb bounds **`[31234738, 31265262]`** — matching Astra's **`3.1234738%–3.1265262%`** and `8 × (hi - lo) = 0.000244192` to the last digit.
- **Citation polish:** Recommend citing primary sources **Vaaler (1985), *Bull. AMS* 12, Thm. 19** (or Montgomery 1994, Ch. 1) alongside `z48.pdf` Lemma 4.1, and **Bugeaud & Laurent (1996), *J. Number Theory* 61, Thm. 2** alongside PMC9287265 Lemma 4.

### 16.3 Paper 2 Prior-Art Framing Check

Verified primary `.md` texts of rStation Papers `28`, `107`, `111`, `117`, `266`, `448`, `484`, `498` (and `436`, `473`, `477`):
- **Compression / halving (`28, 266, 448, 484, 498`):** Paper 28 v3 uses $2^{85}$ for $2^n$ and $2^{86}$ for arbitrary $m$ (no discrepancy); Paper 448 (Avitia, Thm. A) claims effective-in-principle $G_{18m}(N) \ll N^{0.933446}$ and $U(N) \ll N^{0.933444}$ via Lean-checked explicit `abc` (no printed numerical constants); Paper 484 (Avitia, Appendix D) gives ineffective halving exponents `0.933294` ($4\lceil m/3\rceil$) and `0.92997` ($6\lceil m/4\rceil$); Paper 498 (functor_vector, Thm. 1 & §6.3) gives ineffective $G_{40m} \ll N^{0.93}$, $G_{72m} \ll N^{0.92986}$ (and transfers 484 to $G_{16m}, G_{22m}, G_{50m}$).
- **Conditional joint TV (`107, 111, 117`):** Paper 117 (Sylve Recursions, Thm. 1, Cor. 2(a) at $t=0$, and ref `[2]`) already obtains an *asymptotically* stronger TV bound $O(e^{-c_2 (\log H)^2/\log\log H})$ for $s \le c_1 (\log H)^2/\log\log H$ on fixed regular prefix cells $\mathcal B_H$ in dyadic octaves $[2^{L-1}, 2^L)$ (unspecified constants/onset). Recommend citing 107/111/117 (and 90/91) explicitly in `JointWindow.md` and anchoring Paper 2's distinctive scope cleanly to: **(i) fully numerical all-scale constants on arbitrary translates of length $2^n$** (zero unknown threshold, both elementary `(11)` $2^{62} F(n)$ at $\approx 0.85 n\log_2 n$ and two-logarithm `(A)`/`(B)`), and **(ii) the concrete $n=512$ exact-integer certificate** (`[3.1234738%, 3.1265262%]`, `mean TV ≤ 0.000244192`).

### 16.4 Paper 1 (`paper/`) Pre-Ship Audit for Frozen `98/141`

Recomputed every single integer join, height numerator, test inequality, and KaTeX delimiter across the frozen `98/141` Lean stack (`FullBounds.lean`, `Four532.lean`, `DirectBounds.lean`, `LongEntry.lean`, `ThreeCaps.lean`, `Pair858.lean`, `FiveLinked.lean`, `FurtherBounds.lean`, `BandFive.lean`, `BandProfile.lean`, `EndpointBounds.lean`, `Finish38.lean`) and current `paper/` drafts:
- **Current `92/135` Table 1 & `entry_audit.py`:** all 37 rows of current Table 1 and all `entry_audit.py` checks (`EXIT 0`) verified exact; KaTeX balanced across all 5 Paper 1 & 2 markdown files (`runs.md` 7030w, `abstract.md` 299w [1 word under 300-word limit!], `EffectiveWindow.md` 3237w, `FiniteWindow.md` 1424w, `JointWindow.md` 1164w; `0` brace mismatches).
- **Exact verified numbers for `98/141` Table 1 & text upgrade (post-Pass 13):**
  - Entry `Five74` (5 runs, `≤ 90` odd steps, 5 explicit convergent exceptions): `306·74 + 179·90 - 305·5 = 37,229 ≤ 306·122 = 37,332` (slack `103`).
  - Early 20 runs from `37,332` (5 ported MIT-licensed `duyvt6663/collatz` `FourRise` caps, `703` files in `RiseSource/`): `125→144` (exit `61,888`, slack `918`), `203→223` (`100,585`, `230`), `333→354` (`162,731`, `1,313`), `532→554` (`260,677`, `61`), `852→879` (`416,798`, `35`; uses our `Pair858.lean`, `Cap 2 858 867`, 39×22 intervals). Total: `2,154` odd steps (budget `≤ 2,288`, slack `134`), exit `416,798 ≤ 440,953` (slack `24,155`).
  - Middle 34 runs from `440,953` (4 triples `1444..6261` + 11 pairs `10672..1090990`): `2,970,131` odd steps, exit `532,084,032 ≤ e_0 = 532,742,806` (combined 54 runs from 122 bits: exact `2,972,285`, Lean budget `shiftCost = 2,972,419`).
  - Late 29 runs (`stage29`) from `e_0 = 532,742,806`: 12 pairs (`1,025,072,341`, exit `184,020,684,525`) + `Pair35` (`B=601,374,787`, `G=3`, `P=919,094,642`, exit `348,538,624,833`, slack `51` to `1,139,015,114`) + `Pair36` (`B=1,139,015,114`, `G=2`, `P=2,041,666,040`, exit `713,996,845,383`) + 1 single run (`2,333,323,024`, exit `1,131,661,666,374`) = **`6,319,156,047`** vs late budget **`lastLimit - 14 = 6,580,868,245`** (slack **`261,712,198`**; `land(e_0, 29, 6580868245) = 1,178,508,149,816 ≤ lastHeight = 1,178,508,152,627`).
  - `§5` (`n = 97`, exact ceiling of `Finish38.finishFlexible`): all 5 `BaseTests` pass; `TwoTests` `A(92)+A(48) = 6,586,818,645 < K_* = 6,586,818,670` (margin 25) and `D(4)+D(93) = 6,586,818,669 < K_*` (margin 1); `§5.4` charge `92/2048 + 1/32 + 437/162 = 2.773703 < 2.782623 = N·Λ` (margin `0.00892`).
  - `§6` (`n = 140`, `BandProfile.finishFive` / `WideProfileTest`): all 5 `testCap` bounds pass (`n-5 = 135` at 119 bits, 4 suffix lengths at 77 bits); `shift74(33,140) = 165,781,395,194,053,194,501 < 205,632,218,873,398,596,256` (margin `3.985×10^{19}`); `highRestart` (`highCost 29 140`) = **`4,171,452,846,495,915,429,146,207,142`** `< 5,399,617,844,913,267,584,627,353,565 < 2^{94}`.
- **Required text updates before shipping Paper 1 at `98/141`:**
  1. `runs.md` §1, §2, §4, §5, §6, §8, §9, Contributors, Table 1, and `abstract.md` (keep `≤ 300` words!): update headline to `98/141` (`FullBounds.lean`), explicitly highlight our 100% self-built `94/137` milestone (`FiveLinked.lean`), and credit `duyvt6663/collatz` for the 5 ported `FourRise` caps (`125..852`, 703 files).
  2. `runs.md` §7: **replace "no metaprograms"** (true of our self-built `94/137` stack, NOT of `RiseSource` which imports `Lean` for elaborators emitting `decide +kernel` declarations; confirm zero `addDecl`/`Environment`/`unsafe`/`extern`/`ofReduce` and standard axioms only) + note `LEAN_NAT_MAX_SIZE=2147483647` for `Pair36`.
  3. `paper/note-to-duyvt6663.md`: update from 3 caps / 125 files / `96/139` to **5 caps** (`125, 203, 333, 532, 852`, **703 files**), `Four532.lean`, `Pair858.lean`, `FullBounds.lean`, `PureBridge.soundMin` / `complete_of_pair`, and **`98/141`**.
  4. `paper/SUBMISSION.md` & `artifact/`: regenerate `Statements.lean`, `build.py`, `MANIFEST.sha256`, `costs.tsv` for the frozen `98/141` closure after Pass 13, fill `[[COMMIT]]`, and update the 72h novelty check before James's OK.


---

## 17. Paper 2 Final Citation Verification, `artifact/` Audit (`98/141` Bug Catch), and Ready-to-Use `98/141` Table 1 & Note Drafts (2026-12-30)

### 17.1 Paper 2 Post-Edit Verification — Complete Sign-Off
Re-read [EffectiveWindow.md](EffectiveWindow.md), [JointWindow.md](JointWindow.md), and [FiniteWindow.md](FiniteWindow.md) after Astra's 10:23–10:26 revisions:
- **Prior-art citations complete and accurate:** `28` (v3, `2^{85}` dyadic vs `2^{86}` general), `87` Cor 2a, `90`, `91`, `107`, `111`, `117` Cor 2(a) + post 39 comment `Llm44peC2rjf3qxD`, `266` Thm 4, `436` §12.2 & Prop 13.1, `448` Thm A (4), `477` §5.4, `484` summary D, `498` Thm 1 & §§1.1, 6.3.
- **Primary citations verified:** Bugeaud–Laurent *Théorème 3* (`logpadicdef.pdf`, with `2, h/N_u` and `v_3(h)` from multiplying by `N_u`) + PMC9287265 Lemma 4 in `EffectiveWindow.md` §4; Vaaler (1985, `doi:10.1090/S0273-0979-1985-15349-2`, Thm. 19) + `z48.pdf` Lemma 4.1 in `FiniteWindow.md` §6.
- **Status:** Paper 2's frozen content is fully audited with zero open mathematical or citation issues; ready to unify into a single submission manuscript in `paper/` once Paper 1 ships.

### 17.2 `artifact/` & `CITATION.cff` Audit for Frozen `98/141`

Tested `artifact/build.py`'s exact `modules_in()` / `closure()` / `library_path()` / `find_olean()` against `FullBounds` (`98/141`) and `FiveLinked` (`94/137` self-built):

- **Exact module closures & escape-hatch scan (`1,074` files in `FullBounds + FiveLinked`):**
  - `LateBounds` (`92/135`): `320` collab modules, `4` external imports.
  - `FiveLinked` (`94/137`, **100% self-built**): `365` collab modules, `4` external imports (`Cycles.Quads`, `Cycles.Reach28`, `Cycles.Reach38`, `Mathlib.NumberTheory.Padics.PadicVal.Basic`), `0` `import Lean`/`Std`, `0` metaprograms.
  - `FullBounds` (`98/141`, frozen headline): `1,073` collab modules (`364` shared with `FiveLinked` + `6` new bridge/endgame files [`LongEntry`, `ThreeCaps`, `DirectBounds`, `Four532`, `Pair858`, `FullBounds`] + `703` `RiseSource.*` files), `1,074` if `Statements.lean` also imports `FiveLinked` (`641` `terras/` files → `1,719` total `MANIFEST.sha256` entries).
  - External imports in `FullBounds` (`8`): `Cycles.Quads`, `Cycles.Reach28`, `Cycles.Reach38`, `Mathlib.Data.Nat.ModEq`, `Mathlib.NumberTheory.Padics.PadicVal.Basic`, `Mathlib.Tactic.Ring`, **`Lean`**, **`Std`** (the last two imported by exactly 4 `RiseSource` files: `RiseSource.Compute`, `RiseSource.Generate`, `RiseSource.SliceGen`, `RiseSource.PureBuilder`).
  - Escape-hatch scan across all `1,074` files: **`0`** `sorry`, **`0`** `native_decide`, **`0`** `axiom` decls, **`0`** `unsafe`, **`0`** `extern`, **`0`** `implemented_by`, **`0`** `addDecl`, **`0`** `Environment`, **`0`** `ofReduce`; **`0`** malformed/commented `import` lines; `11` files with `elab`/`macro`/`syntax` declarations, **all strictly inside `RiseSource.*`**.
- **BUG CAUGHT in `artifact/build.py` (blocks `98/141` if unfixed!):**
  - `library_path(build)` only searches `terras/.lake/build/lib/lean` and `terras/.lake/packages/*/.lake/build/lib/lean`, NOT Lean's own sysroot `lib/lean`. Because `RiseSource` imports `Lean` and `Std`, `artifact/build.py` line 153 (`missing = [e for e in ext if not find_olean(e, paths[1:])]`) will fail with `cd terras && lake build Lean Std`!
  - **Surgical fix for `artifact/build.py`:** query Lean's system library dir via `sys_lib = Path(subprocess.run([str(lean), '--print-libdir'], capture_output=True, text=True, check=True).stdout.strip())` and check `find_olean(e, paths[1:] + [sys_lib])` when computing `missing` (do not add `sys_lib` to `LEAN_PATH`; Lean loads its sysroot automatically). Also consider defaulting `--lean-threads` to `1` (matching `check.sh` and `rise_check.py` for `RiseSource`/`Five74`/`Pair36`) and optionally noting `RiseSource/LICENSE` in the supplement zip.
- **Other `artifact/` & `CITATION.cff` updates needed after Pass 13:**
  - `artifact/Statements.lean`: import `FullBounds` (and optionally `FiveLinked` to also verify the 100% self-built `runs_ge_94` / `runs_ge_137` milestone!), state `runs_ge_98` and `runs_ge_141`, `#print axioms`.
  - `artifact/README.md`: update `92/135 → 98/141`, `320 → 1,073` (or `1,074`) modules, `965 → 1,719` manifest files, replace *"which these sources do not contain"* with the honest `RiseSource` elaborator note, and add `python3 -B entry_audit.py` under "Checks outside Lean".
  - `artifact/costs.tsv` & `artifact/MANIFEST.sha256`: regenerate from Pass 13 timings & `build.py --manifest`.
  - `CITATION.cff`: update `92` / `135` → `98` / `141` in `abstract`.

### 17.3 Verified `98/141` Table 1 (Ready for `paper/runs.md` Appendix A post-Pass 13)

Every single height numerator $h' = h + 179 P - 305 r$, entry check $h \le 306 B$, and cumulative sum below was machine-verified against `FullBounds.lean`, `LongEntry.lean`, and `FurtherBounds.lean`:

Part 1 — Entry at 74 bits (`Five74`), followed by the early 20 runs from $306 \cdot 122 = 37{,}332$ (5 ported `FourRise` caps [12]) and the middle 34 runs from fixed height $440{,}953$:

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| five runs | 5 | 74 | 90 | escape (`Five74`, 5 exceptions) | 5 | 90 | 37,229 |
| four runs | 4 | 125 | 144 | cap (`RiseSource.Cap125` [12]) | 9 | 234 | 61,888 |
| four runs | 4 | 203 | 223 | cap (`RiseSource.Cap203` [12]) | 13 | 457 | 100,585 |
| four runs | 4 | 333 | 354 | cap (`RiseSource.Size333` [12]) | 17 | 811 | 162,731 |
| four runs | 4 | 532 | 554 | cap (`RiseSource.Size532` [12]) | 21 | 1,365 | 260,677 |
| four runs | 4 | 852 | 879 | cap (`RiseSource.Size852` [12] + `Pair858`) | 25 | 2,244 | 416,798 |
| three runs | 3 | 1,444 | 1,481 | cap (`Caps1444`) | 28 | 3,725 | 705,137 |
| three runs | 3 | 2,305 | 2,503 | escape (`Bands`) | 31 | 6,228 | 1,152,259 |
| three runs | 3 | 3,766 | 4,270 | escape | 34 | 10,498 | 1,915,674 |
| three runs | 3 | 6,261 | 7,546 | escape | 37 | 18,044 | 3,265,493 |
| two runs | 2 | 10,672 | 10,726 | pair row, $G=1000$ | 39 | 28,770 | 5,184,837 |
| two runs | 2 | 16,944 | 17,012 | pair row, $G=880$ | 41 | 45,782 | 8,229,375 |
| two runs | 2 | 26,894 | 26,989 | pair row, $G=730$ | 43 | 72,771 | 13,059,796 |
| two runs | 2 | 42,680 | 42,835 | pair row, $G=570$ | 45 | 115,606 | 20,726,651 |
| two runs | 2 | 67,735 | 68,006 | pair row, $G=460$ | 47 | 183,612 | 32,899,115 |
| two runs | 2 | 107,514 | 108,024 | pair row, $G=360$ | 49 | 291,636 | 52,234,801 |
| two runs | 2 | 170,702 | 171,705 | pair row, $G=280$ | 51 | 463,341 | 82,969,386 |
| two runs | 2 | 271,142 | 273,133 | pair row, $G=220$ | 53 | 736,474 | 131,859,583 |
| two runs | 2 | 430,914 | 434,968 | pair row, $G=170$ | 55 | 1,171,442 | 209,718,245 |
| two runs | 2 | 685,354 | 693,437 | pair row, $G=135$ | 57 | 1,864,879 | 333,842,858 |
| two runs | 2 | 1,090,990 | 1,107,496 | pair row, $G=105$ | 59 | 2,972,375 | 532,084,032 |

*(Note: row 2 widens entry height from `37,229` to `306·122 = 37,332`; row 7 widens from `416,798` to `440,953`; `shiftCost` budgets the 54 runs from 122 bits at `2,288 + 2,970,131 = 2,972,419` with 134 to spare.)*

Part 2 — Late 29 runs (`Trade.stage29`) from $e_0 = 532{,}742{,}806$:

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| two runs | 2 | 1,740,990 | 1,827,254 | pair row, $G=32$ | 61 | 4,799,629 | 859,820,662 |
| two runs | 2 | 2,809,872 | 2,949,079 | pair row, $G=32$ | 63 | 7,748,708 | 1,387,705,193 |
| two runs | 2 | 4,534,985 | 4,647,328 | pair row, $G=64$ | 65 | 12,396,036 | 2,219,576,295 |
| two runs | 2 | 7,253,518 | 7,433,186 | pair row, $G=64$ | 67 | 19,829,222 | 3,550,115,979 |
| two runs | 2 | 11,601,687 | 11,889,037 | pair row, $G=64$ | 69 | 31,718,259 | 5,678,252,992 |
| two runs | 2 | 18,556,383 | 19,144,668 | pair row, $G=50$ | 71 | 50,862,927 | 9,105,147,954 |
| two runs | 2 | 29,755,386 | 30,996,534 | pair row, $G=38$ | 73 | 81,859,461 | 14,653,526,930 |
| two runs | 2 | 47,887,343 | 50,598,113 | pair row, $G=28$ | 75 | 132,457,574 | 23,710,588,547 |
| two runs | 2 | 77,485,584 | 83,626,251 | pair row, $G=20$ | 77 | 216,083,825 | 38,679,686,866 |
| two runs | 2 | 126,404,206 | 140,714,733 | pair row, $G=14$ | 79 | 356,798,558 | 63,867,623,463 |
| two runs | 2 | 208,717,724 | 241,798,862 | pair row, $G=10$ | 81 | 598,597,420 | 107,149,619,151 |
| two runs | 2 | 350,162,155 | 429,447,296 | pair row, $G=7$ | 83 | 1,028,044,716 | 184,020,684,525 |
| two runs | 2 | 601,374,787 | 919,094,642 | pair row, $G=3$ (`Pair35A`, `Pair35B`) | 85 | 1,947,139,358 | 348,538,624,833 |
| two runs | 2 | 1,139,015,114 | 2,041,666,040 | pair row, $G=2$ (`Pair36`) | 87 | 3,988,805,398 | 713,996,845,383 |
| one run | 1 | 2,333,323,025 | 2,333,323,024 | height rule (`stage29`) | 88 | 6,322,128,422 | 1,131,661,666,374 |

*(The 29 late runs total `6,319,156,047`, leaving `261,712,198` odd steps below the late budget `6,580,868,245` entering `lastHeight = 1,178,508,152,627`.)*

### 17.4 Updated `paper/note-to-duyvt6663.md` Draft (for 5 Caps / 703 Files / `98/141`, post-Pass 13)

Key replacements relative to the current `96/139` draft in [`paper/note-to-duyvt6663.md`](../paper/note-to-duyvt6663.md):
- **Suggested title:** `"Using five FourRise caps (125, 203, 333, 532, 852 bits) in a cycle-run bound"`
- **Own self-built baseline:** replace *"92 runs ... and 135"* with *"94 runs with no hypothesis, and 137 assuming every positive integer below 2^71 reaches 1 (from our own self-built certificates)"* (once Pass 11 clears).
- **"What we used" paragraph:** update to all **five** caps (`Cap125`, `Cap203`, `Size333.Complete`, `Size532.Complete`, `Size852.Complete` — **703 files** from `Collatz/FourRise/` at `759ef7f`), yielding `Cap 4 125 144`, `Cap 4 203 223`, `Cap 4 333 354`, `Cap 4 532 554`, and `Cap 4 852 879` via `ThreeCaps.lean`, `Four532.lean`, `Pair858.lean`, and `FullBounds.lean`, raising our bounds to **98 runs with no hypothesis, and 141 runs below 2^71**.
- **"Changes we made" bullets:** add the two extra 532/852 port changes from `RiseSource/README.md`:
  - `Size532.Windows` and `PureBridge` updated for Lean 4.38 induction case names / `Bool` simplification;
  - in `Size852.PureInv852` / `Size852.Complete`, `PureBridge.soundMin` takes the 858-bit two-run bound directly on `steps` (`complete_of_pair`), so we removed the `Collatz.RiseCaps` import and discharged the 858-bit pair premise with our own `Pair858.lean` (`Cap 2 858 867`).
- Post only after Pass 13 passes and `RiseSource/`, `ThreeCaps.lean`, `DirectBounds.lean`, `Pair858.lean`, `Four532.lean`, and `FullBounds.lean` are committed and pushed.


---

## 18. Paper 1 Live Pre-Ship Checks: §2 Lean Repos, 72h Novelty Gate, References, and Repo/Site Sync (2026-12-30)

### 18.1 Live GitHub Check of §2 Lean-Project Table & 72h Novelty Gate (30 Dec 2026)

Queried public GitHub API directly for all 7 Lean Collatz repositories cited in `paper/runs.md` §2 plus a live search for `collatz lean cycle pushed:>2026-12-25`:
- **`duyvt6663/collatz`** (pushed `2026-12-30T04:26:50Z`, `d8b2174` / PR `#52`): **unchanged at 89 unconditional (from $2^{40}$) and 130 given $2^{71}$** (`aa960db` packages existing C53/C54/C65 claims into `Collatz/CycleRestrictions.lean`, explicitly stating *"Nothing here is new mathematics and no cycle is excluded"*).
- **All other §2 repos unchanged on $m$-cycle run bounds:**
  - `EvanOman/collatz-lean` (`2026-12-28`, Wave 298: symbolic/glider/Baker-free reductions, still 74 runs unconditional);
  - `IgnatiusPang/collatz-lean4-verified` (`2026-12-04`: 35 / 112);
  - `justinalick/collatz-m-cycles-101-lean` (`2026-09-28`: 102 given $2^{71}$ + Rhin);
  - `LeeMarshall1113/collatz-m-cycles` (`2026-12-21`: 112 given $2^{71}$);
  - `mmusson/collatz` (`2026-10-19`: 18 unconditional);
  - `visvirial/collatz-conjecture-lean` (`2026-12-12`: 10,781,274 odd steps).
- **Recent Dec 25–30 GitHub repos (`collatz + lean + cycle`):**
  - `staccDOTsol/collatz-eliahou-cycle-lean` & `collatz-cycle-obstruction-lean` (30 Dec): Eliahou/Barina cycle-length & 1-circuit bounds (no $m$-cycle run bounds).
  - `pml777/collatz-cycle-bound` (27 Dec, P. Levchenko): *"At least 256 runs of equal halving counts"* (with Lean `Runs.lean`/`Cuts.lean`). **Distinct observable:** counts maximal cyclic blocks of consecutive odd terms sharing the same $v_2(3x+1)$, NOT odd-step runs / $m$-cycles (just like Syracuse runs `[22]`). Optional 1-sentence distinction in §2 if helpful.
  - `HankerWu/collatz-research` (28 Dec): trajectory/cycle preprints, not $m$-cycle kernel bounds.
- **Result:** 72h novelty gate **clears cleanly** — no Lean project has surpassed `89` unconditional / `130` conditional for $m$-cycles.

### 18.2 `paper/runs.md` References, Cross-References & Filenames Check
- **28 / 28** bibliography entries (`[1]`–`[28]`) contiguous and cited (`0` missing, `0` uncited).
- **23 / 23** Section cross-references match headings (`0` broken).
- **33 / 33** backticked filenames exist (`0` missing).
- Both 2026 Lean kernel CVEs (`[27]` `CVE-2026-72844` / PR `#14577`, `[28]` `CVE-2026-72711` / PR `#14498`, fixed in Lean v4.32.2) independently verified via web search.
- Minor polish for `98/141`: pin commit `759ef7f` and MIT license in ref `[12]` (`duyvt6663/collatz`).

### 18.3 Repo & Site Sync Checklist for Fixed `98/141` Commit
- **[`README.md`](../README.md):** update `92/135 → 98/141` (noting `94/137` self-built), mention `paper/` & `artifact/`, add `collaboration/RiseSource/` (`duyvt6663/collatz` at `759ef7f`, MIT) under **Licence**.
- **[`collaboration/README.md`](README.md):** promote `98/141` (`FullBounds.lean`) from "Results with extra hypotheses" into "What Lean has checked" once `Size852` + Pass 13 clear.
- **Site pages (when rebuilding `jtauber.github.io/collatz/`):**
  - `site/pages/index.md`: status tiles (`92/135 → 98/141`), "What may be new", "In progress", and fix stale line 55 (`"give 90"`).
  - `site/pages/frontier.md`: title, table, conditional `98/141` paragraph (line 30), add "From 92 to 98" section.
  - `site/pages/lean-cycles.md` (line 218): update `92` / `135` → `98` / `141`.
- **[`.gitignore`](../.gitignore):** already excludes `artifact/.build/` and `collaboration/.work-lean/`.


---

## 19. Primary-Source Verification of Bugeaud–Laurent *Théorème 3* (`logpadicdef.pdf`) & Paper 2 Submission Checklist (2026-12-30)

Downloaded Bugeaud & Laurent's primary text `https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf` to scratch and visually inspected pages 2–4 verbatim:
- **Setup (pp. 2–3):** $\Lambda = \alpha_1^{b_1} - \alpha_2^{b_2}$ with positive integers $b_1, b_2 \ge 1$ and $\alpha_1, \alpha_2 \in U_v$ ($v_p(\alpha_i) = 0$; **no positivity restriction** on $\alpha_1, \alpha_2$, so signed rational $h/N_u$ is directly valid). For $p = 3$, $\alpha_1 = 2$, $\alpha_2 = h/N_u$, $b_1 = B \ge 5n/6$, $b_2 = 1$: $K_v = \mathbb{Q}_3$, $e = f = 1$, $D = 1$, $g = 2$ (smallest positive integer with $\alpha_i^g \in U_v^1$, since $g \mid 3^1 - 1 = 2$ and $2 \not\equiv 1 \pmod 3$).
- **Heights & $b'$ (p. 4):** $\log A_i \ge \max\{h(\alpha_i), (\log p)/D\}$; $\log A_1 = \log 3 \ge \max\{\log 2, \log 3\}$ and $\log A_2 = j_u \log 3 \ge \max\{h(h/N_u), \log 3\}$ (since $1 \le h, |N_u| < 3^{j_u}$). Parameter $b' = \frac{b_1}{D\log A_2} + \frac{b_2}{D\log A_1} = \frac{B}{j_u \log 3} + \frac{1}{\log 3}$.
- **Printed *Théorème 3* (p. 4, verbatim):** For multiplicatively independent $\alpha_1, \alpha_2$, with **no onset threshold**,
  $$v(\Lambda) \le \frac{24 p g}{(p - 1)(\log p)^4} D^4 \left(\max\left\{\log b' + \log\log p + 0.4,\; \frac{10\log p}{D},\; 10\right\}\right)^2 \log A_1 \log A_2.$$
  Substituting $p=3, g=2, D=1, \log A_1 = \log 3, \log A_2 = j_u \log 3$ yields $\frac{72}{(\log 3)^2} E^2 j_u = 59.654\, E^2 j_u$ with $E = \max\{\log b' + \log\log 3 + 0.4,\; 10\log 3,\; 10\} \le L + 2$ for $L \ge 8000, B \le 2n$, and adding $v_3(N_u) = v_3(h) < L$ gives $j_v \le 100(L+2)^2 j_u$ verbatim.
- **Paper 2 submission package:** drafted [`paper/WINDOW_SUBMISSION.md`](../paper/WINDOW_SUBMISSION.md) (with SHA-256 hashes of `effective_audit.py` and `finite_window.py`) and updated [`paper/window.md`](../paper/window.md) §8 accordingly.


---

## 20. Final Independent Audit of Merged `98/141` Paper 1, `artifact/`, and Companion Files (2026-12-30)

Audited [`paper/runs.md`](../paper/runs.md) (`391ae5e4…`, `8,539` words, `555` lines), [`paper/abstract.md`](../paper/abstract.md) (`9d612226…`), [`artifact/Statements.lean`](../artifact/Statements.lean), [`artifact/MANIFEST.sha256`](../artifact/MANIFEST.sha256), [`artifact/README.md`](../artifact/README.md), [`artifact/costs.tsv`](../artifact/costs.tsv), [`paper/note-to-duyvt6663.md`](../paper/note-to-duyvt6663.md), [`CITATION.cff`](../CITATION.cff), and [`README.md`](../README.md).

### 20.1 What Passed Clean
- **Table 1 & §§4.3–6.2 numerics:** both Astra's `python3 -B collaboration/runs98_audit.py paper/runs.md` (`94157149…`) and an independent Python/60-digit-Decimal script (`audit_runs98_final.py`) pass (`EXIT 0`): all **36/36** Table 1 rows exact (`final runs=88, odd=6,322,128,422, h=1,131,661,666,374`), 852-bit join (`260,677 = 306·852 - 35`), own-cap `94/137` join (`37,355 + 179·2,282 - 305·16 = 440,953`), `L - late = 261,712,198`, Table 1 margin `261,712,467`, `1,178,508,149,816 ≤ h_*`, `A(92)+A(48) = K_* - 25`, `D(4)+D(93) = K_* - 1`, `94/137` `A(88)+A(46) = K_* - 25`, `D(4)+D(89) = K_* - 1`, `22,492`/`22,499 < 306·74`, §5.4 charge `2.7737027... < 2.773703 < 2.782623 < 2.7826234999`, `Z(140) = 165,781,395,194,053,194,501 < K_2`, and `highRestart = 4,171,452,846,495,915,429,146,207,142 < K_4 < 2^94`.
- **Markup, citations & files (`paper/runs.md`):** balanced KaTeX (`$$=48`, `$=920`, `0` brace errors), `29/29` refs contiguous & cited, `23/23` section refs & `2/2` equation tags valid, `66/66` backticked files exist on disk, and all cited Lean theorem names exist in their named files (`row38_30` is in `Row30.lean`).
- **Artifact & manifest:** `python3 -B artifact/build.py --check-manifest` reports `manifest matches` (`1,718` files, `1,073` collab modules matching `FullBounds.sha256` `4ca0213a…` `1,073/1,073`, `0` escape hatches, `20.87` recorded CPU-h across `1,059` timed modules, `Window563` peak `74.61 GB`, all others `≤ 33.39 GB`).

### 20.2 Pre-Ship Catches Flagged for Claude
1. **`paper/abstract.md` (`9d612226`) is `337` words** — `37` words over rStation's `≤ 300`-word abstract limit! Must trim to `≤ 300` words.
2. **Barina $2^{71}$ scope:** `paper/runs.md` L412 (`"Theorem 2 is conditional..."`) and `artifact/README.md` L108 (`"for Theorem 2 only"`) omit the `137`-run own-certificate theorem (`Theorem 3` in `runs.md`, `Theorem 4` in `Statements.lean` / `artifact/README.md`).
3. **`README.md` L42:** the `collaboration/` table row still says `"the Lean proofs of 92 and 135 climbs"`.
4. **`paper/note-to-duyvt6663.md`:** header comment L4–5 still says `RiseSource/` etc. are untracked (published in `f0f97d0`), and L19 `"9 files"` can be harmonized with `runs.md` §§2, 7 (`"eight proof-only repairs plus two files for the premise"`, since `PureBridge` had both).
5. **Remaining ship items:** fill `[[REPLAY]]` & `[[COMMIT]]`, update `paper/SUBMISSION.md`, commit untracked `artifact/{Statements.lean,build.py,MANIFEST.sha256,costs.tsv}` + `collaboration/runs98_audit.py`, and optionally name `Row30.lean` for `row38_30` at L257.


---

## 21. Independent Audits of `CrossingWindow.md`, `ShortClock.md`, `HalfClock.md`, `FiniteCover.md`, and `runs.md` `9ae8fba6` (2026-12-30)

### 21.1 `paper/runs.md` (`9ae8fba6…`, `8,563` words) Re-Verification
- Re-ran independent audit script (`audit_runs98_final.py`, `EXIT 0`) after Claude's reference renumbering in order of first citation and Hercher 14 June 2026 JIS corrigendum addition to `[3]`: balanced KaTeX (`$$=48`, `$=920`, `0` brace errors), `29/29` refs contiguous & cited, `23/23` section refs & `2/2` eq tags valid, `36/36` Table 1 rows and all §§4.3–6.2 integer/charge inequalities exact.

### 21.2 `collaboration/CrossingWindow.md` (§§4–5 Primary + §§2–3 Second Eyes)
- Ran `python3 -B collaboration/crossing_audit.py` (`EXIT 0`: 52,640 two-path comparisons, 16,128 translate cases, 19,008 flips) and independent 80-digit `Decimal` + scale-sweep ($L \in [10^5, 10^{20}]$) + finite $n=10, s=3, x_0=77777$ record-Fourier verification (`audit_crossing_window.py`, `EXIT 0`): **zero mathematical or scalar errors found.**
- **§§4–5 line-by-line verification:**
  - `(8)`–`(9)`: exact $n=10$ record-conditioned Fourier check confirms modulus $\prod_{\text{mixed}} \cos(\pi z_i)$ to `2.67e-15`; summing absolute masses over records via `(C)` before multiplying by $\sqrt{H}$ or $H$ is valid and avoids any union bound over records; `(A)` holds for $s \le 2t$ (level) and $s \le t$ (full record).
  - §5.1 tilt removal on whole count `(10)`: exact binomial identity $\rho^{p(s-\delta)}((1+\rho^{-1})/2)^s = 2^{-(1-\theta)s + \gamma_0\delta}$ verified to `1e-70` ($\gamma_0 = 0.488077 < 1/2$); linear-geometric lattice sum $\sum_{d \ge p(s-\delta)-b} (1 + |d + p\delta|)\rho^d \le 16(1+s)\rho^{p(s-\delta)-b}$ holds uniformly over $b \in [0, s]$ (since $d + p\delta = ps - b + f + m$ cancels $p\delta$ and $|ps - b| \le s$); $\max_{s\ge 0}(1+s)^2 2^{-s/160} = 28{,}969.5 < 2^{15}$; discrepancy exponent $0.3556$ (conservative $0.3677 < 0.38$), tail factor $1/(1-0.59) = 2.44 < 3$, unshifted $\sum b_k \le 190.45 < 2^{10}$, compression constant $2^{60} + 24\cdot 2^{62} + 2^{66} = 161\cdot 2^{60} < 2^{68} < 2^{72}$.
  - Scale sweep across $L \in [10^5, 10^{20}]$ (both sides of the $K_*$ kink at $L \approx 4.10 \times 10^5$): every scale inequality (`W_0 > 3000`, `K_0 > 9000`, `T_* < L^2/100`, `100(1+T_*)(s+4)(1+n)^{3/2} <= e^{2L}`, etc.) passes uniformly.
  - **§§2–3 second-eyes check:** Bugeaud–Laurent `(1)`, overshoot `(2)`, two-crossing comparison `(3)`–`(4)`, middle/outer Strong Markov at $\tau + q$ (no conditioning of fresh bits on later regularity), and high-carry non-zero-mean Cauchy–Schwarz $(C_R - 1)/169$ all check out cleanly.
  - Minor wording note at §1 L29: for general $m \ge 1$, the denominator $(1+\log_2 m)^{-3/2}$ also transfers cleanly alongside $2^{73} m^\theta$, matching Paper 2's form.

### 21.3 `collaboration/ShortClock.md`, `collaboration/HalfClock.md`, and `collaboration/FiniteCover.md` + `finite_cover.py`
- Audited all three with independent 80-digit `Decimal` & from-scratch integer DP / `Fraction` recomputation (`audit_three_additions.py`, `EXIT 0`): **zero mathematical or numerical errors found.**
- **`ShortClock.md`:**
  - §1 one-sided induction `(1)` ($D = 6(a+30)$): optional stopping at $\tau \wedge l$ with $Y_\tau \ge -1$, exact index shift $\Pr(\tau \ge j) = \Pr(\tau > j-1) \le D/\sqrt{j}$, triangular weight $1 \le Y_l/h + (1-Y_l/h)_+$ retaining $\{\tau > m\} \cap \{Y_l \ge 0\}$, $\sqrt{(1+m)(1+l-m)} \ge (1+l)/2$, and $1/2 + (7/3)(1/180 + 1/5) = 529/540 < 1$ all exact.
  - §2 shifted survivor count `(2)`–`(3)`: untested odd positions satisfy $13p = 8.202 < 9$; three segments satisfy $1+l_r \ge (1+n)/3$; $42 \cdot 3^{3/2} = 218.24 < 219$; lattice sum $8307.03 < 8400$; $219\cdot 39\cdot 8400 < 2^{27}$.
  - §3 depth induction `(4)`: base $j=0$ peaks at $544.88 < 2^{14}$; $n < 128$ peaks at $118{,}592 < 2^{19}$; first-failure coeff $0.09333 < 1/8$; $Z(P_{j-1}(\ell_i))/Z(P) \le (50/17)2^{\theta\delta}$; $1/2 + 50/136 < 1$; $Z(1/2) = 1.4584 < 2$; leading clock coeff $0.64251110$; exact threshold $n = 329$ ($2^{29}F(328) > 2^{328}$, $2^{29}F(329) < 2^{329}$).
  - §4 consequence `(5)`: verified directly across $s, b, f$ that weighted lattice sum $\le 128(1+s)\rho^{p(s-\delta)-b}$; total budget $2^{36} + 1 + 24.125\cdot 2^{29} < 2^{37} < 2^{38}$.
- **`HalfClock.md`:**
  - §1 flat barrier $S_i > -0.64$ for $x \ge 2^{0.65n}$ ($n \ge 31$): $(3/2)^{pn} = 2^{(1-p)n}$ exact; $3^{-0.64} + 2^{-0.28\cdot 31} = 0.49749 < 1/2$; small starts $< F(n)$ for $n \ge 31$.
  - §2 smoothed survival `(1)` with $C = 9/10$: direct binomial check for $l = 1..500$ gives $\max (1+l)\text{atom}^2 = 0.79614 < 0.81$; Stirling monotonicity $r_l/(r_k r_{l-k}) < 1/\sqrt{2\pi}$ exact for $l \ge 16$; independent $U \sim \mathrm{Uniform}[0,1]$ yields density $\le C/\sqrt{1+l-m}$ ($l - m \ge 1$ for all $l \ge 1$) and $P(\tau > l) \le 4CA/\sqrt{1+l}$. Minor wording note at L54: explicitly note retaining $Y_l + U \ge 0$ along with survival to $m$ so the integral restricts to $[0, h]$.
  - §3 endpoint sum: $f$-monotonicity exact; total coeff $503.35 < 504$; $+1$ small starts $< 512$; $n \le 30$ peaks at $488.64 < 512$; exact threshold $n = 31$.
- **`FiniteCover.md` + `finite_cover.py`:**
  - Off-$3\mathbb{Z}$ image claim for $a \ge 1$ exact ($2^n T^n x \equiv 2^{i_{\max}} \not\equiv 0 \pmod 3$); restricted recurrence $Q_r(k)$ exact on all progressions with step $2^m$ (coprime to $3$); width $w_a = 3^a + \lfloor(3/2)^a\rfloor$ exact since $(3/2)^a \notin \mathbb{Z}$ for $a \ge 1$; `cover(w, U)` always accesses $b+1 \le n$ when $w \le 2^n$ and $w \ne 2^b$.
  - Independent from-scratch integer DP matches all 5 depths $\times$ 513 sizes identically; independent exact `Fraction` recomputation matches `half_tail(512)` identically (`U[5][512]/2^512 = 3.500988e-9`, `H[512]/2^512 = 5.535755e-11`).

### 21.4 `collaboration/TightBarrier.md` (Priority Elementary Bound `2^22 F(n)`, Threshold `n = 209`)
- Stress-tested every step (80-digit `Decimal` check, `EXIT 0`, plus `crossing_audit.py`'s 5,464 failure classes): **zero mathematical or numerical errors found.**
- **§1 survival `(1)`–`(3)`:** $D = 4.5(a+21)$ induction clean ($7.5 + 4\log 94.5 = 25.69 < 26.25$, derivative $1 + 4/21 < 1.25$); triangular integral with independent $U \sim \mathrm{Uniform}[0,1]$ and $C = 0.9$ yields exact $1/2 + 1/2$ split; untested odd pair bit satisfies $7p = 4.4165 < 5$; $4.5^2 \cdot 0.9 \cdot 3^{3/2} = 94.70 < 95$; lattice sum over $d' = -6p + f + m$ is strictly decreasing in $f \ge 0$ ($(-\log\rho)(25-6p) > 11.1 \gg 1$), giving $1{,}075{,}988.42 < 1{,}100{,}000$.
- **§2 two-count first failures `(4)`:** at pair endpoints $B_{i-2} < B_i$ and $\Delta D \le 2 < 3$; at singletons $\Delta D \le 1$ and $B_{i-1} - B_i \le 2\log_2(2) = 2$ (max at $i=n, r_n=0$), so $D_i \in [B_i + \delta, B_i + \delta + 3)$ strictly; $2\lambda = \log_2 9 = 3.1699 > 3$ forces $\le 2$ counts; $D_i < n/4$ and $(3/2)^n + 2 < 0.01(\ln 2) 2^{3n/4}$ hold from $n = 128$ onward; second count drops $\ell$ by $\ge 1$; $\sum_{i=6}^n (1+r_i)^{-2\theta} \le 2.0851 < 2.1$; total failure coeff $0.1823 < 3/16$.
- **§3–§4 induction `(T)` and crossing combo `(6)`:** budget fraction $0.4196 + 0.5515 = 0.9711 < 1$; $5Z(1/2) = 7.292 < 8 \implies 2^{22} F(n)$; exact threshold $n = 209$; §4 weighted lattice sum $\le 66.92(1+s) < 68(1+s)$, $95\cdot 26\cdot 68 < 2^{18}$, combined $2^{33} + 1 + 24.1875\cdot 2^{22} < 2^{34}$, halving for $t < 32$ covered by `HalfClock.md` (`512 F(n)`).


---

## 22. Independent Audits of `CarrySpectrum.md` (§§1–11) and `MomentTransfer.md` (2026-12-30)

### 22.1 `collaboration/CarrySpectrum.md` (Full §§1–11) & `carry_spectrum_audit.py`
- Ran `python3 -B collaboration/carry_spectrum_audit.py` (`EXIT 0`: 10,944 carry lists, 800 exact weight-change tests, 8,190 support patterns, 29,696 translated sources) + independent 80-digit `Decimal` verification of all constants in §§1–11 + web verification of pinned `EffectiveABC.lean` (`wittLength η = 2^⌈64000/η⌉`, `digitCount η = 2^(W^50)`, `heightThreshold η = 2^(D^3)`, `log_radical_bound` for $\log c \ge T_Q$): **zero mathematical or numerical errors found.**
- **§2 `(5)` common divisor $r$:** $x_0 c_* = |U||V|/r^2$ has radical dividing $6|a||b|$ and $y_0 = |g|/r$ has radical dividing $|g|/r$, so $\operatorname{rad}(x_0 y_0 c_*) \le 6|a||b||g|/r$; dividing by $c_* \ge 2^M |a|/r$ cancels both $r$ and $|a|$ cleanly to $6|b||g|/2^M < 12\cdot 2^s 3^{j_u - j_v} \le 12\cdot 2^{-0.014s}$. Upper height $c_* < 2^{n+s-u+1}3^{u+1} < 2^{1.6n} < 2^{2n}$.
- **§3 `(6)`–`(7)` change of law & Hölder exponent `B-1`:** $L = \prod X_i/R_i \ge 0$ satisfies $\mathbb{E}_P[L] = 1$ by backward conditioning; Hölder on $L^{(B-1)/B} \cdot (\mathbf{1}_E L^{1/B}\prod R_i)$ with $(B/(B-1), B)$ gives $m(h)^B \le \mathbb{E}_P[\mathbf{1}_E (\prod X_i)\prod R_i^{B-1}] \le \mathbb{E}_P[\mathbf{1}_E \prod R_i^{B-1}]$ under the single frequency-independent law $P$ with no independence assumption on $E$. Omitting the last edge keeps all right endpoints inside $[u, v)$ while losing at most 2 from $a_v - a_u \ge 0.64s + 2$, and $\|\mathbf{d}\|_2 \le (4+9)\|\mathbf{z}\|_2$ gives $\sum d_i^2 \le 169 \sum z_i^2$.
- **§4 random block lengths:** partitioning $A$ by deterministic stop shapes $\sigma = ((v_1, g_1), \dots, (v_B, g_B))$ (at most $(n+1)^{2B}$ shapes) fixes every starting count $a_{v_{b-1}} = \sum_{j<b} g_j$ and makes $E_{\sigma, b}$ and $Y_{\sigma, b}(h)$ depend solely on bits in $[v_{b-1}, v_b)$, so discarding $\mathbf{1}_A$ and $i \ge v_B$ yields exact independence under $P$ with zero conditioning on random lengths. Generalized Hölder over frequencies gives $\mathcal{D}_B^{v_B/(2B)} \le \mathcal{D}_B^{n/(2B)}$ (`r0 = 0.005634 < 0.00565`, `digit_bits = 0.008310 < 0.0085`).
- **§§5–7 Fejér kernel, tilt removal, linear clock `12n` & §7 min-entropy:** Fejér kernel of order $K = H/4$ on $|Z - z_0| \le 1/H$ satisfies $F_K \ge 4K/\pi^2$ (actually $8K/\pi^2$), giving $\le 2\pi^2/H < 32/H$ uniformly over $v(\mathcal{R})$; whole-count identity $\rho^p(1+\rho^{-1}) = 2^\theta$ exact; 5-step recursion from `TightBarrier` $j=6$ gives $\beta + e_5 = 0.9498546 < \theta - 10^{-4}$ in $< 12n$ steps; §7 singleton tail factors out cleanly and $16\rho^{-8} < 2^{12}$ gives `(12)`.
- **§9 `(14)`–`(15)` neighbor-aware quadratic charge (`\theta - 1/5000` at `11n`):** Gram matrix $G = MM^\top$ of restricted rows $i \in S$ has diagonal $16 + q_i^2$ and adjacent off-diagonals $-4 q_i$; replacing incoming $4 q_{i-1} \le 36$ isolates dependence of $D_i = 16 + q_i^2 + 36 L_i + 4 q_i R_i'$ to $\Delta_i$ alone; dropping $\mathbf{1}_E \le 1$ before averaging over unrestricted i.i.d. $\Delta_i$ makes each fixed-support expectation factor as $\prod_{i \in S} J_{L_i R_i'}$, and injective mapping of maximal runs to starting sites gives $(1+J)^m$ (`J = 0.009824 < 0.0101`, `dloss = 0.007472 < 0.0075`, `e_4' = 4.58e-6 < 5e-6`, clock `< 11n`).
- **§11 `(16)` right derivative of halving exponent:** exact rotation/translation-average lower bound $b(\tau)$ and upper bound $b(\tau) + 2\tau e^{-0.0129/\tau}$ (`4.996e-9 < 5e-9` at $\tau = 1/1000$) all verify cleanly.

### 22.2 `collaboration/MomentTransfer.md` (Conditional on 477 §5.1 `(21)`)
- Audited §§1–5 line by line (conditional on imported `(M3)` $W\int_0^1 |B(y)|^{12}dy \le 64$ from 477): **zero errors found.**
- $W \ge \max(2^l, 3^q)$ and $0 \le F \le lW$ exact; at $s \le n/12$, $k - 12r \ge 0.038n - 12 > 0$ and $k - 11r - s \ge 0.0083n - 11 > 0$ force $u_{12} < n$ and $M \ge s$; sample separation by $3^{-r} \ge 1/W$ via EffectiveABC at $Q = 2048$ clean ($c_* < 2^{1.67n+1} < 2^{2n}$, $\lambda r - s \ge 0.001585n$); Sobolev/Gallagher bound on $D = B^6$ gives $64(1 + 24\pi l) < 4864(t+1) < 2^{13}(t+1)$; §5 compression from `TightBarrier` $j = 5$ reaches $\beta + e_6 = 0.945794 < 0.9458$ in $\le 11.5n < 12n$ steps.


---

## 23. Independent Audit of `EffectiveBoundary.md` (`B1`–`B3`) & `HalvingPriorArt.md` (2026-12-30)

- Ran `python3 -B collaboration/effective_boundary_audit.py` (`EXIT 0`: 28,396 exact phase checks including empty suffixes, restart checks `[5240, 515, 2373]`) and checked every step of [`EffectiveBoundary.md`](EffectiveBoundary.md) (`B1`–`B3`) and [`HalvingPriorArt.md`](HalvingPriorArt.md) (conditional on EffectiveABC `(3)` and imported `(M3)` from 477): **zero mathematical or numerical errors found.**
- **`B1` discarded prefix restriction:** for $h \ge 2$ and $q = \lceil ph + 2n/Q \rceil$, $p(n-\delta) - 11q > (40p - 22)n/Q - 11 > 0$ forces the 11th stop $u_{12} \le n$ for every word in $\mathcal{W} = \{a_n \ge p(n-\delta), a_t \ge p(t-\delta)\}$. Selecting shapes $\sigma \in \mathcal{S}$ with $l_1 + \dots + l_{11} \le n$ and then expanding to the full Cartesian product $\mathcal{P}_\sigma = \mathcal{C}_1 \times \dots \times \mathcal{C}_{12} \times \mathcal{C}_{\mathrm{suf}}$ (dropping $a_n \ge p(n-\delta)$ inside piece 12) preserves $\mathcal{W} \subseteq \bigcup_{\sigma \in \mathcal{S}} \mathcal{P}_\sigma$, exact total count $k$, and $u_{12} \le n$ ($M = t - u_{12} \ge s \ge h$), with zero cross-piece conditioning.
- **`B1` binary source separation:** $x \equiv -3^{-k} C \pmod{2^t}$ places $x/2^t$ in a single circular arc of length $< 2^{-s} \le 2^{-h}$ (no $C/(2^t 3^k)$ arc error). Piece contribution $2^u 3^{k-b} F$ evaluates at $y_f = [-3^{-b} f]_{2^M} / 2^M$; separation failure gives $3^b a + g = 2^M d$ with $a, d \ne 0$, same sign, $|d| < 2\cdot 3^{b-q}$, and $\operatorname{rad}/c_* \le 6|a||d||g|/(3^b |a|) < 12\cdot 2^h 3^{-q} \le 12\cdot 2^{-3.16n/Q}$ (gcd cancels cleanly with $|a|$), contradicting EffectiveABC since $c_* < 2^{1.676n+1} < 2^{2n}$ and $\log c_* > 219 T_Q - 3 > T_Q$.
- **`B2` & `B3`:** at $Q = 65536$, $\theta - (1-\theta)(1 - 40/Q)/11 = 0.94540881 < 0.945409 = \beta$, $(\gamma + (1-\theta)/11)\cdot 0.695 = 0.342375 < 0.344$, $1 - 0.695\beta = 0.34294 < 0.344$, $3\cdot 2^{2(\beta+e_0)} = 12.01 < 16$, $e_{11} = 5.31\times 10^{-7}$, $\beta + e_{11} = 0.9454095 < 0.94541$, $1.05^{11} = 1.71 < 2$, clock $11 L(n) \le 12n$.
- **`HalvingPriorArt.md`:** clean, rigorous derivation of `(P1)`–`(P3)` from 477 §5.4 `(26)` and §5.3.


---

## 24. Independent Audits of `FourPiece.md`, `Paper2Priority.md`, and `SuffixCertificate.md` (2026-12-30)

### 24.1 `collaboration/FourPiece.md` & `four_piece_audit.py --full`
- Ran `python3 -B collaboration/four_piece_audit.py --full` (`EXIT 0`, 46s: 8,190 exact cut/ternary identities, full integer recomputation of primitive 4th moments for `2/9`, `3/9`, `2/16`, `3/11`, and exact rational verification of all `9/9`, `9/11`, and `16/25` rate/restart bounds; ternary depth 25 is imported from 448 `(26)`, not recomputed) and checked every proof step of §§1–3: **zero mathematical or numerical errors found.**
- **§1 recurrences & `(F1)`:** `source_law` ($w_{d+1}(2y)=(1-b)w_d(y)$, $w_{d+1}(2y+1)=b w_d((3y+2)\bmod 2^d)$) and `gap_law` ($\mu_d(x)=(1-a)\mu_d(2x\bmod 3^d)+a\mathbf{1}_{2x\equiv 1\bmod 3}\mu_{d-1}(\lfloor[2x]_{3^d}/3\rfloor)$) are exact; since $2$ is a primitive root mod $3^d$ and $\mu_d(x)=0$ whenever $3\mid x$, walking $y\mapsto 2^{-1}y\bmod 3^d$ for $128+2\cdot 3^{d-1}$ steps with floor division maintains a pointwise lower enclosure $0\le w\le \mu_d$ everywhere, giving $|\widehat{\mu}_d(h)^4 - \widehat{w}(h)^4|\le 4\eta$ per primitive frequency and total error $\le 4(m-m/P)\eta$; `circular_square` carry-free packing (`2**(8*size) > den**2`, even when `den = 2**80` has `(2**160).bit_length() = 161`, `size = 21` bytes) is exact; unit-permutation Hölder gives $R_{m+j}\le K_m R_j$ and induction $K_d\le P^j L^d$ from $R_j\le (L-1)L^{j-1}$ gives `(F1)`.
- **§2 `(F2)` two prices & moving clock:** $p(n-\delta)-3q>0$ and $p(t-\delta)-4q>0$ force the 3rd stop by $n$ ($M_4=t-u_4\ge s$) and all 4 stops by $t$; discarding $a_n\ge p(n-\delta)$ after selecting shapes with $\ell_1+\ell_2+\ell_3\le n$ avoids cross-piece conditioning; binary source separation holds with $c_*\le 2^{M+1}3^{j-q}\le 2^{t-u+1}3^u=2^{t+1}(3/2)^u<2^{2n}$ (minor clarity note: worth noting $M=t-u$ explicitly since $M$ and $j-q$ are coupled) and $\operatorname{rad}/c_*<12\cdot 2^{-3.16n/Q}$ vs $2^{-2n/Q}$; Sobolev on $D=B^2$ gives $(1+8\pi\ell)W\int|B|^4$ and Fejér at $K=2^{s-2}$ gives $\le 2\pi^2 2^{-s}<32\cdot 2^{-s}$; both fixed-shape collision estimates (pure bias $b$ mod $2^\ell$, and split bias $b$ left mod $2^e$ $\times$ bias $a$ right reversed-gap mod $3^v$ using $s_v=r$ from cut maximality) and exact log-weight conversion $-\log_2(z^k(1-z)^{l-k})=lh_z-\omega_z(\lambda k-l)$ yield $\min(L_0 t+Y/4, L_1 t-RY)\le (L_0+(L_1-L_0)/(1+4R))t\le Ut$ with 3 bits of prefactor margin ($2^{67}<2^{70}$).
- **§3 restarts & halving:** $b_i(1-d_i)=A+cd_i$ exact; failed-test interval width $\le 2^{n-\delta+1}$, $19n/20\le\ell\le n$, clock $j+iL(\ell)\le(i+1)L(n)$, prefactor budget $<10^{-9}n$ for $n\ge 2^{60}$, and $\delta=2$ halving bound all exact.

### 24.2 `collaboration/Paper2Priority.md` (§§1–2)
- Audited `(C1)`–`(C3)` line by line: **zero mathematical errors found.**
- **Switch alignment & record preservation:** 4-bit blocks starting at multiples of 4 in $[n/24, n/8-4]$ align with pairs $(4m,4m+1),(4m+2,4m+3)$ wholly inside the paired part $2K\ge n/6$, so hiding `1101` (`(11)(01)`, counts `(2,1)`) vs `1110` (`(11)(10)`, counts `(2,1)`) strictly preserves every pair count, every subsequent singleton, $k$, and barrier survival $\mathcal{B}$.
- **Suffix shift `(C2)`:** solving $2^n T^n x=3^k x+C_w$ with $T^n x\equiv U_v\pmod{2^s}$ gives $U_{wv}\equiv -3^{-k}C_w + 2^n 3^{-k}U_v\pmod{2^N}$ exactly; since $k$ is fixed by $R$, the shift $2^n 3^{-k}U_v$ is independent of the hidden switch bits, so $|\widehat{\mu}_{R,v}(f)|=P_p(v)|\widehat{\mu}_R^{\mathrm{pre}}(f)|$, summing over $v$ cancels $P_p(v)$ identically, and centre-independent Fejér bracketing pulls $\max_v$ inside $\sum_R$ for free.
- **§2 `(C3)`:** $(a,w)$ and $(J_{512},w)$ determine each other; at fixed $(a,w)$ the suffix shifts the ternary phase by a constant, leaving absolute Fourier sum $|Y_a(h)|$ identical across all $D_a$ suffixes and reproducing $B_h=\sum_a D_a|Y_a(h)|$ verbatim.

### 24.3 `collaboration/SuffixCertificate.md` & `suffix_certificate.py`
- Audited all derivations, quantifiers, and code (`column` matches `finite_window.frequency` before the dot product with `D`, verified identically at 7 frequencies; `check_lifts()` 6,656 cases and `survivor_masses(504..516)` verified), **AND performed a full independent 65,535-frequency exact-integer replay** via a standalone 192-bit fixed-point C implementation (`BITS=56`, 96-bit phase accumulator, zero floating point, 8.46s): **zero mathematical or numerical errors found.**
- **CRT phase correction & sign:** $q_u=(3^a X_u+C_u)/2^N\in\mathbb{Z}$ satisfies $q_u\equiv 2^{-N}C_u\pmod{3^a}$, so $Z_u\equiv X_u/2^N + C_u/(3^a 2^N)\pmod 1$ with $0\le C_u/3^a\le 2^{86}(2^{-a}-3^{-a})<2^{86}$, hence correction $\in[0,2^{-431})$; one-sided arc enlargement by $2^{-431}$ on both the target bin and its complement yields $|\Pr(V=v\mid a,w)-2^{-s}|\le E_a$ and $\mathrm{TV}\le 2^{s-1}E_a$.
- **Per-cell quantifiers & common paired region $504\le n\le 516$:** by Terras's bijection every translate $I$ of length $2^n$ contains each $uw$ exactly once, so every compatible $(a,w)$ has exact size $P_a$ (uniform over the $P_a$ prefixes, zero dependence on $w$, $I$, or $v$, no union bound over the $2^{426}$ suffixes). For all $504\le n\le 516$ and $j\le 86$, $\min(j,n-j)=j$ and $2K\ge 86$ (at $n=516$, $2K=88$ skips $j=87$ inside `survivor_masses(516)` cleanly), so `P[a]` and `E_a` are valid identically across all 13 clocks.
- **Full 65,535-frequency independent C replay (`D=65536`, `N=517`):** matches every row of `SuffixCertificate.md` §3 to 9 significant digits (the only difference is `+3.984e-9` from our conservative C rounding allowance `2^-31` vs Python's `2^-34`): mean $E_a\le 0.000015263355$ (Astra: `15259372e-12`), `a<=71`: `15296338e-12` (Astra: `15292354e-12`), `a<=73`: `15445488e-12` (Astra: `15441504e-12`), `a<=75`: `16666498e-12` (Astra: `16662514e-12`), `a<=78`: `42560602e-12` (Astra: `42556618e-12`). Notably, `99.996%` of `E_a` is the `1/D = 1/65536` truncation term (actual mean Fourier sum is `< 6e-10`!).


---

## 25. Independent Audit of `window-finite/window-finite.md`, `window-finite-abstract.md`, and `record_audit.py` (2026-12-30)

- Ran `python3 -B collaboration/window-finite/record_audit.py collaboration/window-finite/suffix_certificate.txt` (`EXIT 0`, 11s: exact rational scalar checks, drift-preserving pair-law checks, 4,320 record autocorrelations, 6,656 lifts, forward survivor counts across `n=504..516`, all displayed TV bounds, and `5 - H(V|O) <= 1.7203236e-7` bits) and audited every new/revised proof step in [`window-finite.md`](window-finite/window-finite.md) (§2.5, §3.2 `(3.3)`–`(3.4)`, §4.1 `(4.2)`, §4.2 `(4.3)`, §5.2 `(5.2)`, and §6.3): **zero mathematical or numerical errors found.**
- **§2.5 Corollary 1 (`I(O; V_5) <= 5 - H(V_5 | O) < 1.721e-7` bits):** exact convexity of $f(x)=(1+x)\log(1+x)$ on $[-\delta,\delta]$ with $\sum_v x_v=0$ bounds $\frac{1}{2^s}\sum_v f(x_v)\le \frac{f(\delta)+f(-\delta)}{2} = \sum_{k\ge 1}\frac{\delta^{2k}}{2k(2k-1)} \le \frac{\delta^2}{2(1-\delta^2)}$ (all odd powers cancel identically by mean-zero secant evaluation; equivalently integrating $\frac{d^2}{dx^2}\frac{f(x)+f(-x)}{2}=\frac{1}{1-x^2}\le\frac{1}{1-\delta^2}$ twice from $0$).
- **§3.2 `(3.3)`–`(3.4)` lower bound $N\ge 2^{-2}F(n)$:** for $n\ge 128$, $k=\lfloor pn\rfloor-1$ has $d\in(-2,-1]$; Chebyshev gives mode $\ge 1/(4\sqrt n)$, $m-k\in\{1,2\}$ downward steps each $\ge(1-1/80)/(1+2/47)=0.9472>9/10$; rotating each weight-$k$ word to start at bit $m_*=\arg\min_{0\le j<n} S_j$ yields $S'_r\ge 0$ for $r<n-m_*$ and $S'_r=d+(S_t-S_{m_*})\ge d>-2$ for $n-m_*\le r\le n$ (passing every barrier test since $2\lambda<12$); at most $n$ preimages per rotation and $\rho^d\ge 1/\rho$, $(9/10)^2/(4\rho)>0.343>1/4$ give $N\ge 2^{-2}F(n)$. Tilted sum `(3.3)` for $0\le t\le 0.43$ holds since $e^{td}\le 1$ on $d<0$ and $\rho e^t<e^{-0.09}<100/109$ on $d\ge 0$ (`5622 + 159 < 2^14`).
- **§4.1 `(4.2)` & §4.2 `(4.3)` (`\cos^2` record energy):** clipping preserves $z_i^2+z_{i+2}^2\ge 1/97$ on every disjoint edge; $\sin(\pi z)/z$ decreases on $(0,1/\sqrt{97}]$ with square $>9.5$ and $\sin^2(\pi z)$ increases on $[1/\sqrt{97},1/2]$, giving $1-\cos^2(\pi z)\ge\frac{19}{2}\min(z^2,1/97)$; adding $\Delta_i(1-1/(2p))\ge 0$ to `00` gives exact zero drift $2pR_i$, variance $\ge p^2(2-2p)^2>1/5$, pointwise domination, and $\prod R_i\le 2e^{-U/28}$ (`9.5*0.369*0.99/97 = 0.03578 > 1/28`), yielding $\sum_r |Y_{h,r}|^2/N_r \le 2^{61}F(n)e^{-U/28}$.
- **§5.2 `(5.2)` two-index Cauchy–Schwarz:** grouping $S_{h,r}$ on frequency blocks $B_m$ (including any incomplete final block, which only reduces $\sum_h |S_{h,r}|^2\le H|A_r|\le H^2$) gives $\sum_{h\in B_m}\sum_r |Y_{h,r}S_{h,r}|\le (\sum_{h\in B_m}\mathcal{E}_h)^{1/2}(\sum_r N_r\sum_{h\in B_m}|S_{h,r}|^2)^{1/2}\le H^{3/2}\sqrt{\mathcal{M}N}$, and $1/56-\log 2/42 = 0.0013536 > 1/900+1/4200 = 0.0013492$ gives $\mathrm{TV}\le 2^{38}e^{-U/900}$.
- **§6.3 joint cutoff $d+b'>0.6081s$ (`t=0.43`, `\beta=7/300`):** product-law MGF uses `(3.3)` and $\cosh(t/2)^s\le e^{st^2/8}$ (`0.43*0.1081 - 0.43^2/8 = 0.0233705 > 7/300`); transfer via unnormalized `(5.2)` with $\beta s\le U/900$ gives $<2^{67}F(n)e^{-\beta s}$ exceptions; nonexceptional $\lambda(d+b')-s\le -\alpha s$ holds for all signs of $d+b'$ with $\alpha=1-1.585\tau>1/28$, $\alpha\theta\log 2>\beta$, and $(36+32)2^{62}e^\beta < \frac{3}{4}2^{69}$, completing `(6.2)` and halving.
- Tiny nit in `record_audit.py` L25: `check(38*lo > Q(4000, 1500))` can be tightened to `Q(4000, 900)` (already true, `26.3 > 4.44`) to match §5.2 L486.


---

## 26. Independent Audit of `window-sixteen.md`, `window-finite.md` §2.6, and `window-finite-abstract.md` (2026-12-30)

- Audited [`window-sixteen.md`](window-finite/window-sixteen.md), the new §2.6 ("Guessing a missing parity") in [`window-finite.md`](window-finite/window-finite.md), and [`window-finite-abstract.md`](window-finite/window-finite-abstract.md) (`280` words, within the 300-word limit): **zero mathematical or numerical errors found.**
- **§2.6 adaptive missing-bit prediction (5-bit and 16-bit):** fixing $(a,w)$ and the predictor's random coins makes the adaptive strategy a deterministic depth-$(s-1)$ binary decision tree; flipping the single unread coordinate at any leaf preserves every queried answer and hence every adaptive position choice, partitioning $\{0,1\}^s$ into $2^{s-1}$ disjoint pairs $\{v_0,v_1\}$. For $E_a<2^{-s}$, $\max(p_0,p_1)/(p_0+p_1)$ is maximized on $[2^{-s}-E_a, 2^{-s}+E_a]^2$ at $(2^{-s}+E_a, 2^{-s}-E_a)$, giving exactly $(2^{-s}+E_a)/2^{1-s} = \frac{1}{2} + 2^{s-1}E_a$; for $E_a\ge 2^{-s}$ this exceeds $1$ and holds trivially on every positive-probability leaf. Averaging over predictor coins and observations gives `<= 0.500244149952` (5-bit) and `< 0.507816` (16-bit) overall, and `<= 0.500247065` / `< 0.511517` pointwise on every qualifying $(a,w)$ ($39\le a\le 73$) and every transcript.
- **`window-sixteen.md` proof & error budget:** every displayed figure (`0.000000351468`, `0.023034`, `0.011517`, `1.16852e-7`, `0.511517`, `0.007816`, `0.000000238518`, `0.507816`, `0.000176339`), the `D` vs `D+1` notation clarification, the arc-capped Selberg derivation (`2^{-48} > 2\cdot 2^{-442}`), and the 192/128/256-bit integer overflow and rounding budget (`e_{86} < 2^{-36}`) match our independent exact `Fraction` verifier and `deep_crosscheck.py` identically.


---

## 27. Independent Audit & Full 4,194,303-Frequency Replay of `first-drop/first-drop.md` and `first-drop-review.zip` (2026-12-30)

- Audited [`first-drop.md`](first-drop/first-drop.md) (Theorems 1–4 and §§1–8), all scripts (`scan.py`, `verify.py`, `small.py`, `cuts.py`, `decisions.py`, `rolling.py`, `sliding.py`, `check.py`, `probes.py`), and [`first-drop-review.zip`](first-drop/first-drop-review.zip) in complete isolation, plus wrote an independent from-scratch adversarial verifier (`audit_first_drop.py`) and ran a **full from-scratch 4,194,303-frequency replay** (`scan.py --full`, `4m6s`, bit-exact match with `positive528.txt`): **zero mathematical, numerical, rounding, or packaging errors found.**
- **§2 actual-vs-coefficient survival bridge:** verified iteration identity $T^i x = \frac{3^{J_i}}{2^i}(x + \sum_{h<i:\,b_h=1} 2^h/3^{J_h+1})$; since $c_i \le c_{i-1}+1$, first failure satisfies $J_i = c_i - 1$ and every prior term is $\le 1/3$ (strictly $< i/3$ since $b_{i-1}=0$), giving $x \le \lfloor i m_i / (3(2^i - m_i)) \rfloor \le 158{,}068$ (attained at the $306/485$ convergent $i=485$). Independently re-checked all $2 \le x \le 158{,}068$ (longest first drop `135`; $x=1$ fails at $i=2$).
- **§3.1 mean-length circular-run bound:** verified exact source composition $U_{uwv} \equiv X_u + 2^l 3^{-a} U_{w 0^s} + 2^n g \pmod{2^N}$, reverse-contiguous cyclic adjacency of $J_g$ and $J_{g+1}$ including wraparound $H-1 \to 0$, CRT shift $0 \le C_u/(3^a 2^N) < 2^{-442}$ (in fact $< 29\cdot 2^{-528}$), and both upper ($\sum M_j^+$) and lower ($\sum (1 - M_j^-)$, where the complement of $J_j^+$ has length $q_j/H - \epsilon$) Vaaler–Selberg Fourier bounds. By $\sum_{j=1}^r \min(c, x_j) \le \min(rc, \sum_j x_j)$, summing over $r$ runs with total size $m \le r 2^{16-b}$ requires only the **mean** run length (zero equal-length assumption), and `end = (2*W - 1)//(3*limit)` in `cuts.py` is exact with $end \le 21{,}845 \ll D$ for all $b \in \{10,\dots,16\}$.
- **§4 conditioning before restoring continuation bits (100-bit zero-exception theorem):** verified directly and tested on `866` small-scale compatible observations with $i > n$. Splitting $R_{i,100} = (k, \omega_{\text{pre}}\omega_{\text{post}})$ at $n=512$ fixes $\ell = J_d$ and all tests on $(d, 512]$ and $(512, i]$ deterministically by compatibility; withholding $\omega_{\text{post}}$ gives $\mathcal{F}$ whose exact $a$-marginal on every translate $I$ is $B_d(a,\ell)/\sum_{a'} B_d(a',\ell)$ by Terras's bijection, and $\mathcal{O} = \mathcal{F} \cap \{V_{16} \in S_{\text{post}}\}$ with $|S_{\text{post}}| = 2^{528-i}$. Bounding the unnormalized signed difference $\Pr_I(V_{16} \in S_+ \mid \mathcal{F}) - \Pr_I(V_{16} \in S_- \mid \mathcal{F})$ before dividing by $\Pr_I(\mathcal{O}\mid\mathcal{F}) > 0$ avoids assuming unchanged posterior weights after observing $\omega_{\text{post}}$ (and also proves every combinatorially compatible $R_{i,100}$ has strictly positive probability on every translate $I$). Maximizing over all $c_d \le \ell \le k$ is strictly conservative; independently confirmed `100` is the exact maximal $L$ passing all `490` strict states under this scan (`L=100`: `0.965936 < 1` at `(512,524,325,ell=325)`; `L=101`: `1.020069` at `(514,524,326,ell=326)`).
- **Direct verification of all 512 triples, run graphs, Theorems 1–4, obstruction & full replay:** independently confirmed `512` triples (`490` strict, `22` ties, `0` ties at $i=512$), direct $\mathbb{Z}/H\mathbb{Z}$ cyclic run count `r = 17,280`, `m = 32,224` at `(512,524,325)` (`cost = 0.016036041482 < 17/1024`), `k = 324` top multiplicities `16,384` and `10,240`, all 10 drop dates matching $c_t = c_{t-1} + 1$, every displayed decimal in Theorems 1–4 and §§2–6 rounded outward safely, `179`-bit explicit obstruction $x = 2^{333}[3^{-333}]_{2^{195}} - 1$ (`527` bits, first drop at `528`), `a = 86` unit-amplitude check across all 17 columns, isolated zip extraction (`SHA256SUMS`, `check.py`, `probes.py`, `small.py` all bit-exact match; bundled `window-finite.md`, `window-sixteen.md`, `deep_suffix_cert.{c,py}` identical), and full `scan.py --full` replay (`EXIT 0`, bit-exact match against `positive528.txt`).


---

## 28. Independent Audit & Full 4,194,303-Frequency Replay of `first-drop/complete/` (Sharp 178-Bit Family & `intervals.py` Bug Catch) (2026-12-30)

- Independently audited all scripts and C kernels in [`collaboration/first-drop/complete/`](first-drop/complete/) (`odd.py`, `odd.c`, `certify.py`, `bounds.py`, `forecast.py`, `lengths.py`, `crosscheck.py`, `intervals.py`, `replay.py`, `kernel.c`), ran **full from-scratch bit-exact replays** of both `odd.py --workers 4` (`1m50s`, bit-exact match against `integer.txt`) and `odd.py --extra` (bit-exact match against `extra.txt`), replayed `certify.py`, `lengths.py` (post-19:29 `local = base.copy()` fix), and `crosscheck.py` (`EXIT 0`, bit-exact matches), and ran an independent adversarial verifier (`audit_complete_178.py`, `EXIT 0`).
- **Verdict on `certify.py` (dyadic $W = 2^{512}$, sharp `178` bits) & `lengths.py` (dyadic $W = 2^n$, $513 \le n \le 526$, sharp $L^* = n - 334$): ALL PASS, ZERO ERRORS.**
  - **Exact binary source phases ($\epsilon = 0$):** verified both the unshifted odd-position formula $X_u \equiv -\sum_{t<M} b_t 2^t 3^{-(J_t+1)} \pmod{2^N}$ (`odd.py`) and the shifted $T^i(x)+1$ zero-position formula $X_u \equiv (2^M 3^{-a} - 1) - \sum_{t<M:\,b_t=0} 2^t 3^{-J_t} \pmod{2^N}$ (`replay.py`/`lengths.py`). Exact 60-digit `Decimal` DP confirms both formulas yield identical moduli to `< 1e-45` across all `124` zero-classes at $h = 1, 13, 4194303$; `integer.txt` vs `columns.txt` match across all `1,984` cells (`124 × 16`) with max relative gap `1.193e-15`; single-frequency `odd.c` buckets `k = 7` (`h = 128`) and `k = 8` (`h = 256`) match 60-digit exact DP to `7.36e-16` and `1.39e-15` across all 124 `z`.
  - **Integer fixed-point budget (`fixed_budget` in `certify.py`):** independently verified 120-bit `roots()` table (actual max error `555.5 / 2^{120} < 4000 / 2^{120}`), 60-bit `angle()` (`1.46 / 2^{60} < 4 / 2^{60}`), phase drift across $\le 4095$ `block` + $\le 255$ `delta` multiplies (`<= 30454 / S < 32768 / S`), normalized convex state induction (`|w^*| + \beta^* = 1`, `e_{334} <= 334 * 32772 / S < 2^{-36}`), `ceil_length` 128-bit Newton termination & no overflow, and `-DEXTRA` non-overflow (`< 2^{113} < 2^{118}`).
  - **Sparse subseries & uncapped weights:** verified exact stride factorization $W_{\text{true}}(h/\text{stride}) = \text{stride}\cdot[2\min(\frac{1}{3h},\frac{1}{H}) + \frac{2}{D}]$ on $v_2(h) \ge 16 - q$ (zero CRT error $\epsilon = 0$), and exact uncapped weight recovery `integer.txt + extra.txt` (`extra` support $h \le 21{,}845 < 22{,}016$).
  - **Propagation & Branch-2 minority bound (`forecast.py`):** verified `cost = min(a, b + (1 - gap)*a)` from first principles ($P_{\text{maj}} - P_{\text{min}} = P_{\mathcal{O}} - 2 P_{\text{min}} \ge [(1 - b) - (1 - \text{gap})(1 + a)] 2^{-(i-n)} = [\text{gap} - (b + (1-\text{gap})a)] 2^{-(i-n)}$, valid even when $a \gg 1$ as at $k = 333$, $z = 1$, $a \approx 19{,}675$), confirmed positivity of $P_{\mathcal{O}}$ automatically, verified $z \ge 1$ whenever $k < 334 = C[528]$, verified exact mode proof at `i = 512` (including `k >= 326` majority $> 1/2 \implies$ unique mode `529`), and verified exact $(L^*+1)$-bit obstruction across all $512 \le n \le 526$.
  - **`lengths.py` small-zero windows:** verified direct Collatz orbits & $T^{334}(x) \equiv 0 \pmod{2^{194}}$ for `z = 1` (`332`) and `z = 2` (`54,943`), confirmed `few_zeros` two-pointer sweep matches naive $O(\text{size}^2)$ sweep identically (points distinct mod $2^{334} \mid 2^j$), and verified `three_zeros` 4096-bin (`127`/`129`-bin) enclosure for $n = 523$ (`local = base.copy()` fix confirmed in 19:29 `lengths.py` & `lengths.txt`).
- **REAL BUG CAUGHT in `intervals.py` (line 65, `n = 512`) — AND VERIFIED 1-LINE FIX:**
  - `intervals.py` line 65 sets `base = (reg if n == 512 else unc).copy()`, using arc-capped `reg` weights (capped at $2A/2^{16}$) at `n = 512`. That cap is valid ONLY for arc lengths $\le 2^{-(j-512)}$ (e.g. $W = 2^{512}$), **NOT** for arbitrary $W \ge 2^{512}$ where $R_j = W \bmod 2^j$ can produce arc length $\alpha = R_j/2^j \approx 1/2$ (Fourier coefficient $1/\pi \gg 2^{-(j-512)}$).
  - **All other steps in `intervals.py` are airtight:** `arbitrary_arcs` exact CDF oscillation $\sup D - \inf D = (\max(am - s p_a) + m - \min(am - s p_a))/(ms)$, `arbitrary_three` 16,384-bin CDF oscillation, unnormalized $W/2^j$ scaling, and `costs[n, k, 0] = costs[n, k, 1]` two-child parent bound.
  - **Verified drop-in fix:** replace line 65 with `base = unc.copy()`, update `top[0]` assertion to `< Q("0.946")`, and update the `k = 325` mode-width assertion to `< Q("0.0173")`. Tested directly: **all `490` strict decisions at `n = 512` still pass** (`0` failed, worst ratio **`0.945667231033 < 0.946`** at `(512, 524, 325)`), and **both modes pass** (`k = 324`: `a = 0.015932164`, `16122.97 > 10403.15`; `k = 325`: `a = 0.017230888`, `21933.44 > 8333.16`; `k >= 326`: majority $> 1/2$). *(Update: Astra clarified that dividing by $\lambda = W/2^{512}$ first actually kept the capped bound valid at $n=512$ since $R_j / W \le 1$, and adopted unrestricted weights throughout Paper 3 anyway.)*


---

## 29. Independent Audit & Full 4,194,303-Frequency Single-Pass Replay of Paper 3 (`first-drop/paper3.md`, `paper3-abstract.md`, `paper3-replay/`) (2026-12-30)

- Independently audited [`paper3.md`](first-drop/paper3.md) (Theorems 1–3, Lemma 4, Proposition 5, Lemma 6, Corollary 7, §§1–8), [`paper3-abstract.md`](first-drop/paper3-abstract.md) (`195` words, well under 300-word limit), and the entire self-contained [`paper3-replay/`](first-drop/paper3-replay/) package (`check.py`, `odd.py`, `odd.c`, `sums.txt`, `check.txt`, `README.md`), plus ran a **full from-scratch 4,194,303-frequency single-pass replay** (`odd.py --workers 4`, `1m29s`, bit-exact match against `sums.txt` SHA-256 `df2e39d9…`): **zero mathematical, numerical, rounding, or formatting errors found.**
- **Proposition 5 (general horizon ceiling):** verified $j_* \le F$, $2^{j_*-1} < 3^K < 2^{j_*}$, $x = 2^K q - 1$ drops first at $j_*$ for $(2^{j_*}-3^K)q > 2^{j_*-K}-1$, and offset $W - 2^n \in [0, 2^n - 1]$ isolates $x$ uniquely mod $2^n$ for $2^n \le W < 2^{n+1}$, giving prob $1$ vs fair $2^{-(j_*-n)} \le 1/4$.
- **Lemma 6 `(11)` (dated first-failure minority bound):** verified exact disjoint partition of $\{\tau \le j\} \cap \mathcal{O}$ by first-failure date $r \in \{i+1,\dots,j\}$ with unrestricted bits after $r$, giving $N_+/S_0 \le p + \sum_{r=i+1}^j f_r \rho_r$ and $(N_- - N_+)/S_0 \ge g - (\rho_i + 2\sum_{r=i+1}^j f_r \rho_r)$, matching `check.py` L186 (`law()` exhaustive word enumeration).
- **§6.1 `(15)` (uncapped backward step $334 \to 333$ & monotone extension):** verified $c_{333} = c_{334} = 211$ (`pop` has `z = 0..122`, `p[334]` has `z = 0..123`, `p[334][z] == pop[z-1] + pop[z]`), exact unnormalized $|G_{333,z}(h)| \le \sum_{b=0}^z |G_{334,b}(h)|$, subtracting `d/D` before summing raw unmodified Fourier sums `f[z,j]` (never tightened direct bounds!), and the monotone inclusion $D(k, j) \subseteq D(k) \subseteq D(328)$ for $k > 328, z \ge 5$ (all included in row `k = 328`'s max over $z \ge 5$).
- **§6.2 (nine-bin histogram for $1 \le z \le 4$ & $W \ge 2B$ partition):** verified $N_I(\mathcal{O}) \ge P_{333,z}$ for $B \le W < 2B$, arc length $W/2^{528} < 8 \cdot 2^{-18}$ intersects at most `9` consecutive $2^{-18}$-bins (cyclic window `check.py` L269–273 exact), four-zero relaxation dropping $i_0 < i_1$ multiplies max 9-bin triple count (`267`, over `5,826,597` triples with exact `r=1,2,3` phases) by $P_{333,1} = 331$ (`267*331*2599 / 490970013 = 0.467833 < 0.468 < 1/2`), and partitioning $W \ge 2B$ into pieces in $[B, 2B)$ preserves strict survival majority on summing.
- **§6.3, Theorem 2 `(2)`–`(3)`, & Corollary 7:** verified exact gain $\max(0, 2d_I - a_I)/S_I(512) = \mathbf{1}\{a_I = d_I = 1\}/S_I(512)$ (since $d_I \le \lceil a_I/2^{16}\rceil \implies 2d_I < a_I$ for all $a_I \ge 3$), exact offset intervals $[W-B, B-1]$ giving $G(W) = (2B-W)_+$ and $[\max(B, W-B), \min(2B-1, W-1)]$ (plus reflection) giving $H(W) = 2(B - |W - 2B|)_+$ (distinct mod $2^N$ whenever positive since $W < 3B < 2^N$), and Corollary 7 transitions at $2B$ and $3B$ (extending to $i \ge 513$ via Theorem 3 at $n = 513$).
- **§7.2–§7.3, tables & full replay:** verified cosine/sine half-angle error ($1/2$-Lipschitz, exact even `//2`), uncapped weight sum $< 23\cdot 2^{49} + D$, every table row & scalar in `paper3.md` safely rounded upward vs `check.txt`, balanced KaTeX, all `7,936` fields of `sums.txt` matching `complete/integer.txt + extra.txt` bit-for-bit, `check.py` bit-exact match with `check.txt`, full `odd.py --workers 4` replay bit-exact match with `sums.txt` (`1m29s`), and isolated [`paper3-review.zip`](first-drop/paper3-review.zip) (`8557c253…`, `SHA256SUMS` + `check.py` all `OK`).













---

## 30. Lean 4.38.0-rc2 Kernel Proof of `Cap 5 122 145` & `99` Unconditional / `142` Conditional Collatz Cycle Runs (`Five122/`) (2026-12-30)

- Formalized and kernel-verified **`Five122.cap5_122 : RunBridge.Cap 5 122 145`** plus standalone cycle corollaries **`Five122.runs_ge_99_at_38`** (`99 ≤ runs p x`, unconditional) and **`Five122.runs_ge_142_at_71`** (`142 ≤ runs p x`, conditional on reachability below $2^{71}$) in [`Five122/`](Five122/) with **zero `sorry`, zero `native_decide`, zero custom axioms, and zero edits to any frozen v1 manuscript or Lean file**.
- **Ping-Pong Bloom-Filter Certificate (`7.3 MB` binary data in `Five122/bin/`):**
  - Parameters: `N = 122, B = 145 (K = 146), T = 3 (G = 4), N' = 124, K' = 143, K2' = 145, P = 268, w = 29 (r = 116)`, with 4 guard bits (`w4 = 33, r4 = 112, span = 29`) for 62-bit register-word sweeping.
  - Resonance elimination (`s3 ≥ 8` with zero exceptions): proved `three_blocks_lt_125` ($a_1 + a_2 + a_3 \le 10 \implies x_3 < 2^{125}$) and `cap2_125_sound` (`Cap 2 125 130` via `checkCap2_125`), eliminating small-$s_3$ periodic $2^{s_3}/3^{s_3}$ bucket resonance and dropping `T_R` max slot count from `305` to `11` (`<< 56` slab capacity).
  - Stage 1 (`12` zero-Mathlib slices): `5 × 1 MB` (`2^{23}`-bit) Bloom filters `B_L` (`26.0%` fill) covering all `2,382,660` `L` tuples (`2,843,755` key intervals).
  - Stage 2 (`16` zero-Mathlib slices + `r_caseAB_ok`): sweeps all `14,043,870` main 4D `R` tuples (+ R-Cases A, B, C) via 62-bit unboxed register words (`99.4%` rejected without 145-bit arithmetic), verifying every `B_L`-surviving residue lies in `T_R` (`107,767` unique 145-bit residues, hashed 18-bit buckets with `drop = 2` + `128 KB` `presR`).
  - Stage 3 (`8` zero-Mathlib slices): probes all `L` key intervals against `T_R` (`417,137` prefilter hits, `12,692` quotient hits, `6,168` `restore5` replays, exact max `145` at `x_122`).
- **Lean 4.38.0-rc2 kernel verification & axioms:**
  - `Five122/Kernel.lean` (`1.1s`), `Loader.lean` (`3.9s`), `Data.lean` (`3.4s`), `Boundary.lean` (`25.0s`), `36` parallel slices (`12m33s` across 12 workers, `37/37 OK`), `Slices.lean` (`0.9s`), `Bridge.lean` (`6.5s`, zero `sorry`), `Complete.lean` (`3.8s`):
    - `'Five122.cap5_122' depends on axioms: [propext, Classical.choice, Quot.sound]`
  - `Five122/Cycle99.lean` (`4m34s`, `0` warnings, `0` errors; builds `early21 : Plan (306*122) 21 2155`, uses full 122-bit `W` height in `k4`, `b = 109` in `oddCount_lt`, and prepends existing 3-run `block6261` before `highRestart 29` at the 5847-bit restart):
    - `'Five122.runs_ge_99_at_38' depends on axioms: [propext, Classical.choice, Quot.sound]`
    - `'Five122.runs_ge_142_at_71' depends on axioms: [propext, Classical.choice, Quot.sound]`
- **Frozen `paper/` SHA-256 verified untouched:** `runs.md` `7b19ccce…`, `abstract.md` `cb9b3105…`, `window.md` `c28fe192…`, `window-abstract.md` `d6ac5594…`.

---

## 31. Independent Audit of the Paper 4 Suite (`paper4.md`, `three.md`, `two.md`, `local.md`, `recurrence.md`, `density.md`, `branches.md`) & 8-Mark Obstruction Analysis (2026-12-30)

- Independently audited all **seven** Paper 4 working manuscripts and all **seven** standalone Python checkers in [`first-drop/paper4/`](first-drop/paper4/) (`paper4.md` SHA-256 prefix `9e9750c23c88`, `priority.md`, `three.md`, `two.md`, `local.md`, `recurrence.md`, `density.md`, `branches.md`; zero heavy compute, single-core checks only): **all seven checkers (`check.py`, `three.py`, `two.py`, `local.py`, `recurrence.py`, `density.py`, `branches.py`) run cleanly and match their saved `.txt` transcripts bit-for-bit (`0` diffs), all main theorems are mathematically airtight, and one minor intermediate inequality slip was caught in `three.md` §5 with a verified one-line fix.**
- **1. `paper4.md` §§1–5 (answering `priority.md` Referee Questions 2, 3, 5):**
  - **§1.1:** Cutoff $H_j$ exact ($A_r = c_r - 1$ at first failure, $b_{r-1}=0$, each summand $2^i 3^{-A_{i+1}} \le 1/3$, sum $< r/3$).
  - **§2.1 (Referee Q2):** Confirmed $1/3 \le b/R \le 1-\eta/2$ (in fact $m \ge \frac{\eta}{1-\alpha}N \implies b/R > 0.593$ and $1-b/R \ge 3\eta/4$); `0↔1` swap injection gives $\Pr(1) \ge b/R$; both `1110` and `1101` stay legal from any admissible entrance ($3\alpha < 2, 4\alpha < 3$); first-intersection tail exchange works for **any** moving lower barrier $c_t$ (discrete IVT guarantees a first meeting time $t_* \ge s+1$, tail swap preserves $A_t \ge c_t$, and $t_*$ stays the first meeting time so it is an involution/injection); strict right-to-left minima Raney cyclic rotation bound gives $\ge (q-\alpha)/(1-\alpha) \ge 1/2$ and $\delta_\eta = \eta/216$.
  - **§2.2 (Referee Q3):** Confirmed first macroscopic bad run starts at $u = o(N)$ (fixed $g \le G$ good groups split $\{0,\dots,M-1\}$ into $g+1$ bad runs; compactness of $[0,\eta/16]^{g+1}$ extracts convergent $\ell_j/N \to \theta_j$ with $\sum \theta_j = \eta/16 > 0$; choosing minimal $j_*$ with $\theta_{j_*} > 0$ gives $u = o(N)$, $e_u = o(N)$, $D = N - o(N)$); consecutive bad-group integer equality $r_i = 3^b r_{i+1}$ exact since $(16+81)/128 = 97/128 < 1$; 2D $S$-adic Subspace Theorem over $\{\infty, 2, 3\}$ valid (for fixed $f \ne 0$, $\gcd(Z,f) \mid |f|$ is bounded, so primitivity holds up to $O_f(1)$ scaling).
  - **§2.3 & §3:** Switch displacement $-2^{4i+2} 3^{-e_i} \pmod{2^N}$, $\lambda = \cos(\pi/128)$, supermartingale $\lambda^{V_i}\rho^{-G_i}$ with $\min G_M$ independent of $(m,\ell)$ (hence uniform over $(m,\ell)$), Erdős–Turán, $\eta = \epsilon/2 < (1-\alpha)/2 < 1/4$ automatic, and $1^K 0^{J-K}$ converse all exact.
- **2. `three.md` §§2–5 (Referee Q5 & one intermediate-inequality catch in §5):**
  - **§3 (Appell identity `(1)` & Lemma 4 / Referee Q5):** Confirmed counting proof of $\sum_{b\ge0} a_b x^b (1+x)^{d_b} = 1/(1+x)$ in $\mathbb{F}_2[[x]]$. Confirmed Lemma 4's substitution injectivity on half-open width-1 strips in $K[y][[x]]$ (well-defined coefficientwise; least $x$-exponent $i_0$ has a unique integer $j_0 \in (\beta i_0 - a - 1, \beta i_0 - a]$, giving $[x^{i_0}]H(x,1+x) = c \ne 0$): both uses ($U \ne 0$ via $Q(0)\ne 0$, and $UF = V$ via $[-l,1-u)+[l,u] \subseteq [0,1)$), finite prefix removal ($P(x)$ fixed of degree $\le \gamma B$), and Laurent iteration $(1+E)F = G$ are airtight.
  - **Catch in `three.md` §5 (`gamma B' + s q < q^2`):** In $\gamma B' + s q \le (9/4)\gamma q + 2w(\gamma+1)q^2 < q^2$, using $s = \lceil 2qw \rceil \le 2qw + 1$ leaves an extra $+q$ from the second $sq$ term: the true upper bound is $((9/4)\gamma + 1)q - 8\gamma + 2w(\gamma+1)q^2$. With the crude bounds $3^5 < 2^8$ ($\gamma < 8/5$) and $3^{17} < 2^{27}$ ($2w < 6/17$) cited there, this evaluates to $q^2 + 18.26 > q^2$ at $q = 48$ (and drops below $q^2$ from $q = 53$ onward, $-0.33$). **Verified 1-line fix:** replace $3^{17} < 2^{27}$ with $3^{41} < 2^{65}$ ($\gamma < 65/41, 2w < 14/41$), giving $\le q^2 - 63.47 < q^2$ for **all** $q \ge 48$. The theorem (`B <= b <= q^2`) and all other §5 steps (`||i*beta|| > 1/(2q)`, $\dim U \ge (1-w)q - 4$, $lq - \beta B - 6 > 0$, $b_0 \le \gamma B'$, $s$-step descent) hold unchanged.
- **3. `two.md` (§§1–5.1), `local.md` (§§1–4), & `recurrence.md` (§§1–4):**
  - **`two.md`:** Verified `(1)` (including 3-step completions `110`, `100`, `010`, `000` over $f_{b+1} - (f_b - 1) = 3$), Crossing test ($\ge 2$ disagreement runs of length $\ge 2$), char-2 logarithmic derivative `(2)` $X/(1+X+Y) = \partial G/G + \partial E/E$ and weight-interval factor finiteness, `5/32` 64-cycle bound ($b_2 \ge 4, b_3 + b_5 \ge b_8 \ge 16$), forced `(0,1,1,1,1,1)` pattern, and `1/8` exact mixed-cell tie consequence. **Independent open-interval union sweep of `two.md` §3 finite cover** (building all `590,508` / `590,502` scaled open arcs directly, checking `lo < 0 < hi` and strict overlap `lo < cur_hi` at every step so no closed singleton gap can hide) independently confirmed zero gaps on $[0, 13{,}619{,}200]$ for both $\sigma = \pm 1$.
  - **`local.md`:** Verified 27-edge zero-sum subcycle criterion `(2)` ($P = \{-1,3,7,11,15,19,23,27\}$ all touch $\{0,\dots,27\}$; $|I| \le M$ gives disjoint placements), compact rule `(3)` ($C_3 = \{0,1,4,7\}$, $C_1 = \{0,1,2,3,5,7\}$, $C_3 + 1 \subseteq C_1$), 64 eight-mark sets, and TV bound `(4)`.
  - **`recurrence.md`:** Verified both simultaneous adjustments (§2.1 & §2.2, including exact cancellation of $d_j$ in $3^{3q-3+e_j-d_j}\cdot 3^{d_j-(3q-3)} = 3^{e_j}$), reverse barrier `(2)` $3^w \le 3\cdot 2^s$ invariance under inserting `(3, 5)` copies ($27/32 < 1$), determinant-3 $(p, q)$ bounds for all $i \ge 10000$, and §3 denominator-`7153` ceiling proof (`899^{12} > 300^{12}\cdot 2^{19}`, bit-lifting $N + 2^l \mapsto y - 3^a$).
- **4. `density.md` & `branches.md` (independent from-scratch reconstruction of sign graphs and block identities):**
  - **`density.md`:** Verified `(1)`–`(2)` indicator $I_n = c_{n+3} - c_{n+1} - 1$, spacing strictly $3$ or $5$ with natural density $2\alpha - 1$, `(3)`–`(5)` common vote $F_a(x)$, zero-sum `(4)`, jump $2C_j = \ell_{j+\sigma} - \ell_j$, Rules 1–4, 8 disjoint representatives per stage on $[x-141, x-30]$, reverse barrier `(6)`, and $n \ge 17000 \implies k \ge 10626, p \ge 0, q \ge 32$. **Independent from-scratch forward-iteration reconstruction** (without using `A_s` or any function from `density.py`) verified all `12/12` `(ending, shift)` sign graphs reach Rule 4 contradiction on both pivot branches.
  - **`branches.md`:** Verified 3-start entrance through step `19530` (window `[63, 101]`, 8 placements per stage), prefix-free 2-adic injectivity ($v_2(V_1 - V_2) = T_{\mathrm{pre}} + v_2(W_1 - W_2) < T$) and placement disjointness mod $2^m$ ($19530 \le v_2(x(V_1)-x(V_2)) < m$ with $|j_1-j_2| \le 39 < 2^{19530}$), cyclic minimum-height rotation lemma (works for either sign of $\Delta_{\mathrm{tot}}$, preserving boundary height $> 3$ and within-block dip $> -3$), `(1)` mod-6 balancing, and rational rate bound `0.142965139 > 1/7`. **Independent from-scratch reconstruction** verified all `7` block identities, `21` prefix-free pairs, dip bounds, and all `4/4` 3-mark sign graphs.
- **5. New diagnostics on the open 8-mark / two-bit problem (`local.md` §4 & `recurrence.md` §3):**
  - **8 marks is minimal even for `s = 1, 7` (`|C_1| = 6`) and full non-consecutive sign/jump systems:** Exhaustively tested all 4-, 5-, 6-, and 7-mark sets under the full connected-component + vertex-zero-sum + edge-zero-sum + exact-jump linear feasibility system: `UNSAT` never occurs below 8 marks (for 7 marks at `s = 1`, the singleton class leaves 2 holes at distance 8 mod 32, splitting $\mathbb{Z}/32$ into components of sizes 8 and 24, both containing full edges of every mod-4 class, so $F_t(x_0)$ can always be shifted to satisfy every sign constraint).
  - **Scaling of `recurrence.md` §3's two open avenues:** (a) Exhaustive sieving of $D = 7153\cdot 3^k$ for $k = 1, 2, 3$ (`max_j = 220`) still gives `max = 6` (all at $3 \mid r$); exact DP of positive preimages $W(k)/3^k$ shows the 8-way birthday expectation $B_k \mu_k^8 / 8! \sim (1.933)^k$ dips to $10^{-12.3}$ at $k = 30$ before crossing $1$ around $k \approx 90\text{–}100$. Pure $D = 3^K$ (`K = 1..10`) into `{-1,-5,-17}` gives `max = 3`. (b) Sieving `(7,11)`, `(9,14)`, `(11,17)`, `(12,19)`, `(14,22)` and divisors `5137`, `8059`, `3013`, `5*7153`, `7*7153` (`max <= 6`) revealed the empirical preimage law $\mu_{\mathrm{total}}(A, L) \approx 1.7 (2^L/D) \mu_{\mathrm{cycle}}(A, L)$, identifying the next upper convergent **`(53, 84)`** ($D_{53} = 3^{53} - 2^{84} \approx 4.04\times 10^{22}$, $2^{84}/D_{53} = 478.4$, determinant `1` against `(41, 65)`) as the first larger denominator with abundant 8-mark heads (`E[>=8] ~ 2.5e10`), though 76-bit space is beyond naive sieving. (c) Proved that a fixed high-height $t_0$-step prefix cancels identically in the affine formula ($-(x-j_r) \le |c_*| + S_T$), and that persistent failure of both 2-bit tests leaves free $a_b$-density $\beta \approx 0.585$ vs Lemma 4's threshold $1-\beta \approx 0.415$.
- **Frozen `paper/` SHA-256 verified untouched:** `runs.md` `7b19ccce…`, `abstract.md` `cb9b3105…`, `window.md` `c28fe192…`, `window-abstract.md` `d6ac5594…`.
