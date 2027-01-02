import NineCert.Kernel

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (direct53Idx) 4281 4870 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (direct53Idx) 4870 4871 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (direct53Idx) 4871 4873 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (direct53Idx) 4873 4874 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (direct53Idx) 4874 4875 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (direct53Idx) 4875 4877 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (direct53Idx) 4877 4878 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (direct53Idx) 4878 4880 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (direct53Idx) 4880 4883 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (direct53Idx) 4883 4914 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (direct53Idx) 4914 4917 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (direct53Idx) 4917 4919 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (direct53Idx) 4919 4922 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (direct53Idx) 4922 4925 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (direct53Idx) 4925 4959 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (direct53Idx) 4959 4963 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (direct53Idx) 4963 4969 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (direct53Idx) 4969 5008 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (direct53Idx) 5008 5557 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (direct53Idx) 5557 5559 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (direct53Idx) 5559 5560 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (direct53Idx) 5560 5562 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (direct53Idx) 5562 5563 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (direct53Idx) 5563 5564 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (direct53Idx) 5564 5566 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (direct53Idx) 5566 5568 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (direct53Idx) 5568 5571 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (direct53Idx) 5571 5602 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (direct53Idx) 5602 5604 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (direct53Idx) 5604 5607 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (direct53Idx) 5607 5609 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (direct53Idx) 5609 5612 :=
  pureOfInterval (by decide +kernel)

theorem direct53_02 : PureDone (direct53Idx) 4281 5612 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
