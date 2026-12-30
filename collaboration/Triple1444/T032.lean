import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group32 : groupTop 1444 1482 21 145 1473 32 = true := by decide +kernel
private theorem group33 : groupTop 1444 1482 21 145 1473 33 = true := by decide +kernel
private theorem group34 : groupTop 1444 1482 21 145 1473 34 = true := by decide +kernel
private theorem group35 : groupTop 1444 1482 21 145 1473 35 = true := by decide +kernel

theorem T032 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (32+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group32
  · exact group33
  · exact group34
  · exact group35
end Triple1444
