import NineCert.Kernel

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct53Idx) 6978 6980 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct53Idx) 6980 6983 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct53Idx) 6983 6985 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct53Idx) 6985 6988 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct53Idx) 6988 7023 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct53Idx) 7023 7027 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct53Idx) 7027 7032 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct53Idx) 7032 7072 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct53Idx) 7072 7118 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct53Idx) 7118 7624 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct53Idx) 7624 7625 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct53Idx) 7625 7627 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct53Idx) 7627 7628 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct53Idx) 7628 7630 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct53Idx) 7630 7632 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct53Idx) 7632 7634 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (direct53Idx) 7634 7666 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (direct53Idx) 7666 7669 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (direct53Idx) 7669 7671 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (direct53Idx) 7671 7673 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (direct53Idx) 7673 7677 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (direct53Idx) 7677 7711 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (direct53Idx) 7711 7715 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (direct53Idx) 7715 7721 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (direct53Idx) 7721 7760 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (direct53Idx) 7760 7808 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (direct53Idx) 7808 8313 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (direct53Idx) 8313 8314 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (direct53Idx) 8314 8316 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (direct53Idx) 8316 8317 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (direct53Idx) 8317 8319 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (direct53Idx) 8319 8321 :=
  pureOfInterval (by decide +kernel)

theorem direct53_04 : PureDone (direct53Idx) 6978 8321 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
