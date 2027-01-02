import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (right53Idx presR53 tr53) 0 1276 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (right53Idx presR53 tr53) 1276 1285 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (right53Idx presR53 tr53) 1285 1296 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (right53Idx presR53 tr53) 1296 2489 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (right53Idx presR53 tr53) 2489 2498 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (right53Idx presR53 tr53) 2498 2507 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (right53Idx presR53 tr53) 2507 3702 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (right53Idx presR53 tr53) 3702 3711 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (right53Idx presR53 tr53) 3711 3720 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (right53Idx presR53 tr53) 3720 3746 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (right53Idx presR53 tr53) 3746 3757 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (right53Idx presR53 tr53) 3757 3768 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (right53Idx presR53 tr53) 3768 4919 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (right53Idx presR53 tr53) 4919 4927 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (right53Idx presR53 tr53) 4927 4937 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (right53Idx presR53 tr53) 4937 4963 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (right53Idx presR53 tr53) 4963 4974 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (right53Idx presR53 tr53) 4974 4987 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (right53Idx presR53 tr53) 4987 5015 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (right53Idx presR53 tr53) 5015 5028 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (right53Idx presR53 tr53) 5028 6134 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (right53Idx presR53 tr53) 6134 6143 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (right53Idx presR53 tr53) 6143 6153 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (right53Idx presR53 tr53) 6153 6180 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (right53Idx presR53 tr53) 6180 6190 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (right53Idx presR53 tr53) 6190 6206 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (right53Idx presR53 tr53) 6206 6232 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (right53Idx presR53 tr53) 6232 6245 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (right53Idx presR53 tr53) 6245 7351 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (right53Idx presR53 tr53) 7351 7360 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (right53Idx presR53 tr53) 7360 7370 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (right53Idx presR53 tr53) 7370 7397 :=
  pureOfInterval (by decide +kernel)

theorem right53_00 : PureDone (right53Idx presR53 tr53) 0 7397 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
