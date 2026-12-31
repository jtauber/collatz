import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_08_0 : pureInterval (checkStage3Pair invNat tableR) 1867 1883 = true := by decide +kernel
private theorem s3_08_1 : pureInterval (checkStage3Pair invNat tableR) 1883 1901 = true := by decide +kernel
private theorem s3_08_2 : pureInterval (checkStage3Pair invNat tableR) 1901 1927 = true := by decide +kernel
private theorem s3_08_3 : pureInterval (checkStage3Pair invNat tableR) 1927 1978 = true := by decide +kernel
private theorem s3_08_4 : pureInterval (checkStage3Pair invNat tableR) 1978 2072 = true := by decide +kernel
private theorem s3_08_5 : pureInterval (checkStage3Pair invNat tableR) 2072 2087 = true := by decide +kernel
private theorem s3_08_6 : pureInterval (checkStage3Pair invNat tableR) 2087 2107 = true := by decide +kernel
private theorem s3_08_7 : pureInterval (checkStage3Pair invNat tableR) 2107 2134 = true := by decide +kernel

theorem stage3_08 : PureDone (checkStage3Pair invNat tableR) 1867 2134 :=
  ((((((((pureOfInterval s3_08_0).append (pureOfInterval s3_08_1)).append (pureOfInterval s3_08_2)).append (pureOfInterval s3_08_3)).append (pureOfInterval s3_08_4)).append (pureOfInterval s3_08_5)).append (pureOfInterval s3_08_6)).append (pureOfInterval s3_08_7))

end Five202
