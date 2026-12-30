import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group36 : groupTop 1444 1482 21 145 1473 36 = true := by decide +kernel
private theorem group37 : groupTop 1444 1482 21 145 1473 37 = true := by decide +kernel
private theorem group38 : groupTop 1444 1482 21 145 1473 38 = true := by decide +kernel
private theorem group39 : groupTop 1444 1482 21 145 1473 39 = true := by decide +kernel

theorem T036 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (36+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group36
  · exact group37
  · exact group38
  · exact group39
end Triple1444
