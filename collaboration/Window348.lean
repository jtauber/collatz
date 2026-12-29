import WindowCheck

/-! Three consecutive runs starting below 2^348 have at most 372
odd steps. Split the raw checks so kernel memory can be reclaimed. -/
namespace WindowTriple
set_option maxHeartbeats 130000000
set_option exponentiation.threshold 1500000
set_option maxRecDepth 15000

theorem stitch {f : ℕ → Bool} {i : ℕ} (a : f i = true)
    (b : (List.range i).all f = true) : (List.range (i+1)).all f = true := by
  rw [List.range_succ,List.all_append,b]
  simpa using a

theorem pair348 : FullModulus.checkPair 348 360 = true := by decide +kernel

private theorem g348_0 : group 348 373 13 70 359 0 = true := by decide +kernel
private theorem g348_1 : group 348 373 13 70 359 1 = true := by decide +kernel
private theorem g348_2 : group 348 373 13 70 359 2 = true := by decide +kernel
private theorem g348_3 : group 348 373 13 70 359 3 = true := by decide +kernel
private theorem g348_4 : group 348 373 13 70 359 4 = true := by decide +kernel
private theorem g348_5 : group 348 373 13 70 359 5 = true := by decide +kernel
private theorem g348_6 : group 348 373 13 70 359 6 = true := by decide +kernel
private theorem g348_7 : group 348 373 13 70 359 7 = true := by decide +kernel
private theorem g348_8 : group 348 373 13 70 359 8 = true := by decide +kernel
private theorem g348_9 : group 348 373 13 70 359 9 = true := by decide +kernel
private theorem g348_10 : group 348 373 13 70 359 10 = true := by decide +kernel
private theorem g348_11 : group 348 373 13 70 359 11 = true := by decide +kernel
private theorem g348_12 : group 348 373 13 70 359 12 = true := by decide +kernel
private theorem g348_13 : group 348 373 13 70 359 13 = true := by decide +kernel
private theorem g348_14 : group 348 373 13 70 359 14 = true := by decide +kernel
private theorem g348_15 : group 348 373 13 70 359 15 = true := by decide +kernel
private theorem g348_16 : group 348 373 13 70 359 16 = true := by decide +kernel
private theorem g348_17 : group 348 373 13 70 359 17 = true := by decide +kernel
private theorem g348_18 : group 348 373 13 70 359 18 = true := by decide +kernel
private theorem g348_19 : group 348 373 13 70 359 19 = true := by decide +kernel
private theorem g348_20 : group 348 373 13 70 359 20 = true := by decide +kernel
private theorem g348_21 : group 348 373 13 70 359 21 = true := by decide +kernel
private theorem g348_22 : group 348 373 13 70 359 22 = true := by decide +kernel
private theorem g348_23 : group 348 373 13 70 359 23 = true := by decide +kernel
private theorem g348_24 : group 348 373 13 70 359 24 = true := by decide +kernel
private theorem g348_25 : group 348 373 13 70 359 25 = true := by decide +kernel
private theorem g348_26 : group 348 373 13 70 359 26 = true := by decide +kernel
private theorem g348_27 : group 348 373 13 70 359 27 = true := by decide +kernel
private theorem g348_28 : group 348 373 13 70 359 28 = true := by decide +kernel
private theorem g348_29 : group 348 373 13 70 359 29 = true := by decide +kernel
private theorem g348_30 : group 348 373 13 70 359 30 = true := by decide +kernel
private theorem g348_31 : group 348 373 13 70 359 31 = true := by decide +kernel
private theorem g348_32 : group 348 373 13 70 359 32 = true := by decide +kernel
private theorem g348_33 : group 348 373 13 70 359 33 = true := by decide +kernel
private theorem g348_34 : group 348 373 13 70 359 34 = true := by decide +kernel
private theorem g348_35 : group 348 373 13 70 359 35 = true := by decide +kernel
private theorem g348_36 : group 348 373 13 70 359 36 = true := by decide +kernel
private theorem g348_37 : group 348 373 13 70 359 37 = true := by decide +kernel
private theorem g348_38 : group 348 373 13 70 359 38 = true := by decide +kernel
private theorem g348_39 : group 348 373 13 70 359 39 = true := by decide +kernel
private theorem g348_40 : group 348 373 13 70 359 40 = true := by decide +kernel
private theorem g348_41 : group 348 373 13 70 359 41 = true := by decide +kernel
private theorem g348_42 : group 348 373 13 70 359 42 = true := by decide +kernel
private theorem g348_43 : group 348 373 13 70 359 43 = true := by decide +kernel
private theorem g348_44 : group 348 373 13 70 359 44 = true := by decide +kernel
private theorem g348_45 : group 348 373 13 70 359 45 = true := by decide +kernel
private theorem g348_46 : group 348 373 13 70 359 46 = true := by decide +kernel
private theorem g348_47 : group 348 373 13 70 359 47 = true := by decide +kernel
private theorem g348_48 : group 348 373 13 70 359 48 = true := by decide +kernel
private theorem g348_49 : group 348 373 13 70 359 49 = true := by decide +kernel
private theorem g348_50 : group 348 373 13 70 359 50 = true := by decide +kernel
private theorem g348_51 : group 348 373 13 70 359 51 = true := by decide +kernel
private theorem g348_52 : group 348 373 13 70 359 52 = true := by decide +kernel
private theorem g348_53 : group 348 373 13 70 359 53 = true := by decide +kernel
private theorem g348_54 : group 348 373 13 70 359 54 = true := by decide +kernel
private theorem g348_55 : group 348 373 13 70 359 55 = true := by decide +kernel
private theorem g348_56 : group 348 373 13 70 359 56 = true := by decide +kernel
private theorem g348_57 : group 348 373 13 70 359 57 = true := by decide +kernel
private theorem g348_58 : group 348 373 13 70 359 58 = true := by decide +kernel
private theorem g348_59 : group 348 373 13 70 359 59 = true := by decide +kernel
private theorem g348_60 : group 348 373 13 70 359 60 = true := by decide +kernel
private theorem g348_61 : group 348 373 13 70 359 61 = true := by decide +kernel
private theorem g348_62 : group 348 373 13 70 359 62 = true := by decide +kernel
private theorem g348_63 : group 348 373 13 70 359 63 = true := by decide +kernel
private theorem g348_64 : group 348 373 13 70 359 64 = true := by decide +kernel
private theorem g348_65 : group 348 373 13 70 359 65 = true := by decide +kernel
private theorem g348_66 : group 348 373 13 70 359 66 = true := by decide +kernel
private theorem g348_67 : group 348 373 13 70 359 67 = true := by decide +kernel
private theorem g348_68 : group 348 373 13 70 359 68 = true := by decide +kernel
private theorem g348_69 : group 348 373 13 70 359 69 = true := by decide +kernel

theorem table348 : (List.range 70).all (group 348 373 13 70 359) = true := by
  refine stitch g348_69 ?_
  refine stitch g348_68 ?_
  refine stitch g348_67 ?_
  refine stitch g348_66 ?_
  refine stitch g348_65 ?_
  refine stitch g348_64 ?_
  refine stitch g348_63 ?_
  refine stitch g348_62 ?_
  refine stitch g348_61 ?_
  refine stitch g348_60 ?_
  refine stitch g348_59 ?_
  refine stitch g348_58 ?_
  refine stitch g348_57 ?_
  refine stitch g348_56 ?_
  refine stitch g348_55 ?_
  refine stitch g348_54 ?_
  refine stitch g348_53 ?_
  refine stitch g348_52 ?_
  refine stitch g348_51 ?_
  refine stitch g348_50 ?_
  refine stitch g348_49 ?_
  refine stitch g348_48 ?_
  refine stitch g348_47 ?_
  refine stitch g348_46 ?_
  refine stitch g348_45 ?_
  refine stitch g348_44 ?_
  refine stitch g348_43 ?_
  refine stitch g348_42 ?_
  refine stitch g348_41 ?_
  refine stitch g348_40 ?_
  refine stitch g348_39 ?_
  refine stitch g348_38 ?_
  refine stitch g348_37 ?_
  refine stitch g348_36 ?_
  refine stitch g348_35 ?_
  refine stitch g348_34 ?_
  refine stitch g348_33 ?_
  refine stitch g348_32 ?_
  refine stitch g348_31 ?_
  refine stitch g348_30 ?_
  refine stitch g348_29 ?_
  refine stitch g348_28 ?_
  refine stitch g348_27 ?_
  refine stitch g348_26 ?_
  refine stitch g348_25 ?_
  refine stitch g348_24 ?_
  refine stitch g348_23 ?_
  refine stitch g348_22 ?_
  refine stitch g348_21 ?_
  refine stitch g348_20 ?_
  refine stitch g348_19 ?_
  refine stitch g348_18 ?_
  refine stitch g348_17 ?_
  refine stitch g348_16 ?_
  refine stitch g348_15 ?_
  refine stitch g348_14 ?_
  refine stitch g348_13 ?_
  refine stitch g348_12 ?_
  refine stitch g348_11 ?_
  refine stitch g348_10 ?_
  refine stitch g348_9 ?_
  refine stitch g348_8 ?_
  refine stitch g348_7 ?_
  refine stitch g348_6 ?_
  refine stitch g348_5 ?_
  refine stitch g348_4 ?_
  refine stitch g348_3 ?_
  refine stitch g348_2 ?_
  refine stitch g348_1 ?_
  refine stitch g348_0 ?_
  rfl

#print axioms table348
end WindowTriple
