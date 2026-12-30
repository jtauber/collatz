import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group44 : groupTop 1444 1482 21 145 1473 44 = true := by decide +kernel
private theorem group45 : groupTop 1444 1482 21 145 1473 45 = true := by decide +kernel
private theorem group46 : groupTop 1444 1482 21 145 1473 46 = true := by decide +kernel
private theorem group47 : groupTop 1444 1482 21 145 1473 47 = true := by decide +kernel

theorem T044 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (44+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group44
  · exact group45
  · exact group46
  · exact group47
end Triple1444
