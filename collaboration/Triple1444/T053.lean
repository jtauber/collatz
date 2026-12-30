import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group53 : groupTop 1444 1482 21 145 1473 53 = true := by decide +kernel
private theorem group54 : groupTop 1444 1482 21 145 1473 54 = true := by decide +kernel
private theorem group55 : groupTop 1444 1482 21 145 1473 55 = true := by decide +kernel
private theorem group56 : groupTop 1444 1482 21 145 1473 56 = true := by decide +kernel
private theorem group57 : groupTop 1444 1482 21 145 1473 57 = true := by decide +kernel

theorem T053 : (List.range 5).all (fun i => groupTop 1444 1482 21 145 1473 (53+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group53
  · exact group54
  · exact group55
  · exact group56
  · exact group57
end Triple1444
