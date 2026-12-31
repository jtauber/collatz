import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_02_0 : pureInterval (checkStage3Pair invNat tableR) 270 293 = true := by decide +kernel
private theorem s3_02_1 : pureInterval (checkStage3Pair invNat tableR) 293 381 = true := by decide +kernel
private theorem s3_02_2 : pureInterval (checkStage3Pair invNat tableR) 381 397 = true := by decide +kernel
private theorem s3_02_3 : pureInterval (checkStage3Pair invNat tableR) 397 422 = true := by decide +kernel

theorem stage3_02 : PureDone (checkStage3Pair invNat tableR) 270 422 :=
  ((pureOfInterval s3_02_0).append (pureOfInterval s3_02_1)).append
    ((pureOfInterval s3_02_2).append (pureOfInterval s3_02_3))

end Five122
