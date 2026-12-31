import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_11_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 6775 6796 = true := by decide +kernel
private theorem s2_11_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 6796 6829 = true := by decide +kernel
private theorem s2_11_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 6829 6949 = true := by decide +kernel
private theorem s2_11_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 6949 6959 = true := by decide +kernel
private theorem s2_11_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 6959 6971 = true := by decide +kernel
private theorem s2_11_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 6971 6984 = true := by decide +kernel
private theorem s2_11_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 6984 7001 = true := by decide +kernel
private theorem s2_11_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 7001 7022 = true := by decide +kernel
private theorem s2_11_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 7022 7058 = true := by decide +kernel
private theorem s2_11_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 7058 7174 = true := by decide +kernel
private theorem s2_11_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 7174 7185 = true := by decide +kernel
private theorem s2_11_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 7185 7197 = true := by decide +kernel
private theorem s2_11_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 7197 7211 = true := by decide +kernel
private theorem s2_11_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 7211 7228 = true := by decide +kernel
private theorem s2_11_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 7228 7251 = true := by decide +kernel
private theorem s2_11_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 7251 7295 = true := by decide +kernel

theorem stage2_11 : PureDone (checkStage2Pair invNat bloomL tableR) 6775 7295 :=
  ((((((((((((((((pureOfInterval s2_11_0).append (pureOfInterval s2_11_1)).append (pureOfInterval s2_11_2)).append (pureOfInterval s2_11_3)).append (pureOfInterval s2_11_4)).append (pureOfInterval s2_11_5)).append (pureOfInterval s2_11_6)).append (pureOfInterval s2_11_7)).append (pureOfInterval s2_11_8)).append (pureOfInterval s2_11_9)).append (pureOfInterval s2_11_10)).append (pureOfInterval s2_11_11)).append (pureOfInterval s2_11_12)).append (pureOfInterval s2_11_13)).append (pureOfInterval s2_11_14)).append (pureOfInterval s2_11_15))

end Five202
