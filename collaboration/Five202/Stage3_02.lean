import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_02_0 : pureInterval (checkStage3Pair invNat tableR) 322 415 = true := by decide +kernel
private theorem s3_02_1 : pureInterval (checkStage3Pair invNat tableR) 415 424 = true := by decide +kernel
private theorem s3_02_2 : pureInterval (checkStage3Pair invNat tableR) 424 435 = true := by decide +kernel
private theorem s3_02_3 : pureInterval (checkStage3Pair invNat tableR) 435 447 = true := by decide +kernel
private theorem s3_02_4 : pureInterval (checkStage3Pair invNat tableR) 447 460 = true := by decide +kernel
private theorem s3_02_5 : pureInterval (checkStage3Pair invNat tableR) 460 477 = true := by decide +kernel
private theorem s3_02_6 : pureInterval (checkStage3Pair invNat tableR) 477 499 = true := by decide +kernel
private theorem s3_02_7 : pureInterval (checkStage3Pair invNat tableR) 499 532 = true := by decide +kernel

theorem stage3_02 : PureDone (checkStage3Pair invNat tableR) 322 532 :=
  ((((((((pureOfInterval s3_02_0).append (pureOfInterval s3_02_1)).append (pureOfInterval s3_02_2)).append (pureOfInterval s3_02_3)).append (pureOfInterval s3_02_4)).append (pureOfInterval s3_02_5)).append (pureOfInterval s3_02_6)).append (pureOfInterval s3_02_7))

end Five202
