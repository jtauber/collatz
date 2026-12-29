import No77

/-! The two 55-place log brackets separately do not determine the sign
of the next upper vector. Bound just this linear form directly with
the same two Taylor estimates as Cycles.Logs, keeping the remainders. -/
namespace Suffix
open Cycles Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem lastGap :
    (137 : ℝ) / 2^134 <
      3864812267597295609689840565 * log 2 - 2438425051595107335801557824 * log 3 := by
  obtain ⟨u1,u2⟩ := log_one_sub_near (x := 1/9) (by norm_num) (by norm_num) 62
  obtain ⟨v1,v2⟩ := log_one_sub_near (x := 1/4) (by norm_num) (by norm_num) 99
  rw [show (1:ℝ)-1/9 = 8/9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1:ℝ)-1/4 = 3/4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  linarith

#print axioms lastGap
end Suffix
