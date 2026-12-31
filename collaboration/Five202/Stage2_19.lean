import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_19_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 11677 11697 = true := by decide +kernel
private theorem s2_19_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 11697 11725 = true := by decide +kernel
private theorem s2_19_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 11725 11875 = true := by decide +kernel
private theorem s2_19_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 11875 11889 = true := by decide +kernel
private theorem s2_19_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 11889 11905 = true := by decide +kernel
private theorem s2_19_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 11905 11925 = true := by decide +kernel
private theorem s2_19_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 11925 11958 = true := by decide +kernel
private theorem s2_19_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 11958 12102 = true := by decide +kernel
private theorem s2_19_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 12102 12116 = true := by decide +kernel
private theorem s2_19_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 12116 12133 = true := by decide +kernel
private theorem s2_19_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 12133 12157 = true := by decide +kernel
private theorem s2_19_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 12157 12200 = true := by decide +kernel
private theorem s2_19_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 12200 12331 = true := by decide +kernel
private theorem s2_19_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 12331 12346 = true := by decide +kernel
private theorem s2_19_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 12346 12365 = true := by decide +kernel
private theorem s2_19_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 12365 12392 = true := by decide +kernel

theorem stage2_19 : PureDone (checkStage2Pair invNat bloomL tableR) 11677 12392 :=
  ((((((((((((((((pureOfInterval s2_19_0).append (pureOfInterval s2_19_1)).append (pureOfInterval s2_19_2)).append (pureOfInterval s2_19_3)).append (pureOfInterval s2_19_4)).append (pureOfInterval s2_19_5)).append (pureOfInterval s2_19_6)).append (pureOfInterval s2_19_7)).append (pureOfInterval s2_19_8)).append (pureOfInterval s2_19_9)).append (pureOfInterval s2_19_10)).append (pureOfInterval s2_19_11)).append (pureOfInterval s2_19_12)).append (pureOfInterval s2_19_13)).append (pureOfInterval s2_19_14)).append (pureOfInterval s2_19_15))

end Five202
