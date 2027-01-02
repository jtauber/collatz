import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (full7Idx (markPresL7 presL7)) 0 2166 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (full7Idx (markPresL7 presL7)) 2166 2169 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (full7Idx (markPresL7 presL7)) 2169 2173 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (full7Idx (markPresL7 presL7)) 2173 2177 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (full7Idx (markPresL7 presL7)) 2177 2183 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (full7Idx (markPresL7 presL7)) 2183 2193 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (full7Idx (markPresL7 presL7)) 2193 2213 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (full7Idx (markPresL7 presL7)) 2213 2217 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (full7Idx (markPresL7 presL7)) 2217 2223 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (full7Idx (markPresL7 presL7)) 2223 2235 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (full7Idx (markPresL7 presL7)) 2235 2259 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (full7Idx (markPresL7 presL7)) 2259 2265 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (full7Idx (markPresL7 presL7)) 2265 2280 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (full7Idx (markPresL7 presL7)) 2280 2307 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (full7Idx (markPresL7 presL7)) 2307 2317 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (full7Idx (markPresL7 presL7)) 2317 2352 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (full7Idx (markPresL7 presL7)) 2352 2365 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (full7Idx (markPresL7 presL7)) 2365 2400 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (full7Idx (markPresL7 presL7)) 2400 2442 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (full7Idx (markPresL7 presL7)) 2442 2457 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (full7Idx (markPresL7 presL7)) 2457 2496 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (full7Idx (markPresL7 presL7)) 2496 2540 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (full7Idx (markPresL7 presL7)) 2540 2586 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (full7Idx (markPresL7 presL7)) 2586 2637 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (full7Idx (markPresL7 presL7)) 2637 2718 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (full7Idx (markPresL7 presL7)) 2718 2808 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (full7Idx (markPresL7 presL7)) 2808 2903 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (full7Idx (markPresL7 presL7)) 2903 3085 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (full7Idx (markPresL7 presL7)) 3085 4281 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (full7Idx (markPresL7 presL7)) 4281 4284 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (full7Idx (markPresL7 presL7)) 4284 4287 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (full7Idx (markPresL7 presL7)) 4287 4291 :=
  pureOfInterval (by decide +kernel)

theorem stage1_7_00 : PureDone (full7Idx (markPresL7 presL7)) 0 4291 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
