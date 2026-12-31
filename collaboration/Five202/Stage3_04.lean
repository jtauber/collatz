import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_04_0 : pureInterval (checkStage3Pair invNat tableR) 777 835 = true := by decide +kernel
private theorem s3_04_1 : pureInterval (checkStage3Pair invNat tableR) 835 846 = true := by decide +kernel
private theorem s3_04_2 : pureInterval (checkStage3Pair invNat tableR) 846 859 = true := by decide +kernel
private theorem s3_04_3 : pureInterval (checkStage3Pair invNat tableR) 859 875 = true := by decide +kernel
private theorem s3_04_4 : pureInterval (checkStage3Pair invNat tableR) 875 894 = true := by decide +kernel
private theorem s3_04_5 : pureInterval (checkStage3Pair invNat tableR) 894 922 = true := by decide +kernel
private theorem s3_04_6 : pureInterval (checkStage3Pair invNat tableR) 922 984 = true := by decide +kernel
private theorem s3_04_7 : pureInterval (checkStage3Pair invNat tableR) 984 1041 = true := by decide +kernel

theorem stage3_04 : PureDone (checkStage3Pair invNat tableR) 777 1041 :=
  ((((((((pureOfInterval s3_04_0).append (pureOfInterval s3_04_1)).append (pureOfInterval s3_04_2)).append (pureOfInterval s3_04_3)).append (pureOfInterval s3_04_4)).append (pureOfInterval s3_04_5)).append (pureOfInterval s3_04_6)).append (pureOfInterval s3_04_7))

end Five202
