import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (full7Idx (markPresL7 presL7)) 23484 23571 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (full7Idx (markPresL7 presL7)) 23571 23709 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (full7Idx (markPresL7 presL7)) 23709 24077 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (full7Idx (markPresL7 presL7)) 24077 25455 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (full7Idx (markPresL7 presL7)) 25455 25462 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (full7Idx (markPresL7 presL7)) 25462 25499 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (full7Idx (markPresL7 presL7)) 25499 25510 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (full7Idx (markPresL7 presL7)) 25510 25553 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (full7Idx (markPresL7 presL7)) 25553 25636 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (full7Idx (markPresL7 presL7)) 25636 25732 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (full7Idx (markPresL7 presL7)) 25732 25962 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (full7Idx (markPresL7 presL7)) 25962 27571 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (full7Idx (markPresL7 presL7)) 27571 27578 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (full7Idx (markPresL7 presL7)) 27578 27615 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (full7Idx (markPresL7 presL7)) 27615 27627 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (full7Idx (markPresL7 presL7)) 27627 27675 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (full7Idx (markPresL7 presL7)) 27675 27760 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (full7Idx (markPresL7 presL7)) 27760 27939 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (full7Idx (markPresL7 presL7)) 27939 29686 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (full7Idx (markPresL7 presL7)) 29686 29693 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (full7Idx (markPresL7 presL7)) 29693 29731 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (full7Idx (markPresL7 presL7)) 29731 29744 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (full7Idx (markPresL7 presL7)) 29744 29823 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (full7Idx (markPresL7 presL7)) 29823 29919 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (full7Idx (markPresL7 presL7)) 29919 30237 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (full7Idx (markPresL7 presL7)) 30237 31807 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (full7Idx (markPresL7 presL7)) 31807 31817 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (full7Idx (markPresL7 presL7)) 31817 31857 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (full7Idx (markPresL7 presL7)) 31857 31911 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (full7Idx (markPresL7 presL7)) 31911 32042 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (full7Idx (markPresL7 presL7)) 32042 33920 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (full7Idx (markPresL7 presL7)) 33920 33927 :=
  pureOfInterval (by decide +kernel)

theorem stage1_7_06 : PureDone (full7Idx (markPresL7 presL7)) 23484 33927 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
