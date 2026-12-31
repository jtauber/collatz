import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_13_0 : pureInterval (checkStage3Pair invNat tableR) 4001 4140 = true := by decide +kernel
private theorem s3_13_1 : pureInterval (checkStage3Pair invNat tableR) 4140 4179 = true := by decide +kernel
private theorem s3_13_2 : pureInterval (checkStage3Pair invNat tableR) 4179 4338 = true := by decide +kernel
private theorem s3_13_3 : pureInterval (checkStage3Pair invNat tableR) 4338 4373 = true := by decide +kernel
private theorem s3_13_4 : pureInterval (checkStage3Pair invNat tableR) 4373 4541 = true := by decide +kernel
private theorem s3_13_5 : pureInterval (checkStage3Pair invNat tableR) 4541 4576 = true := by decide +kernel
private theorem s3_13_6 : pureInterval (checkStage3Pair invNat tableR) 4576 4747 = true := by decide +kernel
private theorem s3_13_7 : pureInterval (checkStage3Pair invNat tableR) 4747 4787 = true := by decide +kernel

theorem stage3_13 : PureDone (checkStage3Pair invNat tableR) 4001 4787 :=
  ((((((((pureOfInterval s3_13_0).append (pureOfInterval s3_13_1)).append (pureOfInterval s3_13_2)).append (pureOfInterval s3_13_3)).append (pureOfInterval s3_13_4)).append (pureOfInterval s3_13_5)).append (pureOfInterval s3_13_6)).append (pureOfInterval s3_13_7))

end Five202
