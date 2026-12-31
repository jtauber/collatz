import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_11_0 : pureInterval (checkStage1Pair invNat bloomL) 2932 2976 = true := by decide +kernel
private theorem s1_11_1 : pureInterval (checkStage1Pair invNat bloomL) 2976 3102 = true := by decide +kernel
private theorem s1_11_2 : pureInterval (checkStage1Pair invNat bloomL) 3102 3123 = true := by decide +kernel
private theorem s1_11_3 : pureInterval (checkStage1Pair invNat bloomL) 3123 3155 = true := by decide +kernel
private theorem s1_11_4 : pureInterval (checkStage1Pair invNat bloomL) 3155 3301 = true := by decide +kernel
private theorem s1_11_5 : pureInterval (checkStage1Pair invNat bloomL) 3301 3321 = true := by decide +kernel
private theorem s1_11_6 : pureInterval (checkStage1Pair invNat bloomL) 3321 3350 = true := by decide +kernel
private theorem s1_11_7 : pureInterval (checkStage1Pair invNat bloomL) 3350 3421 = true := by decide +kernel

theorem stage1_11 : PureDone (checkStage1Pair invNat bloomL) 2932 3421 :=
  ((((((((pureOfInterval s1_11_0).append (pureOfInterval s1_11_1)).append (pureOfInterval s1_11_2)).append (pureOfInterval s1_11_3)).append (pureOfInterval s1_11_4)).append (pureOfInterval s1_11_5)).append (pureOfInterval s1_11_6)).append (pureOfInterval s1_11_7))

end Five202
