import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct7Idx sevenSorted) 516 554 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct7Idx sevenSorted) 554 560 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct7Idx sevenSorted) 560 600 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct7Idx sevenSorted) 600 605 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct7Idx sevenSorted) 605 646 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct7Idx sevenSorted) 646 653 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct7Idx sevenSorted) 653 694 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct7Idx sevenSorted) 694 737 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct7Idx sevenSorted) 737 747 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct7Idx sevenSorted) 747 790 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct7Idx sevenSorted) 790 836 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct7Idx sevenSorted) 836 884 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct7Idx sevenSorted) 884 969 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct7Idx sevenSorted) 969 1060 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct7Idx sevenSorted) 1060 1197 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct7Idx sevenSorted) 1197 2116 :=
  pureOfInterval (by decide +kernel)

theorem direct7_03 : PureDone (direct7Idx sevenSorted) 516 2116 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15)

end NineCert
