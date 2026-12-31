import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_23_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 15037 15063 = true := by decide +kernel
private theorem s2_23_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 15063 15131 = true := by decide +kernel
private theorem s2_23_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 15131 15249 = true := by decide +kernel
private theorem s2_23_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 15249 15269 = true := by decide +kernel
private theorem s2_23_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 15269 15301 = true := by decide +kernel
private theorem s2_23_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 15301 15463 = true := by decide +kernel
private theorem s2_23_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 15463 15480 = true := by decide +kernel
private theorem s2_23_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 15480 15504 = true := by decide +kernel
private theorem s2_23_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 15504 15551 = true := by decide +kernel
private theorem s2_23_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 15551 15694 = true := by decide +kernel
private theorem s2_23_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 15694 15714 = true := by decide +kernel
private theorem s2_23_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 15714 15745 = true := by decide +kernel
private theorem s2_23_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 15745 15910 = true := by decide +kernel
private theorem s2_23_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 15910 15928 = true := by decide +kernel
private theorem s2_23_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 15928 15953 = true := by decide +kernel
private theorem s2_23_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 15953 16009 = true := by decide +kernel

theorem stage2_23 : PureDone (checkStage2Pair invNat bloomL tableR) 15037 16009 :=
  ((((((((((((((((pureOfInterval s2_23_0).append (pureOfInterval s2_23_1)).append (pureOfInterval s2_23_2)).append (pureOfInterval s2_23_3)).append (pureOfInterval s2_23_4)).append (pureOfInterval s2_23_5)).append (pureOfInterval s2_23_6)).append (pureOfInterval s2_23_7)).append (pureOfInterval s2_23_8)).append (pureOfInterval s2_23_9)).append (pureOfInterval s2_23_10)).append (pureOfInterval s2_23_11)).append (pureOfInterval s2_23_12)).append (pureOfInterval s2_23_13)).append (pureOfInterval s2_23_14)).append (pureOfInterval s2_23_15))

end Five202
