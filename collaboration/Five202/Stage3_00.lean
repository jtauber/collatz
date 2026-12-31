import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_00_0 : pureInterval (checkStage3Pair invNat tableR) 0 11 = true := by decide +kernel
private theorem s3_00_1 : pureInterval (checkStage3Pair invNat tableR) 11 21 = true := by decide +kernel
private theorem s3_00_2 : pureInterval (checkStage3Pair invNat tableR) 21 32 = true := by decide +kernel
private theorem s3_00_3 : pureInterval (checkStage3Pair invNat tableR) 32 44 = true := by decide +kernel
private theorem s3_00_4 : pureInterval (checkStage3Pair invNat tableR) 44 58 = true := by decide +kernel
private theorem s3_00_5 : pureInterval (checkStage3Pair invNat tableR) 58 75 = true := by decide +kernel
private theorem s3_00_6 : pureInterval (checkStage3Pair invNat tableR) 75 97 = true := by decide +kernel
private theorem s3_00_7 : pureInterval (checkStage3Pair invNat tableR) 97 132 = true := by decide +kernel

theorem stage3_00 : PureDone (checkStage3Pair invNat tableR) 0 132 :=
  ((((((((pureOfInterval s3_00_0).append (pureOfInterval s3_00_1)).append (pureOfInterval s3_00_2)).append (pureOfInterval s3_00_3)).append (pureOfInterval s3_00_4)).append (pureOfInterval s3_00_5)).append (pureOfInterval s3_00_6)).append (pureOfInterval s3_00_7))

end Five202
