import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct7Idx sevenSorted) 145 148 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct7Idx sevenSorted) 148 153 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct7Idx sevenSorted) 153 168 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct7Idx sevenSorted) 168 187 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct7Idx sevenSorted) 187 190 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct7Idx sevenSorted) 190 193 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct7Idx sevenSorted) 193 197 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct7Idx sevenSorted) 197 207 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct7Idx sevenSorted) 207 233 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct7Idx sevenSorted) 233 236 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct7Idx sevenSorted) 236 239 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct7Idx sevenSorted) 239 244 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct7Idx sevenSorted) 244 277 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct7Idx sevenSorted) 277 280 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct7Idx sevenSorted) 280 283 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct7Idx sevenSorted) 283 288 :=
  pureOfInterval (by decide +kernel)

theorem direct7_01 : PureDone (direct7Idx sevenSorted) 145 288 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15)

end NineCert
