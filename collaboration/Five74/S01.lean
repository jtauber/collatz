import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g00_m1_5_m2_14_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 14 7 = true := by decide +kernel  -- 0.758 Gb
theorem g00_m1_5_m2_21_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 21 9 = true := by decide +kernel  -- 0.831 Gb
theorem g00_m1_5_m2_30_18 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 30 18 = true := by decide +kernel  -- 0.848 Gb
theorem g00_m1_5_m2_48_34 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 5 48 34 = true := by decide +kernel  -- 0.249 Gb
theorem g00_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 6 = true := by decide +kernel
theorem g00_m1_6_m2_1_6 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 1 6 = true := by decide +kernel  -- 0.758 Gb
theorem g00_m1_6_m2_7_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 7 7 = true := by decide +kernel  -- 0.828 Gb
theorem g00_m1_6_m2_14_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 14 7 = true := by decide +kernel  -- 0.738 Gb
theorem g00_m1_6_m2_21_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 21 9 = true := by decide +kernel  -- 0.809 Gb
theorem g00_m1_6_m2_30_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 30 21 = true := by decide +kernel  -- 0.836 Gb
theorem g00_m1_6_m2_51_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 6 51 30 = true := by decide +kernel  -- 0.177 Gb
theorem g00_h7 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 7 = true := by decide +kernel
theorem g00_m1_7_m2_1_6 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 7 1 6 = true := by decide +kernel  -- 0.747 Gb
theorem g00_m1_7_m2_7_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 7 7 7 = true := by decide +kernel  -- 0.832 Gb
theorem g00_m1_7_m2_14_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 7 14 8 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_7_m2_22_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 7 22 11 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_7_m2_33_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 7 33 47 = true := by decide +kernel  -- 0.776 Gb
theorem g00_h8 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 8 = true := by decide +kernel
theorem g00_m1_8_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 8 1 7 = true := by decide +kernel  -- 0.847 Gb
theorem g00_m1_8_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 8 8 7 = true := by decide +kernel  -- 0.806 Gb
theorem g00_m1_8_m2_15_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 8 15 8 = true := by decide +kernel  -- 0.805 Gb
theorem g00_m1_8_m2_23_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 8 23 12 = true := by decide +kernel  -- 0.842 Gb
theorem g00_m1_8_m2_35_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 8 35 44 = true := by decide +kernel  -- 0.610 Gb
theorem g00_h9 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 9 = true := by decide +kernel
theorem g00_m1_9_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 9 1 7 = true := by decide +kernel  -- 0.835 Gb
theorem g00_m1_9_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 9 8 7 = true := by decide +kernel  -- 0.790 Gb
theorem g00_m1_9_m2_15_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 9 15 8 = true := by decide +kernel  -- 0.784 Gb
theorem g00_m1_9_m2_23_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 9 23 12 = true := by decide +kernel  -- 0.815 Gb
theorem g00_m1_9_m2_35_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 9 35 43 = true := by decide +kernel  -- 0.556 Gb
theorem g00_h10 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 10 = true := by decide +kernel
theorem g00_m1_10_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 10 1 7 = true := by decide +kernel  -- 0.827 Gb
end Five74Cert
