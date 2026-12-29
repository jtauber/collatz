import NextCase

/-!
A necessary equation for the still-open 76-run case. The large exponents
remain symbolic. No large powers are evaluated in this reduction.
-/
namespace Suffix
open Cycles Terras
set_option maxHeartbeats 3000000

/-- The exponent in the block equation counts exactly the even inputs. -/
theorem even_cost {y j l r : ℕ} (hy : y%2=1)
    (hr : start y j+1 = 2^klen y j*r)
    (eq : 3^klen y j*r = 2^l*start y (j+1)+1) :
    pos y j + oddCount (pos y (j+1)) y + l =
      pos y (j+1) + oddCount (pos y j) y := by
  have ho := start_odd hy j
  obtain ⟨k,d,hk,_,hodd,hev,_,hb⟩ := block_spec ho
  have hkl : klen y j = k := by
    unfold klen
    rw [hb,(even_run hev).2,oddCount_of_odd hodd]
  have h := block_exact ho
  change 2^blockLen (start y j)*_ + 2^klen y j = 3^klen y j*(start y j+1) at h
  rw [hr,hkl,← start_succ,hb,pow_add,mul_assoc, mul_left_comm (3^k) (2^k),
      ← hkl,eq,mul_add,mul_one] at h
  have he := Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos _) (Nat.add_right_cancel h)
  have ht : 0 < start y (j+1) := by have := start_odd hy (j+1); omega
  have hdl : d = l := (Nat.pow_right_injective (by decide : 2 ≤ 2))
    (Nat.eq_of_mul_eq_mul_right ht he)
  have ho' : oddCount (pos y (j+1)) y = oddCount (pos y j) y + klen y j := by
    rw [pos_succ,oddCount_add]
    rfl
  rw [ho', pos_succ,hb,hkl,hdl]
  omega

/-- Two chosen runs use at most the period's even count minus one
mandatory even input for each of the other runs. -/
theorem two_cost {y p j l d n : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hn : runs p y = 2+n)
    (hl : pos y j + oddCount (pos y (j+1)) y + l =
      pos y (j+1) + oddCount (pos y j) y)
    (hd : pos y (j+1) + oddCount (pos y (j+2)) y + d =
      pos y (j+2) + oddCount (pos y (j+1)) y) :
    l+d+n+oddCount p y ≤ p := by
  have rest (i a : ℕ) : pos y i + oddCount (pos y (i+a)) y + a ≤
      pos y (i+a) + oddCount (pos y i) y := by
    induction a with
    | zero => simp
    | succ a ih =>
      obtain ⟨_,r,e,he',hr,eq⟩ := TripleRuns.data hy (i+a)
      have := even_cost hy hr eq
      rw [show i+a.succ = i+a+1 by omega]
      omega
  have sum := rest (j+2) n
  rw [Nat.add_assoc j 2 n,← hn,pos_add_period hc (pos_runs hy hp hc he) j,
      Nat.add_comm (pos y j) p,oddCount_add,hc] at sum
  omega

/-- The long first run requires many halvings before the small landing. -/
theorem shift_min {k m l d r s u t : ℕ} (hk : 258856747 ≤ k)
    (hr : 1 ≤ r) (ht : t < 2^45) (h1 : 3^k*r = 2^l*u+1)
    (hs : u+1 = 2^m*s) (h2 : 3^m*s = 2^d*t+1) :
    410278193 ≤ l+d := by
  have comp : 3^k ≤ 2^(l+d+45) := by
    calc
      _ ≤ 3^k*r := Nat.le_mul_of_pos_right _ hr
      _ = 2^l*u+1 := h1
      _ ≤ 2^l*(u+1) := by rw [mul_add,mul_one]; have := Nat.two_pow_pos l; omega
      _ = 2^l*(2^m*s) := by rw [hs]
      _ ≤ 2^l*(3^m*s) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
        (Nat.pow_le_pow_left (by decide : 2 ≤ 3) m))
      _ = 2^l*(2^d*t+1) := by rw [h2]
      _ ≤ 2^l*(2^d*2^45) := Nat.mul_le_mul_left _ (Nat.mul_lt_mul_of_pos_left ht (Nat.two_pow_pos d))
      _ = _ := by rw [← pow_add, ← pow_add, Nat.add_assoc]
  have hlog := Real.log_le_log (by positivity : (0:ℝ) < 3^k)
    (by exact_mod_cast comp : (3:ℝ)^k ≤ 2^(l+d+45))
  rw [Real.log_pow,Real.log_pow] at hlog
  obtain ⟨_,hu,hv,_⟩ := log_two_three_55
  by_contra! h
  have left := mul_le_mul_of_nonneg_right (show (258856747:ℝ) ≤ k by exact_mod_cast hk)
    (Real.log_nonneg (by norm_num : (1:ℝ) ≤ 3))
  have right := mul_le_mul_of_nonneg_right
    (show ((l+d+45:ℕ):ℝ) ≤ 410278237 by exact_mod_cast (show l+d+45 ≤ 410278237 by omega))
    (Real.log_nonneg (by norm_num : (1:ℝ) ≤ 2))
  linarith only [left,right,hlog,hu,hv]

/-- Necessary conditions only. Here k,m count odd steps and l,d count
the following even steps. The small final landing is t. -/
theorem necessary76 {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 76) :
    ∃ k m l d r t : ℕ, 258856747 ≤ k ∧ 1 ≤ m ∧ m < 51 ∧
      1 ≤ l ∧ l < 10439860591 ∧ 20 ≤ d ∧ d < 10439860591 ∧
      410278193 ≤ l+d ∧ l+d ≤ 3853041847 ∧
      1 ≤ r ∧ t%2=1 ∧ 2^38 ≤ t ∧ t < 2^45 ∧
      3^m ∣ 2^d*t+1 ∧ 3^(k+m)*r + 3^m*2^l = 3^m + 2^(l+m) + 2^(l+m+d)*t := by
  obtain ⟨ep,ek,j,hk,hm,huge,ht⟩ := next_case hy hp hc he hnt hn
  obtain ⟨_,r,l,hl,hr,h1⟩ := TripleRuns.data hy j
  obtain ⟨hm0,s,d,_,hs,h2⟩ := TripleRuns.data hy (j+1)
  have total := two_cost (n:=74) hy hp hc he hn (even_cost hy hr h1) (even_cost hy hs h2)
  rw [ek,ep] at total
  have hu := unreachable_of_reaches_one (by omega : 0 < y) reach_38 hnt
  have hf := start_floor hu (j+2)
  have hr0 : 1 ≤ r := by
    by_contra! h
    rw [show r=0 by omega,mul_zero] at hr
    omega
  have hd : 20 ≤ d := by
    by_contra! h
    have le := Nat.mul_le_mul (Nat.pow_le_pow_right (by decide : 0<2) (show d ≤ 19 by omega))
      (show start y (j+2) ≤ 2^45-1 by omega)
    have hsm := Nat.mul_le_mul_right s (Nat.pow_le_pow_left (by decide : 2 ≤ 3) (klen y (j+1)))
    rw [h2,← hs,show j+1+1=j+2 by rfl] at hsm
    omega
  have eq := TripleRuns.eliminate h1 hs h2
  rw [mul_add _ (start y (j+1+1)) 1,mul_one,← add_assoc] at eq
  exact ⟨klen y j,klen y (j+1),l,d,r,start y (j+2),hk,hm0,hm,hl,by omega,hd,by omega,
    shift_min hk hr0 ht h1 hs h2,by omega,hr0,start_odd hy _,by omega,ht,⟨s,h2.symm⟩,Nat.add_right_cancel eq⟩

#print axioms necessary76
end Suffix

namespace LandingFilter
open Cycles Terras

/-- Only 3,284 dictionary entries are needed for every stream. -/
theorem match76 {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 76) :
    ∃ m i b : ℕ, 1 ≤ m ∧ m < 51 ∧ 1 ≤ i ∧ i < 3675*1048576-20 ∧
      391 ≤ b ∧ b ≤ 3674 ∧ wordHit m i b := by
  obtain ⟨k,m,l,d,r,t,hk,hm,hm',hl,_,hd,_,hlo,hhi,_,_,_,ht,_,eq⟩ :=
    Suffix.necessary76 hy hp hc he hnt hn
  let b := (l+d)/1048576
  have hb : 391 ≤ b ∧ b ≤ 3674 := by unfold b; omega
  have hq : b*1048576 ≤ l+d := by unfold b; omega
  have hr : l+d-b*1048576 < 1048576 := by unfold b; omega
  refine ⟨m,3674*1048576+l-b*1048576,b,hm,hm',by omega,by omega,hb.1,hb.2,?_⟩
  exact hit (by omega : 661800 ≤ k) hq (by omega : b*1048576 ≤ 3674*1048576)
    hr.le ht precision eq

#print axioms match76
end LandingFilter
