import Window348

/-! Three consecutive runs starting below 2^131 have at most 147
odd steps. Split the raw checks so kernel memory can be reclaimed. -/
namespace WindowTriple
set_option maxHeartbeats 130000000
set_option exponentiation.threshold 1500000
set_option maxRecDepth 15000

theorem pair131 : FullModulus.checkPair 131 143 = true := by decide +kernel

private theorem g131_0 : group 131 148 13 44 142 0 = true := by decide +kernel
private theorem g131_1 : group 131 148 13 44 142 1 = true := by decide +kernel
private theorem g131_2 : group 131 148 13 44 142 2 = true := by decide +kernel
private theorem g131_3 : group 131 148 13 44 142 3 = true := by decide +kernel
private theorem g131_4 : group 131 148 13 44 142 4 = true := by decide +kernel
private theorem g131_5 : group 131 148 13 44 142 5 = true := by decide +kernel
private theorem g131_6 : group 131 148 13 44 142 6 = true := by decide +kernel
private theorem g131_7 : group 131 148 13 44 142 7 = true := by decide +kernel
private theorem g131_8 : group 131 148 13 44 142 8 = true := by decide +kernel
private theorem g131_9 : group 131 148 13 44 142 9 = true := by decide +kernel
private theorem g131_10 : group 131 148 13 44 142 10 = true := by decide +kernel
private theorem g131_11 : group 131 148 13 44 142 11 = true := by decide +kernel
private theorem g131_12 : group 131 148 13 44 142 12 = true := by decide +kernel
private theorem g131_13 : group 131 148 13 44 142 13 = true := by decide +kernel
private theorem g131_14 : group 131 148 13 44 142 14 = true := by decide +kernel
private theorem g131_15 : group 131 148 13 44 142 15 = true := by decide +kernel
private theorem g131_16 : group 131 148 13 44 142 16 = true := by decide +kernel
private theorem g131_17 : group 131 148 13 44 142 17 = true := by decide +kernel
private theorem g131_18 : group 131 148 13 44 142 18 = true := by decide +kernel
private theorem g131_19 : group 131 148 13 44 142 19 = true := by decide +kernel
private theorem g131_20 : group 131 148 13 44 142 20 = true := by decide +kernel
private theorem g131_21 : group 131 148 13 44 142 21 = true := by decide +kernel
private theorem g131_22 : group 131 148 13 44 142 22 = true := by decide +kernel
private theorem g131_23 : group 131 148 13 44 142 23 = true := by decide +kernel
private theorem g131_24 : group 131 148 13 44 142 24 = true := by decide +kernel
private theorem g131_25 : group 131 148 13 44 142 25 = true := by decide +kernel
private theorem g131_26 : group 131 148 13 44 142 26 = true := by decide +kernel
private theorem g131_27 : group 131 148 13 44 142 27 = true := by decide +kernel
private theorem g131_28 : group 131 148 13 44 142 28 = true := by decide +kernel
private theorem g131_29 : group 131 148 13 44 142 29 = true := by decide +kernel
private theorem g131_30 : group 131 148 13 44 142 30 = true := by decide +kernel
private theorem g131_31 : group 131 148 13 44 142 31 = true := by decide +kernel
private theorem g131_32 : group 131 148 13 44 142 32 = true := by decide +kernel
private theorem g131_33 : group 131 148 13 44 142 33 = true := by decide +kernel
private theorem g131_34 : group 131 148 13 44 142 34 = true := by decide +kernel
private theorem g131_35 : group 131 148 13 44 142 35 = true := by decide +kernel
private theorem g131_36 : group 131 148 13 44 142 36 = true := by decide +kernel
private theorem g131_37 : group 131 148 13 44 142 37 = true := by decide +kernel
private theorem g131_38 : group 131 148 13 44 142 38 = true := by decide +kernel
private theorem g131_39 : group 131 148 13 44 142 39 = true := by decide +kernel
private theorem g131_40 : group 131 148 13 44 142 40 = true := by decide +kernel
private theorem g131_41 : group 131 148 13 44 142 41 = true := by decide +kernel
private theorem g131_42 : group 131 148 13 44 142 42 = true := by decide +kernel
private theorem g131_43 : group 131 148 13 44 142 43 = true := by decide +kernel

theorem table131 : (List.range 44).all (group 131 148 13 44 142) = true := by
  refine stitch g131_43 ?_
  refine stitch g131_42 ?_
  refine stitch g131_41 ?_
  refine stitch g131_40 ?_
  refine stitch g131_39 ?_
  refine stitch g131_38 ?_
  refine stitch g131_37 ?_
  refine stitch g131_36 ?_
  refine stitch g131_35 ?_
  refine stitch g131_34 ?_
  refine stitch g131_33 ?_
  refine stitch g131_32 ?_
  refine stitch g131_31 ?_
  refine stitch g131_30 ?_
  refine stitch g131_29 ?_
  refine stitch g131_28 ?_
  refine stitch g131_27 ?_
  refine stitch g131_26 ?_
  refine stitch g131_25 ?_
  refine stitch g131_24 ?_
  refine stitch g131_23 ?_
  refine stitch g131_22 ?_
  refine stitch g131_21 ?_
  refine stitch g131_20 ?_
  refine stitch g131_19 ?_
  refine stitch g131_18 ?_
  refine stitch g131_17 ?_
  refine stitch g131_16 ?_
  refine stitch g131_15 ?_
  refine stitch g131_14 ?_
  refine stitch g131_13 ?_
  refine stitch g131_12 ?_
  refine stitch g131_11 ?_
  refine stitch g131_10 ?_
  refine stitch g131_9 ?_
  refine stitch g131_8 ?_
  refine stitch g131_7 ?_
  refine stitch g131_6 ?_
  refine stitch g131_5 ?_
  refine stitch g131_4 ?_
  refine stitch g131_3 ?_
  refine stitch g131_2 ?_
  refine stitch g131_1 ?_
  refine stitch g131_0 ?_
  rfl

#print axioms table131
end WindowTriple
