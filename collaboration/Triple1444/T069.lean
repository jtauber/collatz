import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group69 : groupTop 1444 1482 21 145 1473 69 = true := by decide +kernel
private theorem group70 : groupTop 1444 1482 21 145 1473 70 = true := by decide +kernel
private theorem group71 : groupTop 1444 1482 21 145 1473 71 = true := by decide +kernel
private theorem group72 : groupTop 1444 1482 21 145 1473 72 = true := by decide +kernel
private theorem group73 : groupTop 1444 1482 21 145 1473 73 = true := by decide +kernel
private theorem group74 : groupTop 1444 1482 21 145 1473 74 = true := by decide +kernel

theorem T069 : (List.range 6).all (fun i => groupTop 1444 1482 21 145 1473 (69+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group69
  · exact group70
  · exact group71
  · exact group72
  · exact group73
  · exact group74
end Triple1444
