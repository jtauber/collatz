import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group75 : groupTop 1444 1482 21 145 1473 75 = true := by decide +kernel
private theorem group76 : groupTop 1444 1482 21 145 1473 76 = true := by decide +kernel
private theorem group77 : groupTop 1444 1482 21 145 1473 77 = true := by decide +kernel
private theorem group78 : groupTop 1444 1482 21 145 1473 78 = true := by decide +kernel
private theorem group79 : groupTop 1444 1482 21 145 1473 79 = true := by decide +kernel
private theorem group80 : groupTop 1444 1482 21 145 1473 80 = true := by decide +kernel
private theorem group81 : groupTop 1444 1482 21 145 1473 81 = true := by decide +kernel

theorem T075 : (List.range 7).all (fun i => groupTop 1444 1482 21 145 1473 (75+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group75
  · exact group76
  · exact group77
  · exact group78
  · exact group79
  · exact group80
  · exact group81
end Triple1444
