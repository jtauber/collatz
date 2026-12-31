import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_09_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 5839 5850 = true := by decide +kernel
private theorem s2_09_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 5850 5863 = true := by decide +kernel
private theorem s2_09_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 5863 5877 = true := by decide +kernel
private theorem s2_09_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 5877 5896 = true := by decide +kernel
private theorem s2_09_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 5896 5923 = true := by decide +kernel
private theorem s2_09_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 5923 6050 = true := by decide +kernel
private theorem s2_09_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 6050 6059 = true := by decide +kernel
private theorem s2_09_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 6059 6070 = true := by decide +kernel
private theorem s2_09_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 6070 6081 = true := by decide +kernel
private theorem s2_09_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 6081 6095 = true := by decide +kernel
private theorem s2_09_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 6095 6112 = true := by decide +kernel
private theorem s2_09_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 6112 6135 = true := by decide +kernel
private theorem s2_09_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 6135 6177 = true := by decide +kernel
private theorem s2_09_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 6177 6280 = true := by decide +kernel
private theorem s2_09_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 6280 6290 = true := by decide +kernel
private theorem s2_09_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 6290 6301 = true := by decide +kernel

theorem stage2_09 : PureDone (checkStage2Pair invNat bloomL tableR) 5839 6301 :=
  ((((((((((((((((pureOfInterval s2_09_0).append (pureOfInterval s2_09_1)).append (pureOfInterval s2_09_2)).append (pureOfInterval s2_09_3)).append (pureOfInterval s2_09_4)).append (pureOfInterval s2_09_5)).append (pureOfInterval s2_09_6)).append (pureOfInterval s2_09_7)).append (pureOfInterval s2_09_8)).append (pureOfInterval s2_09_9)).append (pureOfInterval s2_09_10)).append (pureOfInterval s2_09_11)).append (pureOfInterval s2_09_12)).append (pureOfInterval s2_09_13)).append (pureOfInterval s2_09_14)).append (pureOfInterval s2_09_15))

end Five202
