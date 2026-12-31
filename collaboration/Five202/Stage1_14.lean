import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_14_0 : pureInterval (checkStage1Pair invNat bloomL) 4787 4960 = true := by decide +kernel
private theorem s1_14_1 : pureInterval (checkStage1Pair invNat bloomL) 4960 5016 = true := by decide +kernel
private theorem s1_14_2 : pureInterval (checkStage1Pair invNat bloomL) 5016 5181 = true := by decide +kernel
private theorem s1_14_3 : pureInterval (checkStage1Pair invNat bloomL) 5181 5367 = true := by decide +kernel
private theorem s1_14_4 : pureInterval (checkStage1Pair invNat bloomL) 5367 5430 = true := by decide +kernel
private theorem s1_14_5 : pureInterval (checkStage1Pair invNat bloomL) 5430 5605 = true := by decide +kernel
private theorem s1_14_6 : pureInterval (checkStage1Pair invNat bloomL) 5605 5797 = true := by decide +kernel
private theorem s1_14_7 : pureInterval (checkStage1Pair invNat bloomL) 5797 5996 = true := by decide +kernel

theorem stage1_14 : PureDone (checkStage1Pair invNat bloomL) 4787 5996 :=
  ((((((((pureOfInterval s1_14_0).append (pureOfInterval s1_14_1)).append (pureOfInterval s1_14_2)).append (pureOfInterval s1_14_3)).append (pureOfInterval s1_14_4)).append (pureOfInterval s1_14_5)).append (pureOfInterval s1_14_6)).append (pureOfInterval s1_14_7))

end Five202
