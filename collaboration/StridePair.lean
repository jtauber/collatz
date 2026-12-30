import StrideInverse

/-! A whole row from a single inverse. Pad the height B to be a multiple
of G, so successive exponents differ by a fixed stride t. The inverse
for the first nontrivial group is also the multiplier for every step,
after multiplying it by 3. Moduli decrease along the row. -/
namespace Suffix.Stride
open ScalePair
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

def cut (t H j : ℕ) := H - (j+1)*t

def screen (D w u : ℕ) : Bool :=
  let X := u / power 2 (D-w)
  decide (256 < D ∧ 0 < w ∧ 1 < X) &&
    mask D w u X (min 44 w) == 0 && mask D w u (X-1) (min 44 w) == 0

def scan (t H G delta : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | n+1, j, u =>
    let D := cut t H j
    let w := D - (bitGuess (t-1) + (G*t-(j+1)*t))
    screen D w u && scan t H G delta n (j+1)
      (u * delta &&& (power 2 (cut t H (j+1)) - 1))

def check (t H G : ℕ) : Bool :=
  let D := cut t H 1
  let z := power 3 (t-1)
  let seed := inv (z*9) D (D.log2+1)
  decide (0 < t ∧ 2 ≤ G ∧ G*t < H ∧ 485*t ≤ 306*(H-1-G*t) ∧
    z < power 2 (bitGuess (t-1))) &&
  scan t H G (3*seed) (G-1) 1 seed

private theorem floor_cut {i G t : ℕ} (hg : 0 < G) :
    i*(G*t)/G = i*t := by
  rw [show i*(G*t)=i*t*G by ring, Nat.mul_div_cancel _ hg]

private theorem passed {t H G j u : ℕ} (hg : 0 < G) (ht : 0 < t)
    (hz : 3^(t-1) < 2^(bitGuess (t-1)))
    (hu : u < 2^(cut t H j)) (hi : 3^(j*t+1)*u ≡ 1 [MOD 2^(cut t H j)])
    (test : screen (cut t H j) (cut t H j - (bitGuess (t-1) + (G*t-(j+1)*t))) u = true) :
    ok (G*t) H G j = true := by
  let D := cut t H j
  let b := G*t-(j+1)*t
  let w := D-(bitGuess (t-1)+b)
  change screen D w u = true at test
  simp only [screen, power_eq, mask_eq, Bool.and_eq_true, beq_iff_eq,
    decide_eq_true_eq] at test
  obtain ⟨⟨⟨hD,hw,hX⟩,h0⟩,h1⟩ := test
  have hd : 0 < D := by omega
  have hc := canonical hd hu hi
  have hbit : bitGuess (t-1)+b = D-w := by unfold w at *; omega
  have hT : 3^(t-1)*2^b < 2^(D-w) := by
    rw [← hbit, pow_add]
    exact Nat.mul_lt_mul_of_pos_right hz (Nat.two_pow_pos _)
  have he : 3^(j*t+1)*u % 2^D = 1 := by
    change 3^(j*t+1)*u % 2^D = 1 % 2^D at hi
    rwa [Nat.mod_eq_of_lt (one_lt_pow₀ (by decide : (1:ℕ)<2) hd.ne')] at hi
  have hdif : (j+1)*t-(j*t+1)=t-1 := by rw [Nat.add_mul, one_mul]; omega
  simp only [ok, floor_cut hg, hdif, Bool.or_eq_true, Bool.and_eq_true,
    decide_eq_true_eq, Nat.and_two_pow_sub_one_eq_mod, Nat.shiftRight_eq_div_pow,
    Nat.shiftLeft_eq]
  right
  unfold D cut at hc
  rw [hc]
  refine ⟨he,?_⟩
  unfold D cut at hD
  rw [ite_eq_right (not_le_of_gt hD)]
  simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
  exact ⟨⟨⟨hw,hT,hX⟩,Huge.finishMask (min_le_right 44 w) h0⟩,
    Huge.finishMask (min_le_right 44 w) h1⟩

private theorem scan_sound {t H G delta : ℕ} (hg : 0 < G) (ht : 0 < t)
    (hz : 3^(t-1) < 2^(bitGuess (t-1)))
    (hd : 3^t*delta ≡ 1 [MOD 2^(cut t H 1)]) {n j u : ℕ} (hj : 1 ≤ j)
    (hu : u < 2^(cut t H j)) (hi : 3^(j*t+1)*u ≡ 1 [MOD 2^(cut t H j)])
    (h : scan t H G delta n j u = true) :
    ∀ i, j ≤ i → i < j+n → ok (G*t) H G i = true := by
  induction n generalizing j u with
  | zero => intros; omega
  | succ n ih =>
    rw [scan, Bool.and_eq_true] at h
    intro i hi₀ hi₁
    by_cases eq : i = j
    · subst i
      exact passed hg ht hz hu hi h.1
    let m := 2^(cut t H (j+1))
    have hdiv (k : ℕ) (hk : k ≤ j+1) : m ∣ 2^(cut t H k) := by
      apply pow_dvd_pow
      unfold cut
      exact Nat.sub_le_sub_left (Nat.mul_le_mul_right _ (by omega)) _
    have hi' := (hi.of_dvd (hdiv j (by omega))).mul (hd.of_dvd (hdiv 1 (by omega)))
    rw [mul_mul_mul_comm, ← pow_add, one_mul,
        show j*t+1+t=(j+1)*t+1 by rw [Nat.add_mul,one_mul]; omega] at hi'
    have hstep := h.2
    simp only [power_eq, Nat.and_two_pow_sub_one_eq_mod] at hstep
    exact ih (j:=j+1) (by omega) (Nat.mod_lt _ (Nat.two_pow_pos _))
      (((Nat.mod_modEq _ m).mul_left _).trans hi') hstep i (by omega) (by omega)

theorem sound {t H G : ℕ} (h : check t H G = true) : row (G*t) H G = true := by
  simp only [check, power_eq, inv_eq, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨ht,hg,hh,he,hz⟩,test⟩ := h
  have hG : 0 < G := by omega
  have hD : 0 < cut t H 1 := Nat.sub_pos_of_lt ((Nat.mul_le_mul_right t hg).trans_lt hh)
  have hpow : 3^(t-1)*9 = 3^(t+1) := by
    rw [show (9:ℕ) = 3^2 by decide, ← pow_add, show t-1+2=t+1 by omega]
  rw [hpow] at test
  have ho : (3:ℕ)^(t+1) ≡ 1 [MOD 2] := by
    simpa only [one_pow] using (show (3:ℕ) ≡ 1 [MOD 2] by decide).pow (t+1)
  have hi := inverse ho hD ((cut t H 1).log2+1)
  rw [min_eq_left Nat.lt_log2_self.le] at hi
  have hd := hi
  rw [pow_succ, mul_assoc] at hd
  rw [row, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true]
  refine ⟨⟨hG, Nat.le_mul_of_pos_right _ ht, hh⟩, ?_⟩
  intro i hi'
  rw [List.mem_range] at hi'
  by_cases iz : i=0
  · subst i
    simp only [ok, floor_cut hG, zero_add, one_mul, Nat.mul_div_cancel_left _ hG, Bool.or_eq_true, decide_eq_true_eq]
    exact Or.inl he
  apply scan_sound hG ht hz hd (j:=1) le_rfl (inv3_lt _ _ _) _ test i (by omega) (by omega)
  simpa only [one_mul] using hi

#print axioms sound
end Suffix.Stride
