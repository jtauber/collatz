import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g02_m1_1_m2_24_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 1 24 17 = true := by decide +kernel  -- 0.831 Gb
theorem g02_m1_1_m2_41_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 1 41 35 = true := by decide +kernel  -- 0.283 Gb
theorem g02_h2 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 2 = true := by decide +kernel
theorem g02_m1_2_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 2 1 7 = true := by decide +kernel  -- 0.826 Gb
theorem g02_m1_2_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 2 8 7 = true := by decide +kernel  -- 0.750 Gb
theorem g02_m1_2_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 2 15 9 = true := by decide +kernel  -- 0.813 Gb
theorem g02_m1_2_m2_24_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 2 24 21 = true := by decide +kernel  -- 0.848 Gb
theorem g02_m1_2_m2_45_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 2 45 30 = true := by decide +kernel  -- 0.181 Gb
theorem g02_h3 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 3 = true := by decide +kernel
theorem g02_m1_3_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 3 1 7 = true := by decide +kernel  -- 0.833 Gb
theorem g02_m1_3_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 3 8 8 = true := by decide +kernel  -- 0.845 Gb
theorem g02_m1_3_m2_16_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 3 16 11 = true := by decide +kernel  -- 0.844 Gb
theorem g02_m1_3_m2_27_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 3 27 47 = true := by decide +kernel  -- 0.778 Gb
theorem g02_h4 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 4 = true := by decide +kernel
theorem g02_m1_4_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 4 1 7 = true := by decide +kernel  -- 0.830 Gb
theorem g02_m1_4_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 4 8 8 = true := by decide +kernel  -- 0.829 Gb
theorem g02_m1_4_m2_16_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 4 16 11 = true := by decide +kernel  -- 0.808 Gb
theorem g02_m1_4_m2_27_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 4 27 46 = true := by decide +kernel  -- 0.724 Gb
theorem g02_h5 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 5 = true := by decide +kernel
theorem g02_m1_5_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 5 1 7 = true := by decide +kernel  -- 0.818 Gb
theorem g02_m1_5_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 5 8 8 = true := by decide +kernel  -- 0.811 Gb
theorem g02_m1_5_m2_16_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 5 16 12 = true := by decide +kernel  -- 0.837 Gb
theorem g02_m1_5_m2_28_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 5 28 44 = true := by decide +kernel  -- 0.615 Gb
theorem g02_h6 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 6 = true := by decide +kernel
theorem g02_m1_6_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 6 1 7 = true := by decide +kernel  -- 0.802 Gb
theorem g02_m1_6_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 6 8 8 = true := by decide +kernel  -- 0.790 Gb
theorem g02_m1_6_m2_16_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 6 16 12 = true := by decide +kernel  -- 0.810 Gb
theorem g02_m1_6_m2_28_43 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 6 28 43 = true := by decide +kernel  -- 0.562 Gb
theorem g02_h7 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 7 = true := by decide +kernel
theorem g02_m1_7_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 7 1 7 = true := by decide +kernel  -- 0.786 Gb
theorem g02_m1_7_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 7 8 8 = true := by decide +kernel  -- 0.769 Gb
theorem g02_m1_7_m2_16_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 7 16 14 = true := by decide +kernel  -- 0.843 Gb
theorem g02_m1_7_m2_30_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 2 7 30 40 = true := by decide +kernel  -- 0.444 Gb
theorem g02_h8 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 8 = true := by decide +kernel
end Five74Cert
