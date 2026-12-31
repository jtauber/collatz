import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_05_0 : pureInterval (checkStage3Pair invNat tableR) 898 945 = true := by decide +kernel
private theorem s3_05_1 : pureInterval (checkStage3Pair invNat tableR) 945 1033 = true := by decide +kernel
private theorem s3_05_2 : pureInterval (checkStage3Pair invNat tableR) 1033 1143 = true := by decide +kernel
private theorem s3_05_3 : pureInterval (checkStage3Pair invNat tableR) 1143 1190 = true := by decide +kernel

theorem stage3_05 : PureDone (checkStage3Pair invNat tableR) 898 1190 :=
  ((pureOfInterval s3_05_0).append (pureOfInterval s3_05_1)).append
    ((pureOfInterval s3_05_2).append (pureOfInterval s3_05_3))

end Five122
