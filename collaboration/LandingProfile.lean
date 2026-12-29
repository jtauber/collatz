import SharpLanding

/-!
For a fixed odd length k, all possible landings after d even steps
belong to one *computable* residue class. Below 3^k it suffices to
inspect one representative per d. Only the extremal exponent needs
checking, since a longer block contains a suffix of the stated length.
-/
namespace LandingProfile
open Cycles Terras Descent SharpLanding
set_option maxHeartbeats 4000000

def residue (k d : ℕ) : ℕ :=
  let M := 3^k
  (M-1)*mpow M ((M+1)/2) d % M

theorem residue_lt (k d : ℕ) : residue k d < 3^k :=
  Nat.mod_lt _ (by positivity)

theorem residue_ok (k d : ℕ) : 2^d * residue k d + 1 ≡ 0 [MOD 3^k] := by
  let M := 3^k
  let a := (M+1)/2
  have he : 2*a=M+1 := by
    have hh : M%2=1 := by
      unfold M
      rw [Nat.pow_mod]
      simp
    unfold a
    omega
  have h : 2*a ≡ 1 [MOD M] := by
    rw [he,add_comm]
    exact Nat.add_mod_right _ _
  have hc : 2^d * mpow M a d ≡ 1 [MOD M] := by
    refine ((mpow_mod M a d).mul_left _).trans ?_
    rw [← mul_pow]
    simpa using h.pow d
  change 2^d*((M-1)*mpow M a d%M)+1 ≡ 0 [MOD M]
  refine (((Nat.mod_modEq _ M).mul_left _).add_right _).trans ?_
  rw [mul_left_comm]
  refine ((hc.mul_left (M-1)).add_right 1).trans ?_
  have hm : 0 < M := by unfold M; positivity
  rw [mul_one,Nat.sub_add_cancel hm]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)

/-- Exact even outside the range where a single representative suffices. -/
theorem block_iff_mod {k d t : ℕ} : Block k d t ↔ t % 3^k = residue k d := by
  rw [block_iff,← Nat.modEq_zero_iff_dvd]
  have hr := residue_ok k d
  have hu : Nat.Coprime (3^k) (2^d) :=
    ((by decide : Nat.Coprime 3 2).pow_left k).pow_right d
  constructor
  · intro h
    have g : t ≡ residue k d [MOD 3^k] :=
      Nat.ModEq.cancel_left_of_coprime hu (Nat.ModEq.add_right_cancel' 1 (h.trans hr.symm))
    exact Eq.trans g (Nat.mod_eq_of_lt (residue_lt _ _))
  · intro h
    rw [← h] at hr
    exact (((Nat.mod_modEq t (3^k)).symm.mul_left (2^d)).add_right 1).trans hr

theorem block_iff_eq {k d t : ℕ} (ht : t < 3^k) :
    Block k d t ↔ t = residue k d := by
  rw [block_iff_mod, Nat.mod_eq_of_lt ht]

/-- Testing a finite list of residues is equivalent to excluding all
incoming runs of length k or more in the given rectangle. -/
theorem criterion {k L U : ℕ} (hU : U ≤ 3^k) (ok : ℕ → Prop) :
    (∀ d < L, (residue k d)%2 = 1 → residue k d < U → ok (residue k d)) ↔
    (∀ m d t : ℕ, k ≤ m → d < L → t%2=1 → t < U → Block m d t → ok t) := by
  constructor
  · intro h m d t hm hd ho ht hb
    have e : Block k d t := block_iff.mpr (dvd_trans (pow_dvd_pow _ hm) (block_iff.mp hb))
    have he := (block_iff_eq (ht.trans_le hU)).mp e
    rw [he] at ho ht ⊢
    exact h d hd ho ht
  · intro h d hd ho ht
    exact h k d _ le_rfl hd ho ht ((block_iff_eq (ht.trans_le hU)).mpr rfl)

/-- To certify an exact maximum we only need one successful test at
k, and a complete absence of representatives at k+1. -/
theorem maximum_iff {k L U : ℕ} (hu : U ≤ 3^k) :
    IsGreatest {m : ℕ | ∃ d t : ℕ, d < L ∧ t%2=1 ∧ t < U ∧ Block m d t} k ↔
    (∃ d < L, (residue k d)%2=1 ∧ residue k d < U) ∧
    (∀ d < L, (residue (k+1) d)%2=1 → U ≤ residue (k+1) d) := by
  have hu' : U ≤ 3^(k+1) := hu.trans (Nat.pow_le_pow_right (by decide) (by omega))
  constructor
  · rintro ⟨⟨d,t,hd,ho,ht,hb⟩,upper⟩
    rw [(block_iff_eq (ht.trans_le hu)).mp hb] at ho ht
    refine ⟨⟨d,hd,ho,ht⟩,?_⟩
    intro i hi hg
    by_contra! h
    exact (Nat.not_succ_le_self k) (upper (show k+1 ∈ {m : ℕ | ∃ d t : ℕ,
      d < L ∧ t%2=1 ∧ t < U ∧ Block m d t} from
      ⟨i,_,hi,hg,h,(block_iff_eq (h.trans_le hu')).mpr rfl⟩))
  · rintro ⟨⟨d,hd,ho,ht⟩,top⟩
    refine ⟨⟨d,_,hd,ho,ht,(block_iff_eq (ht.trans_le hu)).mpr rfl⟩,?_⟩
    rintro m ⟨i,t,hi,hg,hb,hr⟩
    by_contra! h
    exact (criterion (L:=L) hu' (fun _ => False)).mp
      (fun j hj he hlt => not_lt_of_ge (top j hj he) hlt) m i t h hi hg hb hr

def Safe (k L U : ℕ) : Prop :=
  ∀ d < L, (residue k d)%2 = 1 → residue k d < U → ∃ i, T^[i] (residue k d) = 1

theorem safe50 : Safe 50 10439860591 (2^48) := by
  intro d hd ho ht
  have hb : Block 50 d (residue 50 d) := (block_iff_eq (residue_lt _ _)).mpr rfl
  by_contra! hn
  have := avoiding hd ho ht hb hn
  omega

theorem incoming {k L U p y j : ℕ} (hu : U ≤ 3^k) (h : Safe k L U)
    (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y) (hn : ∀ i, T^[i] y ≠ 1)
    (hl : p ≤ L) (ht : start y (j+1) < U) : klen y j < k := by
  obtain ⟨d,hd,he⟩ := landing (j:=j) hy hp hc
  by_contra! hm
  obtain ⟨i,hi⟩ := (criterion (L:=L) hu (fun t => ∃ a, T^[a] t = 1)).mp h
    (klen y j) d _ hm (hd.trans_le hl) (start_odd hy _) ht (block_iff.mpr he)
  unfold start at hi
  rw [iter_add] at hi
  exact hn _ hi

#print axioms maximum_iff
#print axioms incoming
end LandingProfile
