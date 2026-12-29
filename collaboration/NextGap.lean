import Cycles.Quads

namespace Suffix
open Cycles Real Finset
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem nextGap :
    (139 : ℝ) / 2^119 <
      3864812267597295609689840565 * log 2 - 2438425051595107335801557824 * log 3 ∧
      4693379534815017050757210536 * log 2 < 2961192793318160248825795741 * log 3 := by
  obtain ⟨u1,u2⟩ := log_one_sub_near (x := 1/9) (by norm_num) (by norm_num) 62
  obtain ⟨v1,v2⟩ := log_one_sub_near (x := 1/4) (by norm_num) (by norm_num) 99
  rw [show (1:ℝ)-1/9 = 8/9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1:ℝ)-1/4 = 3/4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  constructor <;> linarith


#print axioms nextGap
end Suffix
