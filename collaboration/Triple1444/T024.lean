import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group24 : groupTop 1444 1482 21 145 1473 24 = true := by decide +kernel
private theorem group25 : groupTop 1444 1482 21 145 1473 25 = true := by decide +kernel
private theorem group26 : groupTop 1444 1482 21 145 1473 26 = true := by decide +kernel
private theorem group27 : groupTop 1444 1482 21 145 1473 27 = true := by decide +kernel

theorem T024 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (24+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group24
  · exact group25
  · exact group26
  · exact group27
end Triple1444
