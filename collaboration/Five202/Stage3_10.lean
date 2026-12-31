import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_10_0 : pureInterval (checkStage3Pair invNat tableR) 2517 2550 = true := by decide +kernel
private theorem s3_10_1 : pureInterval (checkStage3Pair invNat tableR) 2550 2683 = true := by decide +kernel
private theorem s3_10_2 : pureInterval (checkStage3Pair invNat tableR) 2683 2699 = true := by decide +kernel
private theorem s3_10_3 : pureInterval (checkStage3Pair invNat tableR) 2699 2721 = true := by decide +kernel
private theorem s3_10_4 : pureInterval (checkStage3Pair invNat tableR) 2721 2755 = true := by decide +kernel
private theorem s3_10_5 : pureInterval (checkStage3Pair invNat tableR) 2755 2890 = true := by decide +kernel
private theorem s3_10_6 : pureInterval (checkStage3Pair invNat tableR) 2890 2908 = true := by decide +kernel
private theorem s3_10_7 : pureInterval (checkStage3Pair invNat tableR) 2908 2932 = true := by decide +kernel

theorem stage3_10 : PureDone (checkStage3Pair invNat tableR) 2517 2932 :=
  ((((((((pureOfInterval s3_10_0).append (pureOfInterval s3_10_1)).append (pureOfInterval s3_10_2)).append (pureOfInterval s3_10_3)).append (pureOfInterval s3_10_4)).append (pureOfInterval s3_10_5)).append (pureOfInterval s3_10_6)).append (pureOfInterval s3_10_7))

end Five202
