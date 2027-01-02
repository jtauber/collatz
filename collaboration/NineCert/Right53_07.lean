import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (right53Idx presR53 tr53) 31714 31767 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (right53Idx presR53 tr53) 31767 31850 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (right53Idx presR53 tr53) 31850 31980 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (right53Idx presR53 tr53) 31980 32879 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (right53Idx presR53 tr53) 32879 32925 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (right53Idx presR53 tr53) 32925 32975 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (right53Idx presR53 tr53) 32975 33063 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (right53Idx presR53 tr53) 33063 33197 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (right53Idx presR53 tr53) 33197 34096 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (right53Idx presR53 tr53) 34096 34145 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (right53Idx presR53 tr53) 34145 34232 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (right53Idx presR53 tr53) 34232 34330 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (right53Idx presR53 tr53) 34330 34641 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (right53Idx presR53 tr53) 34641 35358 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (right53Idx presR53 tr53) 35358 35448 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (right53Idx presR53 tr53) 35448 35583 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (right53Idx presR53 tr53) 35583 36528 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (right53Idx presR53 tr53) 36528 36617 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (right53Idx presR53 tr53) 36617 36751 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (right53Idx presR53 tr53) 36751 37742 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (right53Idx presR53 tr53) 37742 37833 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (right53Idx presR53 tr53) 37833 37973 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (right53Idx presR53 tr53) 37973 38964 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (right53Idx presR53 tr53) 38964 39101 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (right53Idx presR53 tr53) 39101 40176 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (right53Idx presR53 tr53) 40176 40317 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (right53Idx presR53 tr53) 40317 41435 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (right53Idx presR53 tr53) 41435 41751 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (right53Idx presR53 tr53) 41751 42834 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (right53Idx presR53 tr53) 42834 44138 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (right53Idx presR53 tr53) 44138 46389 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (right53Idx presR53 tr53) 46389 54675 :=
  pureOfInterval (by decide +kernel)

theorem right53_07 : PureDone (right53Idx presR53 tr53) 31714 54675 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
