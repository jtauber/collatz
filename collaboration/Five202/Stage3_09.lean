import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_09_0 : pureInterval (checkStage3Pair invNat tableR) 2134 2197 = true := by decide +kernel
private theorem s3_09_1 : pureInterval (checkStage3Pair invNat tableR) 2197 2281 = true := by decide +kernel
private theorem s3_09_2 : pureInterval (checkStage3Pair invNat tableR) 2281 2298 = true := by decide +kernel
private theorem s3_09_3 : pureInterval (checkStage3Pair invNat tableR) 2298 2321 = true := by decide +kernel
private theorem s3_09_4 : pureInterval (checkStage3Pair invNat tableR) 2321 2358 = true := by decide +kernel
private theorem s3_09_5 : pureInterval (checkStage3Pair invNat tableR) 2358 2480 = true := by decide +kernel
private theorem s3_09_6 : pureInterval (checkStage3Pair invNat tableR) 2480 2496 = true := by decide +kernel
private theorem s3_09_7 : pureInterval (checkStage3Pair invNat tableR) 2496 2517 = true := by decide +kernel

theorem stage3_09 : PureDone (checkStage3Pair invNat tableR) 2134 2517 :=
  ((((((((pureOfInterval s3_09_0).append (pureOfInterval s3_09_1)).append (pureOfInterval s3_09_2)).append (pureOfInterval s3_09_3)).append (pureOfInterval s3_09_4)).append (pureOfInterval s3_09_5)).append (pureOfInterval s3_09_6)).append (pureOfInterval s3_09_7))

end Five202
