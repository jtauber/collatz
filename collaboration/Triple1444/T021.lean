import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group21 : groupTop 1444 1482 21 145 1473 21 = true := by decide +kernel
private theorem group22 : groupTop 1444 1482 21 145 1473 22 = true := by decide +kernel
private theorem group23 : groupTop 1444 1482 21 145 1473 23 = true := by decide +kernel

theorem T021 : (List.range 3).all (fun i => groupTop 1444 1482 21 145 1473 (21+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group21
  · exact group22
  · exact group23
end Triple1444
