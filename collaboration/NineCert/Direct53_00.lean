import NineCert.Kernel

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct53Idx) 0 1430 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct53Idx) 1430 1432 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct53Idx) 1432 1433 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct53Idx) 1433 1434 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct53Idx) 1434 1436 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct53Idx) 1436 1437 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct53Idx) 1437 1439 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct53Idx) 1439 1441 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct53Idx) 1441 1445 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct53Idx) 1445 2118 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct53Idx) 2118 2119 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct53Idx) 2119 2121 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct53Idx) 2121 2122 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct53Idx) 2122 2123 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct53Idx) 2123 2125 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct53Idx) 2125 2126 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (direct53Idx) 2126 2128 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (direct53Idx) 2128 2132 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (direct53Idx) 2132 2805 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (direct53Idx) 2805 2807 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (direct53Idx) 2807 2808 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (direct53Idx) 2808 2810 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (direct53Idx) 2810 2811 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (direct53Idx) 2811 2812 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (direct53Idx) 2812 2814 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (direct53Idx) 2814 2816 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (direct53Idx) 2816 2818 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (direct53Idx) 2818 2850 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (direct53Idx) 2850 2852 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (direct53Idx) 2852 2855 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (direct53Idx) 2855 2857 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (direct53Idx) 2857 2860 :=
  pureOfInterval (by decide +kernel)

theorem direct53_00 : PureDone (direct53Idx) 0 2860 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
