import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group40 : groupTop 1444 1482 21 145 1473 40 = true := by decide +kernel
private theorem group41 : groupTop 1444 1482 21 145 1473 41 = true := by decide +kernel
private theorem group42 : groupTop 1444 1482 21 145 1473 42 = true := by decide +kernel
private theorem group43 : groupTop 1444 1482 21 145 1473 43 = true := by decide +kernel

theorem T040 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (40+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group40
  · exact group41
  · exact group42
  · exact group43
end Triple1444
