import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g02_m1_35_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 35 1 = true := by decide +kernel  -- 0.476 Gb
theorem g02_m1_36_1 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 36 1 = true := by decide +kernel  -- 0.444 Gb
theorem g02_m1_37_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 37 2 = true := by decide +kernel  -- 0.791 Gb
theorem g02_m1_39_2 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 39 2 = true := by decide +kernel  -- 0.662 Gb
theorem g02_m1_41_3 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 41 3 = true := by decide +kernel  -- 0.774 Gb
theorem g02_m1_44_4 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 44 4 = true := by decide +kernel  -- 0.759 Gb
theorem g02_m1_48_8 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 48 8 = true := by decide +kernel  -- 0.806 Gb
theorem g02_m1_56_18 : groupFiveSlice RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 56 18 = true := by decide +kernel  -- 0.362 Gb
theorem g03_h1 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 1 = true := by decide +kernel
theorem g03_m1_1_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 1 1 7 = true := by decide +kernel  -- 0.820 Gb
theorem g03_m1_1_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 1 8 8 = true := by decide +kernel  -- 0.801 Gb
theorem g03_m1_1_m2_16_13 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 1 16 13 = true := by decide +kernel  -- 0.845 Gb
theorem g03_m1_1_m2_29_42 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 1 29 42 = true := by decide +kernel  -- 0.499 Gb
theorem g03_h2 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 = true := by decide +kernel
theorem g03_m1_2_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 2 1 7 = true := by decide +kernel  -- 0.803 Gb
theorem g03_m1_2_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 2 8 8 = true := by decide +kernel  -- 0.780 Gb
theorem g03_m1_2_m2_16_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 2 16 14 = true := by decide +kernel  -- 0.823 Gb
theorem g03_m1_2_m2_30_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 2 30 40 = true := by decide +kernel  -- 0.431 Gb
theorem g03_h3 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 = true := by decide +kernel
theorem g03_m1_3_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 3 1 7 = true := by decide +kernel  -- 0.782 Gb
theorem g03_m1_3_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 3 8 9 = true := by decide +kernel  -- 0.847 Gb
theorem g03_m1_3_m2_17_19 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 3 17 19 = true := by decide +kernel  -- 0.846 Gb
theorem g03_m1_3_m2_36_33 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 3 36 33 = true := by decide +kernel  -- 0.228 Gb
theorem g03_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 4 = true := by decide +kernel
theorem g03_m1_4_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 4 1 7 = true := by decide +kernel  -- 0.769 Gb
theorem g03_m1_4_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 4 8 9 = true := by decide +kernel  -- 0.813 Gb
theorem g03_m1_4_m2_17_22 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 4 17 22 = true := by decide +kernel  -- 0.838 Gb
theorem g03_m1_4_m2_39_29 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 4 39 29 = true := by decide +kernel  -- 0.153 Gb
theorem g03_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 5 = true := by decide +kernel
theorem g03_m1_5_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 5 1 7 = true := by decide +kernel  -- 0.770 Gb
theorem g03_m1_5_m2_8_10 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 5 8 10 = true := by decide +kernel  -- 0.823 Gb
theorem g03_m1_5_m2_18_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 5 18 35 = true := by decide +kernel  -- 0.847 Gb
theorem g03_m1_5_m2_53_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 5 53 14 = true := by decide +kernel  -- 0.023 Gb
theorem g03_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 6 = true := by decide +kernel
theorem g03_m1_6_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 3 6 1 8 = true := by decide +kernel  -- 0.845 Gb
end Five74Cert
