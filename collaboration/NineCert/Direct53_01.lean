import NineCert.Kernel

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct53Idx) 2860 3492 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct53Idx) 3492 3495 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct53Idx) 3495 3496 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct53Idx) 3496 3497 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct53Idx) 3497 3499 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct53Idx) 3499 3500 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct53Idx) 3500 3501 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct53Idx) 3501 3503 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct53Idx) 3503 3505 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct53Idx) 3505 3510 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct53Idx) 3510 3539 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct53Idx) 3539 3542 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct53Idx) 3542 3544 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct53Idx) 3544 3547 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct53Idx) 3547 3552 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct53Idx) 3552 4182 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (direct53Idx) 4182 4183 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (direct53Idx) 4183 4185 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (direct53Idx) 4185 4186 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (direct53Idx) 4186 4187 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (direct53Idx) 4187 4189 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (direct53Idx) 4189 4190 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (direct53Idx) 4190 4192 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (direct53Idx) 4192 4196 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (direct53Idx) 4196 4226 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (direct53Idx) 4226 4229 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (direct53Idx) 4229 4231 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (direct53Idx) 4231 4234 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (direct53Idx) 4234 4237 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (direct53Idx) 4237 4271 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (direct53Idx) 4271 4275 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (direct53Idx) 4275 4281 :=
  pureOfInterval (by decide +kernel)

theorem direct53_01 : PureDone (direct53Idx) 2860 4281 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
