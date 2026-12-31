import Five122.Boundary
import Five122.Stage1_00
import Five122.Stage1_01
import Five122.Stage1_02
import Five122.Stage1_03
import Five122.Stage1_04
import Five122.Stage1_05
import Five122.Stage1_06
import Five122.Stage1_07
import Five122.Stage1_08
import Five122.Stage1_09
import Five122.Stage1_10
import Five122.Stage1_11
import Five122.Stage2_00
import Five122.Stage2_01
import Five122.Stage2_02
import Five122.Stage2_03
import Five122.Stage2_04
import Five122.Stage2_05
import Five122.Stage2_06
import Five122.Stage2_07
import Five122.Stage2_08
import Five122.Stage2_09
import Five122.Stage2_10
import Five122.Stage2_11
import Five122.Stage2_12
import Five122.Stage2_13
import Five122.Stage2_14
import Five122.Stage2_15
import Five122.Stage3_00
import Five122.Stage3_01
import Five122.Stage3_02
import Five122.Stage3_03
import Five122.Stage3_04
import Five122.Stage3_05
import Five122.Stage3_06
import Five122.Stage3_07

namespace Five122

theorem stage1_all : PureDone (checkStage1Pair invNat bloomL) 0 3782 :=
  (((((((((((stage1_00.append stage1_01).append stage1_02).append stage1_03).append stage1_04).append stage1_05).append stage1_06).append stage1_07).append stage1_08).append stage1_09).append stage1_10).append stage1_11)

theorem stage2_all : PureDone (checkStage2Pair invNat bloomL tableR) 0 20449 :=
  (((((((((((((((stage2_00.append stage2_01).append stage2_02).append stage2_03).append stage2_04).append stage2_05).append stage2_06).append stage2_07).append stage2_08).append stage2_09).append stage2_10).append stage2_11).append stage2_12).append stage2_13).append stage2_14).append stage2_15)

theorem stage3_all : PureDone (checkStage3Pair invNat tableR) 0 3782 :=
  (((((((stage3_00.append stage3_01).append stage3_02).append stage3_03).append stage3_04).append stage3_05).append stage3_06).append stage3_07)

end Five122
