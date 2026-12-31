import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_01_0 : pureInterval (checkStage1Pair invNat bloomL) 132 211 = true := by decide +kernel
private theorem s1_01_1 : pureInterval (checkStage1Pair invNat bloomL) 211 220 = true := by decide +kernel
private theorem s1_01_2 : pureInterval (checkStage1Pair invNat bloomL) 220 231 = true := by decide +kernel
private theorem s1_01_3 : pureInterval (checkStage1Pair invNat bloomL) 231 242 = true := by decide +kernel
private theorem s1_01_4 : pureInterval (checkStage1Pair invNat bloomL) 242 256 = true := by decide +kernel
private theorem s1_01_5 : pureInterval (checkStage1Pair invNat bloomL) 256 272 = true := by decide +kernel
private theorem s1_01_6 : pureInterval (checkStage1Pair invNat bloomL) 272 292 = true := by decide +kernel
private theorem s1_01_7 : pureInterval (checkStage1Pair invNat bloomL) 292 322 = true := by decide +kernel

theorem stage1_01 : PureDone (checkStage1Pair invNat bloomL) 132 322 :=
  ((((((((pureOfInterval s1_01_0).append (pureOfInterval s1_01_1)).append (pureOfInterval s1_01_2)).append (pureOfInterval s1_01_3)).append (pureOfInterval s1_01_4)).append (pureOfInterval s1_01_5)).append (pureOfInterval s1_01_6)).append (pureOfInterval s1_01_7))

end Five202
