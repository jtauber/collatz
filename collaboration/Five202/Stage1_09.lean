import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_09_0 : pureInterval (checkStage1Pair invNat bloomL) 2134 2197 = true := by decide +kernel
private theorem s1_09_1 : pureInterval (checkStage1Pair invNat bloomL) 2197 2281 = true := by decide +kernel
private theorem s1_09_2 : pureInterval (checkStage1Pair invNat bloomL) 2281 2298 = true := by decide +kernel
private theorem s1_09_3 : pureInterval (checkStage1Pair invNat bloomL) 2298 2321 = true := by decide +kernel
private theorem s1_09_4 : pureInterval (checkStage1Pair invNat bloomL) 2321 2358 = true := by decide +kernel
private theorem s1_09_5 : pureInterval (checkStage1Pair invNat bloomL) 2358 2480 = true := by decide +kernel
private theorem s1_09_6 : pureInterval (checkStage1Pair invNat bloomL) 2480 2496 = true := by decide +kernel
private theorem s1_09_7 : pureInterval (checkStage1Pair invNat bloomL) 2496 2517 = true := by decide +kernel

theorem stage1_09 : PureDone (checkStage1Pair invNat bloomL) 2134 2517 :=
  ((((((((pureOfInterval s1_09_0).append (pureOfInterval s1_09_1)).append (pureOfInterval s1_09_2)).append (pureOfInterval s1_09_3)).append (pureOfInterval s1_09_4)).append (pureOfInterval s1_09_5)).append (pureOfInterval s1_09_6)).append (pureOfInterval s1_09_7))

end Five202
