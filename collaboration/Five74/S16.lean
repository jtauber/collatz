import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g04_m1_2_m2_21_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 2 21 43 = true := by decide +kernel  -- 0.564 Gb
theorem g04_h3 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 3 = true := by decide +kernel
theorem g04_m1_3_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 3 1 8 = true := by decide +kernel  -- 0.777 Gb
theorem g04_m1_3_m2_9_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 3 9 14 = true := by decide +kernel  -- 0.838 Gb
theorem g04_m1_3_m2_23_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 3 23 40 = true := by decide +kernel  -- 0.446 Gb
theorem g04_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 4 = true := by decide +kernel
theorem g04_m1_4_m2_1_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 4 1 9 = true := by decide +kernel  -- 0.840 Gb
theorem g04_m1_4_m2_10_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 4 10 17 = true := by decide +kernel  -- 0.834 Gb
theorem g04_m1_4_m2_27_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 4 27 35 = true := by decide +kernel  -- 0.284 Gb
theorem g04_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 5 = true := by decide +kernel
theorem g04_m1_5_m2_1_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 5 1 9 = true := by decide +kernel  -- 0.818 Gb
theorem g04_m1_5_m2_10_20 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 5 10 20 = true := by decide +kernel  -- 0.838 Gb
theorem g04_m1_5_m2_30_31 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 5 30 31 = true := by decide +kernel  -- 0.198 Gb
theorem g04_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 6 = true := by decide +kernel
theorem g04_m1_6_m2_1_10 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 6 1 10 = true := by decide +kernel  -- 0.846 Gb
theorem g04_m1_6_m2_11_29 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 6 11 29 = true := by decide +kernel  -- 0.843 Gb
theorem g04_m1_6_m2_40_20 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 6 40 20 = true := by decide +kernel  -- 0.056 Gb
theorem g04_h7 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 7 = true := by decide +kernel
theorem g04_m1_7_m2_1_10 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 7 1 10 = true := by decide +kernel  -- 0.803 Gb
theorem g04_m1_7_m2_11_48 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 7 11 48 = true := by decide +kernel  -- 0.839 Gb
theorem g04_h8 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 8 = true := by decide +kernel
theorem g04_m1_8_m2_1_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 8 1 11 = true := by decide +kernel  -- 0.835 Gb
theorem g04_m1_8_m2_12_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 8 12 46 = true := by decide +kernel  -- 0.719 Gb
theorem g04_h9 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 9 = true := by decide +kernel
theorem g04_m1_9_m2_1_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 9 1 11 = true := by decide +kernel  -- 0.799 Gb
theorem g04_m1_9_m2_12_45 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 9 12 45 = true := by decide +kernel  -- 0.667 Gb
theorem g04_h10 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 10 = true := by decide +kernel
theorem g04_m1_10_m2_1_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 10 1 12 = true := by decide +kernel  -- 0.814 Gb
theorem g04_m1_10_m2_13_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 10 13 43 = true := by decide +kernel  -- 0.564 Gb
theorem g04_h11 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 11 = true := by decide +kernel
theorem g04_m1_11_m2_1_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 11 1 14 = true := by decide +kernel  -- 0.838 Gb
theorem g04_m1_11_m2_15_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 11 15 40 = true := by decide +kernel  -- 0.446 Gb
theorem g04_h12 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 12 = true := by decide +kernel
theorem g04_m1_12_m2_1_15 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 12 1 15 = true := by decide +kernel  -- 0.826 Gb
theorem g04_m1_12_m2_16_38 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 12 16 38 = true := by decide +kernel  -- 0.375 Gb
theorem g04_h13 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 13 = true := by decide +kernel
theorem g04_m1_13_m2_1_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 13 1 17 = true := by decide +kernel  -- 0.834 Gb
theorem g04_m1_13_m2_18_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 13 18 35 = true := by decide +kernel  -- 0.284 Gb
theorem g04_h14 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 14 = true := by decide +kernel
theorem g04_m1_14_m2_1_20 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 14 1 20 = true := by decide +kernel  -- 0.838 Gb
theorem g04_m1_14_m2_21_31 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 14 21 31 = true := by decide +kernel  -- 0.198 Gb
theorem g04_h15 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 15 = true := by decide +kernel
theorem g04_m1_15_m2_1_24 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 15 1 24 = true := by decide +kernel  -- 0.846 Gb
theorem g04_m1_15_m2_25_26 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 15 25 26 = true := by decide +kernel  -- 0.114 Gb
theorem g04_h16 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 16 = true := by decide +kernel
end Five74Cert
