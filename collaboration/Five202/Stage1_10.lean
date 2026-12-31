import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_10_0 : pureInterval (checkStage1Pair invNat bloomL) 2517 2550 = true := by decide +kernel
private theorem s1_10_1 : pureInterval (checkStage1Pair invNat bloomL) 2550 2683 = true := by decide +kernel
private theorem s1_10_2 : pureInterval (checkStage1Pair invNat bloomL) 2683 2699 = true := by decide +kernel
private theorem s1_10_3 : pureInterval (checkStage1Pair invNat bloomL) 2699 2721 = true := by decide +kernel
private theorem s1_10_4 : pureInterval (checkStage1Pair invNat bloomL) 2721 2755 = true := by decide +kernel
private theorem s1_10_5 : pureInterval (checkStage1Pair invNat bloomL) 2755 2890 = true := by decide +kernel
private theorem s1_10_6 : pureInterval (checkStage1Pair invNat bloomL) 2890 2908 = true := by decide +kernel
private theorem s1_10_7 : pureInterval (checkStage1Pair invNat bloomL) 2908 2932 = true := by decide +kernel

theorem stage1_10 : PureDone (checkStage1Pair invNat bloomL) 2517 2932 :=
  ((((((((pureOfInterval s1_10_0).append (pureOfInterval s1_10_1)).append (pureOfInterval s1_10_2)).append (pureOfInterval s1_10_3)).append (pureOfInterval s1_10_4)).append (pureOfInterval s1_10_5)).append (pureOfInterval s1_10_6)).append (pureOfInterval s1_10_7))

end Five202
