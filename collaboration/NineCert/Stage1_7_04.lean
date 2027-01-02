import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (full7Idx (markPresL7 presL7)) 12933 12951 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (full7Idx (markPresL7 presL7)) 12951 13026 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (full7Idx (markPresL7 presL7)) 13026 13076 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (full7Idx (markPresL7 presL7)) 13076 13165 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (full7Idx (markPresL7 presL7)) 13165 13262 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (full7Idx (markPresL7 presL7)) 13262 13446 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (full7Idx (markPresL7 presL7)) 13446 14867 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (full7Idx (markPresL7 presL7)) 14867 14871 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (full7Idx (markPresL7 presL7)) 14871 14876 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (full7Idx (markPresL7 presL7)) 14876 14883 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (full7Idx (markPresL7 presL7)) 14883 14913 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (full7Idx (markPresL7 presL7)) 14913 14920 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (full7Idx (markPresL7 presL7)) 14920 14934 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (full7Idx (markPresL7 presL7)) 14934 14965 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (full7Idx (markPresL7 presL7)) 14965 15006 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (full7Idx (markPresL7 presL7)) 15006 15050 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (full7Idx (markPresL7 presL7)) 15050 15097 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (full7Idx (markPresL7 presL7)) 15097 15146 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (full7Idx (markPresL7 presL7)) 15146 15235 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (full7Idx (markPresL7 presL7)) 15235 15331 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (full7Idx (markPresL7 presL7)) 15331 15514 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (full7Idx (markPresL7 presL7)) 15514 16984 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (full7Idx (markPresL7 presL7)) 16984 16988 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (full7Idx (markPresL7 presL7)) 16988 16993 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (full7Idx (markPresL7 presL7)) 16993 17002 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (full7Idx (markPresL7 presL7)) 17002 17032 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (full7Idx (markPresL7 presL7)) 17032 17040 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (full7Idx (markPresL7 presL7)) 17040 17077 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (full7Idx (markPresL7 presL7)) 17077 17092 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (full7Idx (markPresL7 presL7)) 17092 17132 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (full7Idx (markPresL7 presL7)) 17132 17183 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (full7Idx (markPresL7 presL7)) 17183 17263 :=
  pureOfInterval (by decide +kernel)

theorem stage1_7_04 : PureDone (full7Idx (markPresL7 presL7)) 12933 17263 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
