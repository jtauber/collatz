import FiveCutBridge

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 64000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem g00_m1_10_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 10 8 7 = true := by decide +kernel  -- 0.775 Gb
theorem g00_m1_10_m2_15_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 10 15 8 = true := by decide +kernel  -- 0.763 Gb
theorem g00_m1_10_m2_23_14 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 10 23 14 = true := by decide +kernel  -- 0.839 Gb
theorem g00_m1_10_m2_37_40 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 10 37 40 = true := by decide +kernel  -- 0.446 Gb
theorem g00_h11 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 11 = true := by decide +kernel
theorem g00_m1_11_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 11 1 7 = true := by decide +kernel  -- 0.817 Gb
theorem g00_m1_11_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 11 8 7 = true := by decide +kernel  -- 0.758 Gb
theorem g00_m1_11_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 11 15 9 = true := by decide +kernel  -- 0.832 Gb
theorem g00_m1_11_m2_24_17 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 11 24 17 = true := by decide +kernel  -- 0.826 Gb
theorem g00_m1_11_m2_41_35 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 11 41 35 = true := by decide +kernel  -- 0.280 Gb
theorem g00_h12 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 12 = true := by decide +kernel
theorem g00_m1_12_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 12 1 7 = true := by decide +kernel  -- 0.828 Gb
theorem g00_m1_12_m2_8_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 12 8 7 = true := by decide +kernel  -- 0.738 Gb
theorem g00_m1_12_m2_15_9 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 12 15 9 = true := by decide +kernel  -- 0.809 Gb
theorem g00_m1_12_m2_24_21 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 12 24 21 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_12_m2_45_30 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 12 45 30 = true := by decide +kernel  -- 0.180 Gb
theorem g00_h13 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 13 = true := by decide +kernel
theorem g00_m1_13_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 13 1 7 = true := by decide +kernel  -- 0.832 Gb
theorem g00_m1_13_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 13 8 8 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_13_m2_16_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 13 16 11 = true := by decide +kernel  -- 0.838 Gb
theorem g00_m1_13_m2_27_47 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 13 27 47 = true := by decide +kernel  -- 0.779 Gb
theorem g00_h14 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 14 = true := by decide +kernel
theorem g00_m1_14_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 14 1 7 = true := by decide +kernel  -- 0.818 Gb
theorem g00_m1_14_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 14 8 8 = true := by decide +kernel  -- 0.824 Gb
theorem g00_m1_14_m2_16_11 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 14 16 11 = true := by decide +kernel  -- 0.812 Gb
theorem g00_m1_14_m2_27_46 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 14 27 46 = true := by decide +kernel  -- 0.723 Gb
theorem g00_h15 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 15 = true := by decide +kernel
theorem g00_m1_15_m2_1_7 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 15 1 7 = true := by decide +kernel  -- 0.806 Gb
theorem g00_m1_15_m2_8_8 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 15 8 8 = true := by decide +kernel  -- 0.805 Gb
theorem g00_m1_15_m2_16_12 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 15 16 12 = true := by decide +kernel  -- 0.842 Gb
theorem g00_m1_15_m2_28_44 : groupFiveSliceM2 RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 0 15 28 44 = true := by decide +kernel  -- 0.611 Gb
theorem g00_h16 : groupFiveM1Header RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 16 = true := by decide +kernel
end Five74Cert
