import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_11_0 : pureInterval (checkStage3Pair invNat tableR) 2932 2976 = true := by decide +kernel
private theorem s3_11_1 : pureInterval (checkStage3Pair invNat tableR) 2976 3102 = true := by decide +kernel
private theorem s3_11_2 : pureInterval (checkStage3Pair invNat tableR) 3102 3123 = true := by decide +kernel
private theorem s3_11_3 : pureInterval (checkStage3Pair invNat tableR) 3123 3155 = true := by decide +kernel
private theorem s3_11_4 : pureInterval (checkStage3Pair invNat tableR) 3155 3301 = true := by decide +kernel
private theorem s3_11_5 : pureInterval (checkStage3Pair invNat tableR) 3301 3321 = true := by decide +kernel
private theorem s3_11_6 : pureInterval (checkStage3Pair invNat tableR) 3321 3350 = true := by decide +kernel
private theorem s3_11_7 : pureInterval (checkStage3Pair invNat tableR) 3350 3421 = true := by decide +kernel

theorem stage3_11 : PureDone (checkStage3Pair invNat tableR) 2932 3421 :=
  ((((((((pureOfInterval s3_11_0).append (pureOfInterval s3_11_1)).append (pureOfInterval s3_11_2)).append (pureOfInterval s3_11_3)).append (pureOfInterval s3_11_4)).append (pureOfInterval s3_11_5)).append (pureOfInterval s3_11_6)).append (pureOfInterval s3_11_7))

end Five202
