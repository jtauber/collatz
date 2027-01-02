import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct7Idx sevenSorted) 0 49 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct7Idx sevenSorted) 49 51 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct7Idx sevenSorted) 51 53 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct7Idx sevenSorted) 53 55 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct7Idx sevenSorted) 55 59 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct7Idx sevenSorted) 59 64 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct7Idx sevenSorted) 64 93 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct7Idx sevenSorted) 93 95 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct7Idx sevenSorted) 95 97 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct7Idx sevenSorted) 97 99 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct7Idx sevenSorted) 99 102 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct7Idx sevenSorted) 102 107 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct7Idx sevenSorted) 107 115 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct7Idx sevenSorted) 115 140 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct7Idx sevenSorted) 140 142 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct7Idx sevenSorted) 142 145 :=
  pureOfInterval (by decide +kernel)

theorem direct7_00 : PureDone (direct7Idx sevenSorted) 0 145 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15)

end NineCert
