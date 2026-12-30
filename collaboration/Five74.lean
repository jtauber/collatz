import FiveCutBridge
import Local74
import Five74.S00
import Five74.S01
import Five74.S02
import Five74.S03
import Five74.S04
import Five74.S05
import Five74.S06
import Five74.S07
import Five74.S08
import Five74.S09
import Five74.S10
import Five74.S11
import Five74.S12
import Five74.S13
import Five74.S14
import Five74.S15
import Five74.S16
import Five74.S17
import Five74.S18
import Five74.S19
import Five74.S20

namespace Five74Cert
open FiveTile RunBridge
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

private theorem hdr_g00 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 0 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 0 (by decide)

private theorem cleared_g00_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h1
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_1_m2_1_7⟩
    else
      if m2 ≤ 14 then
        exact ⟨8, 7, by omega, by omega, g00_m1_1_m2_8_7⟩
      else
        exact ⟨15, 7, by omega, by omega, g00_m1_1_m2_15_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨22, 8, by omega, by omega, g00_m1_1_m2_22_8⟩
    else
      if m2 ≤ 41 then
        exact ⟨30, 12, by omega, by omega, g00_m1_1_m2_30_12⟩
      else
        exact ⟨42, 44, by omega, by omega, g00_m1_1_m2_42_44⟩

private theorem cleared_g00_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h2
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_2_m2_1_7⟩
    else
      if m2 ≤ 14 then
        exact ⟨8, 7, by omega, by omega, g00_m1_2_m2_8_7⟩
      else
        exact ⟨15, 7, by omega, by omega, g00_m1_2_m2_15_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨22, 8, by omega, by omega, g00_m1_2_m2_22_8⟩
    else
      if m2 ≤ 41 then
        exact ⟨30, 12, by omega, by omega, g00_m1_2_m2_30_12⟩
      else
        exact ⟨42, 43, by omega, by omega, g00_m1_2_m2_42_43⟩

private theorem cleared_g00_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h3
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_3_m2_1_7⟩
    else
      if m2 ≤ 14 then
        exact ⟨8, 7, by omega, by omega, g00_m1_3_m2_8_7⟩
      else
        exact ⟨15, 7, by omega, by omega, g00_m1_3_m2_15_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨22, 8, by omega, by omega, g00_m1_3_m2_22_8⟩
    else
      if m2 ≤ 43 then
        exact ⟨30, 14, by omega, by omega, g00_m1_3_m2_30_14⟩
      else
        exact ⟨44, 40, by omega, by omega, g00_m1_3_m2_44_40⟩

private theorem cleared_g00_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h4
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g00_m1_4_m2_1_6⟩
    else
      if m2 ≤ 13 then
        exact ⟨7, 7, by omega, by omega, g00_m1_4_m2_7_7⟩
      else
        exact ⟨14, 7, by omega, by omega, g00_m1_4_m2_14_7⟩
  else
    if m2 ≤ 28 then
      exact ⟨21, 8, by omega, by omega, g00_m1_4_m2_21_8⟩
    else
      if m2 ≤ 42 then
        exact ⟨29, 14, by omega, by omega, g00_m1_4_m2_29_14⟩
      else
        exact ⟨43, 40, by omega, by omega, g00_m1_4_m2_43_40⟩

private theorem cleared_g00_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h5
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g00_m1_5_m2_1_6⟩
    else
      if m2 ≤ 13 then
        exact ⟨7, 7, by omega, by omega, g00_m1_5_m2_7_7⟩
      else
        exact ⟨14, 7, by omega, by omega, g00_m1_5_m2_14_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨21, 9, by omega, by omega, g00_m1_5_m2_21_9⟩
    else
      if m2 ≤ 47 then
        exact ⟨30, 18, by omega, by omega, g00_m1_5_m2_30_18⟩
      else
        exact ⟨48, 34, by omega, by omega, g00_m1_5_m2_48_34⟩

private theorem cleared_g00_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h6
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g00_m1_6_m2_1_6⟩
    else
      if m2 ≤ 13 then
        exact ⟨7, 7, by omega, by omega, g00_m1_6_m2_7_7⟩
      else
        exact ⟨14, 7, by omega, by omega, g00_m1_6_m2_14_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨21, 9, by omega, by omega, g00_m1_6_m2_21_9⟩
    else
      if m2 ≤ 50 then
        exact ⟨30, 21, by omega, by omega, g00_m1_6_m2_30_21⟩
      else
        exact ⟨51, 30, by omega, by omega, g00_m1_6_m2_51_30⟩

private theorem cleared_g00_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h7
  intro m2 hm2a hm2b
  if m2 ≤ 13 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g00_m1_7_m2_1_6⟩
    else
      exact ⟨7, 7, by omega, by omega, g00_m1_7_m2_7_7⟩
  else
    if m2 ≤ 21 then
      exact ⟨14, 8, by omega, by omega, g00_m1_7_m2_14_8⟩
    else
      if m2 ≤ 32 then
        exact ⟨22, 11, by omega, by omega, g00_m1_7_m2_22_11⟩
      else
        exact ⟨33, 47, by omega, by omega, g00_m1_7_m2_33_47⟩

private theorem cleared_g00_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h8
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_8_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g00_m1_8_m2_8_7⟩
  else
    if m2 ≤ 22 then
      exact ⟨15, 8, by omega, by omega, g00_m1_8_m2_15_8⟩
    else
      if m2 ≤ 34 then
        exact ⟨23, 12, by omega, by omega, g00_m1_8_m2_23_12⟩
      else
        exact ⟨35, 44, by omega, by omega, g00_m1_8_m2_35_44⟩

private theorem cleared_g00_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h9
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_9_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g00_m1_9_m2_8_7⟩
  else
    if m2 ≤ 22 then
      exact ⟨15, 8, by omega, by omega, g00_m1_9_m2_15_8⟩
    else
      if m2 ≤ 34 then
        exact ⟨23, 12, by omega, by omega, g00_m1_9_m2_23_12⟩
      else
        exact ⟨35, 43, by omega, by omega, g00_m1_9_m2_35_43⟩

private theorem cleared_g00_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h10
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_10_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g00_m1_10_m2_8_7⟩
  else
    if m2 ≤ 22 then
      exact ⟨15, 8, by omega, by omega, g00_m1_10_m2_15_8⟩
    else
      if m2 ≤ 36 then
        exact ⟨23, 14, by omega, by omega, g00_m1_10_m2_23_14⟩
      else
        exact ⟨37, 40, by omega, by omega, g00_m1_10_m2_37_40⟩

private theorem cleared_g00_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h11
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_11_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g00_m1_11_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g00_m1_11_m2_15_9⟩
    else
      if m2 ≤ 40 then
        exact ⟨24, 17, by omega, by omega, g00_m1_11_m2_24_17⟩
      else
        exact ⟨41, 35, by omega, by omega, g00_m1_11_m2_41_35⟩

private theorem cleared_g00_m12 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 12 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h12
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_12_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g00_m1_12_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g00_m1_12_m2_15_9⟩
    else
      if m2 ≤ 44 then
        exact ⟨24, 21, by omega, by omega, g00_m1_12_m2_24_21⟩
      else
        exact ⟨45, 30, by omega, by omega, g00_m1_12_m2_45_30⟩

private theorem cleared_g00_m13 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 13 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h13
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_13_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g00_m1_13_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g00_m1_13_m2_16_11⟩
    else
      exact ⟨27, 47, by omega, by omega, g00_m1_13_m2_27_47⟩

private theorem cleared_g00_m14 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 14 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h14
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_14_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g00_m1_14_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g00_m1_14_m2_16_11⟩
    else
      exact ⟨27, 46, by omega, by omega, g00_m1_14_m2_27_46⟩

private theorem cleared_g00_m15 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 15 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h15
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_15_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g00_m1_15_m2_8_8⟩
  else
    if m2 ≤ 27 then
      exact ⟨16, 12, by omega, by omega, g00_m1_15_m2_16_12⟩
    else
      exact ⟨28, 44, by omega, by omega, g00_m1_15_m2_28_44⟩

private theorem cleared_g00_m16 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 16 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h16
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_16_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g00_m1_16_m2_8_8⟩
  else
    if m2 ≤ 27 then
      exact ⟨16, 12, by omega, by omega, g00_m1_16_m2_16_12⟩
    else
      exact ⟨28, 43, by omega, by omega, g00_m1_16_m2_28_43⟩

private theorem cleared_g00_m17 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 17 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h17
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_17_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g00_m1_17_m2_8_8⟩
  else
    if m2 ≤ 29 then
      exact ⟨16, 14, by omega, by omega, g00_m1_17_m2_16_14⟩
    else
      exact ⟨30, 40, by omega, by omega, g00_m1_17_m2_30_40⟩

private theorem cleared_g00_m18 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 18 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h18
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_18_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g00_m1_18_m2_8_9⟩
  else
    if m2 ≤ 33 then
      exact ⟨17, 17, by omega, by omega, g00_m1_18_m2_17_17⟩
    else
      exact ⟨34, 35, by omega, by omega, g00_m1_18_m2_34_35⟩

private theorem cleared_g00_m19 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 19 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h19
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g00_m1_19_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g00_m1_19_m2_8_9⟩
  else
    if m2 ≤ 37 then
      exact ⟨17, 21, by omega, by omega, g00_m1_19_m2_17_21⟩
    else
      exact ⟨38, 30, by omega, by omega, g00_m1_19_m2_38_30⟩

private theorem cleared_g00_m20 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 20 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h20
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g00_m1_20_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g00_m1_20_m2_9_11⟩
    else
      exact ⟨20, 47, by omega, by omega, g00_m1_20_m2_20_47⟩

private theorem cleared_g00_m21 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 21 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h21
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g00_m1_21_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g00_m1_21_m2_9_11⟩
    else
      exact ⟨20, 46, by omega, by omega, g00_m1_21_m2_20_46⟩

private theorem cleared_g00_m22 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 22 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h22
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g00_m1_22_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g00_m1_22_m2_9_12⟩
    else
      exact ⟨21, 44, by omega, by omega, g00_m1_22_m2_21_44⟩

private theorem cleared_g00_m23 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 23 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h23
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g00_m1_23_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g00_m1_23_m2_9_12⟩
    else
      exact ⟨21, 43, by omega, by omega, g00_m1_23_m2_21_43⟩

private theorem cleared_g00_m24 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 24 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h24
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g00_m1_24_m2_1_8⟩
  else
    if m2 ≤ 22 then
      exact ⟨9, 14, by omega, by omega, g00_m1_24_m2_9_14⟩
    else
      exact ⟨23, 40, by omega, by omega, g00_m1_24_m2_23_40⟩

private theorem cleared_g00_m25 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 25 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h25
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g00_m1_25_m2_1_9⟩
  else
    if m2 ≤ 26 then
      exact ⟨10, 17, by omega, by omega, g00_m1_25_m2_10_17⟩
    else
      exact ⟨27, 35, by omega, by omega, g00_m1_25_m2_27_35⟩

private theorem cleared_g00_m26 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 26 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h26
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g00_m1_26_m2_1_9⟩
  else
    if m2 ≤ 30 then
      exact ⟨10, 21, by omega, by omega, g00_m1_26_m2_10_21⟩
    else
      exact ⟨31, 30, by omega, by omega, g00_m1_26_m2_31_30⟩

private theorem cleared_g00_m27 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 27 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h27
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g00_m1_27_m2_1_10⟩
  else
    if m2 ≤ 41 then
      exact ⟨11, 31, by omega, by omega, g00_m1_27_m2_11_31⟩
    else
      exact ⟨42, 18, by omega, by omega, g00_m1_27_m2_42_18⟩

private theorem cleared_g00_m28 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 28 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h28
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g00_m1_28_m2_1_11⟩
  else
    exact ⟨12, 47, by omega, by omega, g00_m1_28_m2_12_47⟩

private theorem cleared_g00_m29 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 29 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h29
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g00_m1_29_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g00_m1_29_m2_12_46⟩

private theorem cleared_g00_m30 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 30 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h30
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g00_m1_30_m2_1_12⟩
  else
    exact ⟨13, 44, by omega, by omega, g00_m1_30_m2_13_44⟩

private theorem cleared_g00_m31 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 31 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h31
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g00_m1_31_m2_1_12⟩
  else
    exact ⟨13, 43, by omega, by omega, g00_m1_31_m2_13_43⟩

private theorem cleared_g00_m32 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 32 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h32
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g00_m1_32_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g00_m1_32_m2_15_40⟩

private theorem cleared_g00_m33 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 33 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h33
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    exact ⟨1, 16, by omega, by omega, g00_m1_33_m2_1_16⟩
  else
    exact ⟨17, 37, by omega, by omega, g00_m1_33_m2_17_37⟩

private theorem cleared_g00_m34 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 34 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h34
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g00_m1_34_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g00_m1_34_m2_18_35⟩

private theorem cleared_g00_m35 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 35 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h35
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    exact ⟨1, 21, by omega, by omega, g00_m1_35_m2_1_21⟩
  else
    exact ⟨22, 30, by omega, by omega, g00_m1_35_m2_22_30⟩

private theorem cleared_g00_m36 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 36 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h36
  intro m2 hm2a hm2b
  if m2 ≤ 25 then
    exact ⟨1, 25, by omega, by omega, g00_m1_36_m2_1_25⟩
  else
    exact ⟨26, 25, by omega, by omega, g00_m1_36_m2_26_25⟩

private theorem cleared_g00_m37 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 0 37 := by
  apply fiveM1Cleared_of_m2_slices hdr_g00 g00_h37
  intro m2 hm2a hm2b
  if m2 ≤ 31 then
    exact ⟨1, 31, by omega, by omega, g00_m1_37_m2_1_31⟩
  else
    exact ⟨32, 18, by omega, by omega, g00_m1_37_m2_32_18⟩

theorem cleared_g00 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 0 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 26 then
    if m1 ≤ 13 then
      if m1 ≤ 6 then
        if m1 ≤ 3 then
          if m1 ≤ 1 then
            have hEq : m1 = 1 := by omega
            exact hEq.symm ▸ cleared_g00_m1
          else
            if m1 ≤ 2 then
              have hEq : m1 = 2 := by omega
              exact hEq.symm ▸ cleared_g00_m2
            else
              have hEq : m1 = 3 := by omega
              exact hEq.symm ▸ cleared_g00_m3
        else
          if m1 ≤ 4 then
            have hEq : m1 = 4 := by omega
            exact hEq.symm ▸ cleared_g00_m4
          else
            if m1 ≤ 5 then
              have hEq : m1 = 5 := by omega
              exact hEq.symm ▸ cleared_g00_m5
            else
              have hEq : m1 = 6 := by omega
              exact hEq.symm ▸ cleared_g00_m6
      else
        if m1 ≤ 9 then
          if m1 ≤ 7 then
            have hEq : m1 = 7 := by omega
            exact hEq.symm ▸ cleared_g00_m7
          else
            if m1 ≤ 8 then
              have hEq : m1 = 8 := by omega
              exact hEq.symm ▸ cleared_g00_m8
            else
              have hEq : m1 = 9 := by omega
              exact hEq.symm ▸ cleared_g00_m9
        else
          if m1 ≤ 11 then
            if m1 ≤ 10 then
              have hEq : m1 = 10 := by omega
              exact hEq.symm ▸ cleared_g00_m10
            else
              have hEq : m1 = 11 := by omega
              exact hEq.symm ▸ cleared_g00_m11
          else
            if m1 ≤ 12 then
              have hEq : m1 = 12 := by omega
              exact hEq.symm ▸ cleared_g00_m12
            else
              have hEq : m1 = 13 := by omega
              exact hEq.symm ▸ cleared_g00_m13
    else
      if m1 ≤ 19 then
        if m1 ≤ 16 then
          if m1 ≤ 14 then
            have hEq : m1 = 14 := by omega
            exact hEq.symm ▸ cleared_g00_m14
          else
            if m1 ≤ 15 then
              have hEq : m1 = 15 := by omega
              exact hEq.symm ▸ cleared_g00_m15
            else
              have hEq : m1 = 16 := by omega
              exact hEq.symm ▸ cleared_g00_m16
        else
          if m1 ≤ 17 then
            have hEq : m1 = 17 := by omega
            exact hEq.symm ▸ cleared_g00_m17
          else
            if m1 ≤ 18 then
              have hEq : m1 = 18 := by omega
              exact hEq.symm ▸ cleared_g00_m18
            else
              have hEq : m1 = 19 := by omega
              exact hEq.symm ▸ cleared_g00_m19
      else
        if m1 ≤ 22 then
          if m1 ≤ 20 then
            have hEq : m1 = 20 := by omega
            exact hEq.symm ▸ cleared_g00_m20
          else
            if m1 ≤ 21 then
              have hEq : m1 = 21 := by omega
              exact hEq.symm ▸ cleared_g00_m21
            else
              have hEq : m1 = 22 := by omega
              exact hEq.symm ▸ cleared_g00_m22
        else
          if m1 ≤ 24 then
            if m1 ≤ 23 then
              have hEq : m1 = 23 := by omega
              exact hEq.symm ▸ cleared_g00_m23
            else
              have hEq : m1 = 24 := by omega
              exact hEq.symm ▸ cleared_g00_m24
          else
            if m1 ≤ 25 then
              have hEq : m1 = 25 := by omega
              exact hEq.symm ▸ cleared_g00_m25
            else
              have hEq : m1 = 26 := by omega
              exact hEq.symm ▸ cleared_g00_m26
  else
    if m1 ≤ 39 then
      if m1 ≤ 32 then
        if m1 ≤ 29 then
          if m1 ≤ 27 then
            have hEq : m1 = 27 := by omega
            exact hEq.symm ▸ cleared_g00_m27
          else
            if m1 ≤ 28 then
              have hEq : m1 = 28 := by omega
              exact hEq.symm ▸ cleared_g00_m28
            else
              have hEq : m1 = 29 := by omega
              exact hEq.symm ▸ cleared_g00_m29
        else
          if m1 ≤ 30 then
            have hEq : m1 = 30 := by omega
            exact hEq.symm ▸ cleared_g00_m30
          else
            if m1 ≤ 31 then
              have hEq : m1 = 31 := by omega
              exact hEq.symm ▸ cleared_g00_m31
            else
              have hEq : m1 = 32 := by omega
              exact hEq.symm ▸ cleared_g00_m32
      else
        if m1 ≤ 35 then
          if m1 ≤ 33 then
            have hEq : m1 = 33 := by omega
            exact hEq.symm ▸ cleared_g00_m33
          else
            if m1 ≤ 34 then
              have hEq : m1 = 34 := by omega
              exact hEq.symm ▸ cleared_g00_m34
            else
              have hEq : m1 = 35 := by omega
              exact hEq.symm ▸ cleared_g00_m35
        else
          if m1 ≤ 37 then
            if m1 ≤ 36 then
              have hEq : m1 = 36 := by omega
              exact hEq.symm ▸ cleared_g00_m36
            else
              have hEq : m1 = 37 := by omega
              exact hEq.symm ▸ cleared_g00_m37
          else
            if m1 ≤ 38 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_38_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_39_1
    else
      if m1 ≤ 45 then
        if m1 ≤ 42 then
          if m1 ≤ 40 then
            exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_40_1
          else
            if m1 ≤ 41 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_41_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_42_1
        else
          if m1 ≤ 43 then
            exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_43_1
          else
            if m1 ≤ 44 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_44_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_45_1
      else
        if m1 ≤ 50 then
          if m1 ≤ 46 then
            exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_46_1
          else
            if m1 ≤ 48 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_47_2
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_49_2
        else
          if m1 ≤ 57 then
            if m1 ≤ 53 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_51_3
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_54_4
          else
            if m1 ≤ 65 then
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_58_8
            else
              exact fiveM1Cleared_of_m1_slice hdr_g00 (by omega) (by omega) g00_m1_66_18

private theorem hdr_g01 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 1 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 1 (by decide)

private theorem cleared_g01_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h1
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g01_m1_1_m2_1_6⟩
    else
      if m2 ≤ 13 then
        exact ⟨7, 7, by omega, by omega, g01_m1_1_m2_7_7⟩
      else
        exact ⟨14, 7, by omega, by omega, g01_m1_1_m2_14_7⟩
  else
    if m2 ≤ 29 then
      exact ⟨21, 9, by omega, by omega, g01_m1_1_m2_21_9⟩
    else
      if m2 ≤ 50 then
        exact ⟨30, 21, by omega, by omega, g01_m1_1_m2_30_21⟩
      else
        exact ⟨51, 30, by omega, by omega, g01_m1_1_m2_51_30⟩

private theorem cleared_g01_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h2
  intro m2 hm2a hm2b
  if m2 ≤ 13 then
    if m2 ≤ 6 then
      exact ⟨1, 6, by omega, by omega, g01_m1_2_m2_1_6⟩
    else
      exact ⟨7, 7, by omega, by omega, g01_m1_2_m2_7_7⟩
  else
    if m2 ≤ 21 then
      exact ⟨14, 8, by omega, by omega, g01_m1_2_m2_14_8⟩
    else
      if m2 ≤ 32 then
        exact ⟨22, 11, by omega, by omega, g01_m1_2_m2_22_11⟩
      else
        exact ⟨33, 47, by omega, by omega, g01_m1_2_m2_33_47⟩

private theorem cleared_g01_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h3
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_3_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g01_m1_3_m2_8_7⟩
  else
    if m2 ≤ 22 then
      exact ⟨15, 8, by omega, by omega, g01_m1_3_m2_15_8⟩
    else
      if m2 ≤ 34 then
        exact ⟨23, 12, by omega, by omega, g01_m1_3_m2_23_12⟩
      else
        exact ⟨35, 44, by omega, by omega, g01_m1_3_m2_35_44⟩

private theorem cleared_g01_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h4
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_4_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g01_m1_4_m2_8_7⟩
  else
    if m2 ≤ 22 then
      exact ⟨15, 8, by omega, by omega, g01_m1_4_m2_15_8⟩
    else
      if m2 ≤ 35 then
        exact ⟨23, 13, by omega, by omega, g01_m1_4_m2_23_13⟩
      else
        exact ⟨36, 42, by omega, by omega, g01_m1_4_m2_36_42⟩

private theorem cleared_g01_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h5
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_5_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g01_m1_5_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g01_m1_5_m2_15_9⟩
    else
      if m2 ≤ 39 then
        exact ⟨24, 16, by omega, by omega, g01_m1_5_m2_24_16⟩
      else
        exact ⟨40, 37, by omega, by omega, g01_m1_5_m2_40_37⟩

private theorem cleared_g01_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h6
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_6_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g01_m1_6_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g01_m1_6_m2_15_9⟩
    else
      if m2 ≤ 40 then
        exact ⟨24, 17, by omega, by omega, g01_m1_6_m2_24_17⟩
      else
        exact ⟨41, 35, by omega, by omega, g01_m1_6_m2_41_35⟩

private theorem cleared_g01_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h7
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_7_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g01_m1_7_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g01_m1_7_m2_15_9⟩
    else
      if m2 ≤ 44 then
        exact ⟨24, 21, by omega, by omega, g01_m1_7_m2_24_21⟩
      else
        exact ⟨45, 30, by omega, by omega, g01_m1_7_m2_45_30⟩

private theorem cleared_g01_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h8
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_8_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g01_m1_8_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g01_m1_8_m2_16_11⟩
    else
      exact ⟨27, 47, by omega, by omega, g01_m1_8_m2_27_47⟩

private theorem cleared_g01_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h9
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_9_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g01_m1_9_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g01_m1_9_m2_16_11⟩
    else
      exact ⟨27, 46, by omega, by omega, g01_m1_9_m2_27_46⟩

private theorem cleared_g01_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h10
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_10_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g01_m1_10_m2_8_8⟩
  else
    if m2 ≤ 27 then
      exact ⟨16, 12, by omega, by omega, g01_m1_10_m2_16_12⟩
    else
      exact ⟨28, 44, by omega, by omega, g01_m1_10_m2_28_44⟩

private theorem cleared_g01_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h11
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_11_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g01_m1_11_m2_8_8⟩
  else
    if m2 ≤ 28 then
      exact ⟨16, 13, by omega, by omega, g01_m1_11_m2_16_13⟩
    else
      exact ⟨29, 42, by omega, by omega, g01_m1_11_m2_29_42⟩

private theorem cleared_g01_m12 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 12 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h12
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_12_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g01_m1_12_m2_8_9⟩
  else
    if m2 ≤ 32 then
      exact ⟨17, 16, by omega, by omega, g01_m1_12_m2_17_16⟩
    else
      exact ⟨33, 37, by omega, by omega, g01_m1_12_m2_33_37⟩

private theorem cleared_g01_m13 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 13 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h13
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_13_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g01_m1_13_m2_8_9⟩
  else
    if m2 ≤ 33 then
      exact ⟨17, 17, by omega, by omega, g01_m1_13_m2_17_17⟩
    else
      exact ⟨34, 35, by omega, by omega, g01_m1_13_m2_34_35⟩

private theorem cleared_g01_m14 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 14 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h14
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g01_m1_14_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g01_m1_14_m2_8_9⟩
  else
    if m2 ≤ 37 then
      exact ⟨17, 21, by omega, by omega, g01_m1_14_m2_17_21⟩
    else
      exact ⟨38, 30, by omega, by omega, g01_m1_14_m2_38_30⟩

private theorem cleared_g01_m15 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 15 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h15
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g01_m1_15_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g01_m1_15_m2_9_11⟩
    else
      exact ⟨20, 47, by omega, by omega, g01_m1_15_m2_20_47⟩

private theorem cleared_g01_m16 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 16 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h16
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g01_m1_16_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g01_m1_16_m2_9_11⟩
    else
      exact ⟨20, 46, by omega, by omega, g01_m1_16_m2_20_46⟩

private theorem cleared_g01_m17 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 17 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h17
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g01_m1_17_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g01_m1_17_m2_9_12⟩
    else
      exact ⟨21, 44, by omega, by omega, g01_m1_17_m2_21_44⟩

private theorem cleared_g01_m18 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 18 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h18
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g01_m1_18_m2_1_8⟩
  else
    if m2 ≤ 21 then
      exact ⟨9, 13, by omega, by omega, g01_m1_18_m2_9_13⟩
    else
      exact ⟨22, 42, by omega, by omega, g01_m1_18_m2_22_42⟩

private theorem cleared_g01_m19 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 19 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h19
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g01_m1_19_m2_1_9⟩
  else
    if m2 ≤ 25 then
      exact ⟨10, 16, by omega, by omega, g01_m1_19_m2_10_16⟩
    else
      exact ⟨26, 37, by omega, by omega, g01_m1_19_m2_26_37⟩

private theorem cleared_g01_m20 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 20 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h20
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g01_m1_20_m2_1_9⟩
  else
    if m2 ≤ 26 then
      exact ⟨10, 17, by omega, by omega, g01_m1_20_m2_10_17⟩
    else
      exact ⟨27, 35, by omega, by omega, g01_m1_20_m2_27_35⟩

private theorem cleared_g01_m21 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 21 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h21
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g01_m1_21_m2_1_9⟩
  else
    if m2 ≤ 30 then
      exact ⟨10, 21, by omega, by omega, g01_m1_21_m2_10_21⟩
    else
      exact ⟨31, 30, by omega, by omega, g01_m1_21_m2_31_30⟩

private theorem cleared_g01_m22 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 22 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h22
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g01_m1_22_m2_1_10⟩
  else
    if m2 ≤ 40 then
      exact ⟨11, 30, by omega, by omega, g01_m1_22_m2_11_30⟩
    else
      exact ⟨41, 19, by omega, by omega, g01_m1_22_m2_41_19⟩

private theorem cleared_g01_m23 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 23 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h23
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g01_m1_23_m2_1_11⟩
  else
    exact ⟨12, 47, by omega, by omega, g01_m1_23_m2_12_47⟩

private theorem cleared_g01_m24 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 24 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h24
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g01_m1_24_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g01_m1_24_m2_12_46⟩

private theorem cleared_g01_m25 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 25 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h25
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g01_m1_25_m2_1_12⟩
  else
    exact ⟨13, 44, by omega, by omega, g01_m1_25_m2_13_44⟩

private theorem cleared_g01_m26 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 26 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h26
  intro m2 hm2a hm2b
  if m2 ≤ 13 then
    exact ⟨1, 13, by omega, by omega, g01_m1_26_m2_1_13⟩
  else
    exact ⟨14, 42, by omega, by omega, g01_m1_26_m2_14_42⟩

private theorem cleared_g01_m27 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 27 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h27
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g01_m1_27_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g01_m1_27_m2_15_40⟩

private theorem cleared_g01_m28 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 28 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h28
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    exact ⟨1, 16, by omega, by omega, g01_m1_28_m2_1_16⟩
  else
    exact ⟨17, 37, by omega, by omega, g01_m1_28_m2_17_37⟩

private theorem cleared_g01_m29 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 29 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h29
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g01_m1_29_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g01_m1_29_m2_18_35⟩

private theorem cleared_g01_m30 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 30 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h30
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    exact ⟨1, 21, by omega, by omega, g01_m1_30_m2_1_21⟩
  else
    exact ⟨22, 30, by omega, by omega, g01_m1_30_m2_22_30⟩

private theorem cleared_g01_m31 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 31 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h31
  intro m2 hm2a hm2b
  if m2 ≤ 25 then
    exact ⟨1, 25, by omega, by omega, g01_m1_31_m2_1_25⟩
  else
    exact ⟨26, 25, by omega, by omega, g01_m1_31_m2_26_25⟩

private theorem cleared_g01_m32 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 1 32 := by
  apply fiveM1Cleared_of_m2_slices hdr_g01 g01_h32
  intro m2 hm2a hm2b
  if m2 ≤ 30 then
    exact ⟨1, 30, by omega, by omega, g01_m1_32_m2_1_30⟩
  else
    exact ⟨31, 19, by omega, by omega, g01_m1_32_m2_31_19⟩

theorem cleared_g01 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 1 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 23 then
    if m1 ≤ 11 then
      if m1 ≤ 5 then
        if m1 ≤ 2 then
          if m1 ≤ 1 then
            have hEq : m1 = 1 := by omega
            exact hEq.symm ▸ cleared_g01_m1
          else
            have hEq : m1 = 2 := by omega
            exact hEq.symm ▸ cleared_g01_m2
        else
          if m1 ≤ 3 then
            have hEq : m1 = 3 := by omega
            exact hEq.symm ▸ cleared_g01_m3
          else
            if m1 ≤ 4 then
              have hEq : m1 = 4 := by omega
              exact hEq.symm ▸ cleared_g01_m4
            else
              have hEq : m1 = 5 := by omega
              exact hEq.symm ▸ cleared_g01_m5
      else
        if m1 ≤ 8 then
          if m1 ≤ 6 then
            have hEq : m1 = 6 := by omega
            exact hEq.symm ▸ cleared_g01_m6
          else
            if m1 ≤ 7 then
              have hEq : m1 = 7 := by omega
              exact hEq.symm ▸ cleared_g01_m7
            else
              have hEq : m1 = 8 := by omega
              exact hEq.symm ▸ cleared_g01_m8
        else
          if m1 ≤ 9 then
            have hEq : m1 = 9 := by omega
            exact hEq.symm ▸ cleared_g01_m9
          else
            if m1 ≤ 10 then
              have hEq : m1 = 10 := by omega
              exact hEq.symm ▸ cleared_g01_m10
            else
              have hEq : m1 = 11 := by omega
              exact hEq.symm ▸ cleared_g01_m11
    else
      if m1 ≤ 17 then
        if m1 ≤ 14 then
          if m1 ≤ 12 then
            have hEq : m1 = 12 := by omega
            exact hEq.symm ▸ cleared_g01_m12
          else
            if m1 ≤ 13 then
              have hEq : m1 = 13 := by omega
              exact hEq.symm ▸ cleared_g01_m13
            else
              have hEq : m1 = 14 := by omega
              exact hEq.symm ▸ cleared_g01_m14
        else
          if m1 ≤ 15 then
            have hEq : m1 = 15 := by omega
            exact hEq.symm ▸ cleared_g01_m15
          else
            if m1 ≤ 16 then
              have hEq : m1 = 16 := by omega
              exact hEq.symm ▸ cleared_g01_m16
            else
              have hEq : m1 = 17 := by omega
              exact hEq.symm ▸ cleared_g01_m17
      else
        if m1 ≤ 20 then
          if m1 ≤ 18 then
            have hEq : m1 = 18 := by omega
            exact hEq.symm ▸ cleared_g01_m18
          else
            if m1 ≤ 19 then
              have hEq : m1 = 19 := by omega
              exact hEq.symm ▸ cleared_g01_m19
            else
              have hEq : m1 = 20 := by omega
              exact hEq.symm ▸ cleared_g01_m20
        else
          if m1 ≤ 21 then
            have hEq : m1 = 21 := by omega
            exact hEq.symm ▸ cleared_g01_m21
          else
            if m1 ≤ 22 then
              have hEq : m1 = 22 := by omega
              exact hEq.symm ▸ cleared_g01_m22
            else
              have hEq : m1 = 23 := by omega
              exact hEq.symm ▸ cleared_g01_m23
  else
    if m1 ≤ 35 then
      if m1 ≤ 29 then
        if m1 ≤ 26 then
          if m1 ≤ 24 then
            have hEq : m1 = 24 := by omega
            exact hEq.symm ▸ cleared_g01_m24
          else
            if m1 ≤ 25 then
              have hEq : m1 = 25 := by omega
              exact hEq.symm ▸ cleared_g01_m25
            else
              have hEq : m1 = 26 := by omega
              exact hEq.symm ▸ cleared_g01_m26
        else
          if m1 ≤ 27 then
            have hEq : m1 = 27 := by omega
            exact hEq.symm ▸ cleared_g01_m27
          else
            if m1 ≤ 28 then
              have hEq : m1 = 28 := by omega
              exact hEq.symm ▸ cleared_g01_m28
            else
              have hEq : m1 = 29 := by omega
              exact hEq.symm ▸ cleared_g01_m29
      else
        if m1 ≤ 32 then
          if m1 ≤ 30 then
            have hEq : m1 = 30 := by omega
            exact hEq.symm ▸ cleared_g01_m30
          else
            if m1 ≤ 31 then
              have hEq : m1 = 31 := by omega
              exact hEq.symm ▸ cleared_g01_m31
            else
              have hEq : m1 = 32 := by omega
              exact hEq.symm ▸ cleared_g01_m32
        else
          if m1 ≤ 33 then
            exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_33_1
          else
            if m1 ≤ 34 then
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_34_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_35_1
    else
      if m1 ≤ 41 then
        if m1 ≤ 38 then
          if m1 ≤ 36 then
            exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_36_1
          else
            if m1 ≤ 37 then
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_37_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_38_1
        else
          if m1 ≤ 39 then
            exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_39_1
          else
            if m1 ≤ 40 then
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_40_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_41_1
      else
        if m1 ≤ 48 then
          if m1 ≤ 43 then
            exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_42_2
          else
            if m1 ≤ 45 then
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_44_2
            else
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_46_3
        else
          if m1 ≤ 52 then
            exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_49_4
          else
            if m1 ≤ 60 then
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_53_8
            else
              exact fiveM1Cleared_of_m1_slice hdr_g01 (by omega) (by omega) g01_m1_61_18

private theorem hdr_g02 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 2 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 2 (by decide)

private theorem cleared_g02_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h1
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_1_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g02_m1_1_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g02_m1_1_m2_15_9⟩
    else
      if m2 ≤ 40 then
        exact ⟨24, 17, by omega, by omega, g02_m1_1_m2_24_17⟩
      else
        exact ⟨41, 35, by omega, by omega, g02_m1_1_m2_41_35⟩

private theorem cleared_g02_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h2
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_2_m2_1_7⟩
    else
      exact ⟨8, 7, by omega, by omega, g02_m1_2_m2_8_7⟩
  else
    if m2 ≤ 23 then
      exact ⟨15, 9, by omega, by omega, g02_m1_2_m2_15_9⟩
    else
      if m2 ≤ 44 then
        exact ⟨24, 21, by omega, by omega, g02_m1_2_m2_24_21⟩
      else
        exact ⟨45, 30, by omega, by omega, g02_m1_2_m2_45_30⟩

private theorem cleared_g02_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h3
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_3_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g02_m1_3_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g02_m1_3_m2_16_11⟩
    else
      exact ⟨27, 47, by omega, by omega, g02_m1_3_m2_27_47⟩

private theorem cleared_g02_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h4
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_4_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g02_m1_4_m2_8_8⟩
  else
    if m2 ≤ 26 then
      exact ⟨16, 11, by omega, by omega, g02_m1_4_m2_16_11⟩
    else
      exact ⟨27, 46, by omega, by omega, g02_m1_4_m2_27_46⟩

private theorem cleared_g02_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h5
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_5_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g02_m1_5_m2_8_8⟩
  else
    if m2 ≤ 27 then
      exact ⟨16, 12, by omega, by omega, g02_m1_5_m2_16_12⟩
    else
      exact ⟨28, 44, by omega, by omega, g02_m1_5_m2_28_44⟩

private theorem cleared_g02_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h6
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_6_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g02_m1_6_m2_8_8⟩
  else
    if m2 ≤ 27 then
      exact ⟨16, 12, by omega, by omega, g02_m1_6_m2_16_12⟩
    else
      exact ⟨28, 43, by omega, by omega, g02_m1_6_m2_28_43⟩

private theorem cleared_g02_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h7
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_7_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g02_m1_7_m2_8_8⟩
  else
    if m2 ≤ 29 then
      exact ⟨16, 14, by omega, by omega, g02_m1_7_m2_16_14⟩
    else
      exact ⟨30, 40, by omega, by omega, g02_m1_7_m2_30_40⟩

private theorem cleared_g02_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h8
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_8_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g02_m1_8_m2_8_9⟩
  else
    if m2 ≤ 33 then
      exact ⟨17, 17, by omega, by omega, g02_m1_8_m2_17_17⟩
    else
      exact ⟨34, 35, by omega, by omega, g02_m1_8_m2_34_35⟩

private theorem cleared_g02_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h9
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g02_m1_9_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g02_m1_9_m2_8_9⟩
  else
    if m2 ≤ 37 then
      exact ⟨17, 21, by omega, by omega, g02_m1_9_m2_17_21⟩
    else
      exact ⟨38, 30, by omega, by omega, g02_m1_9_m2_38_30⟩

private theorem cleared_g02_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h10
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g02_m1_10_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g02_m1_10_m2_9_11⟩
    else
      exact ⟨20, 47, by omega, by omega, g02_m1_10_m2_20_47⟩

private theorem cleared_g02_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h11
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g02_m1_11_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g02_m1_11_m2_9_11⟩
    else
      exact ⟨20, 46, by omega, by omega, g02_m1_11_m2_20_46⟩

private theorem cleared_g02_m12 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 12 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h12
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g02_m1_12_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g02_m1_12_m2_9_12⟩
    else
      exact ⟨21, 44, by omega, by omega, g02_m1_12_m2_21_44⟩

private theorem cleared_g02_m13 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 13 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h13
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g02_m1_13_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g02_m1_13_m2_9_12⟩
    else
      exact ⟨21, 43, by omega, by omega, g02_m1_13_m2_21_43⟩

private theorem cleared_g02_m14 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 14 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h14
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g02_m1_14_m2_1_8⟩
  else
    if m2 ≤ 22 then
      exact ⟨9, 14, by omega, by omega, g02_m1_14_m2_9_14⟩
    else
      exact ⟨23, 40, by omega, by omega, g02_m1_14_m2_23_40⟩

private theorem cleared_g02_m15 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 15 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h15
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g02_m1_15_m2_1_9⟩
  else
    if m2 ≤ 26 then
      exact ⟨10, 17, by omega, by omega, g02_m1_15_m2_10_17⟩
    else
      exact ⟨27, 35, by omega, by omega, g02_m1_15_m2_27_35⟩

private theorem cleared_g02_m16 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 16 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h16
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g02_m1_16_m2_1_9⟩
  else
    if m2 ≤ 30 then
      exact ⟨10, 21, by omega, by omega, g02_m1_16_m2_10_21⟩
    else
      exact ⟨31, 30, by omega, by omega, g02_m1_16_m2_31_30⟩

private theorem cleared_g02_m17 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 17 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h17
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g02_m1_17_m2_1_10⟩
  else
    if m2 ≤ 41 then
      exact ⟨11, 31, by omega, by omega, g02_m1_17_m2_11_31⟩
    else
      exact ⟨42, 18, by omega, by omega, g02_m1_17_m2_42_18⟩

private theorem cleared_g02_m18 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 18 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h18
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g02_m1_18_m2_1_11⟩
  else
    exact ⟨12, 47, by omega, by omega, g02_m1_18_m2_12_47⟩

private theorem cleared_g02_m19 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 19 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h19
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g02_m1_19_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g02_m1_19_m2_12_46⟩

private theorem cleared_g02_m20 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 20 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h20
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g02_m1_20_m2_1_12⟩
  else
    exact ⟨13, 44, by omega, by omega, g02_m1_20_m2_13_44⟩

private theorem cleared_g02_m21 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 21 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h21
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g02_m1_21_m2_1_12⟩
  else
    exact ⟨13, 43, by omega, by omega, g02_m1_21_m2_13_43⟩

private theorem cleared_g02_m22 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 22 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h22
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g02_m1_22_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g02_m1_22_m2_15_40⟩

private theorem cleared_g02_m23 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 23 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h23
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    exact ⟨1, 15, by omega, by omega, g02_m1_23_m2_1_15⟩
  else
    exact ⟨16, 38, by omega, by omega, g02_m1_23_m2_16_38⟩

private theorem cleared_g02_m24 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 24 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h24
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g02_m1_24_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g02_m1_24_m2_18_35⟩

private theorem cleared_g02_m25 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 25 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h25
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    exact ⟨1, 21, by omega, by omega, g02_m1_25_m2_1_21⟩
  else
    exact ⟨22, 30, by omega, by omega, g02_m1_25_m2_22_30⟩

private theorem cleared_g02_m26 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 26 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h26
  intro m2 hm2a hm2b
  if m2 ≤ 25 then
    exact ⟨1, 25, by omega, by omega, g02_m1_26_m2_1_25⟩
  else
    exact ⟨26, 25, by omega, by omega, g02_m1_26_m2_26_25⟩

private theorem cleared_g02_m27 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 2 27 := by
  apply fiveM1Cleared_of_m2_slices hdr_g02 g02_h27
  intro m2 hm2a hm2b
  if m2 ≤ 31 then
    exact ⟨1, 31, by omega, by omega, g02_m1_27_m2_1_31⟩
  else
    exact ⟨32, 18, by omega, by omega, g02_m1_27_m2_32_18⟩

theorem cleared_g02 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 2 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 21 then
    if m1 ≤ 10 then
      if m1 ≤ 5 then
        if m1 ≤ 2 then
          if m1 ≤ 1 then
            have hEq : m1 = 1 := by omega
            exact hEq.symm ▸ cleared_g02_m1
          else
            have hEq : m1 = 2 := by omega
            exact hEq.symm ▸ cleared_g02_m2
        else
          if m1 ≤ 3 then
            have hEq : m1 = 3 := by omega
            exact hEq.symm ▸ cleared_g02_m3
          else
            if m1 ≤ 4 then
              have hEq : m1 = 4 := by omega
              exact hEq.symm ▸ cleared_g02_m4
            else
              have hEq : m1 = 5 := by omega
              exact hEq.symm ▸ cleared_g02_m5
      else
        if m1 ≤ 7 then
          if m1 ≤ 6 then
            have hEq : m1 = 6 := by omega
            exact hEq.symm ▸ cleared_g02_m6
          else
            have hEq : m1 = 7 := by omega
            exact hEq.symm ▸ cleared_g02_m7
        else
          if m1 ≤ 8 then
            have hEq : m1 = 8 := by omega
            exact hEq.symm ▸ cleared_g02_m8
          else
            if m1 ≤ 9 then
              have hEq : m1 = 9 := by omega
              exact hEq.symm ▸ cleared_g02_m9
            else
              have hEq : m1 = 10 := by omega
              exact hEq.symm ▸ cleared_g02_m10
    else
      if m1 ≤ 15 then
        if m1 ≤ 12 then
          if m1 ≤ 11 then
            have hEq : m1 = 11 := by omega
            exact hEq.symm ▸ cleared_g02_m11
          else
            have hEq : m1 = 12 := by omega
            exact hEq.symm ▸ cleared_g02_m12
        else
          if m1 ≤ 13 then
            have hEq : m1 = 13 := by omega
            exact hEq.symm ▸ cleared_g02_m13
          else
            if m1 ≤ 14 then
              have hEq : m1 = 14 := by omega
              exact hEq.symm ▸ cleared_g02_m14
            else
              have hEq : m1 = 15 := by omega
              exact hEq.symm ▸ cleared_g02_m15
      else
        if m1 ≤ 18 then
          if m1 ≤ 16 then
            have hEq : m1 = 16 := by omega
            exact hEq.symm ▸ cleared_g02_m16
          else
            if m1 ≤ 17 then
              have hEq : m1 = 17 := by omega
              exact hEq.symm ▸ cleared_g02_m17
            else
              have hEq : m1 = 18 := by omega
              exact hEq.symm ▸ cleared_g02_m18
        else
          if m1 ≤ 19 then
            have hEq : m1 = 19 := by omega
            exact hEq.symm ▸ cleared_g02_m19
          else
            if m1 ≤ 20 then
              have hEq : m1 = 20 := by omega
              exact hEq.symm ▸ cleared_g02_m20
            else
              have hEq : m1 = 21 := by omega
              exact hEq.symm ▸ cleared_g02_m21
  else
    if m1 ≤ 31 then
      if m1 ≤ 26 then
        if m1 ≤ 23 then
          if m1 ≤ 22 then
            have hEq : m1 = 22 := by omega
            exact hEq.symm ▸ cleared_g02_m22
          else
            have hEq : m1 = 23 := by omega
            exact hEq.symm ▸ cleared_g02_m23
        else
          if m1 ≤ 24 then
            have hEq : m1 = 24 := by omega
            exact hEq.symm ▸ cleared_g02_m24
          else
            if m1 ≤ 25 then
              have hEq : m1 = 25 := by omega
              exact hEq.symm ▸ cleared_g02_m25
            else
              have hEq : m1 = 26 := by omega
              exact hEq.symm ▸ cleared_g02_m26
      else
        if m1 ≤ 28 then
          if m1 ≤ 27 then
            have hEq : m1 = 27 := by omega
            exact hEq.symm ▸ cleared_g02_m27
          else
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_28_1
        else
          if m1 ≤ 29 then
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_29_1
          else
            if m1 ≤ 30 then
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_30_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_31_1
    else
      if m1 ≤ 36 then
        if m1 ≤ 33 then
          if m1 ≤ 32 then
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_32_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_33_1
        else
          if m1 ≤ 34 then
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_34_1
          else
            if m1 ≤ 35 then
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_35_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_36_1
      else
        if m1 ≤ 43 then
          if m1 ≤ 38 then
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_37_2
          else
            if m1 ≤ 40 then
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_39_2
            else
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_41_3
        else
          if m1 ≤ 47 then
            exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_44_4
          else
            if m1 ≤ 55 then
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_48_8
            else
              exact fiveM1Cleared_of_m1_slice hdr_g02 (by omega) (by omega) g02_m1_56_18

private theorem hdr_g03 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 3 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 3 (by decide)

private theorem cleared_g03_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h1
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g03_m1_1_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g03_m1_1_m2_8_8⟩
  else
    if m2 ≤ 28 then
      exact ⟨16, 13, by omega, by omega, g03_m1_1_m2_16_13⟩
    else
      exact ⟨29, 42, by omega, by omega, g03_m1_1_m2_29_42⟩

private theorem cleared_g03_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h2
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g03_m1_2_m2_1_7⟩
    else
      exact ⟨8, 8, by omega, by omega, g03_m1_2_m2_8_8⟩
  else
    if m2 ≤ 29 then
      exact ⟨16, 14, by omega, by omega, g03_m1_2_m2_16_14⟩
    else
      exact ⟨30, 40, by omega, by omega, g03_m1_2_m2_30_40⟩

private theorem cleared_g03_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h3
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g03_m1_3_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g03_m1_3_m2_8_9⟩
  else
    if m2 ≤ 35 then
      exact ⟨17, 19, by omega, by omega, g03_m1_3_m2_17_19⟩
    else
      exact ⟨36, 33, by omega, by omega, g03_m1_3_m2_36_33⟩

private theorem cleared_g03_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h4
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g03_m1_4_m2_1_7⟩
    else
      exact ⟨8, 9, by omega, by omega, g03_m1_4_m2_8_9⟩
  else
    if m2 ≤ 38 then
      exact ⟨17, 22, by omega, by omega, g03_m1_4_m2_17_22⟩
    else
      exact ⟨39, 29, by omega, by omega, g03_m1_4_m2_39_29⟩

private theorem cleared_g03_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h5
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    if m2 ≤ 7 then
      exact ⟨1, 7, by omega, by omega, g03_m1_5_m2_1_7⟩
    else
      exact ⟨8, 10, by omega, by omega, g03_m1_5_m2_8_10⟩
  else
    if m2 ≤ 52 then
      exact ⟨18, 35, by omega, by omega, g03_m1_5_m2_18_35⟩
    else
      exact ⟨53, 14, by omega, by omega, g03_m1_5_m2_53_14⟩

private theorem cleared_g03_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h6
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g03_m1_6_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g03_m1_6_m2_9_11⟩
    else
      exact ⟨20, 46, by omega, by omega, g03_m1_6_m2_20_46⟩

private theorem cleared_g03_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h7
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g03_m1_7_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g03_m1_7_m2_9_12⟩
    else
      exact ⟨21, 44, by omega, by omega, g03_m1_7_m2_21_44⟩

private theorem cleared_g03_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h8
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g03_m1_8_m2_1_8⟩
  else
    if m2 ≤ 21 then
      exact ⟨9, 13, by omega, by omega, g03_m1_8_m2_9_13⟩
    else
      exact ⟨22, 42, by omega, by omega, g03_m1_8_m2_22_42⟩

private theorem cleared_g03_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h9
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g03_m1_9_m2_1_8⟩
  else
    if m2 ≤ 22 then
      exact ⟨9, 14, by omega, by omega, g03_m1_9_m2_9_14⟩
    else
      exact ⟨23, 40, by omega, by omega, g03_m1_9_m2_23_40⟩

private theorem cleared_g03_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h10
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g03_m1_10_m2_1_9⟩
  else
    if m2 ≤ 28 then
      exact ⟨10, 19, by omega, by omega, g03_m1_10_m2_10_19⟩
    else
      exact ⟨29, 33, by omega, by omega, g03_m1_10_m2_29_33⟩

private theorem cleared_g03_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h11
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g03_m1_11_m2_1_9⟩
  else
    if m2 ≤ 31 then
      exact ⟨10, 22, by omega, by omega, g03_m1_11_m2_10_22⟩
    else
      exact ⟨32, 29, by omega, by omega, g03_m1_11_m2_32_29⟩

private theorem cleared_g03_m12 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 12 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h12
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g03_m1_12_m2_1_10⟩
  else
    if m2 ≤ 45 then
      exact ⟨11, 35, by omega, by omega, g03_m1_12_m2_11_35⟩
    else
      exact ⟨46, 14, by omega, by omega, g03_m1_12_m2_46_14⟩

private theorem cleared_g03_m13 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 13 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h13
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g03_m1_13_m2_1_11⟩
  else
    exact ⟨12, 47, by omega, by omega, g03_m1_13_m2_12_47⟩

private theorem cleared_g03_m14 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 14 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h14
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g03_m1_14_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g03_m1_14_m2_12_46⟩

private theorem cleared_g03_m15 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 15 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h15
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g03_m1_15_m2_1_12⟩
  else
    exact ⟨13, 44, by omega, by omega, g03_m1_15_m2_13_44⟩

private theorem cleared_g03_m16 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 16 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h16
  intro m2 hm2a hm2b
  if m2 ≤ 13 then
    exact ⟨1, 13, by omega, by omega, g03_m1_16_m2_1_13⟩
  else
    exact ⟨14, 42, by omega, by omega, g03_m1_16_m2_14_42⟩

private theorem cleared_g03_m17 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 17 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h17
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g03_m1_17_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g03_m1_17_m2_15_40⟩

private theorem cleared_g03_m18 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 18 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h18
  intro m2 hm2a hm2b
  if m2 ≤ 16 then
    exact ⟨1, 16, by omega, by omega, g03_m1_18_m2_1_16⟩
  else
    exact ⟨17, 37, by omega, by omega, g03_m1_18_m2_17_37⟩

private theorem cleared_g03_m19 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 19 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h19
  intro m2 hm2a hm2b
  if m2 ≤ 19 then
    exact ⟨1, 19, by omega, by omega, g03_m1_19_m2_1_19⟩
  else
    exact ⟨20, 33, by omega, by omega, g03_m1_19_m2_20_33⟩

private theorem cleared_g03_m20 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 20 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h20
  intro m2 hm2a hm2b
  if m2 ≤ 22 then
    exact ⟨1, 22, by omega, by omega, g03_m1_20_m2_1_22⟩
  else
    exact ⟨23, 29, by omega, by omega, g03_m1_20_m2_23_29⟩

private theorem cleared_g03_m21 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 21 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h21
  intro m2 hm2a hm2b
  if m2 ≤ 27 then
    exact ⟨1, 27, by omega, by omega, g03_m1_21_m2_1_27⟩
  else
    exact ⟨28, 23, by omega, by omega, g03_m1_21_m2_28_23⟩

private theorem cleared_g03_m22 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 3 22 := by
  apply fiveM1Cleared_of_m2_slices hdr_g03 g03_h22
  intro m2 hm2a hm2b
  if m2 ≤ 35 then
    exact ⟨1, 35, by omega, by omega, g03_m1_22_m2_1_35⟩
  else
    exact ⟨36, 14, by omega, by omega, g03_m1_22_m2_36_14⟩

theorem cleared_g03 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 3 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 18 then
    if m1 ≤ 9 then
      if m1 ≤ 4 then
        if m1 ≤ 2 then
          if m1 ≤ 1 then
            have hEq : m1 = 1 := by omega
            exact hEq.symm ▸ cleared_g03_m1
          else
            have hEq : m1 = 2 := by omega
            exact hEq.symm ▸ cleared_g03_m2
        else
          if m1 ≤ 3 then
            have hEq : m1 = 3 := by omega
            exact hEq.symm ▸ cleared_g03_m3
          else
            have hEq : m1 = 4 := by omega
            exact hEq.symm ▸ cleared_g03_m4
      else
        if m1 ≤ 6 then
          if m1 ≤ 5 then
            have hEq : m1 = 5 := by omega
            exact hEq.symm ▸ cleared_g03_m5
          else
            have hEq : m1 = 6 := by omega
            exact hEq.symm ▸ cleared_g03_m6
        else
          if m1 ≤ 7 then
            have hEq : m1 = 7 := by omega
            exact hEq.symm ▸ cleared_g03_m7
          else
            if m1 ≤ 8 then
              have hEq : m1 = 8 := by omega
              exact hEq.symm ▸ cleared_g03_m8
            else
              have hEq : m1 = 9 := by omega
              exact hEq.symm ▸ cleared_g03_m9
    else
      if m1 ≤ 13 then
        if m1 ≤ 11 then
          if m1 ≤ 10 then
            have hEq : m1 = 10 := by omega
            exact hEq.symm ▸ cleared_g03_m10
          else
            have hEq : m1 = 11 := by omega
            exact hEq.symm ▸ cleared_g03_m11
        else
          if m1 ≤ 12 then
            have hEq : m1 = 12 := by omega
            exact hEq.symm ▸ cleared_g03_m12
          else
            have hEq : m1 = 13 := by omega
            exact hEq.symm ▸ cleared_g03_m13
      else
        if m1 ≤ 15 then
          if m1 ≤ 14 then
            have hEq : m1 = 14 := by omega
            exact hEq.symm ▸ cleared_g03_m14
          else
            have hEq : m1 = 15 := by omega
            exact hEq.symm ▸ cleared_g03_m15
        else
          if m1 ≤ 16 then
            have hEq : m1 = 16 := by omega
            exact hEq.symm ▸ cleared_g03_m16
          else
            if m1 ≤ 17 then
              have hEq : m1 = 17 := by omega
              exact hEq.symm ▸ cleared_g03_m17
            else
              have hEq : m1 = 18 := by omega
              exact hEq.symm ▸ cleared_g03_m18
  else
    if m1 ≤ 27 then
      if m1 ≤ 22 then
        if m1 ≤ 20 then
          if m1 ≤ 19 then
            have hEq : m1 = 19 := by omega
            exact hEq.symm ▸ cleared_g03_m19
          else
            have hEq : m1 = 20 := by omega
            exact hEq.symm ▸ cleared_g03_m20
        else
          if m1 ≤ 21 then
            have hEq : m1 = 21 := by omega
            exact hEq.symm ▸ cleared_g03_m21
          else
            have hEq : m1 = 22 := by omega
            exact hEq.symm ▸ cleared_g03_m22
      else
        if m1 ≤ 24 then
          if m1 ≤ 23 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_23_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_24_1
        else
          if m1 ≤ 25 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_25_1
          else
            if m1 ≤ 26 then
              exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_26_1
            else
              exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_27_1
    else
      if m1 ≤ 32 then
        if m1 ≤ 29 then
          if m1 ≤ 28 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_28_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_29_1
        else
          if m1 ≤ 30 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_30_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_31_2
      else
        if m1 ≤ 37 then
          if m1 ≤ 34 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_33_2
          else
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_35_3
        else
          if m1 ≤ 41 then
            exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_38_4
          else
            if m1 ≤ 48 then
              exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_42_7
            else
              exact fiveM1Cleared_of_m1_slice hdr_g03 (by omega) (by omega) g03_m1_49_20

private theorem hdr_g04 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 4 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 4 (by decide)

private theorem cleared_g04_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h1
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g04_m1_1_m2_1_8⟩
  else
    if m2 ≤ 19 then
      exact ⟨9, 11, by omega, by omega, g04_m1_1_m2_9_11⟩
    else
      exact ⟨20, 45, by omega, by omega, g04_m1_1_m2_20_45⟩

private theorem cleared_g04_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h2
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g04_m1_2_m2_1_8⟩
  else
    if m2 ≤ 20 then
      exact ⟨9, 12, by omega, by omega, g04_m1_2_m2_9_12⟩
    else
      exact ⟨21, 43, by omega, by omega, g04_m1_2_m2_21_43⟩

private theorem cleared_g04_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h3
  intro m2 hm2a hm2b
  if m2 ≤ 8 then
    exact ⟨1, 8, by omega, by omega, g04_m1_3_m2_1_8⟩
  else
    if m2 ≤ 22 then
      exact ⟨9, 14, by omega, by omega, g04_m1_3_m2_9_14⟩
    else
      exact ⟨23, 40, by omega, by omega, g04_m1_3_m2_23_40⟩

private theorem cleared_g04_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h4
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g04_m1_4_m2_1_9⟩
  else
    if m2 ≤ 26 then
      exact ⟨10, 17, by omega, by omega, g04_m1_4_m2_10_17⟩
    else
      exact ⟨27, 35, by omega, by omega, g04_m1_4_m2_27_35⟩

private theorem cleared_g04_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h5
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g04_m1_5_m2_1_9⟩
  else
    if m2 ≤ 29 then
      exact ⟨10, 20, by omega, by omega, g04_m1_5_m2_10_20⟩
    else
      exact ⟨30, 31, by omega, by omega, g04_m1_5_m2_30_31⟩

private theorem cleared_g04_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h6
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g04_m1_6_m2_1_10⟩
  else
    if m2 ≤ 39 then
      exact ⟨11, 29, by omega, by omega, g04_m1_6_m2_11_29⟩
    else
      exact ⟨40, 20, by omega, by omega, g04_m1_6_m2_40_20⟩

private theorem cleared_g04_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h7
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g04_m1_7_m2_1_10⟩
  else
    exact ⟨11, 48, by omega, by omega, g04_m1_7_m2_11_48⟩

private theorem cleared_g04_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h8
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g04_m1_8_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g04_m1_8_m2_12_46⟩

private theorem cleared_g04_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h9
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g04_m1_9_m2_1_11⟩
  else
    exact ⟨12, 45, by omega, by omega, g04_m1_9_m2_12_45⟩

private theorem cleared_g04_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h10
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g04_m1_10_m2_1_12⟩
  else
    exact ⟨13, 43, by omega, by omega, g04_m1_10_m2_13_43⟩

private theorem cleared_g04_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h11
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g04_m1_11_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g04_m1_11_m2_15_40⟩

private theorem cleared_g04_m12 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 12 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h12
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    exact ⟨1, 15, by omega, by omega, g04_m1_12_m2_1_15⟩
  else
    exact ⟨16, 38, by omega, by omega, g04_m1_12_m2_16_38⟩

private theorem cleared_g04_m13 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 13 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h13
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g04_m1_13_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g04_m1_13_m2_18_35⟩

private theorem cleared_g04_m14 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 14 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h14
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    exact ⟨1, 20, by omega, by omega, g04_m1_14_m2_1_20⟩
  else
    exact ⟨21, 31, by omega, by omega, g04_m1_14_m2_21_31⟩

private theorem cleared_g04_m15 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 15 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h15
  intro m2 hm2a hm2b
  if m2 ≤ 24 then
    exact ⟨1, 24, by omega, by omega, g04_m1_15_m2_1_24⟩
  else
    exact ⟨25, 26, by omega, by omega, g04_m1_15_m2_25_26⟩

private theorem cleared_g04_m16 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 4 16 := by
  apply fiveM1Cleared_of_m2_slices hdr_g04 g04_h16
  intro m2 hm2a hm2b
  if m2 ≤ 29 then
    exact ⟨1, 29, by omega, by omega, g04_m1_16_m2_1_29⟩
  else
    exact ⟨30, 20, by omega, by omega, g04_m1_16_m2_30_20⟩

theorem cleared_g04 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 4 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 15 then
    if m1 ≤ 7 then
      if m1 ≤ 3 then
        if m1 ≤ 1 then
          have hEq : m1 = 1 := by omega
          exact hEq.symm ▸ cleared_g04_m1
        else
          if m1 ≤ 2 then
            have hEq : m1 = 2 := by omega
            exact hEq.symm ▸ cleared_g04_m2
          else
            have hEq : m1 = 3 := by omega
            exact hEq.symm ▸ cleared_g04_m3
      else
        if m1 ≤ 5 then
          if m1 ≤ 4 then
            have hEq : m1 = 4 := by omega
            exact hEq.symm ▸ cleared_g04_m4
          else
            have hEq : m1 = 5 := by omega
            exact hEq.symm ▸ cleared_g04_m5
        else
          if m1 ≤ 6 then
            have hEq : m1 = 6 := by omega
            exact hEq.symm ▸ cleared_g04_m6
          else
            have hEq : m1 = 7 := by omega
            exact hEq.symm ▸ cleared_g04_m7
    else
      if m1 ≤ 11 then
        if m1 ≤ 9 then
          if m1 ≤ 8 then
            have hEq : m1 = 8 := by omega
            exact hEq.symm ▸ cleared_g04_m8
          else
            have hEq : m1 = 9 := by omega
            exact hEq.symm ▸ cleared_g04_m9
        else
          if m1 ≤ 10 then
            have hEq : m1 = 10 := by omega
            exact hEq.symm ▸ cleared_g04_m10
          else
            have hEq : m1 = 11 := by omega
            exact hEq.symm ▸ cleared_g04_m11
      else
        if m1 ≤ 13 then
          if m1 ≤ 12 then
            have hEq : m1 = 12 := by omega
            exact hEq.symm ▸ cleared_g04_m12
          else
            have hEq : m1 = 13 := by omega
            exact hEq.symm ▸ cleared_g04_m13
        else
          if m1 ≤ 14 then
            have hEq : m1 = 14 := by omega
            exact hEq.symm ▸ cleared_g04_m14
          else
            have hEq : m1 = 15 := by omega
            exact hEq.symm ▸ cleared_g04_m15
  else
    if m1 ≤ 23 then
      if m1 ≤ 19 then
        if m1 ≤ 17 then
          if m1 ≤ 16 then
            have hEq : m1 = 16 := by omega
            exact hEq.symm ▸ cleared_g04_m16
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_17_1
        else
          if m1 ≤ 18 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_18_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_19_1
      else
        if m1 ≤ 21 then
          if m1 ≤ 20 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_20_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_21_1
        else
          if m1 ≤ 22 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_22_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_23_1
    else
      if m1 ≤ 29 then
        if m1 ≤ 25 then
          if m1 ≤ 24 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_24_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_25_1
        else
          if m1 ≤ 27 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_26_2
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_28_2
      else
        if m1 ≤ 36 then
          if m1 ≤ 32 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_30_3
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_33_4
        else
          if m1 ≤ 44 then
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_37_8
          else
            exact fiveM1Cleared_of_m1_slice hdr_g04 (by omega) (by omega) g04_m1_45_18

private theorem hdr_g05 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 5 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 5 (by decide)

private theorem cleared_g05_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h1
  intro m2 hm2a hm2b
  if m2 ≤ 9 then
    exact ⟨1, 9, by omega, by omega, g05_m1_1_m2_1_9⟩
  else
    if m2 ≤ 32 then
      exact ⟨10, 23, by omega, by omega, g05_m1_1_m2_10_23⟩
    else
      exact ⟨33, 27, by omega, by omega, g05_m1_1_m2_33_27⟩

private theorem cleared_g05_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h2
  intro m2 hm2a hm2b
  if m2 ≤ 10 then
    exact ⟨1, 10, by omega, by omega, g05_m1_2_m2_1_10⟩
  else
    exact ⟨11, 48, by omega, by omega, g05_m1_2_m2_11_48⟩

private theorem cleared_g05_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h3
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g05_m1_3_m2_1_11⟩
  else
    exact ⟨12, 46, by omega, by omega, g05_m1_3_m2_12_46⟩

private theorem cleared_g05_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h4
  intro m2 hm2a hm2b
  if m2 ≤ 11 then
    exact ⟨1, 11, by omega, by omega, g05_m1_4_m2_1_11⟩
  else
    exact ⟨12, 45, by omega, by omega, g05_m1_4_m2_12_45⟩

private theorem cleared_g05_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h5
  intro m2 hm2a hm2b
  if m2 ≤ 12 then
    exact ⟨1, 12, by omega, by omega, g05_m1_5_m2_1_12⟩
  else
    exact ⟨13, 43, by omega, by omega, g05_m1_5_m2_13_43⟩

private theorem cleared_g05_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h6
  intro m2 hm2a hm2b
  if m2 ≤ 13 then
    exact ⟨1, 13, by omega, by omega, g05_m1_6_m2_1_13⟩
  else
    exact ⟨14, 41, by omega, by omega, g05_m1_6_m2_14_41⟩

private theorem cleared_g05_m7 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 7 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h7
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    exact ⟨1, 15, by omega, by omega, g05_m1_7_m2_1_15⟩
  else
    exact ⟨16, 38, by omega, by omega, g05_m1_7_m2_16_38⟩

private theorem cleared_g05_m8 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 8 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h8
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g05_m1_8_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g05_m1_8_m2_18_35⟩

private theorem cleared_g05_m9 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 9 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h9
  intro m2 hm2a hm2b
  if m2 ≤ 20 then
    exact ⟨1, 20, by omega, by omega, g05_m1_9_m2_1_20⟩
  else
    exact ⟨21, 31, by omega, by omega, g05_m1_9_m2_21_31⟩

private theorem cleared_g05_m10 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 10 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h10
  intro m2 hm2a hm2b
  if m2 ≤ 23 then
    exact ⟨1, 23, by omega, by omega, g05_m1_10_m2_1_23⟩
  else
    exact ⟨24, 27, by omega, by omega, g05_m1_10_m2_24_27⟩

private theorem cleared_g05_m11 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 5 11 := by
  apply fiveM1Cleared_of_m2_slices hdr_g05 g05_h11
  intro m2 hm2a hm2b
  if m2 ≤ 29 then
    exact ⟨1, 29, by omega, by omega, g05_m1_11_m2_1_29⟩
  else
    exact ⟨30, 20, by omega, by omega, g05_m1_11_m2_30_20⟩

theorem cleared_g05 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 5 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 13 then
    if m1 ≤ 6 then
      if m1 ≤ 3 then
        if m1 ≤ 1 then
          have hEq : m1 = 1 := by omega
          exact hEq.symm ▸ cleared_g05_m1
        else
          if m1 ≤ 2 then
            have hEq : m1 = 2 := by omega
            exact hEq.symm ▸ cleared_g05_m2
          else
            have hEq : m1 = 3 := by omega
            exact hEq.symm ▸ cleared_g05_m3
      else
        if m1 ≤ 4 then
          have hEq : m1 = 4 := by omega
          exact hEq.symm ▸ cleared_g05_m4
        else
          if m1 ≤ 5 then
            have hEq : m1 = 5 := by omega
            exact hEq.symm ▸ cleared_g05_m5
          else
            have hEq : m1 = 6 := by omega
            exact hEq.symm ▸ cleared_g05_m6
    else
      if m1 ≤ 9 then
        if m1 ≤ 7 then
          have hEq : m1 = 7 := by omega
          exact hEq.symm ▸ cleared_g05_m7
        else
          if m1 ≤ 8 then
            have hEq : m1 = 8 := by omega
            exact hEq.symm ▸ cleared_g05_m8
          else
            have hEq : m1 = 9 := by omega
            exact hEq.symm ▸ cleared_g05_m9
      else
        if m1 ≤ 11 then
          if m1 ≤ 10 then
            have hEq : m1 = 10 := by omega
            exact hEq.symm ▸ cleared_g05_m10
          else
            have hEq : m1 = 11 := by omega
            exact hEq.symm ▸ cleared_g05_m11
        else
          if m1 ≤ 12 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_12_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_13_1
  else
    if m1 ≤ 19 then
      if m1 ≤ 16 then
        if m1 ≤ 14 then
          exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_14_1
        else
          if m1 ≤ 15 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_15_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_16_1
      else
        if m1 ≤ 17 then
          exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_17_1
        else
          if m1 ≤ 18 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_18_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_19_1
    else
      if m1 ≤ 24 then
        if m1 ≤ 20 then
          exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_20_1
        else
          if m1 ≤ 22 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_21_2
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_23_2
      else
        if m1 ≤ 31 then
          if m1 ≤ 27 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_25_3
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_28_4
        else
          if m1 ≤ 39 then
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_32_8
          else
            exact fiveM1Cleared_of_m1_slice hdr_g05 (by omega) (by omega) g05_m1_40_18

private theorem hdr_g06 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 6 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 6 (by decide)

private theorem cleared_g06_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h1
  intro m2 hm2a hm2b
  if m2 ≤ 14 then
    exact ⟨1, 14, by omega, by omega, g06_m1_1_m2_1_14⟩
  else
    exact ⟨15, 40, by omega, by omega, g06_m1_1_m2_15_40⟩

private theorem cleared_g06_m2 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 2 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h2
  intro m2 hm2a hm2b
  if m2 ≤ 15 then
    exact ⟨1, 15, by omega, by omega, g06_m1_2_m2_1_15⟩
  else
    exact ⟨16, 38, by omega, by omega, g06_m1_2_m2_16_38⟩

private theorem cleared_g06_m3 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 3 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h3
  intro m2 hm2a hm2b
  if m2 ≤ 17 then
    exact ⟨1, 17, by omega, by omega, g06_m1_3_m2_1_17⟩
  else
    exact ⟨18, 35, by omega, by omega, g06_m1_3_m2_18_35⟩

private theorem cleared_g06_m4 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 4 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h4
  intro m2 hm2a hm2b
  if m2 ≤ 21 then
    exact ⟨1, 21, by omega, by omega, g06_m1_4_m2_1_21⟩
  else
    exact ⟨22, 30, by omega, by omega, g06_m1_4_m2_22_30⟩

private theorem cleared_g06_m5 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 5 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h5
  intro m2 hm2a hm2b
  if m2 ≤ 24 then
    exact ⟨1, 24, by omega, by omega, g06_m1_5_m2_1_24⟩
  else
    exact ⟨25, 26, by omega, by omega, g06_m1_5_m2_25_26⟩

private theorem cleared_g06_m6 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 6 6 := by
  apply fiveM1Cleared_of_m2_slices hdr_g06 g06_h6
  intro m2 hm2a hm2b
  if m2 ≤ 30 then
    exact ⟨1, 30, by omega, by omega, g06_m1_6_m2_1_30⟩
  else
    exact ⟨31, 19, by omega, by omega, g06_m1_6_m2_31_19⟩

theorem cleared_g06 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 6 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 10 then
    if m1 ≤ 5 then
      if m1 ≤ 2 then
        if m1 ≤ 1 then
          have hEq : m1 = 1 := by omega
          exact hEq.symm ▸ cleared_g06_m1
        else
          have hEq : m1 = 2 := by omega
          exact hEq.symm ▸ cleared_g06_m2
      else
        if m1 ≤ 3 then
          have hEq : m1 = 3 := by omega
          exact hEq.symm ▸ cleared_g06_m3
        else
          if m1 ≤ 4 then
            have hEq : m1 = 4 := by omega
            exact hEq.symm ▸ cleared_g06_m4
          else
            have hEq : m1 = 5 := by omega
            exact hEq.symm ▸ cleared_g06_m5
    else
      if m1 ≤ 7 then
        if m1 ≤ 6 then
          have hEq : m1 = 6 := by omega
          exact hEq.symm ▸ cleared_g06_m6
        else
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_7_1
      else
        if m1 ≤ 8 then
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_8_1
        else
          if m1 ≤ 9 then
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_9_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_10_1
  else
    if m1 ≤ 16 then
      if m1 ≤ 12 then
        if m1 ≤ 11 then
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_11_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_12_1
      else
        if m1 ≤ 13 then
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_13_1
        else
          if m1 ≤ 14 then
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_14_1
          else
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_15_2
    else
      if m1 ≤ 21 then
        if m1 ≤ 18 then
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_17_2
        else
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_19_3
      else
        if m1 ≤ 25 then
          exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_22_4
        else
          if m1 ≤ 32 then
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_26_7
          else
            exact fiveM1Cleared_of_m1_slice hdr_g06 (by omega) (by omega) g06_m1_33_20

private theorem hdr_g07 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 7 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 7 (by decide)

private theorem cleared_g07_m1 : FiveM1Cleared RunBridge.highFive 1 74 90 14 84 87 89 7 1 := by
  apply fiveM1Cleared_of_m2_slices hdr_g07 g07_h1
  intro m2 hm2a hm2b
  if m2 ≤ 34 then
    exact ⟨1, 34, by omega, by omega, g07_m1_1_m2_1_34⟩
  else
    exact ⟨35, 14, by omega, by omega, g07_m1_1_m2_35_14⟩

theorem cleared_g07 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 7 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 7 then
    if m1 ≤ 3 then
      if m1 ≤ 1 then
        have hEq : m1 = 1 := by omega
        exact hEq.symm ▸ cleared_g07_m1
      else
        if m1 ≤ 2 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_2_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_3_1
    else
      if m1 ≤ 5 then
        if m1 ≤ 4 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_4_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_5_1
      else
        if m1 ≤ 6 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_6_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_7_1
  else
    if m1 ≤ 13 then
      if m1 ≤ 9 then
        if m1 ≤ 8 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_8_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_9_1
      else
        if m1 ≤ 11 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_10_2
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_12_2
    else
      if m1 ≤ 20 then
        if m1 ≤ 16 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_14_3
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_17_4
      else
        if m1 ≤ 28 then
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_21_8
        else
          exact fiveM1Cleared_of_m1_slice hdr_g07 (by omega) (by omega) g07_m1_29_18

private theorem hdr_g08 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 8 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 8 (by decide)

theorem cleared_g08 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 8 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 6 then
    if m1 ≤ 2 then
      if m1 ≤ 1 then
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_1_1
      else
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_2_1
    else
      if m1 ≤ 3 then
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_3_1
      else
        if m1 ≤ 4 then
          exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_4_1
        else
          exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_5_2
  else
    if m1 ≤ 11 then
      if m1 ≤ 8 then
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_7_2
      else
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_9_3
    else
      if m1 ≤ 15 then
        exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_12_4
      else
        if m1 ≤ 23 then
          exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_16_8
        else
          exact fiveM1Cleared_of_m1_slice hdr_g08 (by omega) (by omega) g08_m1_24_18

private theorem hdr_g09 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 9 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 9 (by decide)

theorem cleared_g09 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 9 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 7 then
    if m1 ≤ 2 then
      exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_1_2
    else
      if m1 ≤ 4 then
        exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_3_2
      else
        exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_5_3
  else
    if m1 ≤ 11 then
      exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_8_4
    else
      if m1 ≤ 20 then
        exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_12_9
      else
        exact fiveM1Cleared_of_m1_slice hdr_g09 (by omega) (by omega) g09_m1_21_16

private theorem hdr_g10 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 10 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 10 (by decide)

theorem cleared_g10 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 10 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 7 then
    if m1 ≤ 3 then
      exact fiveM1Cleared_of_m1_slice hdr_g10 (by omega) (by omega) g10_m1_1_3
    else
      exact fiveM1Cleared_of_m1_slice hdr_g10 (by omega) (by omega) g10_m1_4_4
  else
    if m1 ≤ 16 then
      exact fiveM1Cleared_of_m1_slice hdr_g10 (by omega) (by omega) g10_m1_8_9
    else
      exact fiveM1Cleared_of_m1_slice hdr_g10 (by omega) (by omega) g10_m1_17_15

private theorem hdr_g11 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 11 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 11 (by decide)

theorem cleared_g11 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 11 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  if m1 ≤ 7 then
    exact fiveM1Cleared_of_m1_slice hdr_g11 (by omega) (by omega) g11_m1_1_7
  else
    exact fiveM1Cleared_of_m1_slice hdr_g11 (by omega) (by omega) g11_m1_8_18

private theorem hdr_g12 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 12 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 12 (by decide)

theorem cleared_g12 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 12 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  exact fiveM1Cleared_of_m1_slice hdr_g12 (by omega) (by omega) g12_m1_1_20

private theorem hdr_g13 : groupFiveHeader RunBridge.highFive 1 0 74 90 10 14 84 87 89 160 13 = true := by
  have h := five74_headers_G14
  simp only [List.all_eq_true, List.mem_range] at h
  exact h 13 (by decide)

theorem cleared_g13 : FiveGroupCleared RunBridge.highFive 1 74 90 14 84 87 89 13 := by
  apply fiveGroupCleared_of_m1
  intro m1 hm1 hm2
  exact fiveM1Cleared_of_m1_slice hdr_g13 (by omega) (by omega) g13_m1_1_15

theorem cap3_74 : RunBridge.Cap 3 74 87 := fun x hx hs =>
  Top2p.cap3_of_upper WindowTriple.upper77 x hx (hs.trans (by decide : (2 : ℕ) ^ 74 < 2 ^ 77))

/-- Complete kernel-verified proof of `RunBridge.Five74` (zero external caps). -/
theorem five74 : RunBridge.Five74 := by
  refine certify_Five74_of_groups (G := 14) (P2 := 84) (P3 := 87) (P4 := 89) (fuel := 160)
    (by decide) cap2_74 cap3_74 Local74.upper five74_tail ?_
  intro i hi
  interval_cases i
  · exact cleared_g00
  · exact cleared_g01
  · exact cleared_g02
  · exact cleared_g03
  · exact cleared_g04
  · exact cleared_g05
  · exact cleared_g06
  · exact cleared_g07
  · exact cleared_g08
  · exact cleared_g09
  · exact cleared_g10
  · exact cleared_g11
  · exact cleared_g12
  · exact cleared_g13

#print axioms five74
end Five74Cert
