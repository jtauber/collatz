import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g01_m1_3_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 3 8 7 = true := by decide +kernel  -- 0.803 Gb
theorem g01_m1_3_m2_15_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 3 15 8 = true := by decide +kernel  -- 0.806 Gb
theorem g01_m1_3_m2_23_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 3 23 12 = true := by decide +kernel  -- 0.837 Gb
theorem g01_m1_3_m2_35_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 3 35 44 = true := by decide +kernel  -- 0.611 Gb
theorem g01_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 4 = true := by decide +kernel
theorem g01_m1_4_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 4 1 7 = true := by decide +kernel  -- 0.848 Gb
theorem g01_m1_4_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 4 8 7 = true := by decide +kernel  -- 0.786 Gb
theorem g01_m1_4_m2_15_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 4 15 8 = true := by decide +kernel  -- 0.784 Gb
theorem g01_m1_4_m2_23_13 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 4 23 13 = true := by decide +kernel  -- 0.848 Gb
theorem g01_m1_4_m2_36_42 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 4 36 42 = true := by decide +kernel  -- 0.515 Gb
theorem g01_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 5 = true := by decide +kernel
theorem g01_m1_5_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 5 1 7 = true := by decide +kernel  -- 0.841 Gb
theorem g01_m1_5_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 5 8 7 = true := by decide +kernel  -- 0.785 Gb
theorem g01_m1_5_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 5 15 9 = true := by decide +kernel  -- 0.844 Gb
theorem g01_m1_5_m2_24_16 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 5 24 16 = true := by decide +kernel  -- 0.846 Gb
theorem g01_m1_5_m2_40_37 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 5 40 37 = true := by decide +kernel  -- 0.344 Gb
theorem g01_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 6 = true := by decide +kernel
theorem g01_m1_6_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 6 1 7 = true := by decide +kernel  -- 0.831 Gb
theorem g01_m1_6_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 6 8 7 = true := by decide +kernel  -- 0.769 Gb
theorem g01_m1_6_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 6 15 9 = true := by decide +kernel  -- 0.824 Gb
theorem g01_m1_6_m2_24_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 6 24 17 = true := by decide +kernel  -- 0.824 Gb
theorem g01_m1_6_m2_41_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 6 41 35 = true := by decide +kernel  -- 0.283 Gb
theorem g01_h7 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 7 = true := by decide +kernel
theorem g01_m1_7_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 7 1 7 = true := by decide +kernel  -- 0.826 Gb
theorem g01_m1_7_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 7 8 7 = true := by decide +kernel  -- 0.750 Gb
theorem g01_m1_7_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 7 15 9 = true := by decide +kernel  -- 0.803 Gb
theorem g01_m1_7_m2_24_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 7 24 21 = true := by decide +kernel  -- 0.848 Gb
theorem g01_m1_7_m2_45_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 7 45 30 = true := by decide +kernel  -- 0.178 Gb
theorem g01_h8 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 8 = true := by decide +kernel
theorem g01_m1_8_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 8 1 7 = true := by decide +kernel  -- 0.831 Gb
theorem g01_m1_8_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 8 8 8 = true := by decide +kernel  -- 0.841 Gb
theorem g01_m1_8_m2_16_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 8 16 11 = true := by decide +kernel  -- 0.848 Gb
end Five74Cert
