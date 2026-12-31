import Root45
import Triples

/-! A short interval can rule out a large two-run total even when the
whole height range admits it. Work with the offset from the leftmost
possible cofactor, so no search over individual roots is necessary. -/
namespace Root45
open Cycles Terras Suffix
set_option Elab.async false
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

def test (lo hi F K a l : ℕ) : Bool :=
  let L := lo / 2^a + 1
  let U := (hi+1) / 2^a
  let D := l+(K-a)
  let M := 2^D
  let v := inv3 (3^a) D (D.log2+1)
  let r := (v + M - (L + v*2^l)%M)%M
  decide (U < L ∨ 3^a*U < 2^l*F+1) ||
    decide (v*3^a % M = 1 ∧ U-L < r)

def interval (lo hi F K A B : ℕ) : Bool :=
  decide ((hi+1)/2^A ≤ lo/2^A ∧ 3^A*(hi+1) < 2^B*F) &&
    (List.range A).all fun a => (List.range B).all fun l => l == 0 || test lo hi F K a l

theorem offset {u L M v z : ℕ} (hm : 0 < M) (hl : L ≤ u)
    (he : u+z ≡ v [MOD M]) :
    (v+M-(L+z)%M)%M ≤ u-L := by
  let c := (L+z)%M
  have hc : c < M := Nat.mod_lt _ hm
  have hv : v+M ≡ v [MOD M] := by simp [Nat.ModEq]
  have h : u-L ≡ v+M-c [MOD M] := by
    apply Nat.ModEq.add_right_cancel' c
    rw [Nat.sub_add_cancel (by omega : c ≤ v+M)]
    have eq : u-L+(L+z) = u+z := by omega
    exact ((Nat.mod_modEq _ M).add_left (u-L)).trans (by rw [eq]; exact he.trans hv.symm)
  exact (show (v+M-c)%M = (u-L)%M from h.symm).le.trans (Nat.mod_le _ _)

theorem interval_sound {lo hi F K A B x : ℕ}
    (pass : interval lo hi F K A B = true) (hx : x%2=1)
    (hl : lo ≤ x) (hh : x ≤ hi) (hf : F ≤ start x 1) :
    klen x 0 + klen x 1 < K := by
  obtain ⟨_,u,l,h₁,hu,h₀⟩ := TripleRuns.data hx 0
  rw [start_zero] at hu
  obtain ⟨_,s,_,_,hs,_⟩ := TripleRuns.data hx 1
  simp only [interval,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at pass
  obtain ⟨⟨cut,stop⟩,tab⟩ := pass
  have ha : klen x 0 < A := by
    by_contra! h
    obtain ⟨w,hw⟩ := (pow_dvd_pow 2 h).trans (show 2^klen x 0 ∣ x+1 from ⟨u,hu⟩)
    have h₁' : w ≤ (hi+1)/2^A := (Nat.le_div_iff_mul_le (Nat.two_pow_pos _)).mpr
      (by rw [mul_comm,← hw]; omega)
    have h₂' : lo/2^A < w := (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _)).mpr
      (by rw [mul_comm,← hw]; omega)
    omega
  have hL : lo/2^klen x 0 + 1 ≤ u :=
    (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _)).mpr (by rw [mul_comm,← hu]; omega)
  have hU : u ≤ (hi+1)/2^klen x 0 :=
    (Nat.le_div_iff_mul_le (Nat.two_pow_pos _)).mpr (by rw [mul_comm,← hu]; omega)
  have le : 2^l*F+1 ≤ 3^klen x 0*u := by
    rw [h₀]; exact Nat.add_le_add_right (Nat.mul_le_mul_left _ hf) _
  have hb : l < B := by
    by_contra! h
    have low := Nat.mul_le_mul_right F (Nat.pow_le_pow_right (by decide : 0<2) h)
    have up := Nat.mul_le_mul (Nat.pow_le_pow_right (by decide : 0<3) ha.le)
      (hU.trans (Nat.div_le_self _ _))
    omega
  have ht := tab _ ha _ hb
  simp only [test,Bool.or_eq_true,beq_iff_eq,decide_eq_true_eq] at ht
  rcases ht with h|h|⟨inv,h⟩
  · omega
  · have := Nat.mul_le_mul_left (3^klen x 0) hU
    omega
  by_contra! hk
  let D := l+(K-klen x 0)
  let M := 2^D
  let v := inv3 (3^klen x 0) D (D.log2+1)
  have hd : M ∣ 2^(l+klen x 1) := pow_dvd_pow _ (by unfold D; omega)
  have he : 3^klen x 0*u + 2^l ≡ 1 [MOD M] := by
    rw [h₀,show 2^l*start x 1+1+2^l = 2^l*(start x 1+1)+1 by ring,hs,← mul_assoc,← pow_add]
    simpa only [zero_add] using
      (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hd s)).add_right 1
  have iv : v*3^klen x 0 ≡ 1 [MOD M] := by
    change v*3^klen x 0 % M = 1 % M
    rw [Nat.mod_eq_of_lt (one_lt_pow₀ (by decide : 1<(2:ℕ)) (show D ≠ 0 by unfold D; omega))]
    exact inv
  have hmod := he.mul_left v
  rw [mul_add, ← mul_assoc, mul_one] at hmod
  have eq := ((iv.symm.mul_right u).add_right (v*2^l)).trans hmod
  rw [one_mul] at eq
  exact (not_lt_of_ge ((offset (Nat.two_pow_pos _) hL eq).trans (Nat.sub_le_sub_right hU _))) h

theorem small : interval lower cap (2^100) 67 64 83 = true := by decide +kernel

#print axioms interval_sound
#print axioms small
theorem amplify {k a u v : ℕ} (h : 2^k*v ≤ 3^k*u) (ha : k ≤ a) :
    2^a*v ≤ 3^a*u := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le ha
  rw [add_comm, pow_add, pow_add, mul_assoc, mul_assoc]
  exact Nat.mul_le_mul (Nat.pow_le_pow_left (by decide) d) h

theorem twoLandings {x : ℕ} (hx : x%2=1)
    (hl : lower ≤ x) (hh : x ≤ cap) (hf : 2^100 ≤ start x 1) :
    start x 1 < 2^118 ∧ start x 2 < 2^118 := by
  have hk := interval_sound small hx hl hh hf
  obtain ⟨_,_,l,h₁,e⟩ := block_info hx 0
  rw [start_zero] at e
  obtain ⟨_,_,d,h₂,f⟩ := block_info hx 1
  have h {k l u v : ℕ} (h : 1 ≤ l)
      (e : 2^(k+l)*v+2^k = 3^k*(u+1)) :
      2^k*(2*v) ≤ 3^k*(u+1) := by
    rw [← e, ← mul_assoc, ← pow_succ]
    exact (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega))).trans
      (Nat.le_add_right _ _)
  have he := h h₁ e
  change 2^klen x 0*(2*start x 1) ≤ 3^klen x 0*(x+1) at he
  have hf' := h h₂ f
  have both : 2^(klen x 0+klen x 1)*(4*start x 2) ≤ 3^(klen x 0+klen x 1)*(x+3) := by
    have hh' : 2^klen x 0*(2*(start x 1+1)) ≤ 3^klen x 0*(x+3) := by
      have hpow := Nat.pow_le_pow_left (by decide : 2≤3) (klen x 0)
      rw [mul_add 2, mul_add, mul_one]
      rw [show x+3=x+1+2 by omega, mul_add (3^_)]
      omega
    rw [pow_add,pow_add,show 4*start x 2=2*(2*start x 2) by ring]
    calc
      _ = (2^klen x 0*2)*(2^klen x 1*(2*start x 2)) := by ring
      _ ≤ (2^klen x 0*2)*(3^klen x 1*(start x 1+1)) := Nat.mul_le_mul_left _ hf'
      _ = 3^klen x 1*(2^klen x 0*(2*(start x 1+1))) := by ring
      _ ≤ 3^klen x 1*(3^klen x 0*(x+3)) := Nat.mul_le_mul_left _ hh'
      _ = _ := by ring
  have two := amplify both (show klen x 0 + klen x 1 ≤ 66 by omega)
  unfold cap at hh
  norm_num at two
  constructor
  · have cut : klen x 0 < 64 := by
      obtain ⟨_,dv,_⟩ := block_info hx 0
      rw [start_zero] at dv
      by_contra! h64
      obtain ⟨w,hw⟩ := (pow_dvd_pow 2 h64).trans dv
      unfold lower at hl
      norm_num at hw
      omega
    have tighter := amplify he (show klen x 0 ≤ 63 by omega)
    norm_num at tighter
    omega
  · omega

theorem excluded_of_second {x : ℕ} (hx : x%2=1) (hc : T^[P] x = x)
    (hk : oddCount P x = K) (hu : x ≤ cap)
    (f₁ : 2^100 ≤ start x 1) (f₂ : 2^118 ≤ start x 2) : False :=
  (not_lt_of_ge f₂) (twoLandings hx (low (by omega) hc hk (first35 hx hu f₁)) hu f₁).2

#print axioms twoLandings
#print axioms excluded_of_second
end Root45
