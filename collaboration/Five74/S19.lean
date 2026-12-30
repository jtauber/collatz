import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g06_m1_5_m2_1_24 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 5 1 24 = true := by decide +kernel  -- 0.843 Gb
theorem g06_m1_5_m2_25_26 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 5 25 26 = true := by decide +kernel  -- 0.110 Gb
theorem g06_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 6 = true := by decide +kernel
theorem g06_m1_6_m2_1_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 6 1 30 = true := by decide +kernel  -- 0.849 Gb
theorem g06_m1_6_m2_31_19 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 6 31 19 = true := by decide +kernel  -- 0.045 Gb
theorem g06_m1_7_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 7 1 = true := by decide +kernel  -- 0.835 Gb
theorem g06_m1_8_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 8 1 = true := by decide +kernel  -- 0.777 Gb
theorem g06_m1_9_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 9 1 = true := by decide +kernel  -- 0.719 Gb
theorem g06_m1_10_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 10 1 = true := by decide +kernel  -- 0.660 Gb
theorem g06_m1_11_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 11 1 = true := by decide +kernel  -- 0.603 Gb
theorem g06_m1_12_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 12 1 = true := by decide +kernel  -- 0.550 Gb
theorem g06_m1_13_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 13 1 = true := by decide +kernel  -- 0.510 Gb
theorem g06_m1_14_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 14 1 = true := by decide +kernel  -- 0.475 Gb
theorem g06_m1_15_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 15 2 = true := by decide +kernel  -- 0.847 Gb
theorem g06_m1_17_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 17 2 = true := by decide +kernel  -- 0.709 Gb
theorem g06_m1_19_3 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 19 3 = true := by decide +kernel  -- 0.828 Gb
theorem g06_m1_22_4 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 22 4 = true := by decide +kernel  -- 0.811 Gb
theorem g06_m1_26_7 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 26 7 = true := by decide +kernel  -- 0.794 Gb
theorem g06_m1_33_20 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 33 20 = true := by decide +kernel  -- 0.473 Gb
theorem g07_h1 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 7 1 = true := by decide +kernel
theorem g07_m1_1_m2_1_34 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 1 1 34 = true := by decide +kernel  -- 0.849 Gb
theorem g07_m1_1_m2_35_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 1 35 14 = true := by decide +kernel  -- 0.024 Gb
theorem g07_m1_2_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 2 1 = true := by decide +kernel  -- 0.810 Gb
theorem g07_m1_3_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 3 1 = true := by decide +kernel  -- 0.747 Gb
theorem g07_m1_4_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 4 1 = true := by decide +kernel  -- 0.693 Gb
theorem g07_m1_5_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 5 1 = true := by decide +kernel  -- 0.639 Gb
theorem g07_m1_6_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 6 1 = true := by decide +kernel  -- 0.586 Gb
theorem g07_m1_7_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 7 1 = true := by decide +kernel  -- 0.538 Gb
theorem g07_m1_8_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 8 1 = true := by decide +kernel  -- 0.500 Gb
theorem g07_m1_9_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 9 1 = true := by decide +kernel  -- 0.462 Gb
theorem g07_m1_10_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 10 2 = true := by decide +kernel  -- 0.812 Gb
theorem g07_m1_12_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 12 2 = true := by decide +kernel  -- 0.679 Gb
theorem g07_m1_14_3 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 7 14 3 = true := by decide +kernel  -- 0.802 Gb
end Five74Cert
