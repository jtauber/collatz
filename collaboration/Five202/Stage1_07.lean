import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_07_0 : pureInterval (checkStage1Pair invNat bloomL) 1510 1546 = true := by decide +kernel
private theorem s1_07_1 : pureInterval (checkStage1Pair invNat bloomL) 1546 1654 = true := by decide +kernel
private theorem s1_07_2 : pureInterval (checkStage1Pair invNat bloomL) 1654 1667 = true := by decide +kernel
private theorem s1_07_3 : pureInterval (checkStage1Pair invNat bloomL) 1667 1682 = true := by decide +kernel
private theorem s1_07_4 : pureInterval (checkStage1Pair invNat bloomL) 1682 1702 = true := by decide +kernel
private theorem s1_07_5 : pureInterval (checkStage1Pair invNat bloomL) 1702 1730 = true := by decide +kernel
private theorem s1_07_6 : pureInterval (checkStage1Pair invNat bloomL) 1730 1792 = true := by decide +kernel
private theorem s1_07_7 : pureInterval (checkStage1Pair invNat bloomL) 1792 1867 = true := by decide +kernel

theorem stage1_07 : PureDone (checkStage1Pair invNat bloomL) 1510 1867 :=
  ((((((((pureOfInterval s1_07_0).append (pureOfInterval s1_07_1)).append (pureOfInterval s1_07_2)).append (pureOfInterval s1_07_3)).append (pureOfInterval s1_07_4)).append (pureOfInterval s1_07_5)).append (pureOfInterval s1_07_6)).append (pureOfInterval s1_07_7))

end Five202
