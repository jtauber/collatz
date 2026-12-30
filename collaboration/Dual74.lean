import CapBridge
import Triple77
import Dual74Part0
import Dual74Part1
import Dual74Part2

namespace DualQuad
open QuadRect RunBridge

theorem upper74 : Cap 4 74 93 := by
  have t : Cap 3 74 87 := fun x hx hs =>
    Top2p.cap3_of_upper WindowTriple.upper77 x hx (hs.trans (by decide : (2:ℕ)^74 < 2^77))
  apply certify_cap4 (L:=15) (by decide : 0 < 37) t
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact check74_0
  · exact check74_1
  · exact check74_2
  · exact check74_3
  · exact check74_4
  · exact check74_5
  · exact check74_6
  · exact check74_7
  · exact check74_8
  · exact check74_9
  · exact check74_10
  · exact check74_11
  · exact check74_12
  · exact check74_13
  · exact check74_14
  · exact check74_15
  · exact check74_16
  · exact check74_17
  · exact check74_18
  · exact check74_19
  · exact check74_20
  · exact check74_21
  · exact check74_22
  · exact check74_23
  · exact check74_24
  · exact check74_25
  · exact check74_26
  · exact check74_27
  · exact check74_28
  · exact check74_29
  · exact check74_30
  · exact check74_31
  · exact check74_32
  · exact check74_33
  · exact check74_34
  · exact check74_35
  · exact check74_36

#print axioms upper74
end DualQuad
