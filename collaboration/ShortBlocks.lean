import SevenTriples
import Quad77
import Bound140
import Incompatibility

namespace Suffix
open Cycles Terras WindowTriple PackedTriple TripleCheck RunBridge Top2p Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 12000

/-- An exceptional prefix that forces a later visit to 1 can be discarded
at every rotation of an orbit avoiding the floor. No uniform time limit
or periodicity is needed. -/
theorem prunePrefix {y N r B P e t : ℕ} {f : ℕ → ℕ}
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (esc : ∀ x : ℕ, x%2=1 → x < 2^B → P < count r x → ∃ j, T^[j] x = 1)
    (he : e ≤ 306*B) (hc : e+179*P ≤ t+305*r) (tail : Fine y t f) :
    Fine y e (fun j => P+f (j-r)) := by
  intro a j hs
  have hsum : ∑ i ∈ range r, klen y (a+i) ≤ P := by
    rw [← count_eq hy]
    by_contra! h
    obtain ⟨i,hi⟩ := esc _ (start_odd hy a) (height_pow hs he) h
    have low := (hu.shift (pos y a)).floor i
    change N-1 < T^[i] (start y a) at low
    omega
  by_cases hj : j ≤ r
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (hsum.trans (Nat.le_add_right _ _))
  have hn : (e:ℝ)+179*(↑(∑ i ∈ range r, klen y (a+i) : ℕ):ℝ)
      ≤ (t:ℝ)+305*r := by
    exact_mod_cast (show e+179*(∑ i ∈ range r, klen y (a+i)) ≤ t+305*r by omega)
  have hh : Height (start y (a+r)) (t) := by
    unfold Height at *
    linarith only [hs,grow hy hN hu a r,
      mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  have htail := tail (a+r) (j-r) hh
  have split := sum_range_add (fun i => klen y (a+i)) r (j-r)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add hsum htail

/-- The recovered 49-bit inputs escape, so a four-run continuation is
affordable even with the smaller 74-bit entry used by other chains. -/
theorem prefix49 {y N : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (tail : Envelope y 74 f) :
    Envelope y 49 (fun j => 47+f (j-3)) := by
  have rem : Fine y (306*74) f := fun a j hs => tail a j (height_pow hs le_rfl)
  have esc (x : ℕ) (hx : x%2=1) (hs : x < 2^49) (h : 47 < count 3 x) :
      ∃ j, T^[j] x = 1 := by
    obtain ⟨i,_,hi⟩ := Continuation.reaches_one hx hs h
    exact ⟨i,hi⟩
  have H := prunePrefix (e:=306*49) hy hN hu esc le_rfl (by decide) rem
  exact fun a j hs => H a j (height_of_lt hs)

theorem quadRoutes {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (rest : Envelope y 1447 t) :
    Envelope y 77 (fun j => 2373+t (j-19)) ∧
    Envelope y 119 (fun j => 2276+t (j-15)) := by
  have tail : Fine y (306*1447) _ := fun a j hs => rest a j (height_pow hs le_rfl)
  have e905 := addFine (e:=276360) hy hN hu Triple905.upper (by decide)
    (by decide +kernel) tail
  have e563 := addFine (e:=171844) hy hN hu (cap3_of_upper upper563)
    (by decide) (by decide +kernel) e905
  have e348 := addFine (e:=106171) hy hN hu (cap3_of_upper upper348)
    (by decide) (by decide +kernel) e563
  have e214 := addFine (e:=65200) hy hN hu (cap3_of_upper upper217)
    (by decide) (by decide +kernel) e348
  have e131 := addFine (e:=39802) hy hN hu (cap3_of_upper tight131)
    (by decide) (by decide +kernel) e214
  have e77 := addFine (e:=306*77) hy hN hu Quad77.upper le_rfl (by decide) e131
  have g : Envelope y 77 _ := fun a j hs => e77 a j (height_of_lt hs)
  have v : Envelope y 119 _ := fun a j hs => e131 a j (height_of_lt
    (hs.trans (by decide : (2:ℕ)^119 < 2^(39802/306))))
  exact ⟨by simpa only [← Nat.add_assoc, Nat.sub_sub] using g,
    by simpa only [← Nat.add_assoc, Nat.sub_sub] using v⟩

set_option linter.defProp false in
def afterSeven := restart (restart (restart (restart (restart (restart (restart rows33))))))

theorem runs_ge_84_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 84 ≤ runs p x := by
  refine finishWith (n:=83) (B:=49) (C:=2644) hx hp hc hnt (by decide) (by decide)
    (.inr ⟨rfl,rfl⟩) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterSeven
  obtain ⟨G,_⟩ := quadRoutes hy hN hu rest
  have F := prefix49 hy hN hu (fun a j hs => G a j (hs.trans
    (by decide : (2:ℕ)^74 < 2^77)))
  exact ⟨_,_,F,G,by unfold PassWith; decide +kernel⟩

theorem runs_ge_128_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 128 ≤ runs p x := by
  refine finishProfile (n:=127) hx hp hc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have rest := pair_tail hy hN hu afterSeven
  obtain ⟨G,W⟩ := quadRoutes hy hN hu rest
  refine ⟨_,_,_,_,_,fun a j hs => G a j (hs.trans (by decide : (2:ℕ)^74 < 2^77)),
    G,W,pair_tail hy hN hu (restart afterTen),pair_tail hy hN hu afterTen,?_⟩
  unfold ProfileTest
  decide +kernel

#print axioms prunePrefix
#print axioms runs_ge_84_at_38
#print axioms runs_ge_128_at_71
end Suffix
