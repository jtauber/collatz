import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_00_0 : pureInterval (checkStage1Pair invNat bloomL) 0 11 = true := by decide +kernel
private theorem s1_00_1 : pureInterval (checkStage1Pair invNat bloomL) 11 21 = true := by decide +kernel
private theorem s1_00_2 : pureInterval (checkStage1Pair invNat bloomL) 21 32 = true := by decide +kernel
private theorem s1_00_3 : pureInterval (checkStage1Pair invNat bloomL) 32 44 = true := by decide +kernel
private theorem s1_00_4 : pureInterval (checkStage1Pair invNat bloomL) 44 58 = true := by decide +kernel
private theorem s1_00_5 : pureInterval (checkStage1Pair invNat bloomL) 58 75 = true := by decide +kernel
private theorem s1_00_6 : pureInterval (checkStage1Pair invNat bloomL) 75 97 = true := by decide +kernel
private theorem s1_00_7 : pureInterval (checkStage1Pair invNat bloomL) 97 132 = true := by decide +kernel

theorem stage1_00 : PureDone (checkStage1Pair invNat bloomL) 0 132 :=
  ((((((((pureOfInterval s1_00_0).append (pureOfInterval s1_00_1)).append (pureOfInterval s1_00_2)).append (pureOfInterval s1_00_3)).append (pureOfInterval s1_00_4)).append (pureOfInterval s1_00_5)).append (pureOfInterval s1_00_6)).append (pureOfInterval s1_00_7))

end Five202
