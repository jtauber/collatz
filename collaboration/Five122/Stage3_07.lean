import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_07_0 : pureInterval (checkStage3Pair invNat tableR) 1675 1899 = true := by decide +kernel
private theorem s3_07_1 : pureInterval (checkStage3Pair invNat tableR) 1899 2147 = true := by decide +kernel
private theorem s3_07_2 : pureInterval (checkStage3Pair invNat tableR) 2147 2431 = true := by decide +kernel
private theorem s3_07_3 : pureInterval (checkStage3Pair invNat tableR) 2431 3782 = true := by decide +kernel

theorem stage3_07 : PureDone (checkStage3Pair invNat tableR) 1675 3782 :=
  ((pureOfInterval s3_07_0).append (pureOfInterval s3_07_1)).append
    ((pureOfInterval s3_07_2).append (pureOfInterval s3_07_3))

end Five122
