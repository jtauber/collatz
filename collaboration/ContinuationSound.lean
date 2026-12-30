import ContinuationCheck

namespace Continuation
open Cycles Terras
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

private theorem clip {i p D : ℕ} (hD : D ≤ p) : 2^(min i p) ≡ 2^i [MOD 2^D] := by
  rcases le_total i p with h|h
  · rw [min_eq_left h]
  · rw [min_eq_right h]
    exact (Nat.modEq_zero_iff_dvd.mpr (pow_dvd_pow (2:ℕ) hD)).trans
      (Nat.modEq_zero_iff_dvd.mpr (pow_dvd_pow (2:ℕ) (hD.trans h))).symm

/-- Only the first three runs enter the covering argument. The predicate
can inspect any feature of the entire trajectory of a recovered input. -/
theorem sound {B H L P : ℕ} {accept : ℕ → Bool}
    (width : B < H+2) (prec : B+2 ≤ H+L)
    (pair : FullModulus.checkPair B (P+1) = true)
    (checked : (List.range B).all (first B H L P accept) = true)
    {y j : ℕ} (hy : y%2=1) (hx : start y j < 2^B)
    (htot : H ≤ klen y j + klen y (j+1) + klen y (j+2)) :
    accept (start y j) = true := by
  obtain ⟨hk,r,l,hl,hr,h1⟩ := TripleRuns.data hy j
  obtain ⟨hm,s,d,hd,ht,h2⟩ := TripleRuns.data hy (j+1)
  obtain ⟨_,hv,_⟩ := FullModulus.block_data hy (j+2)
  have hkm := FullModulus.two_runs pair hy hx
  set k := klen y j
  set m := klen y (j+1)
  have hkb : k ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp
    ((Nat.le_of_dvd (by omega) (show 2^k ∣ start y j+1 from ⟨r,hr⟩)).trans hx)
  let p := H+L-k
  let q := min (l+d) p
  let i := min l p
  let D := H+min q L-k
  have hp : 2 ≤ p := by unfold p; omega
  have hq : 2 ≤ q ∧ q ≤ p := by unfold q; omega
  have hi : 1 ≤ i ∧ i ≤ (if q=p then q else q-1) := by unfold i q; split <;> omega
  have hdp : D ≤ p := by unfold D p; omega
  have hw : B < k+D := by unfold D; omega
  have hd' : D ≤ l+m+d+klen y (j+2) := by unfold D q; omega
  simp only [first,List.all_eq_true,List.mem_range] at checked
  specialize checked (k-1) (by omega) (m-1) (by omega)
  rw [Nat.sub_add_cancel hk,Nat.sub_add_cancel hm] at checked
  let M := 2^p
  let u := FullModulus.inverse (3^k) p (p.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) p (p.log2+1)*2^m)%M
  simp only [scan, Bool.and_eq_true, decide_eq_true_eq,List.all_eq_true,
    List.mem_range,Bool.or_eq_true] at checked
  have hu : 3^k*u ≡ 1 [MOD M] := checked.1.2.2.1
  have hc : 3^(k+m)*c ≡ 2^m [MOD M] := checked.1.2.2.2
  have hdiv : 2^D ∣ M := pow_dvd_pow _ hdp
  have he := TripleRuns.residue (a:=k) le_rfl (D:=D) hd' h1 ht h2 hv
    (hu.of_dvd hdiv) (hc.of_dvd hdiv)
  rw [Nat.sub_self,pow_zero,one_mul] at he
  have hz := TripleCheck.mod_test (u:=u) (c:=c) hdiv checked.1.1 checked.1.2.1 he
  have hz' : u+(M-c)*2^q+(c+M-u)*2^i ≡ r [MOD 2^D] :=
    (((clip (i:=l+d) hdp).mul_left (M-c) |>.add_left u).add
      ((clip (i:=l) hdp).mul_left (c+M-u))).trans hz
  have hr' : r < 2^D := by
    apply Nat.lt_of_mul_lt_mul_left _ (a:=2^k)
    rw [←hr,←pow_add]
    exact lt_of_le_of_lt hx (Nat.pow_lt_pow_right (by decide) hw)
  change (u+(M-c)*2^q+(c+M-u)*2^i)%2^D = r%2^D at hz'
  rw [Nat.mod_eq_of_lt hr'] at hz'
  have test := checked.2 (q-2) (by omega)
  rw [Nat.sub_add_cancel hq.1] at test
  have hit : i-1 < (if q=p then q else q-1) := by omega
  specialize test (i-1) hit
  rw [Nat.sub_add_cancel hi.1] at test
  change 2^B < 2^k*((u+(M-c)*2^q+(c+M-u)*2^i)%2^D) ∨
    accept (2^k*((u+(M-c)*2^q+(c+M-u)*2^i)%2^D)-1) = true at test
  rw [hz',←hr,Nat.add_sub_cancel] at test
  exact test.resolve_left (by omega)

#print axioms sound
end Continuation
