import Cycles.Quads

/-!
# Attaining trajectories for three consecutive odd runs

These give lower bounds for the maxima in ThreeRuns.md. Each certificate
checks a short segment of the actual shortcut map. No cycle or reachability
assumption is needed.
-/

namespace Witnesses
open Cycles Terras

/-- The sum, the three odd lengths and the two intervening even lengths. -/
def Attains (B y K k l m d n : ℕ) : Prop :=
  y % 2 = 1 ∧ y < 2^B ∧
  klen y 0 + klen y 1 + klen y 2 = K ∧
  klen y 0 = k ∧ blockLen (start y 0) = k+l ∧
  klen y 1 = m ∧ blockLen (start y 1) = m+d ∧ klen y 2 = n

theorem Attains.sum {B y K k l m d n : ℕ} (h : Attains B y K k l m d n) :
    klen y 0 + klen y 1 + klen y 2 = K := h.2.2.1

theorem Attains.exists_sum {B y K k l m d n : ℕ} (h : Attains B y K k l m d n) :
    ∃ s : ℕ, s % 2 = 1 ∧ s < 2^B ∧ klen s 0 + klen s 1 + klen s 2 = K :=
  ⟨y, h.1, h.2.1, h.sum⟩

/-- Divisibility checks the odd run. Test each following even step and
the first odd step of the next run to certify both endpoints. -/
private def checkBlock (s k l : ℕ) : Bool :=
  decide (s % 2 = 1 ∧ 2^k ∣ s+1 ∧ 1 ≤ l ∧ T^[k+l] s % 2 = 1) &&
    (List.range l).all fun i => decide (T^[k+i] s % 2 = 0)

private theorem checked_block {y j s k l : ℕ}
    (hs : start y j = s) (hc : checkBlock s k l = true) :
    klen y j = k ∧ blockLen (start y j) = k+l ∧ start y (j+1) = T^[k+l] s := by
  simp only [checkBlock, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at hc
  obtain ⟨⟨hy, hd, hl, ht⟩, hev⟩ := hc
  obtain ⟨a, b, _, hb, ho, hv, he, hbl⟩ := block_spec hy
  have hk : k = a := by
    rcases lt_trichotomy k a with h|h|h
    · have h0 := hev 0 hl
      rw [add_zero] at h0
      have := ho k h
      omega
    · exact h
    · have h0 := hv 0 hb
      rw [add_zero] at h0
      have := odd_run_of_two_pow_dvd hd a h
      omega
  subst a
  have hh : l = b := by
    rcases lt_trichotomy l b with h|h|h
    · have := hv l h
      omega
    · exact h
    · have := hev b h
      omega
  subst b
  unfold klen
  rw [start_succ, hs, hbl, (even_run hv).2, oddCount_of_odd ho]
  exact ⟨rfl, rfl, rfl⟩

private theorem three_blocks {B y K k l m d n r : ℕ}
    (hb : y < 2^B) (ht : k+m+n = K)
    (h0 : checkBlock y k l = true)
    (h1 : checkBlock (T^[k+l] y) m d = true)
    (h2 : checkBlock (T^[m+d] (T^[k+l] y)) n r = true) :
    Attains B y K k l m d n := by
  obtain ⟨hk, hl, hs⟩ := checked_block (start_zero y) h0
  obtain ⟨hm, hd, hs'⟩ := checked_block hs h1
  obtain ⟨hn, _, _⟩ := checked_block hs' h2
  have hy : y % 2 = 1 := by
    simp only [checkBlock, Bool.and_eq_true, decide_eq_true_eq] at h0
    exact h0.1.1
  refine ⟨hy, hb, ?_, hk, hl, hm, hd, hn⟩
  rw [hk, hm, hn, ht]

theorem witness35 : Attains 35 18420702975 43 8 1 22 1 13 := by
  apply three_blocks (r := 2) <;> decide +kernel

theorem witness47 : Attains 47 101003068178431 60 26 1 6 1 28 := by
  apply three_blocks (r := 1) <;> decide +kernel

theorem witness49 : Attains 49 101003068178431 60 26 1 6 1 28 :=
  ⟨witness47.1, by decide +kernel, witness47.2.2⟩

theorem witness81 : Attains 81 2391268873783466358996991 89 27 1 30 1 32 := by
  apply three_blocks (r := 1) <;> decide +kernel

theorem witness81_other : Attains 81 983888810050553572560895 89 12 6 60 2 17 := by
  apply three_blocks (r := 6) <;> decide +kernel

#print axioms witness35
#print axioms witness47
#print axioms witness49
#print axioms witness81
#print axioms witness81_other

end Witnesses
