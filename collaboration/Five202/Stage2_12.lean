import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_12_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 7295 7401 = true := by decide +kernel
private theorem s2_12_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 7401 7412 = true := by decide +kernel
private theorem s2_12_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 7412 7424 = true := by decide +kernel
private theorem s2_12_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 7424 7439 = true := by decide +kernel
private theorem s2_12_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 7439 7458 = true := by decide +kernel
private theorem s2_12_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 7458 7485 = true := by decide +kernel
private theorem s2_12_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 7485 7618 = true := by decide +kernel
private theorem s2_12_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 7618 7629 = true := by decide +kernel
private theorem s2_12_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 7629 7640 = true := by decide +kernel
private theorem s2_12_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 7640 7654 = true := by decide +kernel
private theorem s2_12_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 7654 7670 = true := by decide +kernel
private theorem s2_12_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 7670 7692 = true := by decide +kernel
private theorem s2_12_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 7692 7729 = true := by decide +kernel
private theorem s2_12_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 7729 7847 = true := by decide +kernel
private theorem s2_12_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 7847 7858 = true := by decide +kernel
private theorem s2_12_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 7858 7870 = true := by decide +kernel

theorem stage2_12 : PureDone (checkStage2Pair invNat bloomL tableR) 7295 7870 :=
  ((((((((((((((((pureOfInterval s2_12_0).append (pureOfInterval s2_12_1)).append (pureOfInterval s2_12_2)).append (pureOfInterval s2_12_3)).append (pureOfInterval s2_12_4)).append (pureOfInterval s2_12_5)).append (pureOfInterval s2_12_6)).append (pureOfInterval s2_12_7)).append (pureOfInterval s2_12_8)).append (pureOfInterval s2_12_9)).append (pureOfInterval s2_12_10)).append (pureOfInterval s2_12_11)).append (pureOfInterval s2_12_12)).append (pureOfInterval s2_12_13)).append (pureOfInterval s2_12_14)).append (pureOfInterval s2_12_15))

end Five202
