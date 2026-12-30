import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g03_m1_17_m2_1_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 17 1 14 = true := by decide +kernel  -- 0.823 Gb
theorem g03_m1_17_m2_15_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 17 15 40 = true := by decide +kernel  -- 0.431 Gb
theorem g03_h18 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 18 = true := by decide +kernel
theorem g03_m1_18_m2_1_16 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 18 1 16 = true := by decide +kernel  -- 0.833 Gb
theorem g03_m1_18_m2_17_37 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 18 17 37 = true := by decide +kernel  -- 0.330 Gb
theorem g03_h19 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 19 = true := by decide +kernel
theorem g03_m1_19_m2_1_19 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 19 1 19 = true := by decide +kernel  -- 0.846 Gb
theorem g03_m1_19_m2_20_33 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 19 20 33 = true := by decide +kernel  -- 0.228 Gb
theorem g03_h20 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 20 = true := by decide +kernel
theorem g03_m1_20_m2_1_22 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 20 1 22 = true := by decide +kernel  -- 0.838 Gb
theorem g03_m1_20_m2_23_29 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 20 23 29 = true := by decide +kernel  -- 0.153 Gb
theorem g03_h21 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 21 = true := by decide +kernel
theorem g03_m1_21_m2_1_27 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 21 1 27 = true := by decide +kernel  -- 0.847 Gb
theorem g03_m1_21_m2_28_23 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 21 28 23 = true := by decide +kernel  -- 0.080 Gb
theorem g03_h22 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 22 = true := by decide +kernel
theorem g03_m1_22_m2_1_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 22 1 35 = true := by decide +kernel  -- 0.847 Gb
theorem g03_m1_22_m2_36_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 22 36 14 = true := by decide +kernel  -- 0.023 Gb
theorem g03_m1_23_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 23 1 = true := by decide +kernel  -- 0.813 Gb
theorem g03_m1_24_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 24 1 = true := by decide +kernel  -- 0.757 Gb
theorem g03_m1_25_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 25 1 = true := by decide +kernel  -- 0.700 Gb
theorem g03_m1_26_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 26 1 = true := by decide +kernel  -- 0.643 Gb
theorem g03_m1_27_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 27 1 = true := by decide +kernel  -- 0.588 Gb
theorem g03_m1_28_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 28 1 = true := by decide +kernel  -- 0.537 Gb
theorem g03_m1_29_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 29 1 = true := by decide +kernel  -- 0.499 Gb
theorem g03_m1_30_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 30 1 = true := by decide +kernel  -- 0.465 Gb
theorem g03_m1_31_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 31 2 = true := by decide +kernel  -- 0.829 Gb
theorem g03_m1_33_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 33 2 = true := by decide +kernel  -- 0.694 Gb
theorem g03_m1_35_3 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 35 3 = true := by decide +kernel  -- 0.813 Gb
theorem g03_m1_38_4 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 38 4 = true := by decide +kernel  -- 0.800 Gb
theorem g03_m1_42_7 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 42 7 = true := by decide +kernel  -- 0.787 Gb
theorem g03_m1_49_20 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 49 20 = true := by decide +kernel  -- 0.472 Gb
theorem g04_h1 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 1 = true := by decide +kernel
theorem g04_m1_1_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 1 1 8 = true := by decide +kernel  -- 0.823 Gb
theorem g04_m1_1_m2_9_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 1 9 11 = true := by decide +kernel  -- 0.799 Gb
theorem g04_m1_1_m2_20_45 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 1 20 45 = true := by decide +kernel  -- 0.667 Gb
theorem g04_h2 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 2 = true := by decide +kernel
theorem g04_m1_2_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 2 1 8 = true := by decide +kernel  -- 0.800 Gb
theorem g04_m1_2_m2_9_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 2 9 12 = true := by decide +kernel  -- 0.814 Gb
end Five74Cert
