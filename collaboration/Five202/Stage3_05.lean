import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_05_0 : pureInterval (checkStage3Pair invNat tableR) 1041 1054 = true := by decide +kernel
private theorem s3_05_1 : pureInterval (checkStage3Pair invNat tableR) 1054 1068 = true := by decide +kernel
private theorem s3_05_2 : pureInterval (checkStage3Pair invNat tableR) 1068 1085 = true := by decide +kernel
private theorem s3_05_3 : pureInterval (checkStage3Pair invNat tableR) 1085 1108 = true := by decide +kernel
private theorem s3_05_4 : pureInterval (checkStage3Pair invNat tableR) 1108 1144 = true := by decide +kernel
private theorem s3_05_5 : pureInterval (checkStage3Pair invNat tableR) 1144 1242 = true := by decide +kernel
private theorem s3_05_6 : pureInterval (checkStage3Pair invNat tableR) 1242 1254 = true := by decide +kernel
private theorem s3_05_7 : pureInterval (checkStage3Pair invNat tableR) 1254 1267 = true := by decide +kernel

theorem stage3_05 : PureDone (checkStage3Pair invNat tableR) 1041 1267 :=
  ((((((((pureOfInterval s3_05_0).append (pureOfInterval s3_05_1)).append (pureOfInterval s3_05_2)).append (pureOfInterval s3_05_3)).append (pureOfInterval s3_05_4)).append (pureOfInterval s3_05_5)).append (pureOfInterval s3_05_6)).append (pureOfInterval s3_05_7))

end Five202
