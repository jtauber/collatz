import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group15 : groupTop 1444 1482 21 145 1473 15 = true := by decide +kernel
private theorem group16 : groupTop 1444 1482 21 145 1473 16 = true := by decide +kernel
private theorem group17 : groupTop 1444 1482 21 145 1473 17 = true := by decide +kernel

theorem T015 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (15+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group15
  · exact group16
  · exact group17
end Triple1444
