import NineCert.Kernel

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct53Idx) 5612 5646 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct53Idx) 5646 5651 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct53Idx) 5651 5655 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct53Idx) 5655 5694 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct53Idx) 5694 6246 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct53Idx) 6246 6247 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct53Idx) 6247 6249 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct53Idx) 6249 6250 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct53Idx) 6250 6251 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct53Idx) 6251 6253 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct53Idx) 6253 6254 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct53Idx) 6254 6256 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct53Idx) 6256 6259 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct53Idx) 6259 6290 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct53Idx) 6290 6293 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct53Idx) 6293 6295 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (direct53Idx) 6295 6297 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (direct53Idx) 6297 6300 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (direct53Idx) 6300 6335 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (direct53Idx) 6335 6339 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (direct53Idx) 6339 6344 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (direct53Idx) 6344 6383 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (direct53Idx) 6383 6429 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (direct53Idx) 6429 6935 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (direct53Idx) 6935 6936 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (direct53Idx) 6936 6938 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (direct53Idx) 6938 6939 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (direct53Idx) 6939 6940 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (direct53Idx) 6940 6942 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (direct53Idx) 6942 6944 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (direct53Idx) 6944 6947 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (direct53Idx) 6947 6978 :=
  pureOfInterval (by decide +kernel)

theorem direct53_03 : PureDone (direct53Idx) 5612 6978 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
