import Top2pCap
import QuadRectSound

/-!
# Bridge from `QuadRect` to `RunBridge.Cap 4` (companion to `Top2pCap`)

Reuses `RunBridge.cap_iff_runs` and `Top2p.cap3_iff_upper` from `Top2pCap.lean`
to connect `QuadRect.certify_quad_upper` and `QuadRect.certify_quad_upper_of_groups`
directly into `RunBridge.Cap 4 B K`. Includes a mixed whole-group + `m1`-sliced
`B = 18` certificate (`mixed_cap4_18`) and exact sharpness `Cap 4 18 K ↔ 32 ≤ K`
witnessed by `x = 159487` (climbs `8, 3, 13, 8`).
-/
namespace QuadRect
open Cycles Terras Finset RunBridge

private lemma v2_eq {k t : ℕ} (ht : t % 2 = 1) : padicValNat 2 (2 ^ k * t) = k := by
  have hn : t ≠ 0 := by omega
  have hd : ¬ 2 ∣ t := by rw [Nat.dvd_iff_mod_eq_zero]; omega
  exact congrArg Prod.fst (Nat.maxPowDvdDiv_of_pow_mul_eq (by positivity : 2 ^ k * t ≠ 0) rfl hd)

theorem cap4_iff_upper {B K : ℕ} :
    RunBridge.Cap 4 B K ↔
      ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
        klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) ≤ K := by
  rw [RunBridge.cap_iff_runs]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.zero_add, Nat.add_zero]

theorem cap4_of_upper {B K : ℕ}
    (h : ∀ {y j : ℕ}, y % 2 = 1 → start y j < 2 ^ B →
      klen y j + klen y (j + 1) + klen y (j + 2) + klen y (j + 3) ≤ K) :
    RunBridge.Cap 4 B K :=
  cap4_iff_upper.mpr h

/-- Certify `RunBridge.Cap 4 B K` from `RunBridge.Cap 3 B P3` and a `QuadRect` table. -/
theorem certify_cap4 {B K L G P3 : ℕ} (hg : 0 < G)
    (h3 : RunBridge.Cap 3 B P3)
    (rows : (List.range G).all (groupQuadRect B (K + 1) L G P3) = true) :
    RunBridge.Cap 4 B K :=
  cap4_of_upper (certify_quad_upper hg (Top2p.cap3_iff_upper.mp h3) rows)

/-- Certify `RunBridge.Cap 4 B K` from `RunBridge.Cap 3 B P3` and per-group / `m1`-sliced clearances. -/
theorem certify_cap4_of_groups {B K G P3 : ℕ} (hg : 0 < G)
    (h3 : RunBridge.Cap 3 B P3)
    (groups : ∀ i < G, QuadGroupCleared B (K + 1) G P3 i) :
    RunBridge.Cap 4 B K :=
  cap4_of_upper (certify_quad_upper_of_groups hg (Top2p.cap3_iff_upper.mp h3) groups)

/-- Live `RunBridge.Cap 4 18 32` certificate via `QuadRect`. -/
theorem demo_cap4_18 : RunBridge.Cap 4 18 32 :=
  cap4_of_upper demo_quad_18

/-- Mixed whole-group + `m1`-sliced `RunBridge.Cap 4 18 32` certificate
(group 0 split into two `m1`-slices; groups 1..17 checked whole). -/
theorem mixed_cap4_18 : RunBridge.Cap 4 18 32 := by
  have rest : (List.range 17).all (fun i => groupQuadRect 18 33 12 18 24 (i + 1)) = true := by
    decide +kernel
  simp only [List.all_eq_true, List.mem_range] at rest
  refine certify_cap4_of_groups (P3 := 24) (by decide : 0 < 18)
    (Top2p.cap3_of_upper demo_triple_18) ?_
  intro i hi
  cases i with
  | zero => exact demo_quad_sliced_18_g0
  | succ i =>
    exact quadGroupCleared_of_rect (by omega) (rest i (by omega))

private lemma rise_valley_step {x k r l nxt : ℕ}
    (hr : r % 2 = 1) (hn : nxt % 2 = 1)
    (h1 : x + 1 = 2 ^ k * r) (h2 : 3 ^ k * r - 1 = 2 ^ l * nxt) :
    rise x = k ∧ valley x = nxt := by
  have hk : rise x = k := by rw [rise, h1, v2_eq hr]
  refine ⟨hk, ?_⟩
  simp only [valley, hk, h1, h2, v2_eq hn, Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)]

/-- Direct witness evaluation: `x = 159487 < 2^18` has 4 consecutive climbs `8, 3, 13, 8` summing to `32`. -/
theorem witness_159487 : RunBridge.count 4 159487 = 32 := by
  have s0 := rise_valley_step (x := 159487) (k := 8) (r := 623) (l := 1) (nxt := 2043751)
    (by decide) (by decide) (by decide) (by decide)
  have s1 := rise_valley_step (x := 2043751) (k := 3) (r := 255469) (l := 1) (nxt := 3448831)
    (by decide) (by decide) (by decide) (by decide)
  have s2 := rise_valley_step (x := 3448831) (k := 13) (r := 421) (l := 1) (nxt := 335604991)
    (by decide) (by decide) (by decide) (by decide)
  have s3 := rise_valley_step (x := 335604991) (k := 8) (r := 1310957) (l := 2) (nxt := 2150297219)
    (by decide) (by decide) (by decide) (by decide)
  simp only [count, s0.1, s0.2, s1.1, s1.2, s2.1, s2.2, s3.1]

/-- Exact sharpness at `B = 18`: `Cap 4 18 K ↔ 32 ≤ K` (matching `Top2p.sharp_cap3_49`). -/
theorem sharp_cap4_18 {K : ℕ} : RunBridge.Cap 4 18 K ↔ 32 ≤ K := by
  constructor
  · intro h
    have := h 159487 (by decide) (by decide)
    rwa [witness_159487] at this
  · exact fun h x hx hs => (mixed_cap4_18 x hx hs).trans h

#print axioms certify_cap4
#print axioms certify_cap4_of_groups
#print axioms demo_cap4_18
#print axioms mixed_cap4_18
#print axioms witness_159487
#print axioms sharp_cap4_18
end QuadRect
