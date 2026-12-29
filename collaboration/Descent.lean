import DescentCheck

/-!
Backward bounds at a small landing. If a run with k odd and l even steps
lands at t, then 3^k divides 2^l t + 1. Group l into intervals of width R.
For l = iR + j the entire interval can be discarded if the representative x
of -1/2^(iR) modulo 3^D exceeds 2^(B+R), since 2^j t is smaller than that.
One multiplication by 2^R moves backwards by a whole interval.
-/
namespace Descent
open Cycles Terras
set_option maxHeartbeats 2000000

theorem mpow_mod (M b e : ℕ) : mpow M b e ≡ b^e [MOD M] := by
  induction e using Nat.strong_induction_on with
  | ind e ih =>
    cases e with
    | zero => rw [mpow, pow_zero]
    | succ n =>
      have h := ih ((n+1)/2) (by omega)
      have hh := (Nat.mod_modEq _ M).trans (h.mul h)
      rw [← pow_add] at hh
      rw [mpow]
      dsimp only
      split
      · rw [show (n+1)/2+(n+1)/2 = n+1 by omega] at hh
        exact hh
      · have ho := (Nat.mod_modEq _ M).trans (hh.mul_right b)
        rw [← pow_succ, show (n+1)/2+(n+1)/2+1 = n+1 by omega] at ho
        exact ho

theorem scan_sound {M R T n x i j z : ℕ} (hm : 0 < M) (hc : Nat.Coprime M 2)
    (hx : x < M) (hs : scan M R T n x = true)
    (ha : 2^(j*R)*x+1 ≡ 0 [MOD M]) (hi : i ≤ j) (hw : j < i+n)
    (hz : 2^(i*R)*z+1 ≡ 0 [MOD M]) : T < z := by
  induction n generalizing x j with
  | zero => omega
  | succ n ih =>
    rw [scan, Bool.and_eq_true, decide_eq_true_eq] at hs
    by_cases h : i = j
    · subst j
      have hh : x ≡ z [MOD M] :=
        Nat.ModEq.cancel_left_of_coprime (hc.pow_right _) (Nat.ModEq.add_right_cancel'
          1 (ha.trans hz.symm))
      have he : x = z % M := (Nat.mod_eq_of_lt hx).symm.trans hh
      exact hs.1.trans_le (he.le.trans (Nat.mod_le _ _))
    obtain ⟨j,rfl⟩ : ∃ t, j=t+1 := ⟨j-1,by omega⟩
    refine ih (Nat.mod_lt _ hm) hs.2 (j:=j) ?_ (by omega) (by omega)
    rw [Nat.shiftLeft_eq]
    refine (((Nat.mod_modEq _ M).mul_left _).add_right _).trans ?_
    rw [Nat.succ_mul, pow_add, mul_assoc, mul_comm (2^R) x] at ha
    exact ha

theorem sound {D R B W n t l : ℕ} (hR : 0 < R) (hW : 0 < W)
    (hv : verify D R B W n = true) (ht : t < 2^B) (hl : l < n*W*R) :
    ¬ 3^D ∣ 2^l*t+1 := by
  intro hd
  let i := l/R
  let a := i/W
  let j := a*W+(W-1)
  have hi : i < n*W := (Nat.div_lt_iff_lt_mul hR).mpr hl
  have ha : a < n := (Nat.div_lt_iff_lt_mul hW).mpr hi
  have lo : a*W ≤ i := Nat.div_mul_le_self i W
  have up : i < a*W+W := by
    have := Nat.mod_add_div i W
    rw [mul_comm W] at this
    unfold a
    have := Nat.mod_lt i hW
    omega
  simp only [verify,List.all_eq_true,List.mem_range] at hv
  specialize hv a ha
  simp only [block,Bool.and_eq_true,decide_eq_true_eq] at hv
  let M := 3^D
  let x := M - mpow M ((M+1)/2) (j*R)
  have hx : mpow M 2 (j*R)*x+1 ≡ 0 [MOD M] := by
    exact hv.1.2.trans (Nat.zero_mod _).symm
  have seed := (((mpow_mod M 2 (j*R)).symm.mul_right x).add_right 1).trans hx
  have hz : 2^(i*R)*(2^(l%R)*t)+1 ≡ 0 [MOD M] := by
    rw [← mul_assoc, ← pow_add, show i*R+l%R=l by unfold i; rw [mul_comm, Nat.div_add_mod]]
    exact Nat.modEq_zero_iff_dvd.mpr hd
  have hit := scan_sound (by unfold M; positivity : 0 < M)
    (Nat.Coprime.pow_left _ (by decide : Nat.Coprime 3 2)) hv.1.1 hv.2 seed
    (by unfold j; omega : i ≤ j) (by unfold j; omega) hz
  have hlt : 2^(l%R)*t ≤ 2^(B+R) := by
    rw [add_comm, pow_add]
    exact Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) (Nat.mod_lt l hR).le) ht.le
  exact (not_lt_of_ge hlt) hit

#print axioms sound
end Descent
