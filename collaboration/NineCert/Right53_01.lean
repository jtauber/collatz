import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (right53Idx presR53 tr53) 7397 7407 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (right53Idx presR53 tr53) 7407 7436 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (right53Idx presR53 tr53) 7436 7449 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (right53Idx presR53 tr53) 7449 7480 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (right53Idx presR53 tr53) 7480 7496 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (right53Idx presR53 tr53) 7496 8562 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (right53Idx presR53 tr53) 8562 8571 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (right53Idx presR53 tr53) 8571 8580 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (right53Idx presR53 tr53) 8580 8608 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (right53Idx presR53 tr53) 8608 8618 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (right53Idx presR53 tr53) 8618 8631 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (right53Idx presR53 tr53) 8631 8660 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (right53Idx presR53 tr53) 8660 8673 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (right53Idx presR53 tr53) 8673 8707 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (right53Idx presR53 tr53) 8707 9774 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (right53Idx presR53 tr53) 9774 9784 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (right53Idx presR53 tr53) 9784 9792 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (right53Idx presR53 tr53) 9792 9820 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (right53Idx presR53 tr53) 9820 9831 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (right53Idx presR53 tr53) 9831 9842 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (right53Idx presR53 tr53) 9842 9873 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (right53Idx presR53 tr53) 9873 9885 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (right53Idx presR53 tr53) 9885 9919 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (right53Idx presR53 tr53) 9919 9935 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (right53Idx presR53 tr53) 9935 9972 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (right53Idx presR53 tr53) 9972 10995 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (right53Idx presR53 tr53) 10995 11004 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (right53Idx presR53 tr53) 11004 11014 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (right53Idx presR53 tr53) 11014 11043 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (right53Idx presR53 tr53) 11043 11053 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (right53Idx presR53 tr53) 11053 11084 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (right53Idx presR53 tr53) 11084 11096 :=
  pureOfInterval (by decide +kernel)

theorem right53_01 : PureDone (right53Idx presR53 tr53) 7397 11096 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
