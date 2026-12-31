import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_03_0 : pureInterval (checkStage1Pair invNat bloomL) 532 622 = true := by decide +kernel
private theorem s1_03_1 : pureInterval (checkStage1Pair invNat bloomL) 622 632 = true := by decide +kernel
private theorem s1_03_2 : pureInterval (checkStage1Pair invNat bloomL) 632 644 = true := by decide +kernel
private theorem s1_03_3 : pureInterval (checkStage1Pair invNat bloomL) 644 657 = true := by decide +kernel
private theorem s1_03_4 : pureInterval (checkStage1Pair invNat bloomL) 657 672 = true := by decide +kernel
private theorem s1_03_5 : pureInterval (checkStage1Pair invNat bloomL) 672 692 = true := by decide +kernel
private theorem s1_03_6 : pureInterval (checkStage1Pair invNat bloomL) 692 719 = true := by decide +kernel
private theorem s1_03_7 : pureInterval (checkStage1Pair invNat bloomL) 719 777 = true := by decide +kernel

theorem stage1_03 : PureDone (checkStage1Pair invNat bloomL) 532 777 :=
  ((((((((pureOfInterval s1_03_0).append (pureOfInterval s1_03_1)).append (pureOfInterval s1_03_2)).append (pureOfInterval s1_03_3)).append (pureOfInterval s1_03_4)).append (pureOfInterval s1_03_5)).append (pureOfInterval s1_03_6)).append (pureOfInterval s1_03_7))

end Five202
