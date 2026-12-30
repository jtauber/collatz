import CapBridge
import Triple77
import Quad77Part0
import Quad77Part1
import Quad77Part2

namespace Quad77
open QuadRect RunBridge

theorem upper : Cap 4 77 97 := by
  apply certify_cap4 (L:=15) (by decide : 0 < 26) (Top2p.cap3_of_upper WindowTriple.upper77)
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact check0
  · exact check1
  · exact check2
  · exact check3
  · exact check4
  · exact check5
  · exact check6
  · exact check7
  · exact check8
  · exact check9
  · exact check10
  · exact check11
  · exact check12
  · exact check13
  · exact check14
  · exact check15
  · exact check16
  · exact check17
  · exact check18
  · exact check19
  · exact check20
  · exact check21
  · exact check22
  · exact check23
  · exact check24
  · exact check25

#print axioms upper
end Quad77
