import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group3 : groupTop 1444 1482 21 145 1473 3 = true := by decide +kernel
private theorem group4 : groupTop 1444 1482 21 145 1473 4 = true := by decide +kernel
private theorem group5 : groupTop 1444 1482 21 145 1473 5 = true := by decide +kernel

theorem T003 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (3+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group3
  · exact group4
  · exact group5
end Triple1444
