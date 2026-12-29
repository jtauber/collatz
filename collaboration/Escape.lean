import EscapeCheck
import No77

/-! A height estimate on a trajectory avoiding the floor can be sharper
than the universal count bound. Keep the two internal falls. If their
sum is small, every exceptional residue descends in 1024 steps. -/
namespace Suffix.Escape
open Cycles Terras Real Finset
set_option maxHeartbeats 8000000
set_option maxRecDepth 10000

theorem reject {B A P L H : ℕ} (width : B < danger A 2+2)
    (tail : 179*H ≤ 306*A+305*(L+3))
    (checked : (List.range B).all (fun i => test B A P L (i+1)) = true)
    {x k m n l d r s t v N : ℕ} (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) x) (hx : x < 2^B)
    (hk : 1 ≤ k) (hm : 1 ≤ m) (hp : k+m ≤ P) (hs : k+m+n ≤ H)
    (hl : 1 ≤ l) (hd : 1 ≤ d) (hr : x+1=2^k*r)
    (h1 : 3^k*r = 2^l*t+1) (ht : t+1=2^m*s)
    (h2 : 3^m*s = 2^d*v+1) (hv : 2^n ∣ v+1) :
    179*(k+m+n) ≤ 306*A+305*(l+d+1) := by
  by_contra! h
  have hb : k ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp
    ((Nat.le_of_dvd (by omega : 0 < x+1) (show 2^k ∣ x+1 from ⟨r,hr⟩)).trans hx)
  have hq : 2 ≤ l+d ∧ l+d ≤ L+1 := by omega
  have htst := checked
  unfold danger at width
  simp only [test,List.all_eq_true,List.mem_range] at htst
  specialize htst (k-1) (by omega) (m-1) (by omega) (l+d-2) (by omega)
  rw [Nat.sub_add_cancel hk,Nat.sub_add_cancel hm,Nat.sub_add_cancel hq.1] at htst
  let D := danger A (l+d)-k+(l+d)
  let M := 2^D
  let u := FullModulus.inverse (3^k) D (D.log2+1)
  let c := (FullModulus.inverse (3^(k+m)) D (D.log2+1)*2^m)%M
  simp only [screen,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at htst
  have hdu : 3^k*u ≡ 1 [MOD M] := htst.1.2.2.1
  have hdc : 3^(k+m)*c ≡ 2^m [MOD M] := htst.1.2.2.2
  have he := TripleRuns.residue (a:=k) le_rfl (D:=D) (by unfold D danger; omega)
    h1 ht h2 hv hdu hdc
  rw [Nat.sub_self,pow_zero,one_mul] at he
  have hz := TripleCheck.mod_test (R:=M) (M:=M) (u:=u) (c:=c)
    (dvd_refl _) htst.1.1 htst.1.2.1 he
  have hr' : r < M := by
    apply Nat.lt_of_mul_lt_mul_left _ (a:=2^k)
    rw [←hr,show M = 2^D from rfl,←pow_add]
    exact lt_of_le_of_lt hx (Nat.pow_lt_pow_right (by decide) (by unfold D danger; omega))
  change (u+(M-c)*2^(l+d)+(c+M-u)*2^l)%M = r%M at hz
  rw [Nat.mod_eq_of_lt hr'] at hz
  have hc := htst.2 (l-1) (by omega)
  rw [Nat.sub_add_cancel hl,hz,←hr,Nat.add_sub_cancel,walk_eq] at hc
  have := hu.floor (2^10)
  omega

theorem loss {s t k l r : ℕ} (ht : 1024 ≤ t) (hl : 1 ≤ l)
    (hr : s+1=2^k*r) (he : 3^k*r=2^l*t+1) :
    306*log ((t : ℝ)+1) ≤ 306*log ((s : ℝ)+1) + (179*k-305*l)*log 2 := by
  have ht0 : (0 : ℝ) < t := by exact_mod_cast (show 0<t by omega)
  have he' : (2 : ℝ)^(k+l)*t ≤ 3^k*((s : ℝ)+1) := by
    exact_mod_cast (show 2^(k+l)*t ≤ 3^k*(s+1) by
      rw [hr,mul_left_comm,he,pow_add,mul_assoc]
      exact Nat.mul_le_mul_left _ (Nat.le_succ _))
  have h := Real.log_le_log (by positivity) he'
  rw [Real.log_mul (by positivity) ht0.ne', Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow] at h
  push_cast at h
  have h32 := Real.log_le_log (by positivity)
    (show (3:ℝ)^306 ≤ 2^485 by exact_mod_cast (show 3^306 ≤ 2^485 by decide +kernel))
  rw [Real.log_pow, Real.log_pow] at h32
  norm_num at h32
  have hsmall : 306 * log (((t:ℝ)+1)/t) ≤ log 2 := by
    have h01 : ((t:ℝ)+1)/t ≤ 1025/1024 := by
      rw [div_le_div_iff₀ ht0 (by norm_num)]
      linarith [(show (1024:ℝ) ≤ t by exact_mod_cast ht)]
    have hp : (1025/1024:ℝ)^306 ≤ 2 := by
      rw [div_pow, div_le_iff₀ (by positivity)]
      exact_mod_cast (show 1025^306 ≤ 2*1024^306 by decide +kernel)
    have hh := Real.log_le_log (by positivity)
      ((pow_le_pow_left₀ (by positivity) h01 306).trans hp)
    rw [Real.log_pow] at hh
    norm_num at hh
    exact hh
  rw [Real.log_div (by positivity) ht0.ne'] at hsmall
  have hl' : (1:ℝ) ≤ l := by exact_mod_cast hl
  linarith [mul_le_mul_of_nonneg_right hl' (Real.log_pos (by norm_num : (1:ℝ)<2)).le,
    mul_le_mul_of_nonneg_left h32 (Nat.cast_nonneg (α := ℝ) k)]

theorem grow {B A P L H : ℕ} (width : B < danger A 2+2)
    (tail : 179*H ≤ 306*A+305*(L+3))
    (checked : (List.range B).all (fun i => test B A P L (i+1)) = true)
    (hp : FullModulus.checkPair B (P+1) = true) (upper : TripleCheck.Upper B H)
    {y N j : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hx : start y j < 2^B) : start y (j+3) < 2^(B+A) := by
  obtain ⟨hk,r,l,hl,hr,h1⟩ := TripleRuns.data hy j
  obtain ⟨hm,s,d,hd,ht,h2⟩ := TripleRuns.data hy (j+1)
  obtain ⟨_,hv,_⟩ := FullModulus.block_data hy (j+2)
  have h := reject width tail checked hN (hu.shift (pos y j)) hx hk hm
    (Nat.le_of_lt_succ (FullModulus.two_runs hp hy hx))
    (upper hy hx) hl hd hr h1 ht h2 hv
  have a := loss (by have := start_floor hu (j+1); omega) hl hr h1
  have b := loss (by have := start_floor hu (j+1+1); omega) hd ht h2
  have c := growth hy hN hu (j+2)
  have hh : Height (start y j) (306*B) := height_of_lt (by simpa using hx)
  have he : (179:ℝ)*(klen y j + (klen y (j+1):ℝ) + klen y (j+2)) ≤
      306*(A:ℝ)+305*((l:ℝ)+d+1) := by exact_mod_cast h
  apply height_pow (h:=306*(B+A)) _ le_rfl
  unfold Height at hh ⊢
  push_cast at hh ⊢
  linarith only [hh,a,b,c,mul_le_mul_of_nonneg_right he
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

theorem prepend {B A P L H : ℕ} (width : B < danger A 2+2)
    (tail : 179*H ≤ 306*A+305*(L+3))
    (checked : (List.range B).all (fun i => test B A P L (i+1)) = true)
    (hp : FullModulus.checkPair B (P+1) = true) (upper : TripleCheck.Upper B H)
    {y N : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (ht : Envelope y (B+A) f) :
    Envelope y B (fun j => H+f (j-3)) := by
  intro a j hs
  have hk := upper hy hs
  have sum3 : ∑ i ∈ range 3, klen y (a+i) ≤ H := by
    rw [sum_range_succ,sum_range_succ,sum_range_one,Nat.add_zero]
    exact hk
  by_cases hj : j ≤ 3
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (sum3.trans (Nat.le_add_right _ _))
  have tail := ht (a+3) (j-3) (grow width tail checked hp upper hy hN hu hs)
  have e := sum_range_add (fun i => klen y (a+i)) 3 (j-3)
  rw [Nat.add_sub_of_le (by omega)] at e
  simp only [← Nat.add_assoc] at e
  rw [e]
  exact Nat.add_le_add sum3 tail

theorem grow119 {y N j : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hx : start y j < 2^77) : start y (j+3) < 2^119 :=
  grow (by decide) (by decide) clear pair WindowTriple.upper77 hy hN hu hx

theorem prepend77 {y N : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (ht : Envelope y 119 f) :
    Envelope y 77 (fun j => 87+f (j-3)) :=
  prepend (by decide) (by decide) clear pair WindowTriple.upper77 hy hN hu ht

#print axioms grow119
end Suffix.Escape
