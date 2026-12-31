import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_03_0 : pureInterval (checkStage3Pair invNat tableR) 422 511 = true := by decide +kernel
private theorem s3_03_1 : pureInterval (checkStage3Pair invNat tableR) 511 531 = true := by decide +kernel
private theorem s3_03_2 : pureInterval (checkStage3Pair invNat tableR) 531 572 = true := by decide +kernel
private theorem s3_03_3 : pureInterval (checkStage3Pair invNat tableR) 572 647 = true := by decide +kernel

theorem stage3_03 : PureDone (checkStage3Pair invNat tableR) 422 647 :=
  ((pureOfInterval s3_03_0).append (pureOfInterval s3_03_1)).append
    ((pureOfInterval s3_03_2).append (pureOfInterval s3_03_3))

end Five122
