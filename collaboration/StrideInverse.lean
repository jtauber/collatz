import ScalePair

/-! A group can supply its inverse by any method, including a product
of inverses from earlier groups. Prove agreement with the original
checker so all existing row and height lemmas still apply. -/
namespace Suffix.Stride
set_option maxHeartbeats 6000000

private theorem update {z u m M : ℕ} (hm : 1 < m) (hM : 0 < M) (hd : M ∣ m*m)
    (hu : z*u ≡ 1 [MOD m]) :
    z * (u * (M+2 - (z%M*u)%M) % M) ≡ 1 [MOD M] := by
  let x := z*u
  let y := (z%M*u)%M
  have hy : y ≡ x [MOD M] :=
    (Nat.mod_modEq _ M).trans ((Nat.mod_modEq z M).mul_right _)
  have hy' : y < M := Nat.mod_lt _ hM
  have hx : x % m = 1 := by
    change x % m = 1 % m at hu
    rwa [Nat.mod_eq_of_lt hm] at hu
  have sq : 1 + x*x ≡ x*2 [MOD M] := by
    obtain ⟨k, hk⟩ : ∃ k, x = 1 + m*k :=
      ⟨x/m, by simpa only [hx] using (Nat.mod_add_div x m).symm⟩
    rw [hk, show 1+(1+m*k)*(1+m*k) = (1+m*k)*2 + m*m*(k*k) by ring]
    have h := (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hd (k*k))).add_left ((1+m*k)*2)
    rwa [add_zero] at h
  refine ((Nat.mod_modEq _ M).mul_left z).trans ?_
  rw [← mul_assoc]
  change x * (M+2-y) ≡ 1 [MOD M]
  apply Nat.ModEq.add_right_cancel' (x*y)
  rw [← mul_add, Nat.sub_add_cancel (by omega : y ≤ M+2)]
  have h2 : M+2 ≡ 2 [MOD M] := by simp [Nat.ModEq]
  exact (h2.mul_left x).trans (sq.symm.trans ((hy.symm.mul_left x).add_left 1))

theorem inverse {z D : ℕ} (hz : z ≡ 1 [MOD 2]) (hd : 0 < D) (i : ℕ) :
    z * inv3 z D i ≡ 1 [MOD 2^(min D (2^i))] := by
  induction i with
  | zero => simpa [inv3, min_eq_right (show 1 ≤ D by omega)] using hz
  | succ i ih =>
    rw [inv3]
    simp only [Nat.and_two_pow_sub_one_eq_mod]
    apply update _ (Nat.two_pow_pos _) _ ih
    · exact one_lt_pow₀ (by decide) (ne_of_gt (lt_min hd (Nat.two_pow_pos i)))
    · rw [← pow_add]
      apply pow_dvd_pow
      rw [pow_succ]
      omega

theorem canonical {a D u : ℕ} (hd : 0 < D) (hu : u < 2^D)
    (hi : 3^a * u ≡ 1 [MOD 2^D]) :
    inv3 (3^a) D (D.log2+1) = u := by
  have hz : (3:ℕ)^a ≡ 1 [MOD 2] := by
    simpa only [one_pow] using (show (3:ℕ) ≡ 1 [MOD 2] by decide).pow a
  have hc := inverse hz hd (D.log2+1)
  rw [min_eq_left Nat.lt_log2_self.le] at hc
  apply Nat.ModEq.eq_of_lt_of_lt _ (inv3_lt _ _ _) hu
  have h := hi.symm.mul_right (inv3 (3^a) D (D.log2+1))
  rw [one_mul, mul_right_comm] at h
  simpa only [one_mul] using h.trans (hc.mul_right u)

#print axioms canonical
end Suffix.Stride
