import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s3_04_0 : pureInterval (checkStage3Pair invNat tableR) 647 681 = true := by decide +kernel
private theorem s3_04_1 : pureInterval (checkStage3Pair invNat tableR) 681 770 = true := by decide +kernel
private theorem s3_04_2 : pureInterval (checkStage3Pair invNat tableR) 770 805 = true := by decide +kernel
private theorem s3_04_3 : pureInterval (checkStage3Pair invNat tableR) 805 898 = true := by decide +kernel

theorem stage3_04 : PureDone (checkStage3Pair invNat tableR) 647 898 :=
  ((pureOfInterval s3_04_0).append (pureOfInterval s3_04_1)).append
    ((pureOfInterval s3_04_2).append (pureOfInterval s3_04_3))

end Five122
