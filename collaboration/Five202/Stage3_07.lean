import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_07_0 : pureInterval (checkStage3Pair invNat tableR) 1510 1546 = true := by decide +kernel
private theorem s3_07_1 : pureInterval (checkStage3Pair invNat tableR) 1546 1654 = true := by decide +kernel
private theorem s3_07_2 : pureInterval (checkStage3Pair invNat tableR) 1654 1667 = true := by decide +kernel
private theorem s3_07_3 : pureInterval (checkStage3Pair invNat tableR) 1667 1682 = true := by decide +kernel
private theorem s3_07_4 : pureInterval (checkStage3Pair invNat tableR) 1682 1702 = true := by decide +kernel
private theorem s3_07_5 : pureInterval (checkStage3Pair invNat tableR) 1702 1730 = true := by decide +kernel
private theorem s3_07_6 : pureInterval (checkStage3Pair invNat tableR) 1730 1792 = true := by decide +kernel
private theorem s3_07_7 : pureInterval (checkStage3Pair invNat tableR) 1792 1867 = true := by decide +kernel

theorem stage3_07 : PureDone (checkStage3Pair invNat tableR) 1510 1867 :=
  ((((((((pureOfInterval s3_07_0).append (pureOfInterval s3_07_1)).append (pureOfInterval s3_07_2)).append (pureOfInterval s3_07_3)).append (pureOfInterval s3_07_4)).append (pureOfInterval s3_07_5)).append (pureOfInterval s3_07_6)).append (pureOfInterval s3_07_7))

end Five202
