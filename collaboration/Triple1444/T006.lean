import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group6 : groupTop 1444 1482 21 145 1473 6 = true := by decide +kernel
private theorem group7 : groupTop 1444 1482 21 145 1473 7 = true := by decide +kernel
private theorem group8 : groupTop 1444 1482 21 145 1473 8 = true := by decide +kernel

theorem T006 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (6+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group6
  · exact group7
  · exact group8
end Triple1444
