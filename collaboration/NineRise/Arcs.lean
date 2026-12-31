import NineRise.Prefix

/-! High arcs at the three thresholds. The low positions lie in the
complement of each arc, with no assumption that the arcs are nested. -/
namespace NineRise
open Cycles Terras RunBridge Suffix Finset Trade Real
set_option maxRecDepth 40000
set_option maxHeartbeats 12000000
set_option exponentiation.threshold 40000

def High (y m B t : ℕ) : Prop := ∃ a : ℕ, ∀ i < m-t, 2^B ≤ start y (a+i)

variable {y p s B t : ℕ} {f : ℕ → ℕ}

theorem direct (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ s+69)
    (E : Envelope y B f) (ht : 2*(s+69) ≤ 3*(s+69-t))
    (hK : f (s+69-t) + f ((s+69)/2) < oddCount p y) :
    High y (runs p y) B t := by
  have sp := start_period hy hp hc he
  have kp (i : ℕ) : klen y (i+runs p y) = klen y i := by simp only [klen,sp]
  rw [← sum_klen hy hp hc he] at hK
  obtain ⟨a,ha⟩ := high_arc (s:=start y) hn ht kp E hK
  exact ⟨a,fun i hi => ha i (by omega)⟩

def incoming (f : ℕ → ℕ) (j : ℕ) := 2644 + f (j-1)

theorem landed (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hn : runs p y ≤ s+69)
    (ep : p = 10439860591) (hb : B ≤ 64) (E : Envelope y B f)
    (ht : 2*(s+69) ≤ 3*(s+69-t))
    (hK : incoming f (s+69-t) + incoming f ((s+69)/2) < oddCount p y) :
    High y (runs p y) B t := by
  have sp := start_period hy hp hc he
  have kp (i : ℕ) : klen y (i+runs p y) = klen y i := by simp only [klen,sp]
  have bound (a j : ℕ) (hl : start y (a+1) < 2^B) :
      ∑ i ∈ range j, klen y (a+i) ≤ incoming f j := by
    cases j with
    | zero => simp
    | succ j =>
      have first := Descent.short_landing hy hp hc ep.le
        (hl.trans_le (Nat.pow_le_pow_right (by decide : 0<2) hb))
      unfold incoming
      rw [Nat.add_comm j 1,sum_range_add,sum_range_one,Nat.add_zero, Nat.add_sub_cancel_left]
      simp only [← Nat.add_assoc]
      exact Nat.add_le_add (by omega) (E (a+1) j hl)
  rw [← sum_klen hy hp hc he] at hK
  obtain ⟨a,ha⟩ := high_arc (s:=fun i => start y (i+1)) hn ht kp bound hK
  refine ⟨a+1,fun i hi => ?_⟩
  rw [show a+1+i=a+i+1 by omega]
  exact ha i (by omega)

/-- In the large branch there are no starts below 2^43. -/
theorem clearTwo (seven : Seven) (nine : Cover) (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ s+69)
    (hs : 0 < s) (Z : Envelope y 74 (shift74 s))
    (big : 72057431991 ≤ oddCount p y) (D : High y (runs p y) 46 2) :
    High y (runs p y) 43 0 := by
  obtain ⟨a,H⟩ := D
  let m := runs p y
  let u := a + (m-2)
  have high (i : ℕ) (i2 : 2 ≤ i) (i9 : i ≤ 9) : 2^46 ≤ start y (u+i) := by
    rw [show u+i = a+(i-2)+runs p y by unfold u m; omega, start_period hy hp hc he]
    exact H _ (by omega)
  have low : ¬ (start y u < 2^43 ∨ start y (u+1) < 2^43) := by
    intro l
    obtain ⟨b,_,bl,bw,_⟩ := lastTwo high l
    have := (lowEnd seven nine hy hu hp hc he hn hs Z b bl bw).1
    omega
  refine ⟨a,fun i hi => ?_⟩
  by_cases h : i < runs p y-2
  · exact le_trans (by decide : (2:ℕ)^43 ≤ 2^46) (H i h)
  rcases (show a+i=u ∨ a+i=u+1 by unfold u m; omega) with e | e <;> rw [e] <;> omega

/-- In the single multiple case, if either of the first two positions
is low, the opposite end of the six-position complement must be high. -/
theorem clearSix (seven : Seven) (nine : Cover) (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ s+69)
    (hs : 0 < s) (Z : Envelope y 74 (shift74 s))
    (ep : p = 10439860591) (ek : oddCount p y = 6586818670)
    (D : High y (runs p y) 46 6) : High y (runs p y) 43 4 := by
  obtain ⟨a,H⟩ := D
  let m := runs p y
  let u := a + (m-6)
  have up : 0 < u := by unfold u m; omega
  have high (i : ℕ) (i6 : 6 ≤ i) (im : i < m) : 2^46 ≤ start y (u+i) := by
    rw [show u+i = a+(i-6)+runs p y by unfold u m; omega, start_period hy hp hc he]
    exact H _ (by unfold m at im; omega)
  have left (i : ℕ) (hi : i < 2) (lo : start y (u+i) < 2^43) :
      2^43 ≤ start y (u+5) ∧ (i=0 → 2^43 ≤ start y (u+4)) := by
    have bound (j : ℕ) (hj : 4 ≤ j) (hj' : j ≤ 5)
        (bad : start y (u+j) < 2^43) : j < i+4 := by
      have hh (r : ℕ) (h2 : 2 ≤ r) (h9 : r ≤ 9) : 2^46 ≤ start y (u+4+r) := by
        rw [Nat.add_assoc]
        exact high _ (by omega) (by unfold m; omega)
      have endBad : start y (u+4) < 2^43 ∨ start y (u+4+1) < 2^43 := by
        rcases (show j=4 ∨ j=5 by omega) with rfl | rfl
        · exact Or.inl bad
        · exact Or.inr bad
      obtain ⟨b,mem,bl,bw,last⟩ := lastTwo hh endBad
      simp only [mem_insert, mem_singleton] at mem
      have hb : u+j ≤ b := by
        by_cases e : j = 5
        · subst j
          rw [last bad]
        · omega
      by_contra! h
      have cap := (lowEnd seven nine hy hu hp hc he hn hs Z b bl bw).2 ep
        (u+i-1) (b-(u+i)) (by omega) (by omega) (by omega) (by omega)
        (by rwa [Nat.sub_add_cancel (by omega)])
      omega
    constructor
    · by_contra! h
      have := bound 5 (by decide) (by decide) h
      omega
    · intro e
      by_contra! h
      have := bound 4 (by decide) (by decide) h
      omega
  have rest (i : ℕ) (h6 : 6 ≤ i) (hi : i < m) : 2^43 ≤ start y (u+i) :=
    le_trans (by decide : (2:ℕ)^43 ≤ 2^46) (high i h6 hi)
  by_cases l0 : start y u < 2^43
  · obtain ⟨h5,h4⟩ := left 0 (by decide) l0
    refine ⟨u+4,fun i hi => ?_⟩
    rw [Nat.add_assoc]
    rcases (show 4+i=4 ∨ 4+i=5 ∨ 6 ≤ 4+i by omega) with h | h | h
    · rw [h]; exact h4 rfl
    · rw [h]; exact h5
    · exact rest _ h (by unfold m; omega)
  by_cases l1 : start y (u+1) < 2^43
  · have h5 := (left 1 (by decide) l1).1
    refine ⟨u+5,fun i hi => ?_⟩
    rw [Nat.add_assoc]
    rcases (show 5+i=5 ∨ 5+i=m ∨ (6 ≤ 5+i ∧ 5+i < m) by unfold m; omega) with h | h | h
    · rw [h]; exact h5
    · rw [h]; unfold m; rw [start_period hy hp hc he]; omega
    · exact rest _ h.1 h.2
  refine ⟨a,fun i hi => ?_⟩
  by_cases h : i < runs p y-6
  · exact le_trans (by decide : (2:ℕ)^43 ≤ 2^46) (H i h)
  rcases (show a+i=u ∨ a+i=u+1 by unfold u m; omega) with e | e <;> rw [e] <;> omega
end NineRise
