import CapBridge
import Quad43Checks

namespace Quad43
open QuadRect RunBridge
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

theorem upper3 : Cap 3 43 53 :=
  Top2p.certify_cap3 (L:=16) (P:=51) (by decide : 0 < 43)
    (by decide +kernel) (by decide +kernel)

theorem upper : Cap 4 43 59 := by
  apply certify_cap4 (L:=14) (by decide : 0 < 43) upper3
  change (List.range 43).all test = true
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
  · exact check26
  · exact check27
  · exact check28
  · exact check29
  · exact check30
  · exact check31
  · exact check32
  · exact check33
  · exact check34
  · exact check35
  · exact check36
  · exact check37
  · exact check38
  · exact check39
  · exact check40
  · exact check41
  · exact check42

#print axioms upper
end Quad43
