import CapBridge
import Triple77
import Exact74.R00
import Exact74.R01
import Exact74.R02
import Exact74.R03
import Exact74.R04
import Exact74.R05
import Exact74.R06
import Exact74.R07
import Exact74.R08
import Exact74.R09
import Exact74.R10
import Exact74.R11

namespace Local74
open QuadRect RunBridge

theorem upper : Cap 4 74 89 := by
  have t : Cap 3 74 87 := fun x hx hs =>
    Top2p.cap3_of_upper WindowTriple.upper77 x hx (hs.trans (by decide : (2:ℕ)^74 < 2^77))
  apply certify_cap4 (L:=20) (by decide : 0 < 74) t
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
  · exact check74_37
  · exact check74_38
  · exact check74_39
  · exact check74_40
  · exact check74_41
  · exact check74_42
  · exact check74_43
  · exact check74_44
  · exact check74_45
  · exact check74_46
  · exact check74_47
  · exact check74_48
  · exact check74_49
  · exact check74_50
  · exact check74_51
  · exact check74_52
  · exact check74_53
  · exact check74_54
  · exact check74_55
  · exact check74_56
  · exact check74_57
  · exact check74_58
  · exact check74_59
  · exact check74_60
  · exact check74_61
  · exact check74_62
  · exact check74_63
  · exact check74_64
  · exact check74_65
  · exact check74_66
  · exact check74_67
  · exact check74_68
  · exact check74_69
  · exact check74_70
  · exact check74_71
  · exact check74_72
  · exact check74_73

/-- Claude's witness attains the upper bound. -/
theorem witness :
    16375805296118719578111%2=1 ∧ 16375805296118719578111 < (2:ℕ)^74 ∧
    count 4 16375805296118719578111 = 89 := by decide +kernel

theorem sharp (k : ℕ) : Cap 4 74 k ↔ 89 ≤ k := by
  constructor
  · intro h
    exact witness.2.2.symm.trans_le (h _ witness.1 witness.2.1)
  · intro h x hx hs
    exact (upper x hx hs).trans h

#print axioms upper
#print axioms sharp
end Local74
