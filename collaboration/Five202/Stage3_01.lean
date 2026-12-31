import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_01_0 : pureInterval (checkStage3Pair invNat tableR) 132 211 = true := by decide +kernel
private theorem s3_01_1 : pureInterval (checkStage3Pair invNat tableR) 211 220 = true := by decide +kernel
private theorem s3_01_2 : pureInterval (checkStage3Pair invNat tableR) 220 231 = true := by decide +kernel
private theorem s3_01_3 : pureInterval (checkStage3Pair invNat tableR) 231 242 = true := by decide +kernel
private theorem s3_01_4 : pureInterval (checkStage3Pair invNat tableR) 242 256 = true := by decide +kernel
private theorem s3_01_5 : pureInterval (checkStage3Pair invNat tableR) 256 272 = true := by decide +kernel
private theorem s3_01_6 : pureInterval (checkStage3Pair invNat tableR) 272 292 = true := by decide +kernel
private theorem s3_01_7 : pureInterval (checkStage3Pair invNat tableR) 292 322 = true := by decide +kernel

theorem stage3_01 : PureDone (checkStage3Pair invNat tableR) 132 322 :=
  ((((((((pureOfInterval s3_01_0).append (pureOfInterval s3_01_1)).append (pureOfInterval s3_01_2)).append (pureOfInterval s3_01_3)).append (pureOfInterval s3_01_4)).append (pureOfInterval s3_01_5)).append (pureOfInterval s3_01_6)).append (pureOfInterval s3_01_7))

end Five202
