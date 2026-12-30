import ContinuationSound
import Continue0
import Continue5
import Continue11
import Continue19
import Continue29
import EscapeCheck49

namespace Continuation
open RunBridge Cycles Terras
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

theorem walk710_eq (x : ℕ) : walk710 x = T^[710] x := by
  simp only [walk710,Suffix.Escape.walk_eq,iter_add]
  rfl

theorem table : (List.range 49).all trial = true := by
  refine Top2p.all_range_add (f:=trial) (a:=29) (b:=20) ?_ block29
  refine Top2p.all_range_add (a:=19) (b:=10) ?_ block19
  refine Top2p.all_range_add (a:=11) (b:=8) ?_ block11
  refine Top2p.all_range_add (a:=5) (b:=6) ?_ block5
  exact block0

/-- All conclusions are restricted to starts with a large first triple. -/
theorem after_large {x : ℕ} (hx : x%2=1) (hs : x < 2^49) (h : 48 ≤ count 3 x) :
    count 6 x ≤ 72 ∧ count 6 x ≤ count 3 x + 17 ∧
    (count 3 x = 60 ↔ winners x) ∧ (count 6 x = 72 ↔ count 3 x = 60) ∧
    (count 6 x = count 3 x + 17 ↔ x = 426778719944703) ∧ T^[710] x ≤ 2 ∧
    frontier (count 3 x) (count 6 x-count 3 x) ∧
    (54 ≤ count 3 x ∧ 68 ≤ count 6 x ↔ valley (valley x) = 10894187986304368639) ∧
    (valley (valley x) = 10894187986304368639 ↔ x ∈ family) := by
  have hc := count_eq hx 3 0
  simp only [start_zero,Finset.sum_range_succ,Finset.sum_range_zero,
    Nat.zero_add] at hc
  have ht := sound (B:=49) (H:=48) (L:=14) (P:=56) (accept:=inspect)
    (by decide) (by decide) Suffix.Escape.pair49 table hx (j:=0)
    (by rwa [start_zero]) (h.trans_eq hc)
  simp only [start_zero,inspect,decide_eq_true_eq,walk710_eq] at ht
  exact ht

theorem reaches_one {x : ℕ} (hx : x%2=1) (hs : x < 2^49) (h : 48 ≤ count 3 x) :
    ∃ i ≤ 711, T^[i] x = 1 := by
  have small := (after_large hx hs h).2.2.2.2.2.1
  have pos := iterate_pos (show 0 < x by omega) 710
  by_cases h1 : T^[710] x = 1
  · exact ⟨710,by decide,h1⟩
  have h2 : T^[710] x = 2 := by omega
  refine ⟨710+1,le_rfl,?_⟩
  rw [← iter_add,h2]
  rfl

theorem cap_avoiding {x : ℕ} (hx : x%2=1) (hs : x < 2^49)
    (hnt : ∀ i, T^[i] x ≠ 1) : count 3 x ≤ 47 := by
  by_contra! h
  obtain ⟨i,_,hi⟩ := reaches_one hx hs h
  exact hnt i hi

/-- Sharpness, plus a warning against extending either equality condition
or the continuation bound to starts below the threshold. -/
theorem attain :
    (∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ count 3 x = 60 ∧ count 6 x = 72) ∧
    (∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ count 3 x = 50 ∧ count 6 x = 67) ∧
    (∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ count 3 x = 15 ∧ count 6 x = 72) := by
  exact ⟨⟨101003068178431, by decide +kernel⟩,
    ⟨426778719944703, by decide +kernel⟩, ⟨67811086915519, by decide +kernel⟩⟩

theorem above68 {x : ℕ} (hx : x%2=1) (hs : x < 2^49)
    (h : 48 ≤ count 3 x) (h6 : 68 < count 6 x) :
    valley (valley x) = 10894187986304368639 := by
  obtain ⟨_,_,_,_,_,_,bounds,merge,_⟩ := after_large hx hs h
  apply merge.mp
  unfold frontier at bounds
  omega

theorem family_exact {x : ℕ} : x ∈ family ↔
    x%2=1 ∧ x < 2^49 ∧ 54 ≤ count 3 x ∧ 68 ≤ count 6 x := by
  constructor
  · intro hm
    simp only [family,List.mem_cons,List.not_mem_nil,or_false] at hm
    rcases hm with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel
  · rintro ⟨hx,hs,h,h6⟩
    obtain ⟨_,_,_,_,_,_,_,h1,h2⟩ := after_large hx hs (by omega)
    exact h2.mp (h1.mp ⟨h,h6⟩)

def realised (a b : ℕ) : Prop :=
  ∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ count 3 x = a ∧ count 6 x = a+b

theorem all_corners : realised 50 17 ∧ realised 52 16 ∧ realised 53 15 ∧ realised 60 12 := by
  exact ⟨⟨426778719944703,by decide +kernel⟩,⟨498195208718107,by decide +kernel⟩,
    ⟨411477620031487,by decide +kernel⟩,⟨101003068178431,by decide +kernel⟩⟩

theorem last_arrival :
    ∃ x : ℕ, x%2=1 ∧ x < 2^49 ∧ 48 ≤ count 3 x ∧ T^[711] x = 1 ∧
      ∀ i < 711, T^[i] x ≠ 1 := by
  let x := 329328867540991
  have hc : T^[709] x = 4 := by
    have h : Suffix.Escape.walk 0 (Suffix.Escape.walk 2 (Suffix.Escape.walk 6
        (Suffix.Escape.walk 7 (Suffix.Escape.walk 9 x)))) = 4 := by decide +kernel
    simp only [Suffix.Escape.walk_eq,iter_add] at h
    exact h
  refine ⟨x,by decide +kernel,by decide +kernel,by decide +kernel,?_,?_⟩
  · rw [show 711 = 709+2 from rfl,← iter_add,hc]
    rfl
  · intro i hi he
    by_cases h : i ≤ 709
    · have h1 := iterate_one (709-i)
      rw [← he,iter_add,Nat.add_sub_of_le h,hc] at h1
      omega
    · rw [show i=709+1 by omega,← iter_add,hc] at he
      exact (by decide : T^[1] 4 ≠ 1) he

#print axioms after_large
#print axioms above68
#print axioms family_exact
#print axioms all_corners
#print axioms last_arrival
#print axioms cap_avoiding
#print axioms attain
end Continuation
