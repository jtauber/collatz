import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g05_m1_7_m2_1_15 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 7 1 15 = true := by decide +kernel  -- 0.839 Gb
theorem g05_m1_7_m2_16_38 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 7 16 38 = true := by decide +kernel  -- 0.382 Gb
theorem g05_h8 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 5 8 = true := by decide +kernel
theorem g05_m1_8_m2_1_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 8 1 17 = true := by decide +kernel  -- 0.847 Gb
theorem g05_m1_8_m2_18_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 8 18 35 = true := by decide +kernel  -- 0.285 Gb
theorem g05_h9 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 5 9 = true := by decide +kernel
theorem g05_m1_9_m2_1_20 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 9 1 20 = true := by decide +kernel  -- 0.845 Gb
theorem g05_m1_9_m2_21_31 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 9 21 31 = true := by decide +kernel  -- 0.199 Gb
theorem g05_h10 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 5 10 = true := by decide +kernel
theorem g05_m1_10_m2_1_23 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 10 1 23 = true := by decide +kernel  -- 0.836 Gb
theorem g05_m1_10_m2_24_27 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 10 24 27 = true := by decide +kernel  -- 0.128 Gb
theorem g05_h11 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 5 11 = true := by decide +kernel
theorem g05_m1_11_m2_1_29 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 11 1 29 = true := by decide +kernel  -- 0.843 Gb
theorem g05_m1_11_m2_30_20 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 11 30 20 = true := by decide +kernel  -- 0.057 Gb
theorem g05_m1_12_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 12 1 = true := by decide +kernel  -- 0.844 Gb
theorem g05_m1_13_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 13 1 = true := by decide +kernel  -- 0.788 Gb
theorem g05_m1_14_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 14 1 = true := by decide +kernel  -- 0.733 Gb
theorem g05_m1_15_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 15 1 = true := by decide +kernel  -- 0.678 Gb
theorem g05_m1_16_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 16 1 = true := by decide +kernel  -- 0.622 Gb
theorem g05_m1_17_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 17 1 = true := by decide +kernel  -- 0.568 Gb
theorem g05_m1_18_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 18 1 = true := by decide +kernel  -- 0.519 Gb
theorem g05_m1_19_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 19 1 = true := by decide +kernel  -- 0.480 Gb
theorem g05_m1_20_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 20 1 = true := by decide +kernel  -- 0.448 Gb
theorem g05_m1_21_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 21 2 = true := by decide +kernel  -- 0.797 Gb
theorem g05_m1_23_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 23 2 = true := by decide +kernel  -- 0.666 Gb
theorem g05_m1_25_3 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 25 3 = true := by decide +kernel  -- 0.777 Gb
theorem g05_m1_28_4 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 28 4 = true := by decide +kernel  -- 0.761 Gb
theorem g05_m1_32_8 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 32 8 = true := by decide +kernel  -- 0.806 Gb
theorem g05_m1_40_18 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 40 18 = true := by decide +kernel  -- 0.362 Gb
theorem g06_h1 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 1 = true := by decide +kernel
theorem g06_m1_1_m2_1_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 1 1 14 = true := by decide +kernel  -- 0.850 Gb
theorem g06_m1_1_m2_15_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 1 15 40 = true := by decide +kernel  -- 0.441 Gb
theorem g06_h2 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 2 = true := by decide +kernel
theorem g06_m1_2_m2_1_15 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 2 1 15 = true := by decide +kernel  -- 0.826 Gb
theorem g06_m1_2_m2_16_38 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 2 16 38 = true := by decide +kernel  -- 0.372 Gb
theorem g06_h3 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 3 = true := by decide +kernel
theorem g06_m1_3_m2_1_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 3 1 17 = true := by decide +kernel  -- 0.832 Gb
theorem g06_m1_3_m2_18_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 3 18 35 = true := by decide +kernel  -- 0.273 Gb
theorem g06_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 4 = true := by decide +kernel
theorem g06_m1_4_m2_1_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 4 1 21 = true := by decide +kernel  -- 0.846 Gb
theorem g06_m1_4_m2_22_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 4 22 30 = true := by decide +kernel  -- 0.174 Gb
theorem g06_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 5 = true := by decide +kernel
end Five74Cert
