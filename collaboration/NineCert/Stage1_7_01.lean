import NineCert.Kernel
import NineCert.Data

namespace NineCert

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem sub_00 : PureDone (full7Idx (markPresL7 presL7)) 4291 4296 :=
  pureOfInterval (by decide +kernel)

private theorem sub_01 : PureDone (full7Idx (markPresL7 presL7)) 4296 4304 :=
  pureOfInterval (by decide +kernel)

private theorem sub_02 : PureDone (full7Idx (markPresL7 presL7)) 4304 4328 :=
  pureOfInterval (by decide +kernel)

private theorem sub_03 : PureDone (full7Idx (markPresL7 presL7)) 4328 4332 :=
  pureOfInterval (by decide +kernel)

private theorem sub_04 : PureDone (full7Idx (markPresL7 presL7)) 4332 4338 :=
  pureOfInterval (by decide +kernel)

private theorem sub_05 : PureDone (full7Idx (markPresL7 presL7)) 4338 4349 :=
  pureOfInterval (by decide +kernel)

private theorem sub_06 : PureDone (full7Idx (markPresL7 presL7)) 4349 4376 :=
  pureOfInterval (by decide +kernel)

private theorem sub_07 : PureDone (full7Idx (markPresL7 presL7)) 4376 4383 :=
  pureOfInterval (by decide +kernel)

private theorem sub_08 : PureDone (full7Idx (markPresL7 presL7)) 4383 4419 :=
  pureOfInterval (by decide +kernel)

private theorem sub_09 : PureDone (full7Idx (markPresL7 presL7)) 4419 4426 :=
  pureOfInterval (by decide +kernel)

private theorem sub_10 : PureDone (full7Idx (markPresL7 presL7)) 4426 4465 :=
  pureOfInterval (by decide +kernel)

private theorem sub_11 : PureDone (full7Idx (markPresL7 presL7)) 4465 4473 :=
  pureOfInterval (by decide +kernel)

private theorem sub_12 : PureDone (full7Idx (markPresL7 presL7)) 4473 4514 :=
  pureOfInterval (by decide +kernel)

private theorem sub_13 : PureDone (full7Idx (markPresL7 presL7)) 4514 4534 :=
  pureOfInterval (by decide +kernel)

private theorem sub_14 : PureDone (full7Idx (markPresL7 presL7)) 4534 4569 :=
  pureOfInterval (by decide +kernel)

private theorem sub_15 : PureDone (full7Idx (markPresL7 presL7)) 4569 4612 :=
  pureOfInterval (by decide +kernel)

private theorem sub_16 : PureDone (full7Idx (markPresL7 presL7)) 4612 4659 :=
  pureOfInterval (by decide +kernel)

private theorem sub_17 : PureDone (full7Idx (markPresL7 presL7)) 4659 4711 :=
  pureOfInterval (by decide +kernel)

private theorem sub_18 : PureDone (full7Idx (markPresL7 presL7)) 4711 4790 :=
  pureOfInterval (by decide +kernel)

private theorem sub_19 : PureDone (full7Idx (markPresL7 presL7)) 4790 4880 :=
  pureOfInterval (by decide +kernel)

private theorem sub_20 : PureDone (full7Idx (markPresL7 presL7)) 4880 4976 :=
  pureOfInterval (by decide +kernel)

private theorem sub_21 : PureDone (full7Idx (markPresL7 presL7)) 4976 5158 :=
  pureOfInterval (by decide +kernel)

private theorem sub_22 : PureDone (full7Idx (markPresL7 presL7)) 5158 6399 :=
  pureOfInterval (by decide +kernel)

private theorem sub_23 : PureDone (full7Idx (markPresL7 presL7)) 6399 6401 :=
  pureOfInterval (by decide +kernel)

private theorem sub_24 : PureDone (full7Idx (markPresL7 presL7)) 6401 6405 :=
  pureOfInterval (by decide +kernel)

private theorem sub_25 : PureDone (full7Idx (markPresL7 presL7)) 6405 6409 :=
  pureOfInterval (by decide +kernel)

private theorem sub_26 : PureDone (full7Idx (markPresL7 presL7)) 6409 6415 :=
  pureOfInterval (by decide +kernel)

private theorem sub_27 : PureDone (full7Idx (markPresL7 presL7)) 6415 6427 :=
  pureOfInterval (by decide +kernel)

private theorem sub_28 : PureDone (full7Idx (markPresL7 presL7)) 6427 6447 :=
  pureOfInterval (by decide +kernel)

private theorem sub_29 : PureDone (full7Idx (markPresL7 presL7)) 6447 6453 :=
  pureOfInterval (by decide +kernel)

private theorem sub_30 : PureDone (full7Idx (markPresL7 presL7)) 6453 6461 :=
  pureOfInterval (by decide +kernel)

private theorem sub_31 : PureDone (full7Idx (markPresL7 presL7)) 6461 6492 :=
  pureOfInterval (by decide +kernel)

theorem stage1_7_01 : PureDone (full7Idx (markPresL7 presL7)) 4291 6492 :=
  (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append (PureDone.append sub_00 sub_01) sub_02) sub_03) sub_04) sub_05) sub_06) sub_07) sub_08) sub_09) sub_10) sub_11) sub_12) sub_13) sub_14) sub_15) sub_16) sub_17) sub_18) sub_19) sub_20) sub_21) sub_22) sub_23) sub_24) sub_25) sub_26) sub_27) sub_28) sub_29) sub_30) sub_31)

end NineCert
