import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group63 : groupTop 1444 1482 21 145 1473 63 = true := by decide +kernel
private theorem group64 : groupTop 1444 1482 21 145 1473 64 = true := by decide +kernel
private theorem group65 : groupTop 1444 1482 21 145 1473 65 = true := by decide +kernel
private theorem group66 : groupTop 1444 1482 21 145 1473 66 = true := by decide +kernel
private theorem group67 : groupTop 1444 1482 21 145 1473 67 = true := by decide +kernel
private theorem group68 : groupTop 1444 1482 21 145 1473 68 = true := by decide +kernel

theorem T063 : (List.range 6).all (fun i => groupTop 1444 1482 21 145 1473 (63+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group63
  · exact group64
  · exact group65
  · exact group66
  · exact group67
  · exact group68
end Triple1444
