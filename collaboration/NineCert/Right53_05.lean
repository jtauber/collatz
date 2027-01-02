import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (right53Idx presR53 tr53) 21983 21995 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (right53Idx presR53 tr53) 21995 22033 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (right53Idx presR53 tr53) 22033 22074 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (right53Idx presR53 tr53) 22074 22117 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (right53Idx presR53 tr53) 22117 22163 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (right53Idx presR53 tr53) 22163 22214 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (right53Idx presR53 tr53) 22214 22304 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (right53Idx presR53 tr53) 22304 23153 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (right53Idx presR53 tr53) 23153 23163 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (right53Idx presR53 tr53) 23163 23200 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (right53Idx presR53 tr53) 23200 23218 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (right53Idx presR53 tr53) 23218 23252 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (right53Idx presR53 tr53) 23252 23294 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (right53Idx presR53 tr53) 23294 23339 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (right53Idx presR53 tr53) 23339 23389 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (right53Idx presR53 tr53) 23389 23473 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (right53Idx presR53 tr53) 23473 23608 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (right53Idx presR53 tr53) 23608 24374 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (right53Idx presR53 tr53) 24374 24413 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (right53Idx presR53 tr53) 24413 24425 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (right53Idx presR53 tr53) 24425 24465 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (right53Idx presR53 tr53) 24465 24508 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (right53Idx presR53 tr53) 24508 24554 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (right53Idx presR53 tr53) 24554 24605 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (right53Idx presR53 tr53) 24605 24691 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (right53Idx presR53 tr53) 24691 24865 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (right53Idx presR53 tr53) 24865 25590 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (right53Idx presR53 tr53) 25590 25630 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (right53Idx presR53 tr53) 25630 25648 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (right53Idx presR53 tr53) 25648 25686 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (right53Idx presR53 tr53) 25686 25731 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (right53Idx presR53 tr53) 25731 25808 :=
  pureOfInterval (by decide +kernel)

theorem right53_05 : PureDone (right53Idx presR53 tr53) 21983 25808 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
