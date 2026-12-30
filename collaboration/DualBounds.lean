import DualRoutes
import Dual74
import Dual125.Q00
import Dual125.Q01
import Dual125.Q02
import Dual125.Q03
import Dual125.Q04
import Dual125.Q05
import Dual125.Q06
import Dual125.Q07
import Dual125.Q08
import Dual125.Q09
import Dual125.Q10
import Dual125.Q11
import Dual125.Q12
import Dual125.Q13
import Dual125.Q14
import Dual125.Q15
import Dual125.Q16
import Dual125.Q17

namespace DualQuad
open QuadRect RunBridge
set_option maxHeartbeats 12000000
set_option maxRecDepth 20000

private theorem clear0 : QuadGroupCleared 125 154 25 147 0 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 146 at hm2
    by_cases h1 : m1 < 4
    · exact ⟨1, 3, by omega, by omega, check125_0_1⟩
    by_cases h4 : m1 < 7
    · exact ⟨4, 3, by omega, by omega, check125_0_4⟩
    by_cases h7 : m1 < 10
    · exact ⟨7, 3, by omega, by omega, check125_0_7⟩
    by_cases h10 : m1 < 13
    · exact ⟨10, 3, by omega, by omega, check125_0_10⟩
    by_cases h13 : m1 < 16
    · exact ⟨13, 3, by omega, by omega, check125_0_13⟩
    by_cases h16 : m1 < 19
    · exact ⟨16, 3, by omega, by omega, check125_0_16⟩
    by_cases h19 : m1 < 22
    · exact ⟨19, 3, by omega, by omega, check125_0_19⟩
    by_cases h22 : m1 < 25
    · exact ⟨22, 3, by omega, by omega, check125_0_22⟩
    by_cases h25 : m1 < 28
    · exact ⟨25, 3, by omega, by omega, check125_0_25⟩
    by_cases h28 : m1 < 31
    · exact ⟨28, 3, by omega, by omega, check125_0_28⟩
    by_cases h31 : m1 < 34
    · exact ⟨31, 3, by omega, by omega, check125_0_31⟩
    by_cases h34 : m1 < 38
    · exact ⟨34, 4, by omega, by omega, check125_0_34⟩
    by_cases h38 : m1 < 42
    · exact ⟨38, 4, by omega, by omega, check125_0_38⟩
    by_cases h42 : m1 < 46
    · exact ⟨42, 4, by omega, by omega, check125_0_42⟩
    by_cases h46 : m1 < 50
    · exact ⟨46, 4, by omega, by omega, check125_0_46⟩
    by_cases h50 : m1 < 55
    · exact ⟨50, 5, by omega, by omega, check125_0_50⟩
    by_cases h55 : m1 < 60
    · exact ⟨55, 5, by omega, by omega, check125_0_55⟩
    by_cases h60 : m1 < 65
    · exact ⟨60, 5, by omega, by omega, check125_0_60⟩
    by_cases h65 : m1 < 71
    · exact ⟨65, 6, by omega, by omega, check125_0_65⟩
    by_cases h71 : m1 < 77
    · exact ⟨71, 6, by omega, by omega, check125_0_71⟩
    by_cases h77 : m1 < 84
    · exact ⟨77, 7, by omega, by omega, check125_0_77⟩
    by_cases h84 : m1 < 92
    · exact ⟨84, 8, by omega, by omega, check125_0_84⟩
    by_cases h92 : m1 < 102
    · exact ⟨92, 10, by omega, by omega, check125_0_92⟩
    by_cases h102 : m1 < 115
    · exact ⟨102, 13, by omega, by omega, check125_0_102⟩
    by_cases h115 : m1 < 135
    · exact ⟨115, 20, by omega, by omega, check125_0_115⟩
    exact ⟨135, 11, by omega, by omega, check125_0_135⟩

private theorem clear1 : QuadGroupCleared 125 154 25 147 1 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 141 at hm2
    by_cases h1 : m1 < 4
    · exact ⟨1, 3, by omega, by omega, check125_1_1⟩
    by_cases h4 : m1 < 7
    · exact ⟨4, 3, by omega, by omega, check125_1_4⟩
    by_cases h7 : m1 < 10
    · exact ⟨7, 3, by omega, by omega, check125_1_7⟩
    by_cases h10 : m1 < 13
    · exact ⟨10, 3, by omega, by omega, check125_1_10⟩
    by_cases h13 : m1 < 16
    · exact ⟨13, 3, by omega, by omega, check125_1_13⟩
    by_cases h16 : m1 < 19
    · exact ⟨16, 3, by omega, by omega, check125_1_16⟩
    by_cases h19 : m1 < 23
    · exact ⟨19, 4, by omega, by omega, check125_1_19⟩
    by_cases h23 : m1 < 27
    · exact ⟨23, 4, by omega, by omega, check125_1_23⟩
    by_cases h27 : m1 < 31
    · exact ⟨27, 4, by omega, by omega, check125_1_27⟩
    by_cases h31 : m1 < 35
    · exact ⟨31, 4, by omega, by omega, check125_1_31⟩
    by_cases h35 : m1 < 39
    · exact ⟨35, 4, by omega, by omega, check125_1_35⟩
    by_cases h39 : m1 < 44
    · exact ⟨39, 5, by omega, by omega, check125_1_39⟩
    by_cases h44 : m1 < 49
    · exact ⟨44, 5, by omega, by omega, check125_1_44⟩
    by_cases h49 : m1 < 54
    · exact ⟨49, 5, by omega, by omega, check125_1_49⟩
    by_cases h54 : m1 < 60
    · exact ⟨54, 6, by omega, by omega, check125_1_54⟩
    by_cases h60 : m1 < 66
    · exact ⟨60, 6, by omega, by omega, check125_1_60⟩
    by_cases h66 : m1 < 73
    · exact ⟨66, 7, by omega, by omega, check125_1_66⟩
    by_cases h73 : m1 < 81
    · exact ⟨73, 8, by omega, by omega, check125_1_73⟩
    by_cases h81 : m1 < 90
    · exact ⟨81, 9, by omega, by omega, check125_1_81⟩
    by_cases h90 : m1 < 101
    · exact ⟨90, 11, by omega, by omega, check125_1_90⟩
    by_cases h101 : m1 < 117
    · exact ⟨101, 16, by omega, by omega, check125_1_101⟩
    exact ⟨117, 24, by omega, by omega, check125_1_117⟩

private theorem clear2 : QuadGroupCleared 125 154 25 147 2 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 136 at hm2
    by_cases h1 : m1 < 4
    · exact ⟨1, 3, by omega, by omega, check125_2_1⟩
    by_cases h4 : m1 < 8
    · exact ⟨4, 4, by omega, by omega, check125_2_4⟩
    by_cases h8 : m1 < 12
    · exact ⟨8, 4, by omega, by omega, check125_2_8⟩
    by_cases h12 : m1 < 16
    · exact ⟨12, 4, by omega, by omega, check125_2_12⟩
    by_cases h16 : m1 < 20
    · exact ⟨16, 4, by omega, by omega, check125_2_16⟩
    by_cases h20 : m1 < 24
    · exact ⟨20, 4, by omega, by omega, check125_2_20⟩
    by_cases h24 : m1 < 28
    · exact ⟨24, 4, by omega, by omega, check125_2_24⟩
    by_cases h28 : m1 < 33
    · exact ⟨28, 5, by omega, by omega, check125_2_28⟩
    by_cases h33 : m1 < 38
    · exact ⟨33, 5, by omega, by omega, check125_2_33⟩
    by_cases h38 : m1 < 43
    · exact ⟨38, 5, by omega, by omega, check125_2_38⟩
    by_cases h43 : m1 < 49
    · exact ⟨43, 6, by omega, by omega, check125_2_43⟩
    by_cases h49 : m1 < 55
    · exact ⟨49, 6, by omega, by omega, check125_2_49⟩
    by_cases h55 : m1 < 62
    · exact ⟨55, 7, by omega, by omega, check125_2_55⟩
    by_cases h62 : m1 < 70
    · exact ⟨62, 8, by omega, by omega, check125_2_62⟩
    by_cases h70 : m1 < 79
    · exact ⟨70, 9, by omega, by omega, check125_2_70⟩
    by_cases h79 : m1 < 90
    · exact ⟨79, 11, by omega, by omega, check125_2_79⟩
    by_cases h90 : m1 < 104
    · exact ⟨90, 14, by omega, by omega, check125_2_90⟩
    by_cases h104 : m1 < 126
    · exact ⟨104, 22, by omega, by omega, check125_2_104⟩
    exact ⟨126, 10, by omega, by omega, check125_2_126⟩

private theorem clear3 : QuadGroupCleared 125 154 25 147 3 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 131 at hm2
    by_cases h1 : m1 < 5
    · exact ⟨1, 4, by omega, by omega, check125_3_1⟩
    by_cases h5 : m1 < 9
    · exact ⟨5, 4, by omega, by omega, check125_3_5⟩
    by_cases h9 : m1 < 13
    · exact ⟨9, 4, by omega, by omega, check125_3_9⟩
    by_cases h13 : m1 < 18
    · exact ⟨13, 5, by omega, by omega, check125_3_13⟩
    by_cases h18 : m1 < 23
    · exact ⟨18, 5, by omega, by omega, check125_3_18⟩
    by_cases h23 : m1 < 28
    · exact ⟨23, 5, by omega, by omega, check125_3_23⟩
    by_cases h28 : m1 < 34
    · exact ⟨28, 6, by omega, by omega, check125_3_28⟩
    by_cases h34 : m1 < 40
    · exact ⟨34, 6, by omega, by omega, check125_3_34⟩
    by_cases h40 : m1 < 47
    · exact ⟨40, 7, by omega, by omega, check125_3_40⟩
    by_cases h47 : m1 < 54
    · exact ⟨47, 7, by omega, by omega, check125_3_47⟩
    by_cases h54 : m1 < 62
    · exact ⟨54, 8, by omega, by omega, check125_3_54⟩
    by_cases h62 : m1 < 71
    · exact ⟨62, 9, by omega, by omega, check125_3_62⟩
    by_cases h71 : m1 < 82
    · exact ⟨71, 11, by omega, by omega, check125_3_71⟩
    by_cases h82 : m1 < 97
    · exact ⟨82, 15, by omega, by omega, check125_3_82⟩
    by_cases h97 : m1 < 120
    · exact ⟨97, 23, by omega, by omega, check125_3_97⟩
    exact ⟨120, 11, by omega, by omega, check125_3_120⟩

private theorem clear4 : QuadGroupCleared 125 154 25 147 4 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 126 at hm2
    by_cases h1 : m1 < 6
    · exact ⟨1, 5, by omega, by omega, check125_4_1⟩
    by_cases h6 : m1 < 11
    · exact ⟨6, 5, by omega, by omega, check125_4_6⟩
    by_cases h11 : m1 < 16
    · exact ⟨11, 5, by omega, by omega, check125_4_11⟩
    by_cases h16 : m1 < 22
    · exact ⟨16, 6, by omega, by omega, check125_4_16⟩
    by_cases h22 : m1 < 28
    · exact ⟨22, 6, by omega, by omega, check125_4_22⟩
    by_cases h28 : m1 < 35
    · exact ⟨28, 7, by omega, by omega, check125_4_28⟩
    by_cases h35 : m1 < 42
    · exact ⟨35, 7, by omega, by omega, check125_4_35⟩
    by_cases h42 : m1 < 50
    · exact ⟨42, 8, by omega, by omega, check125_4_42⟩
    by_cases h50 : m1 < 59
    · exact ⟨50, 9, by omega, by omega, check125_4_50⟩
    by_cases h59 : m1 < 70
    · exact ⟨59, 11, by omega, by omega, check125_4_59⟩
    by_cases h70 : m1 < 84
    · exact ⟨70, 14, by omega, by omega, check125_4_70⟩
    by_cases h84 : m1 < 103
    · exact ⟨84, 19, by omega, by omega, check125_4_84⟩
    exact ⟨103, 23, by omega, by omega, check125_4_103⟩

private theorem clear5 : QuadGroupCleared 125 154 25 147 5 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 121 at hm2
    by_cases h1 : m1 < 7
    · exact ⟨1, 6, by omega, by omega, check125_5_1⟩
    by_cases h7 : m1 < 13
    · exact ⟨7, 6, by omega, by omega, check125_5_7⟩
    by_cases h13 : m1 < 19
    · exact ⟨13, 6, by omega, by omega, check125_5_13⟩
    by_cases h19 : m1 < 26
    · exact ⟨19, 7, by omega, by omega, check125_5_19⟩
    by_cases h26 : m1 < 34
    · exact ⟨26, 8, by omega, by omega, check125_5_26⟩
    by_cases h34 : m1 < 43
    · exact ⟨34, 9, by omega, by omega, check125_5_34⟩
    by_cases h43 : m1 < 53
    · exact ⟨43, 10, by omega, by omega, check125_5_43⟩
    by_cases h53 : m1 < 65
    · exact ⟨53, 12, by omega, by omega, check125_5_53⟩
    by_cases h65 : m1 < 80
    · exact ⟨65, 15, by omega, by omega, check125_5_65⟩
    by_cases h80 : m1 < 102
    · exact ⟨80, 22, by omega, by omega, check125_5_80⟩
    exact ⟨102, 19, by omega, by omega, check125_5_102⟩

private theorem clear6 : QuadGroupCleared 125 154 25 147 6 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 116 at hm2
    by_cases h1 : m1 < 8
    · exact ⟨1, 7, by omega, by omega, check125_6_1⟩
    by_cases h8 : m1 < 15
    · exact ⟨8, 7, by omega, by omega, check125_6_8⟩
    by_cases h15 : m1 < 23
    · exact ⟨15, 8, by omega, by omega, check125_6_15⟩
    by_cases h23 : m1 < 32
    · exact ⟨23, 9, by omega, by omega, check125_6_23⟩
    by_cases h32 : m1 < 42
    · exact ⟨32, 10, by omega, by omega, check125_6_32⟩
    by_cases h42 : m1 < 54
    · exact ⟨42, 12, by omega, by omega, check125_6_42⟩
    by_cases h54 : m1 < 69
    · exact ⟨54, 15, by omega, by omega, check125_6_54⟩
    by_cases h69 : m1 < 90
    · exact ⟨69, 21, by omega, by omega, check125_6_69⟩
    exact ⟨90, 26, by omega, by omega, check125_6_90⟩

private theorem clear7 : QuadGroupCleared 125 154 25 147 7 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 111 at hm2
    by_cases h1 : m1 < 9
    · exact ⟨1, 8, by omega, by omega, check125_7_1⟩
    by_cases h9 : m1 < 18
    · exact ⟨9, 9, by omega, by omega, check125_7_9⟩
    by_cases h18 : m1 < 28
    · exact ⟨18, 10, by omega, by omega, check125_7_18⟩
    by_cases h28 : m1 < 39
    · exact ⟨28, 11, by omega, by omega, check125_7_28⟩
    by_cases h39 : m1 < 53
    · exact ⟨39, 14, by omega, by omega, check125_7_39⟩
    by_cases h53 : m1 < 71
    · exact ⟨53, 18, by omega, by omega, check125_7_53⟩
    by_cases h71 : m1 < 100
    · exact ⟨71, 29, by omega, by omega, check125_7_71⟩
    exact ⟨100, 11, by omega, by omega, check125_7_100⟩

private theorem clear8 : QuadGroupCleared 125 154 25 147 8 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 106 at hm2
    by_cases h1 : m1 < 10
    · exact ⟨1, 9, by omega, by omega, check125_8_1⟩
    by_cases h10 : m1 < 21
    · exact ⟨10, 11, by omega, by omega, check125_8_10⟩
    by_cases h21 : m1 < 33
    · exact ⟨21, 12, by omega, by omega, check125_8_21⟩
    by_cases h33 : m1 < 48
    · exact ⟨33, 15, by omega, by omega, check125_8_33⟩
    by_cases h48 : m1 < 68
    · exact ⟨48, 20, by omega, by omega, check125_8_48⟩
    by_cases h68 : m1 < 102
    · exact ⟨68, 34, by omega, by omega, check125_8_68⟩
    exact ⟨102, 4, by omega, by omega, check125_8_102⟩

private theorem clear9 : QuadGroupCleared 125 154 25 147 9 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 101 at hm2
    by_cases h1 : m1 < 12
    · exact ⟨1, 11, by omega, by omega, check125_9_1⟩
    by_cases h12 : m1 < 25
    · exact ⟨12, 13, by omega, by omega, check125_9_12⟩
    by_cases h25 : m1 < 41
    · exact ⟨25, 16, by omega, by omega, check125_9_25⟩
    by_cases h41 : m1 < 63
    · exact ⟨41, 22, by omega, by omega, check125_9_41⟩
    exact ⟨63, 38, by omega, by omega, check125_9_63⟩

private theorem clear10 : QuadGroupCleared 125 154 25 147 10 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 96 at hm2
    by_cases h1 : m1 < 15
    · exact ⟨1, 14, by omega, by omega, check125_10_1⟩
    by_cases h15 : m1 < 32
    · exact ⟨15, 17, by omega, by omega, check125_10_15⟩
    by_cases h32 : m1 < 55
    · exact ⟨32, 23, by omega, by omega, check125_10_32⟩
    by_cases h55 : m1 < 95
    · exact ⟨55, 40, by omega, by omega, check125_10_55⟩
    exact ⟨95, 1, by omega, by omega, check125_10_95⟩

private theorem clear11 : QuadGroupCleared 125 154 25 147 11 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 91 at hm2
    by_cases h1 : m1 < 18
    · exact ⟨1, 17, by omega, by omega, check125_11_1⟩
    by_cases h18 : m1 < 40
    · exact ⟨18, 22, by omega, by omega, check125_11_18⟩
    by_cases h40 : m1 < 75
    · exact ⟨40, 35, by omega, by omega, check125_11_40⟩
    exact ⟨75, 16, by omega, by omega, check125_11_75⟩

private theorem clear12 : QuadGroupCleared 125 154 25 147 12 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 86 at hm2
    by_cases h1 : m1 < 22
    · exact ⟨1, 21, by omega, by omega, check125_12_1⟩
    by_cases h22 : m1 < 52
    · exact ⟨22, 30, by omega, by omega, check125_12_22⟩
    exact ⟨52, 34, by omega, by omega, check125_12_52⟩

private theorem clear13 : QuadGroupCleared 125 154 25 147 13 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 81 at hm2
    by_cases h1 : m1 < 28
    · exact ⟨1, 27, by omega, by omega, check125_13_1⟩
    by_cases h28 : m1 < 73
    · exact ⟨28, 45, by omega, by omega, check125_13_28⟩
    exact ⟨73, 8, by omega, by omega, check125_13_73⟩

private theorem clear14 : QuadGroupCleared 125 154 25 147 14 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 76 at hm2
    by_cases h1 : m1 < 35
    · exact ⟨1, 34, by omega, by omega, check125_14_1⟩
    exact ⟨35, 41, by omega, by omega, check125_14_35⟩

private theorem clear15 : QuadGroupCleared 125 154 25 147 15 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 71 at hm2
    by_cases h1 : m1 < 45
    · exact ⟨1, 44, by omega, by omega, check125_15_1⟩
    exact ⟨45, 26, by omega, by omega, check125_15_45⟩

private theorem clear16 : QuadGroupCleared 125 154 25 147 16 :=
  quadGroupCleared_of_slices (L:=14) (by decide) (by decide +kernel) fun m1 hm1 hm2 => by
    change m1 < 66 at hm2
    by_cases h1 : m1 < 59
    · exact ⟨1, 58, by omega, by omega, check125_16_1⟩
    exact ⟨59, 7, by omega, by omega, check125_16_59⟩

theorem upper125 : Cap 4 125 153 := by
  have t : Cap 3 125 147 := fun x hx hs =>
    Top2p.cap3_of_upper WindowTriple.tight131 x hx (hs.trans (by decide : (2:ℕ)^125 < 2^131))
  refine certify_cap4_of_groups (by decide : 0 < 25) t ?_
  intro i hi
  interval_cases i
  · exact clear0
  · exact clear1
  · exact clear2
  · exact clear3
  · exact clear4
  · exact clear5
  · exact clear6
  · exact clear7
  · exact clear8
  · exact clear9
  · exact clear10
  · exact clear11
  · exact clear12
  · exact clear13
  · exact clear14
  · exact clear15
  · exact clear16
  · exact quadGroupCleared_of_rect (by decide) check125_17
  · exact quadGroupCleared_of_rect (by decide) check125_18
  · exact quadGroupCleared_of_rect (by decide) check125_19
  · exact quadGroupCleared_of_rect (by decide) check125_20
  · exact quadGroupCleared_of_rect (by decide) check125_21
  · exact quadGroupCleared_of_rect (by decide) check125_22
  · exact quadGroupCleared_of_rect (by decide) check125_23
  · exact quadGroupCleared_of_rect (by decide) check125_24

#print axioms upper125
end DualQuad

namespace Suffix
open Cycles Terras DualQuad

theorem runs_ge_87_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 87 ≤ runs p x :=
  dual38 upper74 upper125 hx hp hc hnt

theorem runs_ge_130_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 130 ≤ runs p x :=
  dual71 upper74 upper125 hx hp hc hreach hnt

#print axioms runs_ge_87_at_38
#print axioms runs_ge_130_at_71
end Suffix
