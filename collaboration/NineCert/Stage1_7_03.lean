import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (full7Idx (markPresL7 presL7)) 8981 9075 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (full7Idx (markPresL7 presL7)) 9075 9251 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (full7Idx (markPresL7 presL7)) 9251 9714 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (full7Idx (markPresL7 presL7)) 9714 10635 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (full7Idx (markPresL7 presL7)) 10635 10639 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (full7Idx (markPresL7 presL7)) 10639 10644 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (full7Idx (markPresL7 presL7)) 10644 10651 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (full7Idx (markPresL7 presL7)) 10651 10679 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (full7Idx (markPresL7 presL7)) 10679 10684 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (full7Idx (markPresL7 presL7)) 10684 10693 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (full7Idx (markPresL7 presL7)) 10693 10726 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (full7Idx (markPresL7 presL7)) 10726 10735 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (full7Idx (markPresL7 presL7)) 10735 10773 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (full7Idx (markPresL7 presL7)) 10773 10789 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (full7Idx (markPresL7 presL7)) 10789 10827 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (full7Idx (markPresL7 presL7)) 10827 10871 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (full7Idx (markPresL7 presL7)) 10871 10920 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (full7Idx (markPresL7 presL7)) 10920 11002 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (full7Idx (markPresL7 presL7)) 11002 11061 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (full7Idx (markPresL7 presL7)) 11061 11186 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (full7Idx (markPresL7 presL7)) 11186 11332 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (full7Idx (markPresL7 presL7)) 11332 12749 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (full7Idx (markPresL7 presL7)) 12749 12753 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (full7Idx (markPresL7 presL7)) 12753 12757 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (full7Idx (markPresL7 presL7)) 12757 12763 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (full7Idx (markPresL7 presL7)) 12763 12774 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (full7Idx (markPresL7 presL7)) 12774 12799 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (full7Idx (markPresL7 presL7)) 12799 12806 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (full7Idx (markPresL7 presL7)) 12806 12842 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (full7Idx (markPresL7 presL7)) 12842 12850 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (full7Idx (markPresL7 presL7)) 12850 12890 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (full7Idx (markPresL7 presL7)) 12890 12933 :=
  pureOfInterval (by decide +kernel)

theorem stage1_7_03 : PureDone (full7Idx (markPresL7 presL7)) 8981 12933 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
