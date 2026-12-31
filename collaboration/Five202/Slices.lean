import Five202.Boundary
import Five202.Stage1_00
import Five202.Stage1_01
import Five202.Stage1_02
import Five202.Stage1_03
import Five202.Stage1_04
import Five202.Stage1_05
import Five202.Stage1_06
import Five202.Stage1_07
import Five202.Stage1_08
import Five202.Stage1_09
import Five202.Stage1_10
import Five202.Stage1_11
import Five202.Stage1_12
import Five202.Stage1_13
import Five202.Stage1_14
import Five202.Stage1_15
import Five202.Stage2_00
import Five202.Stage2_01
import Five202.Stage2_02
import Five202.Stage2_03
import Five202.Stage2_04
import Five202.Stage2_05
import Five202.Stage2_06
import Five202.Stage2_07
import Five202.Stage2_08
import Five202.Stage2_09
import Five202.Stage2_10
import Five202.Stage2_11
import Five202.Stage2_12
import Five202.Stage2_13
import Five202.Stage2_14
import Five202.Stage2_15
import Five202.Stage2_16
import Five202.Stage2_17
import Five202.Stage2_18
import Five202.Stage2_19
import Five202.Stage2_20
import Five202.Stage2_21
import Five202.Stage2_22
import Five202.Stage2_23
import Five202.Stage2_24
import Five202.Stage2_25
import Five202.Stage2_26
import Five202.Stage2_27
import Five202.Stage2_28
import Five202.Stage2_29
import Five202.Stage2_30
import Five202.Stage2_31
import Five202.Stage3_00
import Five202.Stage3_01
import Five202.Stage3_02
import Five202.Stage3_03
import Five202.Stage3_04
import Five202.Stage3_05
import Five202.Stage3_06
import Five202.Stage3_07
import Five202.Stage3_08
import Five202.Stage3_09
import Five202.Stage3_10
import Five202.Stage3_11
import Five202.Stage3_12
import Five202.Stage3_13
import Five202.Stage3_14
import Five202.Stage3_15

namespace Five202

theorem stage1_all : PureDone (checkStage1Pair invNat bloomL) 0 10302 :=
  (((((((((((((((stage1_00.append stage1_01).append stage1_02).append stage1_03).append stage1_04).append stage1_05).append stage1_06).append stage1_07).append stage1_08).append stage1_09).append stage1_10).append stage1_11).append stage1_12).append stage1_13).append stage1_14).append stage1_15)

theorem stage2_all : PureDone (checkStage2Pair invNat bloomL tableR) 0 49729 :=
  (((((((((((((((((((((((((((((((stage2_00.append stage2_01).append stage2_02).append stage2_03).append stage2_04).append stage2_05).append stage2_06).append stage2_07).append stage2_08).append stage2_09).append stage2_10).append stage2_11).append stage2_12).append stage2_13).append stage2_14).append stage2_15).append stage2_16).append stage2_17).append stage2_18).append stage2_19).append stage2_20).append stage2_21).append stage2_22).append stage2_23).append stage2_24).append stage2_25).append stage2_26).append stage2_27).append stage2_28).append stage2_29).append stage2_30).append stage2_31)

theorem stage3_all : PureDone (checkStage3Pair invNat tableR) 0 10302 :=
  (((((((((((((((stage3_00.append stage3_01).append stage3_02).append stage3_03).append stage3_04).append stage3_05).append stage3_06).append stage3_07).append stage3_08).append stage3_09).append stage3_10).append stage3_11).append stage3_12).append stage3_13).append stage3_14).append stage3_15)

end Five202
