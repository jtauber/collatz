import StrideJoint
import RunPlan

namespace Suffix.Stride
set_option Elab.async false
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000

theorem example32 : row 2097152 2201085 32 = true :=
  sound (t:=65536) (G:=32) (H:=2201085) (by decide +kernel)

theorem exampleJoint : row 327680 431613 5 = true ∧ row 589824 901502 3 = true :=
  joint_sound (t:=65536) (m:=2) (G:=5) (H:=431613) (F:=3) (J:=901502)
    (by decide +kernel)

theorem examplePlan : Trade.Plan (306*327680) 4 1333113 := by
  exact Trade.Plan.join (e:=306*327680) (t:=306*589824) (r:=2) (s:=2)
    (P:=431612) (K:=901501) (.ofPair exampleJoint.1) (.ofPair exampleJoint.2)
    (by decide +kernel)

#print axioms example32
#print axioms exampleJoint
#print axioms examplePlan
end Suffix.Stride
