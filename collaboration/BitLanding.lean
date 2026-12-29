import WordFilter
import LastRun

/-!
Pack 1,048,576 consecutive shifts into one division. Five parallel
intersections find every possible 32-bit string of ones. A small t
with 3^51 dividing 2^d*t+1 would force such a string.
-/
namespace BitLanding
open Descent Cycles Terras
set_option maxHeartbeats 80000000
set_option maxRecDepth 10000
set_option Elab.async false

def ones (z : ℕ) : ℕ → ℕ
 | 0 => z
 | n+1 => let a := ones z n; a &&& (a >>> (2^n))

def check (M R i : ℕ) : Bool :=
  let e := (i+1)*R
  let x := mpow M ((M+1)/2) e
  decide ((mpow M 2 e*x)%M = 1) && decide (ones ((x <<< (R+32))/M) 5 = 0)

def verifyChunk (M R n : ℕ) : Bool :=
  (List.range n).all fun i => check M R i

theorem peelChunk {M R j : ℕ} (a : (List.range 15).all
    (fun i => check M R (j*15+i)) = true)
    (b : verifyChunk M R (j*15) = true) : verifyChunk M R ((j+1)*15) = true := by
  simp only [verifyChunk, List.all_eq_true, List.mem_range] at *
  intro i hi
  by_cases h : i < j*15
  · exact b i h
  · simpa only [Nat.add_sub_of_le (by omega : j*15 ≤ i)] using a (i-j*15) (by omega)

theorem detect {z j n : ℕ} (h : ∀ i < 2^n, z.testBit (j+i) = true) :
    (ones z n).testBit j = true := by
  induction n generalizing j with
  | zero => simpa [ones] using h 0 (by decide)
  | succ n ih =>
    rw [pow_succ] at h
    simp only [ones,Nat.testBit_and,Nat.testBit_shiftRight,Bool.and_eq_true]
    refine ⟨ih (fun i hi => h i (by omega)), ih ?_⟩
    intro i hi
    rw [show 2^n+j+i=j+(2^n+i) by omega]
    exact h _ (by omega)

theorem noWord {z j : ℕ} (hz : ones z 5 = 0) : (z >>> j) % 2^32 ≠ 2^32-1 := by
  intro hw
  have hh : ∀ i < 2^5, z.testBit (j+i) = true := by
    intro i hi
    have hi' : i < 32 := hi
    have ht := congrArg (fun a : ℕ => a.testBit i) hw
    simpa only [Nat.testBit_mod_two_pow,Nat.testBit_two_pow_sub_one,Nat.testBit_shiftRight,
      decide_eq_true hi',Bool.true_and] using ht
  have hh' := detect hh
  simp [hz] at hh'

theorem extract {x M R j : ℕ} (hj : j ≤ R) :
    (((x <<< (R+32))/M) >>> j) % 2^32 =
      LandingFilter.word (2^32) M (2^(R-j)*x) := by
  rw [LandingFilter.word_eq,Nat.shiftRight_eq_div_pow,Nat.shiftLeft_eq,
    Nat.div_right_comm,show R+32 = 32+(R-j)+j by omega,pow_add _ (32+(R-j)),
    ← mul_assoc,Nat.mul_div_cancel _ (Nat.two_pow_pos j),pow_add]
  ring_nf

theorem top {M a t : ℕ} (ht : 0 < t) (h : 2^32*t < M) (he : a+t ≡ 0 [MOD M]) :
    LandingFilter.word (2^32) M a = 2^32-1 := by
  have hm : 0 < M := by omega
  have he' : a%M + t ≡ M [MOD M] := by
    refine ((Nat.mod_modEq a M).add_right t).trans (he.trans ?_)
    exact (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)).symm
  have ha : a%M < M := Nat.mod_lt _ hm
  have heq : a%M+t = M := by
    have hv : a%M+t ≡ 0 [MOD M] := he'.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _))
    obtain ⟨r,hr⟩ := Nat.modEq_zero_iff_dvd.mp hv
    have : r < 2 := by
      by_contra! h2
      have := Nat.mul_le_mul_left M h2
      omega
    interval_cases r <;> simp at hr <;> omega
  unfold LandingFilter.word
  apply Nat.div_eq_of_lt_le <;> omega

theorem reject {M R i d t : ℕ} (hm : 1 < M) (hc : Nat.Coprime M 2)
    (h : check M R i = true) (hlo : i*R ≤ d) (hhi : d ≤ (i+1)*R)
    (ht : 0 < t) (hsmall : 2^32*t < M) (hd : M ∣ 2^d*t+1) : False := by
  let x := mpow M ((M+1)/2) ((i+1)*R)
  have hc' : (mpow M 2 ((i+1)*R)*x)%M = 1 ∧ ones ((x <<< (R+32))/M) 5 = 0 := by
    simpa only [check,x,Bool.and_eq_true,decide_eq_true_eq] using h
  have hx : 2^((i+1)*R)*x ≡ 1 [MOD M] := by
    apply ((mpow_mod M 2 ((i+1)*R)).mul_right x).symm.trans
    unfold Nat.ModEq
    rw [hc'.1,Nat.mod_eq_of_lt hm]
  rw [Nat.add_mul,one_mul] at hhi hx
  have ha : 2^(R-(d-i*R))*x + t ≡ 0 [MOD M] := by
    apply Nat.ModEq.cancel_left_of_coprime (hc.pow_right d)
    rw [mul_add,mul_zero,← mul_assoc,← pow_add,show d+(R-(d-i*R))=i*R+R by omega]
    refine (hx.add_right _).trans ?_
    rw [add_comm]
    exact Nat.modEq_zero_iff_dvd.mpr hd
  apply noWord (j:=d-i*R) hc'.2
  rw [extract (by omega)]
  exact top ht hsmall ha

/-- If the binary stream passes the test then every landing is short. -/
theorem short {D R n d t m : ℕ} (hm : 1 < 3^D) (hsize : 2^32*2^45 ≤ 3^D)
    (hR : 0 < R) (hv : verifyChunk (3^D) R n = true) (hd : d < n*R)
    (ht : 0 < t) (ht' : t < 2^45) (he : 3^m ∣ 2^d*t+1) : m < D := by
  by_contra! h
  have hq : d/R < n := (Nat.div_lt_iff_lt_mul hR).mpr hd
  rw [verifyChunk,List.all_eq_true] at hv
  apply reject hm ((by decide : Nat.Coprime 3 2).pow_left D)
    (hv _ (List.mem_range.mpr hq)) (Nat.div_mul_le_self d R) _ ht
    ((Nat.mul_lt_mul_of_pos_left ht' (by decide : 0 < 2^32)).trans_le hsize)
    (dvd_trans (pow_dvd_pow _ h) he)
  exact ((Nat.div_lt_iff_lt_mul hR).mp (Nat.lt_succ_self _)).le

/-- 9,960 large divisions cover all the required exponents d. -/
theorem packed : verifyChunk (3^51) 1048576 (664*15) = true := by
  iterate 664
    refine peelChunk (by decide +kernel) ?_
  rfl

/-- A uniform 50-step upper bound with no assumption about reaching 1. -/
theorem short51 {d t m : ℕ} (hd : d < 10439860591)
    (ht : 0 < t) (ht' : t < 2^45) (he : 3^m ∣ 2^d*t+1) : m < 51 :=
  short (by decide) (by decide) (by decide) packed (by omega : d < 664*15*1048576) ht ht' he

theorem landing51 {p y j : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (hl : p ≤ 10439860591) (ht : start y (j+1) < 2^45) : klen y j < 51 := by
  obtain ⟨l,hlt,hd⟩ := Descent.landing (j:=j) hy hp hc
  have := start_odd hy (j+1)
  exact short51 (hlt.trans_le hl) (by omega : 0 < start y (j+1)) ht hd

#print axioms landing51
end BitLanding
