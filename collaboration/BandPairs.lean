import Adaptive

/- Generated from band_plan.py. One test per subinterval keeps the
kernel's temporary integers small. -/
namespace Bands
open Suffix
set_option Elab.async false
set_option maxHeartbeats 600000000
set_option maxRecDepth 30000

private theorem extend {f : ℕ → Bool} {a n : ℕ}
    (l : (List.range a).all f = true)
    (r : (List.range n).all (fun i => f (a+i)) = true) :
    (List.range (a+n)).all f = true := by
  simp only [List.all_eq_true,List.mem_range] at *
  intro i hi
  by_cases low : i < a
  · exact l i low
  · simpa only [Nat.add_sub_of_le (le_of_not_gt low)] using r (i-a) (by omega)

theorem front2305 : row 2305 2405 64 = true := by decide +kernel
theorem skip2305 : row 2361 2408 640 = true := by decide +kernel

theorem front3766 : row 3766 3901 64 = true := by decide +kernel
theorem skip3766 : row 3935 3982 640 = true := by decide +kernel

theorem front6261 : row 6261 6461 64 = true := by decide +kernel
theorem skip6261 : row 6718 6765 640 = true := by decide +kernel

private theorem r10672_0 : (List.range 580).all (fun i => ok 10672 10727 1000 (0+i)) = true := by decide +kernel
private theorem r10672_580 : (List.range 420).all (fun i => ok 10672 10727 1000 (580+i)) = true := by decide +kernel

theorem pair10672 : row 10672 10727 1000 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=580) (n:=420) (extend (a:=0) (n:=580) (by rfl) r10672_0) r10672_580)⟩

private theorem r16944_0 : (List.range 365).all (fun i => ok 16944 17013 880 (0+i)) = true := by decide +kernel
private theorem r16944_365 : (List.range 365).all (fun i => ok 16944 17013 880 (365+i)) = true := by decide +kernel
private theorem r16944_730 : (List.range 150).all (fun i => ok 16944 17013 880 (730+i)) = true := by decide +kernel

theorem pair16944 : row 16944 17013 880 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=730) (n:=150) (extend (a:=365) (n:=365) (extend (a:=0) (n:=365) (by rfl) r16944_0) r16944_365) r16944_730)⟩

private theorem r26894_0 : (List.range 230).all (fun i => ok 26894 26990 730 (0+i)) = true := by decide +kernel
private theorem r26894_230 : (List.range 230).all (fun i => ok 26894 26990 730 (230+i)) = true := by decide +kernel
private theorem r26894_460 : (List.range 230).all (fun i => ok 26894 26990 730 (460+i)) = true := by decide +kernel
private theorem r26894_690 : (List.range 40).all (fun i => ok 26894 26990 730 (690+i)) = true := by decide +kernel

theorem pair26894 : row 26894 26990 730 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=690) (n:=40) (extend (a:=460) (n:=230) (extend (a:=230) (n:=230) (extend (a:=0) (n:=230) (by rfl) r26894_0) r26894_230) r26894_460) r26894_690)⟩

private theorem r42680_0 : (List.range 145).all (fun i => ok 42680 42836 570 (0+i)) = true := by decide +kernel
private theorem r42680_145 : (List.range 145).all (fun i => ok 42680 42836 570 (145+i)) = true := by decide +kernel
private theorem r42680_290 : (List.range 145).all (fun i => ok 42680 42836 570 (290+i)) = true := by decide +kernel
private theorem r42680_435 : (List.range 135).all (fun i => ok 42680 42836 570 (435+i)) = true := by decide +kernel

theorem pair42680 : row 42680 42836 570 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=435) (n:=135) (extend (a:=290) (n:=145) (extend (a:=145) (n:=145) (extend (a:=0) (n:=145) (by rfl) r42680_0) r42680_145) r42680_290) r42680_435)⟩

private theorem r67735_0 : (List.range 91).all (fun i => ok 67735 68007 460 (0+i)) = true := by decide +kernel
private theorem r67735_91 : (List.range 91).all (fun i => ok 67735 68007 460 (91+i)) = true := by decide +kernel
private theorem r67735_182 : (List.range 91).all (fun i => ok 67735 68007 460 (182+i)) = true := by decide +kernel
private theorem r67735_273 : (List.range 91).all (fun i => ok 67735 68007 460 (273+i)) = true := by decide +kernel
private theorem r67735_364 : (List.range 91).all (fun i => ok 67735 68007 460 (364+i)) = true := by decide +kernel
private theorem r67735_455 : (List.range 5).all (fun i => ok 67735 68007 460 (455+i)) = true := by decide +kernel

theorem pair67735 : row 67735 68007 460 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=455) (n:=5) (extend (a:=364) (n:=91) (extend (a:=273) (n:=91) (extend (a:=182) (n:=91) (extend (a:=91) (n:=91) (extend (a:=0) (n:=91) (by rfl) r67735_0) r67735_91) r67735_182) r67735_273) r67735_364) r67735_455)⟩

private theorem r107514_0 : (List.range 57).all (fun i => ok 107514 108025 360 (0+i)) = true := by decide +kernel
private theorem r107514_57 : (List.range 57).all (fun i => ok 107514 108025 360 (57+i)) = true := by decide +kernel
private theorem r107514_114 : (List.range 57).all (fun i => ok 107514 108025 360 (114+i)) = true := by decide +kernel
private theorem r107514_171 : (List.range 57).all (fun i => ok 107514 108025 360 (171+i)) = true := by decide +kernel
private theorem r107514_228 : (List.range 57).all (fun i => ok 107514 108025 360 (228+i)) = true := by decide +kernel
private theorem r107514_285 : (List.range 57).all (fun i => ok 107514 108025 360 (285+i)) = true := by decide +kernel
private theorem r107514_342 : (List.range 18).all (fun i => ok 107514 108025 360 (342+i)) = true := by decide +kernel

theorem pair107514 : row 107514 108025 360 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=342) (n:=18) (extend (a:=285) (n:=57) (extend (a:=228) (n:=57) (extend (a:=171) (n:=57) (extend (a:=114) (n:=57) (extend (a:=57) (n:=57) (extend (a:=0) (n:=57) (by rfl) r107514_0) r107514_57) r107514_114) r107514_171) r107514_228) r107514_285) r107514_342)⟩

private theorem r170702_0 : (List.range 36).all (fun i => ok 170702 171706 280 (0+i)) = true := by decide +kernel
private theorem r170702_36 : (List.range 36).all (fun i => ok 170702 171706 280 (36+i)) = true := by decide +kernel
private theorem r170702_72 : (List.range 36).all (fun i => ok 170702 171706 280 (72+i)) = true := by decide +kernel
private theorem r170702_108 : (List.range 36).all (fun i => ok 170702 171706 280 (108+i)) = true := by decide +kernel
private theorem r170702_144 : (List.range 36).all (fun i => ok 170702 171706 280 (144+i)) = true := by decide +kernel
private theorem r170702_180 : (List.range 36).all (fun i => ok 170702 171706 280 (180+i)) = true := by decide +kernel
private theorem r170702_216 : (List.range 36).all (fun i => ok 170702 171706 280 (216+i)) = true := by decide +kernel
private theorem r170702_252 : (List.range 28).all (fun i => ok 170702 171706 280 (252+i)) = true := by decide +kernel

theorem pair170702 : row 170702 171706 280 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=252) (n:=28) (extend (a:=216) (n:=36) (extend (a:=180) (n:=36) (extend (a:=144) (n:=36) (extend (a:=108) (n:=36) (extend (a:=72) (n:=36) (extend (a:=36) (n:=36) (extend (a:=0) (n:=36) (by rfl) r170702_0) r170702_36) r170702_72) r170702_108) r170702_144) r170702_180) r170702_216) r170702_252)⟩

private theorem r271142_0 : (List.range 22).all (fun i => ok 271142 273134 220 (0+i)) = true := by decide +kernel
private theorem r271142_22 : (List.range 22).all (fun i => ok 271142 273134 220 (22+i)) = true := by decide +kernel
private theorem r271142_44 : (List.range 22).all (fun i => ok 271142 273134 220 (44+i)) = true := by decide +kernel
private theorem r271142_66 : (List.range 22).all (fun i => ok 271142 273134 220 (66+i)) = true := by decide +kernel
private theorem r271142_88 : (List.range 22).all (fun i => ok 271142 273134 220 (88+i)) = true := by decide +kernel
private theorem r271142_110 : (List.range 22).all (fun i => ok 271142 273134 220 (110+i)) = true := by decide +kernel
private theorem r271142_132 : (List.range 22).all (fun i => ok 271142 273134 220 (132+i)) = true := by decide +kernel
private theorem r271142_154 : (List.range 22).all (fun i => ok 271142 273134 220 (154+i)) = true := by decide +kernel
private theorem r271142_176 : (List.range 22).all (fun i => ok 271142 273134 220 (176+i)) = true := by decide +kernel
private theorem r271142_198 : (List.range 22).all (fun i => ok 271142 273134 220 (198+i)) = true := by decide +kernel

theorem pair271142 : row 271142 273134 220 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=198) (n:=22) (extend (a:=176) (n:=22) (extend (a:=154) (n:=22) (extend (a:=132) (n:=22) (extend (a:=110) (n:=22) (extend (a:=88) (n:=22) (extend (a:=66) (n:=22) (extend (a:=44) (n:=22) (extend (a:=22) (n:=22) (extend (a:=0) (n:=22) (by rfl) r271142_0) r271142_22) r271142_44) r271142_66) r271142_88) r271142_110) r271142_132) r271142_154) r271142_176) r271142_198)⟩

private theorem r430914_0 : (List.range 14).all (fun i => ok 430914 434969 170 (0+i)) = true := by decide +kernel
private theorem r430914_14 : (List.range 14).all (fun i => ok 430914 434969 170 (14+i)) = true := by decide +kernel
private theorem r430914_28 : (List.range 14).all (fun i => ok 430914 434969 170 (28+i)) = true := by decide +kernel
private theorem r430914_42 : (List.range 14).all (fun i => ok 430914 434969 170 (42+i)) = true := by decide +kernel
private theorem r430914_56 : (List.range 14).all (fun i => ok 430914 434969 170 (56+i)) = true := by decide +kernel
private theorem r430914_70 : (List.range 14).all (fun i => ok 430914 434969 170 (70+i)) = true := by decide +kernel
private theorem r430914_84 : (List.range 14).all (fun i => ok 430914 434969 170 (84+i)) = true := by decide +kernel
private theorem r430914_98 : (List.range 14).all (fun i => ok 430914 434969 170 (98+i)) = true := by decide +kernel
private theorem r430914_112 : (List.range 14).all (fun i => ok 430914 434969 170 (112+i)) = true := by decide +kernel
private theorem r430914_126 : (List.range 14).all (fun i => ok 430914 434969 170 (126+i)) = true := by decide +kernel
private theorem r430914_140 : (List.range 14).all (fun i => ok 430914 434969 170 (140+i)) = true := by decide +kernel
private theorem r430914_154 : (List.range 14).all (fun i => ok 430914 434969 170 (154+i)) = true := by decide +kernel
private theorem r430914_168 : (List.range 2).all (fun i => ok 430914 434969 170 (168+i)) = true := by decide +kernel

theorem pair430914 : row 430914 434969 170 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=168) (n:=2) (extend (a:=154) (n:=14) (extend (a:=140) (n:=14) (extend (a:=126) (n:=14) (extend (a:=112) (n:=14) (extend (a:=98) (n:=14) (extend (a:=84) (n:=14) (extend (a:=70) (n:=14) (extend (a:=56) (n:=14) (extend (a:=42) (n:=14) (extend (a:=28) (n:=14) (extend (a:=14) (n:=14) (extend (a:=0) (n:=14) (by rfl) r430914_0) r430914_14) r430914_28) r430914_42) r430914_56) r430914_70) r430914_84) r430914_98) r430914_112) r430914_126) r430914_140) r430914_154) r430914_168)⟩

private theorem r685354_0 : (List.range 9).all (fun i => ok 685354 693438 135 (0+i)) = true := by decide +kernel
private theorem r685354_9 : (List.range 9).all (fun i => ok 685354 693438 135 (9+i)) = true := by decide +kernel
private theorem r685354_18 : (List.range 9).all (fun i => ok 685354 693438 135 (18+i)) = true := by decide +kernel
private theorem r685354_27 : (List.range 9).all (fun i => ok 685354 693438 135 (27+i)) = true := by decide +kernel
private theorem r685354_36 : (List.range 9).all (fun i => ok 685354 693438 135 (36+i)) = true := by decide +kernel
private theorem r685354_45 : (List.range 9).all (fun i => ok 685354 693438 135 (45+i)) = true := by decide +kernel
private theorem r685354_54 : (List.range 9).all (fun i => ok 685354 693438 135 (54+i)) = true := by decide +kernel
private theorem r685354_63 : (List.range 9).all (fun i => ok 685354 693438 135 (63+i)) = true := by decide +kernel
private theorem r685354_72 : (List.range 9).all (fun i => ok 685354 693438 135 (72+i)) = true := by decide +kernel
private theorem r685354_81 : (List.range 9).all (fun i => ok 685354 693438 135 (81+i)) = true := by decide +kernel
private theorem r685354_90 : (List.range 9).all (fun i => ok 685354 693438 135 (90+i)) = true := by decide +kernel
private theorem r685354_99 : (List.range 9).all (fun i => ok 685354 693438 135 (99+i)) = true := by decide +kernel
private theorem r685354_108 : (List.range 9).all (fun i => ok 685354 693438 135 (108+i)) = true := by decide +kernel
private theorem r685354_117 : (List.range 9).all (fun i => ok 685354 693438 135 (117+i)) = true := by decide +kernel
private theorem r685354_126 : (List.range 9).all (fun i => ok 685354 693438 135 (126+i)) = true := by decide +kernel

theorem pair685354 : row 685354 693438 135 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=126) (n:=9) (extend (a:=117) (n:=9) (extend (a:=108) (n:=9) (extend (a:=99) (n:=9) (extend (a:=90) (n:=9) (extend (a:=81) (n:=9) (extend (a:=72) (n:=9) (extend (a:=63) (n:=9) (extend (a:=54) (n:=9) (extend (a:=45) (n:=9) (extend (a:=36) (n:=9) (extend (a:=27) (n:=9) (extend (a:=18) (n:=9) (extend (a:=9) (n:=9) (extend (a:=0) (n:=9) (by rfl) r685354_0) r685354_9) r685354_18) r685354_27) r685354_36) r685354_45) r685354_54) r685354_63) r685354_72) r685354_81) r685354_90) r685354_99) r685354_108) r685354_117) r685354_126)⟩

private theorem r1090990_0 : (List.range 5).all (fun i => ok 1090990 1107497 105 (0+i)) = true := by decide +kernel
private theorem r1090990_5 : (List.range 5).all (fun i => ok 1090990 1107497 105 (5+i)) = true := by decide +kernel
private theorem r1090990_10 : (List.range 5).all (fun i => ok 1090990 1107497 105 (10+i)) = true := by decide +kernel
private theorem r1090990_15 : (List.range 5).all (fun i => ok 1090990 1107497 105 (15+i)) = true := by decide +kernel
private theorem r1090990_20 : (List.range 5).all (fun i => ok 1090990 1107497 105 (20+i)) = true := by decide +kernel
private theorem r1090990_25 : (List.range 5).all (fun i => ok 1090990 1107497 105 (25+i)) = true := by decide +kernel
private theorem r1090990_30 : (List.range 5).all (fun i => ok 1090990 1107497 105 (30+i)) = true := by decide +kernel
private theorem r1090990_35 : (List.range 5).all (fun i => ok 1090990 1107497 105 (35+i)) = true := by decide +kernel
private theorem r1090990_40 : (List.range 5).all (fun i => ok 1090990 1107497 105 (40+i)) = true := by decide +kernel
private theorem r1090990_45 : (List.range 5).all (fun i => ok 1090990 1107497 105 (45+i)) = true := by decide +kernel
private theorem r1090990_50 : (List.range 5).all (fun i => ok 1090990 1107497 105 (50+i)) = true := by decide +kernel
private theorem r1090990_55 : (List.range 5).all (fun i => ok 1090990 1107497 105 (55+i)) = true := by decide +kernel
private theorem r1090990_60 : (List.range 5).all (fun i => ok 1090990 1107497 105 (60+i)) = true := by decide +kernel
private theorem r1090990_65 : (List.range 5).all (fun i => ok 1090990 1107497 105 (65+i)) = true := by decide +kernel
private theorem r1090990_70 : (List.range 5).all (fun i => ok 1090990 1107497 105 (70+i)) = true := by decide +kernel
private theorem r1090990_75 : (List.range 5).all (fun i => ok 1090990 1107497 105 (75+i)) = true := by decide +kernel
private theorem r1090990_80 : (List.range 5).all (fun i => ok 1090990 1107497 105 (80+i)) = true := by decide +kernel
private theorem r1090990_85 : (List.range 5).all (fun i => ok 1090990 1107497 105 (85+i)) = true := by decide +kernel
private theorem r1090990_90 : (List.range 5).all (fun i => ok 1090990 1107497 105 (90+i)) = true := by decide +kernel
private theorem r1090990_95 : (List.range 5).all (fun i => ok 1090990 1107497 105 (95+i)) = true := by decide +kernel
private theorem r1090990_100 : (List.range 5).all (fun i => ok 1090990 1107497 105 (100+i)) = true := by decide +kernel

theorem pair1090990 : row 1090990 1107497 105 = true := by
  rw [row,Bool.and_eq_true]
  exact ⟨by decide,(extend (a:=100) (n:=5) (extend (a:=95) (n:=5) (extend (a:=90) (n:=5) (extend (a:=85) (n:=5) (extend (a:=80) (n:=5) (extend (a:=75) (n:=5) (extend (a:=70) (n:=5) (extend (a:=65) (n:=5) (extend (a:=60) (n:=5) (extend (a:=55) (n:=5) (extend (a:=50) (n:=5) (extend (a:=45) (n:=5) (extend (a:=40) (n:=5) (extend (a:=35) (n:=5) (extend (a:=30) (n:=5) (extend (a:=25) (n:=5) (extend (a:=20) (n:=5) (extend (a:=15) (n:=5) (extend (a:=10) (n:=5) (extend (a:=5) (n:=5) (extend (a:=0) (n:=5) (by rfl) r1090990_0) r1090990_5) r1090990_10) r1090990_15) r1090990_20) r1090990_25) r1090990_30) r1090990_35) r1090990_40) r1090990_45) r1090990_50) r1090990_55) r1090990_60) r1090990_65) r1090990_70) r1090990_75) r1090990_80) r1090990_85) r1090990_90) r1090990_95) r1090990_100)⟩

end Bands
