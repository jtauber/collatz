import TripleCheck

/-! Correctness of the finite three-run checker, including the last shift. -/
namespace TripleCheck
open Cycles Terras
set_option maxHeartbeats 3000000
set_option maxRecDepth 10000

lemma mod_test {R M z l q u c : ℕ} (hm : R ∣ M) (hu : u < M) (hc : c < M)
    (h : z+u*2^l+c*2^q ≡ u+c*2^l [MOD R]) :
    u+(M-c)*2^q+(c+M-u)*2^l ≡ z [MOD R] := by
  apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (u*2^l+c*2^q))
  have e : u+(M-c)*2^q+(c+M-u)*2^l+(u*2^l+c*2^q) =
      u+c*2^l+M*(2^l+2^q) := by
    have e1 := congrArg (fun t => t*2^q) (Nat.sub_add_cancel hc.le)
    have e2 := congrArg (fun t => t*2^l) (Nat.sub_add_cancel (by omega : u ≤ c+M))
    nlinarith only [e1,e2]
  rw [e, ← add_assoc z]
  exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hm _)).add_left _).trans h.symm

theorem shifts_sound {D L T m u c l d z : ℕ} (hm0 : 1 ≤ m) (hm : m ≤ D)
    (hu : u < 2^(D+L)) (hc : c < 2^(D+L)) (hdv : 2^m ∣ c)
    (hz : z ≤ T) (hl : 1 ≤ l) (hd : 1 ≤ d)
    (ht : testShifts T D L m u c = true)
    (h : z+u*2^l+c*2^(l+d) ≡ u+c*2^l [MOD 2^(D+min (l+d) L)]) : False := by
  simp only [testShifts, Bool.and_eq_true, List.all_eq_true,
    List.mem_range, decide_eq_true_eq] at ht
  have div : 2^(D+min (l+d) L) ∣ 2^(D+L) := pow_dvd_pow _ (by omega)
  have he := mod_test div hu hc h
  by_cases hq : l+d < D+L-m
  · have hs := ht.2 (l+d-2) (by omega) (l-1) (by omega)
    rw [Nat.sub_add_cancel (by omega : 2 ≤ l+d), Nat.sub_add_cancel hl] at hs
    exact (not_lt_of_ge ((Nat.mod_le _ _).trans hz)) (hs.trans_eq he)
  · rw [min_eq_right (by omega : L ≤ l+d)] at he
    let P := D+L
    let M := 2^P
    have hm' : 2^m ∣ M := pow_dvd_pow _ (by unfold P; omega)
    have hzero : (M-c)*2^(l+d) ≡ 0 [MOD M] := by
      apply Nat.modEq_zero_iff_dvd.mpr
      apply dvd_trans (pow_dvd_pow 2 (show P ≤ m+(l+d) by unfold P; omega))
      rw [pow_add]
      exact Nat.mul_dvd_mul_right (Nat.dvd_sub hm' hdv) _
    have clip : 2^(min l P) ≡ 2^l [MOD M] := by
      rcases le_total l P with hle|hle
      · rw [min_eq_left hle]
      · rw [min_eq_right hle]
        exact (Nat.modEq_zero_iff_dvd.mpr (dvd_refl M)).trans
          (Nat.modEq_zero_iff_dvd.mpr (pow_dvd_pow _ hle)).symm
    have ha := ((hzero.symm.add_left u).add (clip.mul_left (c+M-u))).trans he
    rw [add_zero] at ha
    have hpos : 1 ≤ min l P := by unfold P; omega
    have hs := ht.1 (min l P-1) (by unfold P; omega)
    rw [Nat.sub_add_cancel hpos] at hs
    exact (not_lt_of_ge ((Nat.mod_le _ _).trans hz)) (hs.trans_eq ha)

theorem sound {B H L bound y j : ℕ} (hy : y%2=1) (hs : start y j < 2^B)
    (hb : bound ≤ H) (hpair : FullModulus.checkPair B (bound+1) = true)
    (ht : check B H L bound = true) :
    klen y j + klen y (j+1) + klen y (j+2) < H := by
  let k := klen y j
  let m := klen y (j+1)
  have hkm : k+m < bound+1 := FullModulus.two_runs hpair hy hs
  obtain ⟨hk,hd,-⟩ := FullModulus.block_data hy j
  have hm := (FullModulus.block_data hy (j+1)).1
  have hkb : k ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans hs)
  change 1 ≤ k at hk
  change 1 ≤ m at hm
  simp only [check, testFirst, List.all_eq_true, List.mem_range] at ht
  specialize ht (k-1) (by omega) (m-1) (by omega)
  rw [Nat.sub_add_cancel hk,Nat.sub_add_cancel hm] at ht
  let D := H-k
  let P := D+L
  let u := FullModulus.inverse (3^k) P (P.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) P (P.log2+1)*2^m)%2^P
  simp only [testMiddle, Bool.and_eq_true, decide_eq_true_eq] at ht
  have hu : 3^k*u ≡ 1 [MOD 2^P] := ht.1.2.2.1
  have hc : 3^(k+m)*c ≡ 2^m [MOD 2^P] := ht.1.2.2.2.1
  by_contra! h
  obtain ⟨z,l,d,_,hz,hl,hd',_,_,hres⟩ :=
    TripleRuns.triple_condition (L:=L) hy hs le_rfl le_rfl hkb h
  rw [Nat.sub_self, pow_zero,one_mul] at hz
  have div : 2^(D+min (l+d) L) ∣ 2^P := pow_dvd_pow _ (by unfold P; omega)
  exact shifts_sound (D:=D) (L:=L) (m:=m) hm (by unfold D; omega)
    ht.1.1 ht.1.2.1 ht.1.2.2.2.2 hz hl hd' ht.2
    (hres _ u c le_rfl (hu.of_dvd div) (hc.of_dvd div))

#print axioms sound
end TripleCheck
