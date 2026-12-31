import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_12_0 : pureInterval (checkStage1Pair invNat bloomL) 3421 3524 = true := by decide +kernel
private theorem s1_12_1 : pureInterval (checkStage1Pair invNat bloomL) 3524 3554 = true := by decide +kernel
private theorem s1_12_2 : pureInterval (checkStage1Pair invNat bloomL) 3554 3632 = true := by decide +kernel
private theorem s1_12_3 : pureInterval (checkStage1Pair invNat bloomL) 3632 3732 = true := by decide +kernel
private theorem s1_12_4 : pureInterval (checkStage1Pair invNat bloomL) 3732 3768 = true := by decide +kernel
private theorem s1_12_5 : pureInterval (checkStage1Pair invNat bloomL) 3768 3922 = true := by decide +kernel
private theorem s1_12_6 : pureInterval (checkStage1Pair invNat bloomL) 3922 3948 = true := by decide +kernel
private theorem s1_12_7 : pureInterval (checkStage1Pair invNat bloomL) 3948 4001 = true := by decide +kernel

theorem stage1_12 : PureDone (checkStage1Pair invNat bloomL) 3421 4001 :=
  ((((((((pureOfInterval s1_12_0).append (pureOfInterval s1_12_1)).append (pureOfInterval s1_12_2)).append (pureOfInterval s1_12_3)).append (pureOfInterval s1_12_4)).append (pureOfInterval s1_12_5)).append (pureOfInterval s1_12_6)).append (pureOfInterval s1_12_7))

end Five202
