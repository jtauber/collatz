import Finish38
import Finish71
import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-!
Interface to the statements of Collatz.MCycles.RiseCap.Valid in
duyvt6663/collatz, Collatz/MCycles/Capacity.lean. These definitions
are local. No external theorem is postulated. The numerical hypotheses
below remain arguments until the two Lean developments are linked.
-/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 6000000

def rise (x : ℕ) := padicValNat 2 (x+1)

def valley (x : ℕ) :=
  let k := rise x
  let z := 3^k * ((x+1)/2^k) - 1
  z / 2^padicValNat 2 z

def count : ℕ → ℕ → ℕ
  | 0, _ => 0
  | r+1, x => rise x + count r (valley x)

def Cap (r B P : ℕ) := ∀ x : ℕ, x%2=1 → x < 2^B → count r x ≤ P

private theorem v2 {k t : ℕ} (ht : t%2=1) : padicValNat 2 (2^k*t) = k := by
  have hn : t ≠ 0 := by omega
  have hd : ¬2 ∣ t := by rw [Nat.dvd_iff_mod_eq_zero]; omega
  have he := Nat.maxPowDvdDiv_of_pow_mul_eq (by positivity : 2^k*t ≠ 0) rfl hd
  exact congrArg Prod.fst he

theorem agree {y : ℕ} (hy : y%2=1) (j : ℕ) :
    rise (start y j) = klen y j ∧ valley (start y j) = start y (j+1) := by
  obtain ⟨_,r,l,hl,hr,ht⟩ := TripleRuns.data hy j
  have he : 2^l % 2 = 0 := Nat.mod_eq_zero_of_dvd (dvd_pow_self _ (by omega))
  have ho : r%2=1 := by
    have e := congrArg (fun x : ℕ => x%2) ht
    rw [Nat.mul_mod, Nat.pow_mod 3, Nat.add_mod, Nat.mul_mod (2^l), he] at e
    simpa using e
  have hk : rise (start y j) = klen y j := by rw [rise,hr,v2 ho]
  refine ⟨hk,?_⟩
  simp only [valley,hk,hr,Nat.mul_div_cancel_left _ (Nat.two_pow_pos _),ht,
    Nat.add_sub_cancel,v2 (start_odd hy (j+1))]

theorem count_eq {y : ℕ} (hy : y%2=1) (r j : ℕ) :
    count r (start y j) = ∑ i ∈ range r, klen y (j+i) := by
  induction r generalizing j with
  | zero => simp [count]
  | succ r ih =>
    rw [count,(agree hy j).1,(agree hy j).2,ih, sum_range_succ']
    rw [add_comm, Nat.add_zero]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    rw [show j+(i+1)=j+1+i by omega]

private theorem grow {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (a r : ℕ) :
    306*log ((start y (a+r):ℝ)+1) ≤ 306*log ((start y a:ℝ)+1) +
      (179*(↑(∑ i ∈ range r, klen y (a+i) : ℕ):ℝ)-305*r)*log 2 := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [← Nat.add_assoc,sum_range_succ]
    push_cast at ih ⊢
    linarith only [ih,growth hy hN hu (a+r)]

theorem addCap {y N r B P e t : ℕ} {f : ℕ → ℕ}
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) (h : Cap r B P)
    (he : e ≤ B) (hc : 306*e+179*P ≤ 306*t+305*r) (tail : Envelope y t f) :
    Envelope y e (fun j => P+f (j-r)) := by
  intro a j hs
  have hsum : ∑ i ∈ range r, klen y (a+i) ≤ P := by
    rw [← count_eq hy]
    exact h _ (start_odd hy a) (hs.trans_le (Nat.pow_le_pow_right (by decide) he))
  by_cases hj : j ≤ r
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (hsum.trans (Nat.le_add_right _ _))
  have hs0 : Height (start y a) (306*e) :=
    height_of_lt (by simpa using hs)
  have hn : (↑(306*e:ℕ):ℝ)+179*(↑(∑ i ∈ range r, klen y (a+i) : ℕ):ℝ)
      ≤ (↑(306*t:ℕ):ℝ)+305*r := by
    exact_mod_cast (show 306*e+179*(∑ i ∈ range r, klen y (a+i)) ≤ 306*t+305*r by omega)
  have hh : Height (start y (a+r)) (306*t) := by
    unfold Height at *
    linarith only [hs0,grow hy hN hu a r,
      mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  have htail := tail (a+r) (j-r) (height_pow hh le_rfl)
  have split := sum_range_add (fun i => klen y (a+i)) r (j-r)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add hsum htail

#print axioms count_eq
#print axioms addCap
end RunBridge
