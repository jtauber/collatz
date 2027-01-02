import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct7Idx sevenSorted) 288 300 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct7Idx sevenSorted) 300 325 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct7Idx sevenSorted) 325 329 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct7Idx sevenSorted) 329 334 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct7Idx sevenSorted) 334 369 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct7Idx sevenSorted) 369 372 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct7Idx sevenSorted) 372 376 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct7Idx sevenSorted) 376 384 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct7Idx sevenSorted) 384 417 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct7Idx sevenSorted) 417 421 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct7Idx sevenSorted) 421 428 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct7Idx sevenSorted) 428 463 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct7Idx sevenSorted) 463 467 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct7Idx sevenSorted) 467 477 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct7Idx sevenSorted) 477 510 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct7Idx sevenSorted) 510 516 :=
  pureOfInterval (by decide +kernel)

theorem direct7_02 : PureDone (direct7Idx sevenSorted) 288 516 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15)

end NineCert
