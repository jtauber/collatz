import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g00_m1_16_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 16 1 7 = true := by decide +kernel  -- 0.790 Gb
theorem g00_m1_16_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 16 8 8 = true := by decide +kernel  -- 0.784 Gb
theorem g00_m1_16_m2_16_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 16 16 12 = true := by decide +kernel  -- 0.815 Gb
theorem g00_m1_16_m2_28_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 16 28 43 = true := by decide +kernel  -- 0.556 Gb
theorem g00_h17 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 17 = true := by decide +kernel
theorem g00_m1_17_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 17 1 7 = true := by decide +kernel  -- 0.775 Gb
theorem g00_m1_17_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 17 8 8 = true := by decide +kernel  -- 0.763 Gb
theorem g00_m1_17_m2_16_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 17 16 14 = true := by decide +kernel  -- 0.839 Gb
theorem g00_m1_17_m2_30_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 17 30 40 = true := by decide +kernel  -- 0.446 Gb
theorem g00_h18 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 18 = true := by decide +kernel
theorem g00_m1_18_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 18 1 7 = true := by decide +kernel  -- 0.758 Gb
theorem g00_m1_18_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 18 8 9 = true := by decide +kernel  -- 0.832 Gb
theorem g00_m1_18_m2_17_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 18 17 17 = true := by decide +kernel  -- 0.826 Gb
theorem g00_m1_18_m2_34_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 18 34 35 = true := by decide +kernel  -- 0.280 Gb
theorem g00_h19 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 19 = true := by decide +kernel
theorem g00_m1_19_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 19 1 7 = true := by decide +kernel  -- 0.738 Gb
theorem g00_m1_19_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 19 8 9 = true := by decide +kernel  -- 0.809 Gb
theorem g00_m1_19_m2_17_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 19 17 21 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_19_m2_38_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 19 38 30 = true := by decide +kernel  -- 0.180 Gb
theorem g00_h20 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 20 = true := by decide +kernel
theorem g00_m1_20_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 20 1 8 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_20_m2_9_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 20 9 11 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_20_m2_20_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 20 20 47 = true := by decide +kernel  -- 0.779 Gb
theorem g00_h21 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 21 = true := by decide +kernel
theorem g00_m1_21_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 21 1 8 = true := by decide +kernel  -- 0.824 Gb
theorem g00_m1_21_m2_9_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 21 9 11 = true := by decide +kernel  -- 0.812 Gb
theorem g00_m1_21_m2_20_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 21 20 46 = true := by decide +kernel  -- 0.723 Gb
theorem g00_h22 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 22 = true := by decide +kernel
theorem g00_m1_22_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 22 1 8 = true := by decide +kernel  -- 0.805 Gb
theorem g00_m1_22_m2_9_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 22 9 12 = true := by decide +kernel  -- 0.842 Gb
theorem g00_m1_22_m2_21_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 22 21 44 = true := by decide +kernel  -- 0.611 Gb
theorem g00_h23 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 23 = true := by decide +kernel
theorem g00_m1_23_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 23 1 8 = true := by decide +kernel  -- 0.784 Gb
theorem g00_m1_23_m2_9_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 23 9 12 = true := by decide +kernel  -- 0.815 Gb
end Five74Cert
