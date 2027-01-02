import NineCert.Heads
import NineCert.Direct7_00
import NineCert.Direct7_01
import NineCert.Direct7_02
import NineCert.Direct7_03
import NineCert.Stage1_7_00
import NineCert.Stage1_7_01
import NineCert.Stage1_7_02
import NineCert.Stage1_7_03
import NineCert.Stage1_7_04
import NineCert.Stage1_7_05
import NineCert.Stage1_7_06
import NineCert.Stage1_7_07
import NineCert.Stage2_7_00
import NineCert.Stage2_7_01
import NineCert.Stage2_7_02
import NineCert.Stage2_7_03
import NineCert.Stage2_7_04
import NineCert.Stage2_7_05
import NineCert.Stage2_7_06
import NineCert.Stage2_7_07
import NineCert.Stage2_7_08
import NineCert.Stage2_7_09
import NineCert.Stage2_7_10
import NineCert.Stage2_7_11
import NineCert.Stage2_7_12
import NineCert.Stage2_7_13
import NineCert.Stage2_7_14
import NineCert.Stage2_7_15
import NineCert.Stage2_7_16
import NineCert.Stage2_7_17
import NineCert.Stage2_7_18
import NineCert.Stage2_7_19
import NineCert.Stage2_7_20
import NineCert.Stage2_7_21
import NineCert.Stage2_7_22
import NineCert.Stage2_7_23
import NineCert.Stage2_7_24
import NineCert.Stage2_7_25
import NineCert.Stage2_7_26
import NineCert.Stage2_7_27
import NineCert.Stage2_7_28
import NineCert.Stage2_7_29
import NineCert.Stage2_7_30
import NineCert.Stage2_7_31
import NineCert.Stage3_7_00
import NineCert.Stage3_7_01
import NineCert.Stage3_7_02
import NineCert.Stage3_7_03
import NineCert.Stage3_7_04
import NineCert.Stage3_7_05
import NineCert.Stage3_7_06
import NineCert.Stage3_7_07
import NineCert.Direct53_00
import NineCert.Direct53_01
import NineCert.Direct53_02
import NineCert.Direct53_03
import NineCert.Direct53_04
import NineCert.Direct53_05
import NineCert.Direct53_06
import NineCert.Direct53_07
import NineCert.Right53_00
import NineCert.Right53_01
import NineCert.Right53_02
import NineCert.Right53_03
import NineCert.Right53_04
import NineCert.Right53_05
import NineCert.Right53_06
import NineCert.Right53_07
import NineCert.Left53_00
import NineCert.Left53_01
import NineCert.Left53_02
import NineCert.Left53_03
import NineCert.Left53_04
import NineCert.Left53_05
import NineCert.Left53_06
import NineCert.Left53_07
import NineCert.Left53_08
import NineCert.Left53_09
import NineCert.Left53_10
import NineCert.Left53_11
import NineCert.Left53_12
import NineCert.Left53_13
import NineCert.Left53_14
import NineCert.Left53_15

namespace NineCert

theorem direct7_done : PureDone (direct7Idx sevenSorted) 0 2116 :=
  (PureDone.append (PureDone.append (PureDone.append direct7_00 direct7_01) direct7_02) direct7_03)

theorem stage1_7_done : PureDone (full7Idx (markPresL7 presL7)) 0 97336 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append stage1_7_00 stage1_7_01) stage1_7_02) stage1_7_03) stage1_7_04) stage1_7_05) stage1_7_06) stage1_7_07)

theorem stage2_7_done : PureDone (right7Idx presL7 presR7 tr7) 0 250047 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append stage2_7_00 stage2_7_01) stage2_7_02) stage2_7_03) stage2_7_04) stage2_7_05) stage2_7_06) stage2_7_07) stage2_7_08) stage2_7_09) stage2_7_10) stage2_7_11) stage2_7_12) stage2_7_13) stage2_7_14) stage2_7_15) stage2_7_16) stage2_7_17) stage2_7_18) stage2_7_19) stage2_7_20) stage2_7_21) stage2_7_22) stage2_7_23) stage2_7_24) stage2_7_25) stage2_7_26) stage2_7_27) stage2_7_28) stage2_7_29) stage2_7_30) stage2_7_31)

theorem stage3_7_done : PureDone (full7Idx (join7Leaf sevenSorted presR7 tr7)) 0 97336 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append stage3_7_00 stage3_7_01) stage3_7_02) stage3_7_03) stage3_7_04) stage3_7_05) stage3_7_06) stage3_7_07)

theorem direct53_done : PureDone (direct53Idx) 0 29584 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append direct53_00 direct53_01) direct53_02) direct53_03) direct53_04) direct53_05) direct53_06) direct53_07)

theorem right53_done : PureDone (right53Idx presR53 tr53) 0 54675 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append right53_00 right53_01) right53_02) right53_03) right53_04) right53_05) right53_06) right53_07)

theorem left53_done : PureDone (left53Idx presR53 tr53) 0 414176 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append left53_00 left53_01) left53_02) left53_03) left53_04) left53_05) left53_06) left53_07) left53_08) left53_09) left53_10) left53_11) left53_12) left53_13) left53_14) left53_15)

end NineCert
