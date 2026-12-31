import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_03_0 : pureInterval (checkStage3Pair invNat tableR) 532 622 = true := by decide +kernel
private theorem s3_03_1 : pureInterval (checkStage3Pair invNat tableR) 622 632 = true := by decide +kernel
private theorem s3_03_2 : pureInterval (checkStage3Pair invNat tableR) 632 644 = true := by decide +kernel
private theorem s3_03_3 : pureInterval (checkStage3Pair invNat tableR) 644 657 = true := by decide +kernel
private theorem s3_03_4 : pureInterval (checkStage3Pair invNat tableR) 657 672 = true := by decide +kernel
private theorem s3_03_5 : pureInterval (checkStage3Pair invNat tableR) 672 692 = true := by decide +kernel
private theorem s3_03_6 : pureInterval (checkStage3Pair invNat tableR) 692 719 = true := by decide +kernel
private theorem s3_03_7 : pureInterval (checkStage3Pair invNat tableR) 719 777 = true := by decide +kernel

theorem stage3_03 : PureDone (checkStage3Pair invNat tableR) 532 777 :=
  ((((((((pureOfInterval s3_03_0).append (pureOfInterval s3_03_1)).append (pureOfInterval s3_03_2)).append (pureOfInterval s3_03_3)).append (pureOfInterval s3_03_4)).append (pureOfInterval s3_03_5)).append (pureOfInterval s3_03_6)).append (pureOfInterval s3_03_7))

end Five202
