import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_20_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 12392 12547 = true := by decide +kernel
private theorem s2_20_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 12547 12561 = true := by decide +kernel
private theorem s2_20_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 12561 12577 = true := by decide +kernel
private theorem s2_20_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 12577 12599 = true := by decide +kernel
private theorem s2_20_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 12599 12638 = true := by decide +kernel
private theorem s2_20_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 12638 12777 = true := by decide +kernel
private theorem s2_20_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 12777 12792 = true := by decide +kernel
private theorem s2_20_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 12792 12812 = true := by decide +kernel
private theorem s2_20_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 12812 12840 = true := by decide +kernel
private theorem s2_20_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 12840 12995 = true := by decide +kernel
private theorem s2_20_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 12995 13009 = true := by decide +kernel
private theorem s2_20_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 13009 13027 = true := by decide +kernel
private theorem s2_20_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 13027 13051 = true := by decide +kernel
private theorem s2_20_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 13051 13098 = true := by decide +kernel
private theorem s2_20_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 13098 13228 = true := by decide +kernel
private theorem s2_20_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 13228 13244 = true := by decide +kernel

theorem stage2_20 : PureDone (checkStage2Pair invNat bloomL tableR) 12392 13244 :=
  ((((((((((((((((pureOfInterval s2_20_0).append (pureOfInterval s2_20_1)).append (pureOfInterval s2_20_2)).append (pureOfInterval s2_20_3)).append (pureOfInterval s2_20_4)).append (pureOfInterval s2_20_5)).append (pureOfInterval s2_20_6)).append (pureOfInterval s2_20_7)).append (pureOfInterval s2_20_8)).append (pureOfInterval s2_20_9)).append (pureOfInterval s2_20_10)).append (pureOfInterval s2_20_11)).append (pureOfInterval s2_20_12)).append (pureOfInterval s2_20_13)).append (pureOfInterval s2_20_14)).append (pureOfInterval s2_20_15))

end Five202
