import Cycles.Quads

/-!
# Keep the entire even run in the residue test

After cancelling the initial power of two, a block gives
  3^k r + 2^l = 1 + 2^l (t+1).
If the next k' odd steps force 2^k' | t+1, the right side is one
modulo 2^(l+k'). The shorter test in RunBounds.lean uses only 2^k'.
This independent, small-height checker keeps the extra l bits.
-/

namespace FullModulus
open Cycles Terras
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

def inverse (z D : ℕ) : ℕ → ℕ
  | 0 => 1
  | i+1 =>
    let u := inverse z D i
    let M := 2^min D (2^(i+1))
    u*(M+2-z*u%M)%M

def checkShift (B H k u l : ℕ) : Bool :=
  let M := 2^(H-k+l)
  decide (3^k*u%M = 1 ∧ 2^(B-k) < (u+M-(u*2^l)%M)%M)

def checkPair (B H : ℕ) : Bool :=
  decide (B < H) && (List.range B).all fun i =>
    let k := i+1
    let D := H-k+2*B
    let u := inverse (3^k) D (D.log2+1)
    (List.range (2*B)).all fun j => checkShift B H k u (j+1)

theorem shift_sound {B H k l r t u : ℕ} (hh : k < H)
    (hc : checkShift B H k u l = true) (hr : r ≤ 2^(B-k))
    (he : 3^k*r = 2^l*t+1) (ht : 2^(H-k) ∣ t+1) : False := by
  let M := 2^(H-k+l)
  have hm : 1 < M := one_lt_pow₀ (by decide) (by omega)
  simp only [checkShift, decide_eq_true_eq] at hc
  have inv : 3^k*u ≡ 1 [MOD M] := by
    change 3^k*u%M = 1%M
    rw [Nat.mod_eq_of_lt hm]
    exact hc.1
  have div : M ∣ 2^l*(t+1) := by
    rw [show M = 2^l*2^(H-k) by unfold M; rw [← pow_add, add_comm]]
    exact Nat.mul_dvd_mul_left _ ht
  have h : 3^k*r+2^l ≡ 1 [MOD M] := by
    rw [he, show 2^l*t+1+2^l = 1+2^l*(t+1) by ring]
    exact (Nat.modEq_zero_iff_dvd.mpr div).add_left 1
  have h1 := h.mul_right u
  rw [show (3^k*r+2^l)*u = 3^k*u*r+u*2^l by ring, one_mul] at h1
  have h2 := (inv.mul_right r).add_right (u*2^l)
  rw [one_mul] at h2
  let v := (u*2^l)%M
  have hv : v < M := Nat.mod_lt _ (by omega)
  have e : r+v ≡ u [MOD M] := by
    change (r+(u*2^l)%M)%M = u%M
    rw [Nat.add_mod_mod]
    exact h2.symm.trans h1
  have e' : u+M-v ≡ r [MOD M] := by
    apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl v)
    rw [Nat.sub_add_cancel (by omega : v ≤ u+M)]
    exact (show u+M ≡ u [MOD M] from Nat.add_mod_right _ _).trans e.symm
  have bad : 2^(B-k) < (u+M-v)%M := hc.2
  change (u+M-v)%M = r%M at e'
  rw [e'] at bad
  exact (not_lt_of_ge ((Nat.mod_le r M).trans hr)) bad

/-- Applicable to any two consecutive odd runs, with no cycle or floor assumption. -/
theorem pair_sound {s t B H k l k' : ℕ} (hc : checkPair B H = true)
    (hs : s < 2^B) (ht : 0 < t) (hk : 1 ≤ k) (hl : 1 ≤ l)
    (hd : 2^k ∣ s+1) (hd' : 2^k' ∣ t+1)
    (he : 2^(k+l)*t+2^k = 3^k*(s+1)) : k+k' < H := by
  have hb : k ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans hs)
  obtain ⟨r, hr⟩ := hd
  have hr' : r ≤ 2^(B-k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [← pow_add, Nat.add_sub_of_le hb, ← hr]
    exact hs
  have e : 3^k*r = 2^l*t+1 := by
    apply Nat.mul_left_cancel (Nat.two_pow_pos k)
    rw [pow_add,hr] at he
    calc
      _ = 3^k*(2^k*r) := by ring
      _ = _ := by rw [← he]; ring
  have hl' : l ≤ 2*B := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    calc
      2^l ≤ 2^l*t := Nat.le_mul_of_pos_right _ ht
      _ ≤ 3^k*r := by omega
      _ ≤ 3^k*3^(B-k) := Nat.mul_le_mul_left _ (hr'.trans (Nat.pow_le_pow_left (by decide) _))
      _ = 3^B := by rw [← pow_add, Nat.add_sub_of_le hb]
      _ ≤ (2^2)^B := Nat.pow_le_pow_left (by decide) _
      _ = _ := (pow_mul _ _ _).symm
  by_contra! h
  simp only [checkPair, Bool.and_eq_true, decide_eq_true_eq,
    List.all_eq_true, List.mem_range] at hc
  have c := hc.2 (k-1) (by omega) (l-1) (by omega)
  rw [Nat.sub_add_cancel hk, Nat.sub_add_cancel hl] at c
  exact shift_sound (by omega : k < H) c hr' e
    (dvd_trans (pow_dvd_pow _ (by omega : H-k ≤ k')) hd')

theorem tight47 : checkPair 47 53 = true := by decide +kernel
theorem tight79 : checkPair 79 85 = true := by decide +kernel
theorem tight81 : checkPair 81 86 = true := by decide +kernel
#print axioms pair_sound
#print axioms tight47
#print axioms tight79
#print axioms tight81

end FullModulus

namespace FullModulus
open Cycles Terras
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

lemma block_data {y : ℕ} (hy : y%2=1) (j : ℕ) :
    1 ≤ klen y j ∧ 2^klen y j ∣ start y j+1 ∧
    ∃ l ≥ 1, 2^(klen y j+l)*start y (j+1)+2^klen y j =
      3^klen y j*(start y j+1) := by
  have hs := start_odd hy j
  obtain ⟨k,l,hk,hl,ho,hv,-,hb⟩ := block_spec hs
  have hkl : klen y j = k := by
    unfold klen
    rw [hb, (even_run hv).2, oddCount_of_odd ho]
  rw [hkl]
  refine ⟨hk, two_pow_dvd_of_odd_run ho, l, hl, ?_⟩
  have he := block_exact hs
  unfold klen at hkl
  rw [hkl,hb] at he
  rw [start_succ, hb]
  exact he

theorem two_runs {B H y j : ℕ} (hc : checkPair B H = true)
    (hy : y%2=1) (hs : start y j < 2^B) : klen y j + klen y (j+1) < H := by
  obtain ⟨hk,hd,l,hl,he⟩ := block_data hy j
  have ht := start_odd hy (j+1)
  exact pair_sound hc hs (by omega) hk hl hd (block_data hy (j+1)).2.1 he

lemma witness {s k l j : ℕ} (hy : s%2=1) (hd : 2^k ∣ s+1)
    (hev : ∀ i < l, T^[k+i] s%2 = 0) (hl : 1 ≤ l)
    (ht : T^[k+l] s%2 = 1) (hd' : 2^j ∣ T^[k+l] s+1) :
    k+j ≤ klen s 0 + klen s 1 := by
  obtain ⟨a,b,ha,hb,ho,hv,he,hbl⟩ := block_spec hy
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
  have hbb : l = b := by
    rcases lt_trichotomy l b with h|h|h
    · have := hv l h
      omega
    · exact h
    · have := hev b h
      omega
  subst b
  have hk0 : klen s 0 = k := by
    unfold klen
    rw [start_zero,hbl,(even_run hv).2,oddCount_of_odd ho]
  have hs1 : start s 1 = T^[k+l] s := by rw [start_succ,start_zero,hbl]
  rw [hk0]
  have ho' := start_odd hy 1
  obtain ⟨a,b,ha,hb,ho,hv,he,hbl⟩ := block_spec ho'
  have hj : j ≤ a := by
    by_contra! h
    have h0 := hv 0 hb
    rw [add_zero,hs1] at h0
    have := odd_run_of_two_pow_dvd hd' a h
    omega
  unfold klen
  rw [hbl, (even_run hv).2, oddCount_of_odd ho]
  omega

theorem sharp47 :
    (∀ y : ℕ, y%2=1 → y < 2^47 → klen y 0 + klen y 1 ≤ 52) ∧
    (∃ y : ℕ, y%2=1 ∧ y < 2^47 ∧ klen y 0 + klen y 1 = 52) := by
  have upper (y : ℕ) (hy : y%2=1) (hs : y < 2^47) :
      klen y 0 + klen y 1 ≤ 52 :=
    Nat.le_of_lt_succ (two_runs tight47 hy (j:=0) hs)
  refine ⟨upper,70368744177663,by decide,by decide,le_antisymm (upper _ (by decide)
    (by decide)) ?_⟩
  exact witness (k:=46) (l:=3) (j:=6) (by decide) (by decide +kernel)
    (by intro i hi; interval_cases i <;> decide +kernel) (by decide) (by decide +kernel)
    (by decide +kernel)

#print axioms two_runs
#print axioms sharp47
end FullModulus
