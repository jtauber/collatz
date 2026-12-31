import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_06_0 : pureInterval (checkStage3Pair invNat tableR) 1190 1294 = true := by decide +kernel
private theorem s3_06_1 : pureInterval (checkStage3Pair invNat tableR) 1294 1412 = true := by decide +kernel
private theorem s3_06_2 : pureInterval (checkStage3Pair invNat tableR) 1412 1538 = true := by decide +kernel
private theorem s3_06_3 : pureInterval (checkStage3Pair invNat tableR) 1538 1675 = true := by decide +kernel

theorem stage3_06 : PureDone (checkStage3Pair invNat tableR) 1190 1675 :=
  ((pureOfInterval s3_06_0).append (pureOfInterval s3_06_1)).append
    ((pureOfInterval s3_06_2).append (pureOfInterval s3_06_3))

end Five122
