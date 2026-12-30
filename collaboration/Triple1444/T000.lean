import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group0 : groupTop 1444 1482 21 145 1473 0 = true := by decide +kernel
private theorem group1 : groupTop 1444 1482 21 145 1473 1 = true := by decide +kernel
private theorem group2 : groupTop 1444 1482 21 145 1473 2 = true := by decide +kernel

theorem T000 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (0+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group0
  · exact group1
  · exact group2
end Triple1444
