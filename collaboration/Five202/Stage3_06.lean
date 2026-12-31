import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_06_0 : pureInterval (checkStage3Pair invNat tableR) 1267 1284 = true := by decide +kernel
private theorem s3_06_1 : pureInterval (checkStage3Pair invNat tableR) 1284 1305 = true := by decide +kernel
private theorem s3_06_2 : pureInterval (checkStage3Pair invNat tableR) 1305 1337 = true := by decide +kernel
private theorem s3_06_3 : pureInterval (checkStage3Pair invNat tableR) 1337 1446 = true := by decide +kernel
private theorem s3_06_4 : pureInterval (checkStage3Pair invNat tableR) 1446 1458 = true := by decide +kernel
private theorem s3_06_5 : pureInterval (checkStage3Pair invNat tableR) 1458 1472 = true := by decide +kernel
private theorem s3_06_6 : pureInterval (checkStage3Pair invNat tableR) 1472 1488 = true := by decide +kernel
private theorem s3_06_7 : pureInterval (checkStage3Pair invNat tableR) 1488 1510 = true := by decide +kernel

theorem stage3_06 : PureDone (checkStage3Pair invNat tableR) 1267 1510 :=
  ((((((((pureOfInterval s3_06_0).append (pureOfInterval s3_06_1)).append (pureOfInterval s3_06_2)).append (pureOfInterval s3_06_3)).append (pureOfInterval s3_06_4)).append (pureOfInterval s3_06_5)).append (pureOfInterval s3_06_6)).append (pureOfInterval s3_06_7))

end Five202
