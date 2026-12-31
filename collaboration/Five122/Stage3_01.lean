import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_01_0 : pureInterval (checkStage3Pair invNat tableR) 133 149 = true := by decide +kernel
private theorem s3_01_1 : pureInterval (checkStage3Pair invNat tableR) 149 172 = true := by decide +kernel
private theorem s3_01_2 : pureInterval (checkStage3Pair invNat tableR) 172 255 = true := by decide +kernel
private theorem s3_01_3 : pureInterval (checkStage3Pair invNat tableR) 255 270 = true := by decide +kernel

theorem stage3_01 : PureDone (checkStage3Pair invNat tableR) 133 270 :=
  ((pureOfInterval s3_01_0).append (pureOfInterval s3_01_1)).append
    ((pureOfInterval s3_01_2).append (pureOfInterval s3_01_3))

end Five122
