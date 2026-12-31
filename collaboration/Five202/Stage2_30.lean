import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_30_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 26000 26218 = true := by decide +kernel
private theorem s2_30_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 26218 26436 = true := by decide +kernel
private theorem s2_30_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 26436 26504 = true := by decide +kernel
private theorem s2_30_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 26504 26710 = true := by decide +kernel
private theorem s2_30_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 26710 26926 = true := by decide +kernel
private theorem s2_30_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 26926 27146 = true := by decide +kernel
private theorem s2_30_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 27146 27369 = true := by decide +kernel
private theorem s2_30_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 27369 27594 = true := by decide +kernel
private theorem s2_30_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 27594 27824 = true := by decide +kernel
private theorem s2_30_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 27824 28060 = true := by decide +kernel
private theorem s2_30_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 28060 28452 = true := by decide +kernel
private theorem s2_30_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 28452 28682 = true := by decide +kernel
private theorem s2_30_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 28682 28914 = true := by decide +kernel
private theorem s2_30_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 28914 29153 = true := by decide +kernel
private theorem s2_30_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 29153 29570 = true := by decide +kernel
private theorem s2_30_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 29570 29807 = true := by decide +kernel

theorem stage2_30 : PureDone (checkStage2Pair invNat bloomL tableR) 26000 29807 :=
  ((((((((((((((((pureOfInterval s2_30_0).append (pureOfInterval s2_30_1)).append (pureOfInterval s2_30_2)).append (pureOfInterval s2_30_3)).append (pureOfInterval s2_30_4)).append (pureOfInterval s2_30_5)).append (pureOfInterval s2_30_6)).append (pureOfInterval s2_30_7)).append (pureOfInterval s2_30_8)).append (pureOfInterval s2_30_9)).append (pureOfInterval s2_30_10)).append (pureOfInterval s2_30_11)).append (pureOfInterval s2_30_12)).append (pureOfInterval s2_30_13)).append (pureOfInterval s2_30_14)).append (pureOfInterval s2_30_15))

end Five202
