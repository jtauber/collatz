import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_15_0 : pureInterval (checkStage3Pair invNat tableR) 5996 6202 = true := by decide +kernel
private theorem s3_15_1 : pureInterval (checkStage3Pair invNat tableR) 6202 6413 = true := by decide +kernel
private theorem s3_15_2 : pureInterval (checkStage3Pair invNat tableR) 6413 6637 = true := by decide +kernel
private theorem s3_15_3 : pureInterval (checkStage3Pair invNat tableR) 6637 7014 = true := by decide +kernel
private theorem s3_15_4 : pureInterval (checkStage3Pair invNat tableR) 7014 7265 = true := by decide +kernel
private theorem s3_15_5 : pureInterval (checkStage3Pair invNat tableR) 7265 7835 = true := by decide +kernel
private theorem s3_15_6 : pureInterval (checkStage3Pair invNat tableR) 7835 8456 = true := by decide +kernel
private theorem s3_15_7 : pureInterval (checkStage3Pair invNat tableR) 8456 10302 = true := by decide +kernel

theorem stage3_15 : PureDone (checkStage3Pair invNat tableR) 5996 10302 :=
  ((((((((pureOfInterval s3_15_0).append (pureOfInterval s3_15_1)).append (pureOfInterval s3_15_2)).append (pureOfInterval s3_15_3)).append (pureOfInterval s3_15_4)).append (pureOfInterval s3_15_5)).append (pureOfInterval s3_15_6)).append (pureOfInterval s3_15_7))

end Five202
