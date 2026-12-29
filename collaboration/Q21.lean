import Adaptive
import Shapes

/-!
# A finite exceptional set for the 38-bit comparison

No hypothesis about external computations. A cycle with at most 88 runs
either has at least 72,057,431,991 odd steps or hits one of six exceptional
period/odd-count pairs. This does not exclude those pairs or the upper range.
-/

namespace ShapeStep
open Cycles Terras Real Suffix
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem at_start {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hu : Unreachable (2^38-1) y) (hn : runs p y ≤ 88) :
    72057431991 ≤ oddCount p y ∨ ∃ x : ℕ, 1 ≤ x ∧ x ≤ 6 ∧
      p = x*10439860591 ∧ oddCount p y = x*6586818670 := by
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have hK0 := one_le_oddCount hp hy
  have hK := advance hy hp hc he hN hu hn hK0 rows38
    0 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega, pos_zero] at e
    omega
  have hg : 0 < gap p (oddCount p y) := by
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hK0
    have h := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at h
    exact sub_pos.mpr h
  have bound {K d h : ℕ} {hs : List (ℕ × ℕ)} (t : tableOK h hs = true)
      (hk : K ≤ oddCount p y) (test : capOK 88 d K h hs = true) :
      gap p (oddCount p y) ≤ (d:ℝ)/2^(h/306) + (quadCharge (88-d):ℝ)/(4*2^38) := by
    have hb := suffix_gap hy hp hc he (by omega : 0 < 2^38) hu
      (Nat.two_pow_pos (h/306)) hm hn hk (cap_of_table hy hN hu t test)
    push_cast at hb
    rw [show (2:ℝ)^38 = 274877906944 by norm_num]
    exact hb
  refine q21_shapes hK0 hg ?_ ?_
  · simpa only [Nat.cast_ofNat] using bound (d:=48) rows38 hK (by decide +kernel)
  · intro hk
    simpa only [Nat.cast_ofNat] using bound (d:=61) rows38 hk (by decide +kernel)

theorem six_exceptions {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 88) :
    72057431991 ≤ oddCount p x ∨ ∃ r : ℕ, 1 ≤ r ∧ r ≤ 6 ∧
      p = r*10439860591 ∧ oddCount p x = r*6586818670 := by
  obtain ⟨a, ha⟩ := exists_least hp hc
  let y := T^[a] x
  have hper : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hu := unreachable_of_reaches_one hx reach_38 hnt
  have hy : 0 < y := by
    have := hu.floor a
    unfold y
    omega
  have hr : runs p y ≤ 88 := by
    unfold y
    rwa [runs_rotate hc a]
  have result := at_start (least_odd hy hmin) hp hper (least_pred_even hp hper hmin)
    (hu.shift a) hr
  unfold y at result
  rw [oddCount_rotate hc a] at result
  exact result

#print axioms six_exceptions
end ShapeStep
