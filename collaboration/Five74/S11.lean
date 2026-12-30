import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g02_m1_8_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 8 1 7 = true := by decide +kernel  -- 0.770 Gb
theorem g02_m1_8_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 8 8 9 = true := by decide +kernel  -- 0.835 Gb
theorem g02_m1_8_m2_17_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 8 17 17 = true := by decide +kernel  -- 0.831 Gb
theorem g02_m1_8_m2_34_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 8 34 35 = true := by decide +kernel  -- 0.283 Gb
theorem g02_h9 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 9 = true := by decide +kernel
theorem g02_m1_9_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 9 1 7 = true := by decide +kernel  -- 0.750 Gb
theorem g02_m1_9_m2_8_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 9 8 9 = true := by decide +kernel  -- 0.813 Gb
theorem g02_m1_9_m2_17_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 9 17 21 = true := by decide +kernel  -- 0.848 Gb
theorem g02_m1_9_m2_38_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 9 38 30 = true := by decide +kernel  -- 0.181 Gb
theorem g02_h10 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 10 = true := by decide +kernel
theorem g02_m1_10_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 10 1 8 = true := by decide +kernel  -- 0.845 Gb
theorem g02_m1_10_m2_9_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 10 9 11 = true := by decide +kernel  -- 0.844 Gb
theorem g02_m1_10_m2_20_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 10 20 47 = true := by decide +kernel  -- 0.778 Gb
theorem g02_h11 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 11 = true := by decide +kernel
theorem g02_m1_11_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 11 1 8 = true := by decide +kernel  -- 0.829 Gb
theorem g02_m1_11_m2_9_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 11 9 11 = true := by decide +kernel  -- 0.808 Gb
theorem g02_m1_11_m2_20_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 11 20 46 = true := by decide +kernel  -- 0.724 Gb
theorem g02_h12 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 12 = true := by decide +kernel
theorem g02_m1_12_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 12 1 8 = true := by decide +kernel  -- 0.811 Gb
theorem g02_m1_12_m2_9_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 12 9 12 = true := by decide +kernel  -- 0.837 Gb
theorem g02_m1_12_m2_21_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 12 21 44 = true := by decide +kernel  -- 0.615 Gb
theorem g02_h13 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 13 = true := by decide +kernel
theorem g02_m1_13_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 13 1 8 = true := by decide +kernel  -- 0.790 Gb
theorem g02_m1_13_m2_9_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 13 9 12 = true := by decide +kernel  -- 0.810 Gb
theorem g02_m1_13_m2_21_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 13 21 43 = true := by decide +kernel  -- 0.562 Gb
theorem g02_h14 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 14 = true := by decide +kernel
theorem g02_m1_14_m2_1_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 14 1 8 = true := by decide +kernel  -- 0.769 Gb
theorem g02_m1_14_m2_9_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 14 9 14 = true := by decide +kernel  -- 0.843 Gb
theorem g02_m1_14_m2_23_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 14 23 40 = true := by decide +kernel  -- 0.444 Gb
theorem g02_h15 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 15 = true := by decide +kernel
theorem g02_m1_15_m2_1_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 15 1 9 = true := by decide +kernel  -- 0.835 Gb
theorem g02_m1_15_m2_10_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 15 10 17 = true := by decide +kernel  -- 0.831 Gb
theorem g02_m1_15_m2_27_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 15 27 35 = true := by decide +kernel  -- 0.283 Gb
theorem g02_h16 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 16 = true := by decide +kernel
theorem g02_m1_16_m2_1_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 16 1 9 = true := by decide +kernel  -- 0.813 Gb
end Five74Cert
