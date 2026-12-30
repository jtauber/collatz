import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group82 : groupTop 1444 1482 21 145 1473 82 = true := by decide +kernel
private theorem group83 : groupTop 1444 1482 21 145 1473 83 = true := by decide +kernel
private theorem group84 : groupTop 1444 1482 21 145 1473 84 = true := by decide +kernel
private theorem group85 : groupTop 1444 1482 21 145 1473 85 = true := by decide +kernel
private theorem group86 : groupTop 1444 1482 21 145 1473 86 = true := by decide +kernel
private theorem group87 : groupTop 1444 1482 21 145 1473 87 = true := by decide +kernel
private theorem group88 : groupTop 1444 1482 21 145 1473 88 = true := by decide +kernel
private theorem group89 : groupTop 1444 1482 21 145 1473 89 = true := by decide +kernel

theorem T082 : (List.range 8).all (fun i => groupTop 1444 1482 21 145 1473 (82+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group82
  · exact group83
  · exact group84
  · exact group85
  · exact group86
  · exact group87
  · exact group88
  · exact group89
end Triple1444
