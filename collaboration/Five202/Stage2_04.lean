import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_04_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 3604 3615 = true := by decide +kernel
private theorem s2_04_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 3615 3626 = true := by decide +kernel
private theorem s2_04_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 3626 3640 = true := by decide +kernel
private theorem s2_04_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 3640 3656 = true := by decide +kernel
private theorem s2_04_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 3656 3678 = true := by decide +kernel
private theorem s2_04_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 3678 3715 = true := by decide +kernel
private theorem s2_04_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 3715 3814 = true := by decide +kernel
private theorem s2_04_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 3814 3823 = true := by decide +kernel
private theorem s2_04_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 3823 3833 = true := by decide +kernel
private theorem s2_04_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 3833 3843 = true := by decide +kernel
private theorem s2_04_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 3843 3856 = true := by decide +kernel
private theorem s2_04_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 3856 3871 = true := by decide +kernel
private theorem s2_04_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 3871 3889 = true := by decide +kernel
private theorem s2_04_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 3889 3916 = true := by decide +kernel
private theorem s2_04_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 3916 4034 = true := by decide +kernel
private theorem s2_04_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 4034 4042 = true := by decide +kernel

theorem stage2_04 : PureDone (checkStage2Pair invNat bloomL tableR) 3604 4042 :=
  ((((((((((((((((pureOfInterval s2_04_0).append (pureOfInterval s2_04_1)).append (pureOfInterval s2_04_2)).append (pureOfInterval s2_04_3)).append (pureOfInterval s2_04_4)).append (pureOfInterval s2_04_5)).append (pureOfInterval s2_04_6)).append (pureOfInterval s2_04_7)).append (pureOfInterval s2_04_8)).append (pureOfInterval s2_04_9)).append (pureOfInterval s2_04_10)).append (pureOfInterval s2_04_11)).append (pureOfInterval s2_04_12)).append (pureOfInterval s2_04_13)).append (pureOfInterval s2_04_14)).append (pureOfInterval s2_04_15))

end Five202
