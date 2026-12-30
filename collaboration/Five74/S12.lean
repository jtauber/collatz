import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g02_m1_16_m2_10_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 16 10 21 = true := by decide +kernel  -- 0.848 Gb
theorem g02_m1_16_m2_31_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 16 31 30 = true := by decide +kernel  -- 0.181 Gb
theorem g02_h17 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 17 = true := by decide +kernel
theorem g02_m1_17_m2_1_10 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 17 1 10 = true := by decide +kernel  -- 0.842 Gb
theorem g02_m1_17_m2_11_31 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 17 11 31 = true := by decide +kernel  -- 0.846 Gb
theorem g02_m1_17_m2_42_18 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 17 42 18 = true := by decide +kernel  -- 0.041 Gb
theorem g02_h18 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 18 = true := by decide +kernel
theorem g02_m1_18_m2_1_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 18 1 11 = true := by decide +kernel  -- 0.844 Gb
theorem g02_m1_18_m2_12_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 18 12 47 = true := by decide +kernel  -- 0.778 Gb
theorem g02_h19 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 19 = true := by decide +kernel
theorem g02_m1_19_m2_1_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 19 1 11 = true := by decide +kernel  -- 0.808 Gb
theorem g02_m1_19_m2_12_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 19 12 46 = true := by decide +kernel  -- 0.724 Gb
theorem g02_h20 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 20 = true := by decide +kernel
theorem g02_m1_20_m2_1_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 20 1 12 = true := by decide +kernel  -- 0.837 Gb
theorem g02_m1_20_m2_13_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 20 13 44 = true := by decide +kernel  -- 0.615 Gb
theorem g02_h21 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 21 = true := by decide +kernel
theorem g02_m1_21_m2_1_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 21 1 12 = true := by decide +kernel  -- 0.810 Gb
theorem g02_m1_21_m2_13_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 21 13 43 = true := by decide +kernel  -- 0.562 Gb
theorem g02_h22 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 22 = true := by decide +kernel
theorem g02_m1_22_m2_1_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 22 1 14 = true := by decide +kernel  -- 0.843 Gb
theorem g02_m1_22_m2_15_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 22 15 40 = true := by decide +kernel  -- 0.444 Gb
theorem g02_h23 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 23 = true := by decide +kernel
theorem g02_m1_23_m2_1_15 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 23 1 15 = true := by decide +kernel  -- 0.822 Gb
theorem g02_m1_23_m2_16_38 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 23 16 38 = true := by decide +kernel  -- 0.379 Gb
theorem g02_h24 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 24 = true := by decide +kernel
theorem g02_m1_24_m2_1_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 24 1 17 = true := by decide +kernel  -- 0.831 Gb
theorem g02_m1_24_m2_18_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 24 18 35 = true := by decide +kernel  -- 0.283 Gb
theorem g02_h25 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 25 = true := by decide +kernel
theorem g02_m1_25_m2_1_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 25 1 21 = true := by decide +kernel  -- 0.848 Gb
theorem g02_m1_25_m2_22_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 25 22 30 = true := by decide +kernel  -- 0.181 Gb
theorem g02_h26 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 26 = true := by decide +kernel
theorem g02_m1_26_m2_1_25 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 26 1 25 = true := by decide +kernel  -- 0.847 Gb
theorem g02_m1_26_m2_26_25 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 26 26 25 = true := by decide +kernel  -- 0.102 Gb
theorem g02_h27 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 27 = true := by decide +kernel
theorem g02_m1_27_m2_1_31 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 27 1 31 = true := by decide +kernel  -- 0.846 Gb
theorem g02_m1_27_m2_32_18 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 27 32 18 = true := by decide +kernel  -- 0.041 Gb
theorem g02_m1_28_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 28 1 = true := by decide +kernel  -- 0.833 Gb
theorem g02_m1_29_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 29 1 = true := by decide +kernel  -- 0.778 Gb
theorem g02_m1_30_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 30 1 = true := by decide +kernel  -- 0.724 Gb
theorem g02_m1_31_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 31 1 = true := by decide +kernel  -- 0.669 Gb
theorem g02_m1_32_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 32 1 = true := by decide +kernel  -- 0.615 Gb
theorem g02_m1_33_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 33 1 = true := by decide +kernel  -- 0.562 Gb
theorem g02_m1_34_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 34 1 = true := by decide +kernel  -- 0.513 Gb
end Five74Cert
