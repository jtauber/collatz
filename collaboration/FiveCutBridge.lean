import FiveTileSound
import HeightProfile
import CapBridge

/-!
# Bridge from `FiveTile` to `RunBridge.Five74`, `RunBridge.FiveCut`, and `RunBridge.Five123`

Connects `FiveTile.certify_five_wl_of_groups` / `FiveTile.certify_five_cut_of_groups` directly into
the three five-run target propositions in `HeightProfile.lean` and `FiveRoute.lean`:
- `FiveTile.certify_Five74_of_groups` / `FiveTile.certify_Five74` → `RunBridge.Five74`
  (`C = 1, c3 = 0, B = 74, K = 90, wl = RunBridge.highFive`)
- `FiveTile.certify_FiveCut_of_groups` / `FiveTile.certify_FiveCut` → `RunBridge.FiveCut`
  (`C = 9, c3 = 2, B = 119, K = 145, wl = []`)
- `FiveTile.certify_Five123_of_groups` / `FiveTile.certify_Five123` → `RunBridge.Five123`
  (`C = 1, c3 = 0, B = 123, K = 145, wl = [RunBridge.outlier]`)

Includes:
- Zero-cost `cap2_74 : RunBridge.Cap 2 74 84` from `FullModulus.tight79`
- Verified real `Five74` tail, all 14 headers, and full group 13 (`k0 ∈ [69..74]`)
- Verified real `FiveCut` tail and all 16 headers
- Sharp end-to-end kernel demos (`B = 12`, fractional `9 * 2^10` mixed whole + `m1`-sliced,
  fractional `9 * 2^12`), whitelist demos (`[1819, 3639, 4095]` and `[9663, 19327]`),
  and planted counterexamples (confirming rejection when `K` is dropped or any witness is omitted).
-/
namespace FiveTile
open Cycles Terras Finset RunBridge

set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

/-! ### Pair-cap helper and `Cap`-based general wrappers -/

/-- Convert `FullModulus.checkPair B (P2 + 1) = true` directly to `RunBridge.Cap 2 B P2`. -/
theorem cap2_of_checkPair {B P2 : ℕ} (hc : FullModulus.checkPair B (P2 + 1) = true) :
    RunBridge.Cap 2 B P2 := by
  rw [RunBridge.cap_iff_runs]
  intro y j hy hs
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.zero_add, Nat.add_zero]
  exact Nat.le_of_lt_succ (FullModulus.two_runs hc hy hs)

/-- `Cap 2 74 84` for free from the already-verified `FullModulus.tight79`. -/
theorem cap2_74 : RunBridge.Cap 2 74 84 := by
  have h79 : RunBridge.Cap 2 79 84 := cap2_of_checkPair FullModulus.tight79
  intro x hx hs
  exact h79 x hx (hs.trans (by decide : (2 : ℕ) ^ 74 < 2 ^ 79))

/-- General whitelist certification from `RunBridge.Cap 2/3/4` at any covering power `2 ^ B'`. -/
theorem certify_five_wl_of_groups_caps {wl : List ℕ} {C B B' K G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G) (hB' : C * 2 ^ B ≤ 2 ^ B')
    (hP2 : RunBridge.Cap 2 B' P2) (hP3 : RunBridge.Cap 3 B' P3) (hP4 : RunBridge.Cap 4 B' P4)
    (hTail : checkTail wl C B K fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared wl C B K G P2 P3 P4 i) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K ∨ x ∈ wl :=
  certify_five_wl_of_groups hG
    (fun x hx hs => hP2 x hx (hs.trans_le hB'))
    (fun x hx hs => hP3 x hx (hs.trans_le hB'))
    (fun x hx hs => hP4 x hx (hs.trans_le hB'))
    hTail hGroups

/-- Whole-table whitelist certification from `RunBridge.Cap 2/3/4` at any covering power `2 ^ B'`. -/
theorem certify_five_wl_of_caps {wl : List ℕ} {C c3 B B' K L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G) (hB' : C * 2 ^ B ≤ 2 ^ B')
    (hP2 : RunBridge.Cap 2 B' P2) (hP3 : RunBridge.Cap 3 B' P3) (hP4 : RunBridge.Cap 4 B' P4)
    (hTail : checkTail wl C B K fuel = true)
    (hGroups : (List.range G).all (groupFive wl C c3 B K L G P2 P3 P4 fuel batchLog) = true) :
    ∀ x : ℕ, x % 2 = 1 → x < C * 2 ^ B → RunBridge.count 5 x ≤ K ∨ x ∈ wl :=
  certify_five_wl hG
    (fun x hx hs => hP2 x hx (hs.trans_le hB'))
    (fun x hx hs => hP3 x hx (hs.trans_le hB'))
    (fun x hx hs => hP4 x hx (hs.trans_le hB'))
    hTail hGroups

/-! ### Public bridge theorems for `RunBridge.Five74`, `RunBridge.FiveCut`, and `RunBridge.Five123` -/

/-- Certify `RunBridge.Five74` from per-group / `m1`-sliced `FiveTile` clearances. -/
theorem certify_Five74_of_groups {G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G)
    (hP2 : RunBridge.Cap 2 74 P2) (hP3 : RunBridge.Cap 3 74 P3) (hP4 : RunBridge.Cap 4 74 P4)
    (hTail : checkTail RunBridge.highFive 1 74 90 fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared RunBridge.highFive 1 74 90 G P2 P3 P4 i) :
    RunBridge.Five74 := by
  intro x hx hs hgt
  have hxs : x < 1 * 2 ^ 74 := by simpa only [one_mul] using hs
  rcases certify_five_wl_of_groups_caps (B' := 74) hG (by simp) hP2 hP3 hP4 hTail hGroups x hx hxs with h | h
  · omega
  · exact h

/-- Certify `RunBridge.Five74` from a whole `FiveTile` table. -/
theorem certify_Five74 {L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G)
    (hP2 : RunBridge.Cap 2 74 P2) (hP3 : RunBridge.Cap 3 74 P3) (hP4 : RunBridge.Cap 4 74 P4)
    (hTail : checkTail RunBridge.highFive 1 74 90 fuel = true)
    (hGroups : (List.range G).all
      (groupFive RunBridge.highFive 1 0 74 90 L G P2 P3 P4 fuel batchLog) = true) :
    RunBridge.Five74 := by
  simp only [List.all_eq_true, List.mem_range] at hGroups
  exact certify_Five74_of_groups hG hP2 hP3 hP4 hTail fun i hi =>
    fiveGroupCleared_of_group (hGroups i hi)

/-- Certify `RunBridge.FiveCut` (`x < 9 * 2^119 → count 5 x ≤ 145`) from per-group / `m1`-sliced clearances. -/
theorem certify_FiveCut_of_groups {B' G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G) (hB' : 9 * 2 ^ 119 ≤ 2 ^ B')
    (hP2 : RunBridge.Cap 2 B' P2) (hP3 : RunBridge.Cap 3 B' P3) (hP4 : RunBridge.Cap 4 B' P4)
    (hTail : checkTail [] 9 119 145 fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared [] 9 119 145 G P2 P3 P4 i) :
    RunBridge.FiveCut :=
  certify_five_cut_of_groups hG
    (fun x hx hs => hP2 x hx (hs.trans_le hB'))
    (fun x hx hs => hP3 x hx (hs.trans_le hB'))
    (fun x hx hs => hP4 x hx (hs.trans_le hB'))
    hTail hGroups

/-- Certify `RunBridge.FiveCut` from a whole `FiveTile` table. -/
theorem certify_FiveCut {B' L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G) (hB' : 9 * 2 ^ 119 ≤ 2 ^ B')
    (hP2 : RunBridge.Cap 2 B' P2) (hP3 : RunBridge.Cap 3 B' P3) (hP4 : RunBridge.Cap 4 B' P4)
    (hTail : checkTail [] 9 119 145 fuel = true)
    (hGroups : (List.range G).all
      (groupFive [] 9 2 119 145 L G P2 P3 P4 fuel batchLog) = true) :
    RunBridge.FiveCut := by
  simp only [List.all_eq_true, List.mem_range] at hGroups
  exact certify_FiveCut_of_groups hG hB' hP2 hP3 hP4 hTail fun i hi =>
    fiveGroupCleared_of_group (hGroups i hi)

/-- Certify `RunBridge.Five123` (`x < 2^123 → 145 < count 5 x → x = outlier`) from per-group clearances. -/
theorem certify_Five123_of_groups {G P2 P3 P4 fuel : ℕ}
    (hG : 0 < G)
    (hP2 : RunBridge.Cap 2 123 P2) (hP3 : RunBridge.Cap 3 123 P3) (hP4 : RunBridge.Cap 4 123 P4)
    (hTail : checkTail [RunBridge.outlier] 1 123 145 fuel = true)
    (hGroups : ∀ i < G, FiveGroupCleared [RunBridge.outlier] 1 123 145 G P2 P3 P4 i) :
    RunBridge.Five123 := by
  intro x hx hs hgt
  have hxs : x < 1 * 2 ^ 123 := by simpa only [one_mul] using hs
  rcases certify_five_wl_of_groups_caps (B' := 123) hG (by simp) hP2 hP3 hP4 hTail hGroups x hx hxs with h | h
  · omega
  · simpa using h

/-- Certify `RunBridge.Five123` from a whole `FiveTile` table. -/
theorem certify_Five123 {L G P2 P3 P4 fuel batchLog : ℕ}
    (hG : 0 < G)
    (hP2 : RunBridge.Cap 2 123 P2) (hP3 : RunBridge.Cap 3 123 P3) (hP4 : RunBridge.Cap 4 123 P4)
    (hTail : checkTail [RunBridge.outlier] 1 123 145 fuel = true)
    (hGroups : (List.range G).all
      (groupFive [RunBridge.outlier] 1 0 123 145 L G P2 P3 P4 fuel batchLog) = true) :
    RunBridge.Five123 := by
  simp only [List.all_eq_true, List.mem_range] at hGroups
  exact certify_Five123_of_groups hG hP2 hP3 hP4 hTail fun i hi =>
    fiveGroupCleared_of_group (hGroups i hi)

/-! ### Live verified pieces of the real `Five74` and `FiveCut` targets -/

/-- Real `Five74` tail (`k0 > 74` has no odd `x < 2^74`). -/
theorem five74_tail : checkTail RunBridge.highFive 1 74 90 160 = true := by
  decide +kernel

/-- Real `Five74` headers + Subcases `3a` and `3b` for all 14 groups (`L = 10, G = 14`). -/
theorem five74_headers_G14 :
    (List.range 14).all (groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160) = true := by
  decide +kernel

/-- Real `Five74` full group 13 (`k0 ∈ [69..74]`), kernel-verified end-to-end. -/
theorem five74_g13 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 13 :=
  fiveGroupCleared_of_group (L := 10) (c3 := 0) (fuel := 160) (batchLog := 3) (by decide +kernel)

/-- Real `FiveCut` tail (`k0 > 119`, all odd `x < 9 * 2^119` with `2^120 ∣ x + 1`). -/
theorem fiveCut_tail : checkTail [] 9 119 145 256 = true := by
  decide +kernel

/-- Real `FiveCut` headers + Subcases `3a` and `3b` for all 16 groups (`L = 12, G = 16`). -/
theorem fiveCut_headers_G16 :
    (List.range 16).all (groupFiveHeader [] 9 2 119 145 12 16 128 136 142 256) = true := by
  decide +kernel

/-! ### End-to-end sharp kernel demos, whitelist demos, and planted counterexamples -/

private theorem cap2_14 : RunBridge.Cap 2 14 18 :=
  cap2_of_checkPair (by decide +kernel)

private theorem cap3_14 : RunBridge.Cap 3 14 21 :=
  Top2p.certify_cap3 (L := 10) (G := 14) (P := 18) (by decide)
    (by decide +kernel) (by decide +kernel)

private theorem cap4_14 : RunBridge.Cap 4 14 23 :=
  QuadRect.certify_cap4 (L := 12) (G := 14) (P3 := 21) (by decide) cap3_14
    (by decide +kernel)

private theorem cap2_16 : RunBridge.Cap 2 16 19 :=
  cap2_of_checkPair (by decide +kernel)

private theorem cap3_16 : RunBridge.Cap 3 16 22 :=
  Top2p.certify_cap3 (L := 10) (G := 16) (P := 19) (by decide)
    (by decide +kernel) (by decide +kernel)

private theorem cap4_16 : RunBridge.Cap 4 16 25 :=
  QuadRect.certify_cap4 (L := 12) (G := 16) (P3 := 22) (by decide) cap3_16
    (by decide +kernel)

/-- Sharp 5-run cap at `B = 12`: `∀ x < 2^12, count 5 x ≤ 23`. -/
theorem demo_five_12 : RunBridge.Cap 5 12 23 := by
  intro x hx hs
  have h := certify_five_wl_of_caps (wl := []) (C := 1) (c3 := 0) (B := 12) (B' := 14)
    (K := 23) (L := 8) (G := 6) (P2 := 18) (P3 := 21) (P4 := 23) (fuel := 64) (batchLog := 2)
    (by decide) (by decide) cap2_14 cap3_14 cap4_14 (by decide +kernel) (by decide +kernel)
    x hx (by simpa only [one_mul] using hs)
  rcases h with h | h
  · exact h
  · cases h

theorem witness_1819 :
    1819 % 2 = 1 ∧ 1819 < (2 : ℕ) ^ 12 ∧ RunBridge.count 5 1819 = 23 := by
  decide +kernel

/-- Exact sharpness at `B = 12`: `Cap 5 12 K ↔ 23 ≤ K`. -/
theorem sharp_five_12 {K : ℕ} : RunBridge.Cap 5 12 K ↔ 23 ≤ K := by
  constructor
  · intro h
    exact witness_1819.2.2.symm.trans_le (h _ witness_1819.1 witness_1819.2.1)
  · exact fun h x hx hs => (demo_five_12 x hx hs).trans h

/-- End-to-end whitelist certification at `B = 12, K = 22` (exact analogue of `RunBridge.Five74`):
every odd `x < 2^12` with `22 < count 5 x` lies in `[1819, 3639, 4095]`. -/
theorem demo_five_12_whitelist :
    ∀ x : ℕ, x % 2 = 1 → x < 2 ^ 12 → 22 < RunBridge.count 5 x → x ∈ ([1819, 3639, 4095] : List ℕ) := by
  intro x hx hs hgt
  have h := certify_five_wl_of_caps (wl := [1819, 3639, 4095]) (C := 1) (c3 := 0) (B := 12) (B' := 14)
    (K := 22) (L := 8) (G := 6) (P2 := 18) (P3 := 21) (P4 := 23) (fuel := 64) (batchLog := 2)
    (by decide) (by decide) cap2_14 cap3_14 cap4_14 (by decide +kernel) (by decide +kernel)
    x hx (by simpa only [one_mul] using hs)
  rcases h with h | h
  · omega
  · exact h

/-- Planted counterexample 1: empty whitelist at `B = 12, K = 22` is rejected by group 0 (`1819` has `k0 = 2`). -/
theorem counterexample_five_12_empty_wl :
    groupFive [] 1 0 12 22 8 6 18 21 23 64 2 0 = false := by
  decide +kernel

/-- Planted counterexample 2: omitting `1819` from `[1819, 3639, 4095]` is rejected by group 0. -/
theorem counterexample_five_12_missing_1819 :
    groupFive [3639, 4095] 1 0 12 22 8 6 18 21 23 64 2 0 = false := by
  decide +kernel

/-- Planted counterexample 3: omitting `4095` is rejected by group 5 (`4095` has `k0 = 12`). -/
theorem counterexample_five_12_missing_4095 :
    groupFive [1819, 3639] 1 0 12 22 8 6 18 21 23 64 2 5 = false := by
  decide +kernel

/-- Mixed whole-group + `m1`-sliced fractional cutoff (`9 * 2^10`): group 0 split into two `m1`-slices. -/
theorem demo_five_9_10_mixed :
    ∀ x : ℕ, x % 2 = 1 → x < 9 * 2 ^ 10 → RunBridge.count 5 x ≤ 23 := by
  have hdr0 : groupFiveHeader [] 9 2 10 23 8 5 18 21 23 64 0 = true := by decide +kernel
  have sl0a : groupFiveSlice [] 9 2 10 23 8 5 18 21 23 64 2 0 1 8 = true := by decide +kernel
  have sl0b : groupFiveSlice [] 9 2 10 23 8 5 18 21 23 64 2 0 9 9 = true := by decide +kernel
  have g0 : FiveGroupCleared [] 9 10 23 5 18 21 23 0 :=
    fiveGroupCleared_of_slices hdr0 fun m1 hm1 hm2 => by
      by_cases h : m1 ≤ 8
      · exact ⟨1, 8, hm1, by omega, sl0a⟩
      · exact ⟨9, 9, by omega, by omega, sl0b⟩
  have rest : (List.range 4).all (fun i => groupFive [] 9 2 10 23 8 5 18 21 23 64 2 (i + 1)) = true := by
    decide +kernel
  simp only [List.all_eq_true, List.mem_range] at rest
  refine certify_five_cut_of_groups (G := 5) (P2 := 18) (P3 := 21) (P4 := 23) (fuel := 64) (by decide)
    (fun x hx hs => cap2_14 x hx (hs.trans_le (by decide)))
    (fun x hx hs => cap3_14 x hx (hs.trans_le (by decide)))
    (fun x hx hs => cap4_14 x hx (hs.trans_le (by decide)))
    (by decide +kernel) ?_
  intro i hi
  cases i with
  | zero => exact g0
  | succ i => exact fiveGroupCleared_of_group (rest i (by omega))

/-- Planted counterexample 4: `9 * 2^10` at `K = 22` fails tail check (`4095 = 4 * 2^10 - 1` has `k0 = 12 > 10`). -/
theorem counterexample_five_9_10_tail :
    checkTail [] 9 10 22 64 = false := by
  decide +kernel

/-- Sharp fractional cutoff at `9 * 2^12`: `∀ x < 9 * 2^12, count 5 x ≤ 26`. -/
theorem demo_five_9_12 :
    ∀ x : ℕ, x % 2 = 1 → x < 9 * 2 ^ 12 → RunBridge.count 5 x ≤ 26 := by
  intro x hx hs
  have h := certify_five_wl_of_caps (wl := []) (C := 9) (c3 := 2) (B := 12) (B' := 16)
    (K := 26) (L := 8) (G := 6) (P2 := 19) (P3 := 22) (P4 := 25) (fuel := 64) (batchLog := 2)
    (by decide) (by decide) cap2_16 cap3_16 cap4_16 (by decide +kernel) (by decide +kernel) x hx hs
  rcases h with h | h
  · exact h
  · cases h

theorem witness_9663 :
    9663 % 2 = 1 ∧ 9663 < 9 * (2 : ℕ) ^ 12 ∧ RunBridge.count 5 9663 = 26 := by
  decide +kernel

/-- Exact sharpness at `9 * 2^12`: `(∀ x < 9 * 2^12, count 5 x ≤ K) ↔ 26 ≤ K`. -/
theorem sharp_five_9_12 {K : ℕ} :
    (∀ x : ℕ, x % 2 = 1 → x < 9 * 2 ^ 12 → RunBridge.count 5 x ≤ K) ↔ 26 ≤ K := by
  constructor
  · intro h
    exact witness_9663.2.2.symm.trans_le (h _ witness_9663.1 witness_9663.2.1)
  · exact fun h x hx hs => (demo_five_9_12 x hx hs).trans h

/-- Fractional cutoff + whitelist together at `9 * 2^12, K = 25`:
every odd `x < 9 * 2^12` with `25 < count 5 x` lies in `[9663, 19327]`. -/
theorem demo_five_9_12_whitelist :
    ∀ x : ℕ, x % 2 = 1 → x < 9 * 2 ^ 12 → 25 < RunBridge.count 5 x → x ∈ ([9663, 19327] : List ℕ) := by
  intro x hx hs hgt
  have h := certify_five_wl_of_caps (wl := [9663, 19327]) (C := 9) (c3 := 2) (B := 12) (B' := 16)
    (K := 25) (L := 8) (G := 6) (P2 := 19) (P3 := 22) (P4 := 25) (fuel := 64) (batchLog := 2)
    (by decide) (by decide) cap2_16 cap3_16 cap4_16 (by decide +kernel) (by decide +kernel) x hx hs
  rcases h with h | h
  · omega
  · exact h

/-- Planted counterexample 5: fractional `9 * 2^12` at `K = 25, wl = []` is rejected by group 2 (`9663` has `k0 = 6`). -/
theorem counterexample_five_9_12 :
    groupFive [] 9 2 12 25 8 6 19 22 25 64 2 2 = false := by
  decide +kernel

#print axioms cap2_of_checkPair
#print axioms cap2_74
#print axioms certify_Five74_of_groups
#print axioms certify_Five74
#print axioms certify_FiveCut_of_groups
#print axioms certify_FiveCut
#print axioms certify_Five123_of_groups
#print axioms certify_Five123
#print axioms five74_tail
#print axioms five74_headers_G14
#print axioms five74_g13
#print axioms fiveCut_tail
#print axioms fiveCut_headers_G16
#print axioms demo_five_12
#print axioms sharp_five_12
#print axioms demo_five_12_whitelist
#print axioms demo_five_9_10_mixed
#print axioms demo_five_9_12
#print axioms sharp_five_9_12
#print axioms demo_five_9_12_whitelist
end FiveTile
