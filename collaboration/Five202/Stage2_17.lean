import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_17_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 10317 10331 = true := by decide +kernel
private theorem s2_17_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 10331 10348 = true := by decide +kernel
private theorem s2_17_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 10348 10371 = true := by decide +kernel
private theorem s2_17_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 10371 10410 = true := by decide +kernel
private theorem s2_17_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 10410 10537 = true := by decide +kernel
private theorem s2_17_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 10537 10550 = true := by decide +kernel
private theorem s2_17_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 10550 10566 = true := by decide +kernel
private theorem s2_17_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 10566 10586 = true := by decide +kernel
private theorem s2_17_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 10586 10618 = true := by decide +kernel
private theorem s2_17_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 10618 10757 = true := by decide +kernel
private theorem s2_17_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 10757 10770 = true := by decide +kernel
private theorem s2_17_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 10770 10785 = true := by decide +kernel
private theorem s2_17_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 10785 10804 = true := by decide +kernel
private theorem s2_17_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 10804 10832 = true := by decide +kernel
private theorem s2_17_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 10832 10979 = true := by decide +kernel
private theorem s2_17_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 10979 10991 = true := by decide +kernel

theorem stage2_17 : PureDone (checkStage2Pair invNat bloomL tableR) 10317 10991 :=
  ((((((((((((((((pureOfInterval s2_17_0).append (pureOfInterval s2_17_1)).append (pureOfInterval s2_17_2)).append (pureOfInterval s2_17_3)).append (pureOfInterval s2_17_4)).append (pureOfInterval s2_17_5)).append (pureOfInterval s2_17_6)).append (pureOfInterval s2_17_7)).append (pureOfInterval s2_17_8)).append (pureOfInterval s2_17_9)).append (pureOfInterval s2_17_10)).append (pureOfInterval s2_17_11)).append (pureOfInterval s2_17_12)).append (pureOfInterval s2_17_13)).append (pureOfInterval s2_17_14)).append (pureOfInterval s2_17_15))

end Five202
