import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group28 : groupTop 1444 1482 21 145 1473 28 = true := by decide +kernel
private theorem group29 : groupTop 1444 1482 21 145 1473 29 = true := by decide +kernel
private theorem group30 : groupTop 1444 1482 21 145 1473 30 = true := by decide +kernel
private theorem group31 : groupTop 1444 1482 21 145 1473 31 = true := by decide +kernel

theorem T028 : (List.range 4).all (fun i => groupTop 1444 1482 21 145 1473 (28+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group28
  · exact group29
  · exact group30
  · exact group31
end Triple1444
