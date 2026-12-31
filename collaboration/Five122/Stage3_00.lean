import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_00_0 : pureInterval (checkStage3Pair invNat tableR) 0 16 = true := by decide +kernel
private theorem s3_00_1 : pureInterval (checkStage3Pair invNat tableR) 16 33 = true := by decide +kernel
private theorem s3_00_2 : pureInterval (checkStage3Pair invNat tableR) 33 61 = true := by decide +kernel
private theorem s3_00_3 : pureInterval (checkStage3Pair invNat tableR) 61 133 = true := by decide +kernel

theorem stage3_00 : PureDone (checkStage3Pair invNat tableR) 0 133 :=
  ((pureOfInterval s3_00_0).append (pureOfInterval s3_00_1)).append
    ((pureOfInterval s3_00_2).append (pureOfInterval s3_00_3))

end Five122
