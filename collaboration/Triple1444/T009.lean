import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group9 : groupTop 1444 1482 21 145 1473 9 = true := by decide +kernel
private theorem group10 : groupTop 1444 1482 21 145 1473 10 = true := by decide +kernel
private theorem group11 : groupTop 1444 1482 21 145 1473 11 = true := by decide +kernel

theorem T009 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (9+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group9
  · exact group10
  · exact group11
end Triple1444
