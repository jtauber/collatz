import Window348

/-! Three consecutive runs starting below 2^563 have at most 589
odd steps. Split the raw checks so kernel memory can be reclaimed. -/
namespace WindowTriple
set_option maxHeartbeats 130000000
set_option exponentiation.threshold 1500000
set_option maxRecDepth 15000

theorem pair563 : FullModulus.checkPair 563 579 = true := by decide +kernel

private theorem g563_0 : group 563 590 14 113 578 0 = true := by decide +kernel
private theorem g563_1 : group 563 590 14 113 578 1 = true := by decide +kernel
private theorem g563_2 : group 563 590 14 113 578 2 = true := by decide +kernel
private theorem g563_3 : group 563 590 14 113 578 3 = true := by decide +kernel
private theorem g563_4 : group 563 590 14 113 578 4 = true := by decide +kernel
private theorem g563_5 : group 563 590 14 113 578 5 = true := by decide +kernel
private theorem g563_6 : group 563 590 14 113 578 6 = true := by decide +kernel
private theorem g563_7 : group 563 590 14 113 578 7 = true := by decide +kernel
private theorem g563_8 : group 563 590 14 113 578 8 = true := by decide +kernel
private theorem g563_9 : group 563 590 14 113 578 9 = true := by decide +kernel
private theorem g563_10 : group 563 590 14 113 578 10 = true := by decide +kernel
private theorem g563_11 : group 563 590 14 113 578 11 = true := by decide +kernel
private theorem g563_12 : group 563 590 14 113 578 12 = true := by decide +kernel
private theorem g563_13 : group 563 590 14 113 578 13 = true := by decide +kernel
private theorem g563_14 : group 563 590 14 113 578 14 = true := by decide +kernel
private theorem g563_15 : group 563 590 14 113 578 15 = true := by decide +kernel
private theorem g563_16 : group 563 590 14 113 578 16 = true := by decide +kernel
private theorem g563_17 : group 563 590 14 113 578 17 = true := by decide +kernel
private theorem g563_18 : group 563 590 14 113 578 18 = true := by decide +kernel
private theorem g563_19 : group 563 590 14 113 578 19 = true := by decide +kernel
private theorem g563_20 : group 563 590 14 113 578 20 = true := by decide +kernel
private theorem g563_21 : group 563 590 14 113 578 21 = true := by decide +kernel
private theorem g563_22 : group 563 590 14 113 578 22 = true := by decide +kernel
private theorem g563_23 : group 563 590 14 113 578 23 = true := by decide +kernel
private theorem g563_24 : group 563 590 14 113 578 24 = true := by decide +kernel
private theorem g563_25 : group 563 590 14 113 578 25 = true := by decide +kernel
private theorem g563_26 : group 563 590 14 113 578 26 = true := by decide +kernel
private theorem g563_27 : group 563 590 14 113 578 27 = true := by decide +kernel
private theorem g563_28 : group 563 590 14 113 578 28 = true := by decide +kernel
private theorem g563_29 : group 563 590 14 113 578 29 = true := by decide +kernel
private theorem g563_30 : group 563 590 14 113 578 30 = true := by decide +kernel
private theorem g563_31 : group 563 590 14 113 578 31 = true := by decide +kernel
private theorem g563_32 : group 563 590 14 113 578 32 = true := by decide +kernel
private theorem g563_33 : group 563 590 14 113 578 33 = true := by decide +kernel
private theorem g563_34 : group 563 590 14 113 578 34 = true := by decide +kernel
private theorem g563_35 : group 563 590 14 113 578 35 = true := by decide +kernel
private theorem g563_36 : group 563 590 14 113 578 36 = true := by decide +kernel
private theorem g563_37 : group 563 590 14 113 578 37 = true := by decide +kernel
private theorem g563_38 : group 563 590 14 113 578 38 = true := by decide +kernel
private theorem g563_39 : group 563 590 14 113 578 39 = true := by decide +kernel
private theorem g563_40 : group 563 590 14 113 578 40 = true := by decide +kernel
private theorem g563_41 : group 563 590 14 113 578 41 = true := by decide +kernel
private theorem g563_42 : group 563 590 14 113 578 42 = true := by decide +kernel
private theorem g563_43 : group 563 590 14 113 578 43 = true := by decide +kernel
private theorem g563_44 : group 563 590 14 113 578 44 = true := by decide +kernel
private theorem g563_45 : group 563 590 14 113 578 45 = true := by decide +kernel
private theorem g563_46 : group 563 590 14 113 578 46 = true := by decide +kernel
private theorem g563_47 : group 563 590 14 113 578 47 = true := by decide +kernel
private theorem g563_48 : group 563 590 14 113 578 48 = true := by decide +kernel
private theorem g563_49 : group 563 590 14 113 578 49 = true := by decide +kernel
private theorem g563_50 : group 563 590 14 113 578 50 = true := by decide +kernel
private theorem g563_51 : group 563 590 14 113 578 51 = true := by decide +kernel
private theorem g563_52 : group 563 590 14 113 578 52 = true := by decide +kernel
private theorem g563_53 : group 563 590 14 113 578 53 = true := by decide +kernel
private theorem g563_54 : group 563 590 14 113 578 54 = true := by decide +kernel
private theorem g563_55 : group 563 590 14 113 578 55 = true := by decide +kernel
private theorem g563_56 : group 563 590 14 113 578 56 = true := by decide +kernel
private theorem g563_57 : group 563 590 14 113 578 57 = true := by decide +kernel
private theorem g563_58 : group 563 590 14 113 578 58 = true := by decide +kernel
private theorem g563_59 : group 563 590 14 113 578 59 = true := by decide +kernel
private theorem g563_60 : group 563 590 14 113 578 60 = true := by decide +kernel
private theorem g563_61 : group 563 590 14 113 578 61 = true := by decide +kernel
private theorem g563_62 : group 563 590 14 113 578 62 = true := by decide +kernel
private theorem g563_63 : group 563 590 14 113 578 63 = true := by decide +kernel
private theorem g563_64 : group 563 590 14 113 578 64 = true := by decide +kernel
private theorem g563_65 : group 563 590 14 113 578 65 = true := by decide +kernel
private theorem g563_66 : group 563 590 14 113 578 66 = true := by decide +kernel
private theorem g563_67 : group 563 590 14 113 578 67 = true := by decide +kernel
private theorem g563_68 : group 563 590 14 113 578 68 = true := by decide +kernel
private theorem g563_69 : group 563 590 14 113 578 69 = true := by decide +kernel
private theorem g563_70 : group 563 590 14 113 578 70 = true := by decide +kernel
private theorem g563_71 : group 563 590 14 113 578 71 = true := by decide +kernel
private theorem g563_72 : group 563 590 14 113 578 72 = true := by decide +kernel
private theorem g563_73 : group 563 590 14 113 578 73 = true := by decide +kernel
private theorem g563_74 : group 563 590 14 113 578 74 = true := by decide +kernel
private theorem g563_75 : group 563 590 14 113 578 75 = true := by decide +kernel
private theorem g563_76 : group 563 590 14 113 578 76 = true := by decide +kernel
private theorem g563_77 : group 563 590 14 113 578 77 = true := by decide +kernel
private theorem g563_78 : group 563 590 14 113 578 78 = true := by decide +kernel
private theorem g563_79 : group 563 590 14 113 578 79 = true := by decide +kernel
private theorem g563_80 : group 563 590 14 113 578 80 = true := by decide +kernel
private theorem g563_81 : group 563 590 14 113 578 81 = true := by decide +kernel
private theorem g563_82 : group 563 590 14 113 578 82 = true := by decide +kernel
private theorem g563_83 : group 563 590 14 113 578 83 = true := by decide +kernel
private theorem g563_84 : group 563 590 14 113 578 84 = true := by decide +kernel
private theorem g563_85 : group 563 590 14 113 578 85 = true := by decide +kernel
private theorem g563_86 : group 563 590 14 113 578 86 = true := by decide +kernel
private theorem g563_87 : group 563 590 14 113 578 87 = true := by decide +kernel
private theorem g563_88 : group 563 590 14 113 578 88 = true := by decide +kernel
private theorem g563_89 : group 563 590 14 113 578 89 = true := by decide +kernel
private theorem g563_90 : group 563 590 14 113 578 90 = true := by decide +kernel
private theorem g563_91 : group 563 590 14 113 578 91 = true := by decide +kernel
private theorem g563_92 : group 563 590 14 113 578 92 = true := by decide +kernel
private theorem g563_93 : group 563 590 14 113 578 93 = true := by decide +kernel
private theorem g563_94 : group 563 590 14 113 578 94 = true := by decide +kernel
private theorem g563_95 : group 563 590 14 113 578 95 = true := by decide +kernel
private theorem g563_96 : group 563 590 14 113 578 96 = true := by decide +kernel
private theorem g563_97 : group 563 590 14 113 578 97 = true := by decide +kernel
private theorem g563_98 : group 563 590 14 113 578 98 = true := by decide +kernel
private theorem g563_99 : group 563 590 14 113 578 99 = true := by decide +kernel
private theorem g563_100 : group 563 590 14 113 578 100 = true := by decide +kernel
private theorem g563_101 : group 563 590 14 113 578 101 = true := by decide +kernel
private theorem g563_102 : group 563 590 14 113 578 102 = true := by decide +kernel
private theorem g563_103 : group 563 590 14 113 578 103 = true := by decide +kernel
private theorem g563_104 : group 563 590 14 113 578 104 = true := by decide +kernel
private theorem g563_105 : group 563 590 14 113 578 105 = true := by decide +kernel
private theorem g563_106 : group 563 590 14 113 578 106 = true := by decide +kernel
private theorem g563_107 : group 563 590 14 113 578 107 = true := by decide +kernel
private theorem g563_108 : group 563 590 14 113 578 108 = true := by decide +kernel
private theorem g563_109 : group 563 590 14 113 578 109 = true := by decide +kernel
private theorem g563_110 : group 563 590 14 113 578 110 = true := by decide +kernel
private theorem g563_111 : group 563 590 14 113 578 111 = true := by decide +kernel
private theorem g563_112 : group 563 590 14 113 578 112 = true := by decide +kernel

theorem table563 : (List.range 113).all (group 563 590 14 113 578) = true := by
  refine stitch g563_112 ?_
  refine stitch g563_111 ?_
  refine stitch g563_110 ?_
  refine stitch g563_109 ?_
  refine stitch g563_108 ?_
  refine stitch g563_107 ?_
  refine stitch g563_106 ?_
  refine stitch g563_105 ?_
  refine stitch g563_104 ?_
  refine stitch g563_103 ?_
  refine stitch g563_102 ?_
  refine stitch g563_101 ?_
  refine stitch g563_100 ?_
  refine stitch g563_99 ?_
  refine stitch g563_98 ?_
  refine stitch g563_97 ?_
  refine stitch g563_96 ?_
  refine stitch g563_95 ?_
  refine stitch g563_94 ?_
  refine stitch g563_93 ?_
  refine stitch g563_92 ?_
  refine stitch g563_91 ?_
  refine stitch g563_90 ?_
  refine stitch g563_89 ?_
  refine stitch g563_88 ?_
  refine stitch g563_87 ?_
  refine stitch g563_86 ?_
  refine stitch g563_85 ?_
  refine stitch g563_84 ?_
  refine stitch g563_83 ?_
  refine stitch g563_82 ?_
  refine stitch g563_81 ?_
  refine stitch g563_80 ?_
  refine stitch g563_79 ?_
  refine stitch g563_78 ?_
  refine stitch g563_77 ?_
  refine stitch g563_76 ?_
  refine stitch g563_75 ?_
  refine stitch g563_74 ?_
  refine stitch g563_73 ?_
  refine stitch g563_72 ?_
  refine stitch g563_71 ?_
  refine stitch g563_70 ?_
  refine stitch g563_69 ?_
  refine stitch g563_68 ?_
  refine stitch g563_67 ?_
  refine stitch g563_66 ?_
  refine stitch g563_65 ?_
  refine stitch g563_64 ?_
  refine stitch g563_63 ?_
  refine stitch g563_62 ?_
  refine stitch g563_61 ?_
  refine stitch g563_60 ?_
  refine stitch g563_59 ?_
  refine stitch g563_58 ?_
  refine stitch g563_57 ?_
  refine stitch g563_56 ?_
  refine stitch g563_55 ?_
  refine stitch g563_54 ?_
  refine stitch g563_53 ?_
  refine stitch g563_52 ?_
  refine stitch g563_51 ?_
  refine stitch g563_50 ?_
  refine stitch g563_49 ?_
  refine stitch g563_48 ?_
  refine stitch g563_47 ?_
  refine stitch g563_46 ?_
  refine stitch g563_45 ?_
  refine stitch g563_44 ?_
  refine stitch g563_43 ?_
  refine stitch g563_42 ?_
  refine stitch g563_41 ?_
  refine stitch g563_40 ?_
  refine stitch g563_39 ?_
  refine stitch g563_38 ?_
  refine stitch g563_37 ?_
  refine stitch g563_36 ?_
  refine stitch g563_35 ?_
  refine stitch g563_34 ?_
  refine stitch g563_33 ?_
  refine stitch g563_32 ?_
  refine stitch g563_31 ?_
  refine stitch g563_30 ?_
  refine stitch g563_29 ?_
  refine stitch g563_28 ?_
  refine stitch g563_27 ?_
  refine stitch g563_26 ?_
  refine stitch g563_25 ?_
  refine stitch g563_24 ?_
  refine stitch g563_23 ?_
  refine stitch g563_22 ?_
  refine stitch g563_21 ?_
  refine stitch g563_20 ?_
  refine stitch g563_19 ?_
  refine stitch g563_18 ?_
  refine stitch g563_17 ?_
  refine stitch g563_16 ?_
  refine stitch g563_15 ?_
  refine stitch g563_14 ?_
  refine stitch g563_13 ?_
  refine stitch g563_12 ?_
  refine stitch g563_11 ?_
  refine stitch g563_10 ?_
  refine stitch g563_9 ?_
  refine stitch g563_8 ?_
  refine stitch g563_7 ?_
  refine stitch g563_6 ?_
  refine stitch g563_5 ?_
  refine stitch g563_4 ?_
  refine stitch g563_3 ?_
  refine stitch g563_2 ?_
  refine stitch g563_1 ?_
  refine stitch g563_0 ?_
  rfl

#print axioms table563
end WindowTriple
