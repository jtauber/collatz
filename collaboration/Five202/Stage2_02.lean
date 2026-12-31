import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_02_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 2748 2765 = true := by decide +kernel
private theorem s2_02_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2765 2787 = true := by decide +kernel
private theorem s2_02_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 2787 2826 = true := by decide +kernel
private theorem s2_02_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 2826 2919 = true := by decide +kernel
private theorem s2_02_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2919 2928 = true := by decide +kernel
private theorem s2_02_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2928 2937 = true := by decide +kernel
private theorem s2_02_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 2937 2948 = true := by decide +kernel
private theorem s2_02_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 2948 2960 = true := by decide +kernel
private theorem s2_02_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 2960 2974 = true := by decide +kernel
private theorem s2_02_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 2974 2991 = true := by decide +kernel
private theorem s2_02_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 2991 3014 = true := by decide +kernel
private theorem s2_02_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 3014 3059 = true := by decide +kernel
private theorem s2_02_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 3059 3144 = true := by decide +kernel
private theorem s2_02_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 3144 3152 = true := by decide +kernel
private theorem s2_02_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 3152 3162 = true := by decide +kernel
private theorem s2_02_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 3162 3172 = true := by decide +kernel

theorem stage2_02 : PureDone (checkStage2Pair invNat bloomL tableR) 2748 3172 :=
  ((((((((((((((((pureOfInterval s2_02_0).append (pureOfInterval s2_02_1)).append (pureOfInterval s2_02_2)).append (pureOfInterval s2_02_3)).append (pureOfInterval s2_02_4)).append (pureOfInterval s2_02_5)).append (pureOfInterval s2_02_6)).append (pureOfInterval s2_02_7)).append (pureOfInterval s2_02_8)).append (pureOfInterval s2_02_9)).append (pureOfInterval s2_02_10)).append (pureOfInterval s2_02_11)).append (pureOfInterval s2_02_12)).append (pureOfInterval s2_02_13)).append (pureOfInterval s2_02_14)).append (pureOfInterval s2_02_15))

end Five202
