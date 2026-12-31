import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_04_0 : pureInterval (checkStage1Pair invNat bloomL) 777 835 = true := by decide +kernel
private theorem s1_04_1 : pureInterval (checkStage1Pair invNat bloomL) 835 846 = true := by decide +kernel
private theorem s1_04_2 : pureInterval (checkStage1Pair invNat bloomL) 846 859 = true := by decide +kernel
private theorem s1_04_3 : pureInterval (checkStage1Pair invNat bloomL) 859 875 = true := by decide +kernel
private theorem s1_04_4 : pureInterval (checkStage1Pair invNat bloomL) 875 894 = true := by decide +kernel
private theorem s1_04_5 : pureInterval (checkStage1Pair invNat bloomL) 894 922 = true := by decide +kernel
private theorem s1_04_6 : pureInterval (checkStage1Pair invNat bloomL) 922 984 = true := by decide +kernel
private theorem s1_04_7 : pureInterval (checkStage1Pair invNat bloomL) 984 1041 = true := by decide +kernel

theorem stage1_04 : PureDone (checkStage1Pair invNat bloomL) 777 1041 :=
  ((((((((pureOfInterval s1_04_0).append (pureOfInterval s1_04_1)).append (pureOfInterval s1_04_2)).append (pureOfInterval s1_04_3)).append (pureOfInterval s1_04_4)).append (pureOfInterval s1_04_5)).append (pureOfInterval s1_04_6)).append (pureOfInterval s1_04_7))

end Five202
