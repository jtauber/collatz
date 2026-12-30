import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g00_h1 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 1 = true := by decide +kernel
theorem g00_m1_1_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 1 7 = true := by decide +kernel  -- 0.796 Gb
theorem g00_m1_1_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 8 7 = true := by decide +kernel  -- 0.847 Gb
theorem g00_m1_1_m2_15_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 15 7 = true := by decide +kernel  -- 0.806 Gb
theorem g00_m1_1_m2_22_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 22 8 = true := by decide +kernel  -- 0.805 Gb
theorem g00_m1_1_m2_30_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 30 12 = true := by decide +kernel  -- 0.833 Gb
theorem g00_m1_1_m2_42_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 1 42 44 = true := by decide +kernel  -- 0.577 Gb
theorem g00_h2 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 2 = true := by decide +kernel
theorem g00_m1_2_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 1 7 = true := by decide +kernel  -- 0.814 Gb
theorem g00_m1_2_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 8 7 = true := by decide +kernel  -- 0.835 Gb
theorem g00_m1_2_m2_15_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 15 7 = true := by decide +kernel  -- 0.790 Gb
theorem g00_m1_2_m2_22_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 22 8 = true := by decide +kernel  -- 0.784 Gb
theorem g00_m1_2_m2_30_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 30 12 = true := by decide +kernel  -- 0.808 Gb
theorem g00_m1_2_m2_42_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 2 42 43 = true := by decide +kernel  -- 0.533 Gb
theorem g00_h3 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 3 = true := by decide +kernel
theorem g00_m1_3_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 1 7 = true := by decide +kernel  -- 0.827 Gb
theorem g00_m1_3_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 8 7 = true := by decide +kernel  -- 0.827 Gb
theorem g00_m1_3_m2_15_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 15 7 = true := by decide +kernel  -- 0.775 Gb
theorem g00_m1_3_m2_22_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 22 8 = true := by decide +kernel  -- 0.763 Gb
theorem g00_m1_3_m2_30_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 30 14 = true := by decide +kernel  -- 0.832 Gb
theorem g00_m1_3_m2_44_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 3 44 40 = true := by decide +kernel  -- 0.428 Gb
theorem g00_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 4 = true := by decide +kernel
theorem g00_m1_4_m2_1_6 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 1 6 = true := by decide +kernel  -- 0.717 Gb
theorem g00_m1_4_m2_7_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 7 7 = true := by decide +kernel  -- 0.827 Gb
theorem g00_m1_4_m2_14_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 14 7 = true := by decide +kernel  -- 0.775 Gb
theorem g00_m1_4_m2_21_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 21 8 = true := by decide +kernel  -- 0.763 Gb
theorem g00_m1_4_m2_29_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 29 14 = true := by decide +kernel  -- 0.836 Gb
theorem g00_m1_4_m2_43_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 4 43 40 = true := by decide +kernel  -- 0.436 Gb
theorem g00_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 5 = true := by decide +kernel
theorem g00_m1_5_m2_1_6 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 1 6 = true := by decide +kernel  -- 0.751 Gb
theorem g00_m1_5_m2_7_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 7 7 = true := by decide +kernel  -- 0.817 Gb
end Five74Cert
