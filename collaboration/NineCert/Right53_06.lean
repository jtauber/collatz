import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (right53Idx presR53 tr53) 25808 25862 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (right53Idx presR53 tr53) 25862 25991 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (right53Idx presR53 tr53) 25991 26802 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (right53Idx presR53 tr53) 26802 26818 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (right53Idx presR53 tr53) 26818 26855 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (right53Idx presR53 tr53) 26855 26898 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (right53Idx presR53 tr53) 26898 26944 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (right53Idx presR53 tr53) 26944 27024 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (right53Idx presR53 tr53) 27024 27079 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (right53Idx presR53 tr53) 27079 27213 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (right53Idx presR53 tr53) 27213 28019 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (right53Idx presR53 tr53) 28019 28061 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (right53Idx presR53 tr53) 28061 28105 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (right53Idx presR53 tr53) 28105 28151 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (right53Idx presR53 tr53) 28151 28199 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (right53Idx presR53 tr53) 28199 28285 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (right53Idx presR53 tr53) 28285 28383 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (right53Idx presR53 tr53) 28383 29233 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (right53Idx presR53 tr53) 29233 29276 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (right53Idx presR53 tr53) 29276 29320 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (right53Idx presR53 tr53) 29320 29367 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (right53Idx presR53 tr53) 29367 29417 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (right53Idx presR53 tr53) 29417 29506 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (right53Idx presR53 tr53) 29506 29680 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (right53Idx presR53 tr53) 29680 30452 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (right53Idx presR53 tr53) 30452 30497 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (right53Idx presR53 tr53) 30497 30544 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (right53Idx presR53 tr53) 30544 30627 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (right53Idx presR53 tr53) 30627 30717 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (right53Idx presR53 tr53) 30717 30857 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (right53Idx presR53 tr53) 30857 31668 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (right53Idx presR53 tr53) 31668 31714 :=
  pureOfInterval (by decide +kernel)

theorem right53_06 : PureDone (right53Idx presR53 tr53) 25808 31714 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
