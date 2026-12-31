import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_05_0 : pureInterval (checkStage1Pair invNat bloomL) 1041 1054 = true := by decide +kernel
private theorem s1_05_1 : pureInterval (checkStage1Pair invNat bloomL) 1054 1068 = true := by decide +kernel
private theorem s1_05_2 : pureInterval (checkStage1Pair invNat bloomL) 1068 1085 = true := by decide +kernel
private theorem s1_05_3 : pureInterval (checkStage1Pair invNat bloomL) 1085 1108 = true := by decide +kernel
private theorem s1_05_4 : pureInterval (checkStage1Pair invNat bloomL) 1108 1144 = true := by decide +kernel
private theorem s1_05_5 : pureInterval (checkStage1Pair invNat bloomL) 1144 1242 = true := by decide +kernel
private theorem s1_05_6 : pureInterval (checkStage1Pair invNat bloomL) 1242 1254 = true := by decide +kernel
private theorem s1_05_7 : pureInterval (checkStage1Pair invNat bloomL) 1254 1267 = true := by decide +kernel

theorem stage1_05 : PureDone (checkStage1Pair invNat bloomL) 1041 1267 :=
  ((((((((pureOfInterval s1_05_0).append (pureOfInterval s1_05_1)).append (pureOfInterval s1_05_2)).append (pureOfInterval s1_05_3)).append (pureOfInterval s1_05_4)).append (pureOfInterval s1_05_5)).append (pureOfInterval s1_05_6)).append (pureOfInterval s1_05_7))

end Five202
