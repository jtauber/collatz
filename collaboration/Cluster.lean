import TwoCuts

/-! A charge obstruction for clustered minima. The gap here is the
natural logarithm gap over one period of the shortcut map. -/
namespace Cluster
open Suffix Cycles Terras Real Finset
set_option maxHeartbeats 15000000

/-- If the gap is large, every d consecutive run starts contain a low one.
This argument needs no table of forward growth or backward valuations. -/
theorem dense {y p N d n B : ℕ} (hy : y%2=1) (hp : 0 < p)
    (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hN : 16 ≤ N) (hu : Unreachable (N-1) y)
    (hm : runs p y = n) (hd : d ≤ n)
    (gap : (d:ℝ)/↑(2^B:ℕ) + (arcCharge (n-d):ℝ)/(324*N) <
         (p:ℝ)*log 2 - (oddCount p y:ℝ)*log 3) (a : ℕ) :
    ∃ i < d, start y (a+i) < 2^B := by
  by_contra! high
  have gp : ∀ j, gterm y (j+runs p y) = gterm y j := by
    intro j
    simp only [gterm, klen, start_period hy hp hc he]
  have h := lam_le_sum_g hy hp hc he
  rw [← sum_shift_period gp a,hm,← Nat.add_sub_of_le hd,
    sum_range_add] at h
  simp only [← Nat.add_assoc] at h
  have left : ∑ i ∈ range d, gterm y (a+i) ≤ (d:ℝ)/↑(2^B:ℕ) := by
    calc
      _ ≤ ∑ _i ∈ range d, 1/↑(2^B:ℕ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity)
            (by exact_mod_cast high i (mem_range.mp hi)))
      _ = _ := by rw [sum_const,card_range,nsmul_eq_mul,← div_eq_mul_one_div]
  exact (not_lt_of_ge (h.trans
    (add_le_add left (arcCharge_le hy hN hu (a+d) (n-d))))) gap

def p41 : ℕ := 123139092617126647266
def k41 : ℕ := 77692117359936589403

theorem q41_gap :
    (157:ℝ)/↑(2^80:ℕ) + (arcCharge (169-157):ℝ)/(324*↑(2^71:ℕ)) <
      (p41:ℝ)*log 2 - (k41:ℝ)*log 3 := by
  have hc : arcCharge (169-157) = 2426 := by decide +kernel
  rw [hc]
  unfold p41 k41
  norm_num
  obtain ⟨hl,_,_,hu⟩ := log_two_three_55
  linarith only [hl,hu]

/-- At the q41 shape with 169 runs there must be two starts below 2^80
at circular distance at least 12. In particular no nine-position window
can contain every such start. -/
theorem q41_separated {y : ℕ} (hy : y%2=1) (hc : T^[p41] y = y)
    (he : T^[p41-1] y % 2 = 0) (hu : Unreachable (2^71-1) y)
    (hm : runs p41 y = 169) (hk : oddCount p41 y = k41) :
    ∃ a j : ℕ, start y a < 2^80 ∧ start y (a+j) < 2^80 ∧ 12 ≤ j ∧ j ≤ 157 := by
  have h := dense (B:=80) (d:=157) hy (by decide : 0 < p41) hc he
    (by decide +kernel : 16 ≤ 2^71) hu hm (by decide) (by rw [hk]; exact q41_gap)
  exact two_cuts (m:=169) (d:=157) (by decide) (by decide)
    (fun i => start y i < 2^80) h

/-- A direct way of applying a numerical arc bound. -/
theorem q41_excluded {y : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hc : T^[p41] y = y)
    (he : T^[p41-1] y % 2 = 0) (hu : Unreachable (2^71-1) y)
    (hm : runs p41 y = 169) (hk : oddCount p41 y = k41)
    (env : Envelope y 80 f) (price : f 157 + f 84 < k41) : False := by
  have hg := cut_gap (n:=169) (d:=157) hy (by decide : 0 < p41) hc he
    (by decide +kernel : 16 ≤ 2^71) hu hm.le (by decide) env (by rw [hk]; exact price)
  rw [hk] at hg
  exact (not_lt_of_ge hg) q41_gap

#print axioms dense
#print axioms q41_separated
#print axioms q41_excluded
end Cluster
