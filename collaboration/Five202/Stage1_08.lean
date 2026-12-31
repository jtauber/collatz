import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_08_0 : pureInterval (checkStage1Pair invNat bloomL) 1867 1883 = true := by decide +kernel
private theorem s1_08_1 : pureInterval (checkStage1Pair invNat bloomL) 1883 1901 = true := by decide +kernel
private theorem s1_08_2 : pureInterval (checkStage1Pair invNat bloomL) 1901 1927 = true := by decide +kernel
private theorem s1_08_3 : pureInterval (checkStage1Pair invNat bloomL) 1927 1978 = true := by decide +kernel
private theorem s1_08_4 : pureInterval (checkStage1Pair invNat bloomL) 1978 2072 = true := by decide +kernel
private theorem s1_08_5 : pureInterval (checkStage1Pair invNat bloomL) 2072 2087 = true := by decide +kernel
private theorem s1_08_6 : pureInterval (checkStage1Pair invNat bloomL) 2087 2107 = true := by decide +kernel
private theorem s1_08_7 : pureInterval (checkStage1Pair invNat bloomL) 2107 2134 = true := by decide +kernel

theorem stage1_08 : PureDone (checkStage1Pair invNat bloomL) 1867 2134 :=
  ((((((((pureOfInterval s1_08_0).append (pureOfInterval s1_08_1)).append (pureOfInterval s1_08_2)).append (pureOfInterval s1_08_3)).append (pureOfInterval s1_08_4)).append (pureOfInterval s1_08_5)).append (pureOfInterval s1_08_6)).append (pureOfInterval s1_08_7))

end Five202
