import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group12 : groupTop 1444 1482 21 145 1473 12 = true := by decide +kernel
private theorem group13 : groupTop 1444 1482 21 145 1473 13 = true := by decide +kernel
private theorem group14 : groupTop 1444 1482 21 145 1473 14 = true := by decide +kernel

theorem T012 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (12+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group12
  · exact group13
  · exact group14
end Triple1444
