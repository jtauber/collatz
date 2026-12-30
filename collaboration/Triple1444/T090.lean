import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group90 : groupTop 1444 1482 21 145 1473 90 = true := by decide +kernel
private theorem group91 : groupTop 1444 1482 21 145 1473 91 = true := by decide +kernel
private theorem group92 : groupTop 1444 1482 21 145 1473 92 = true := by decide +kernel
private theorem group93 : groupTop 1444 1482 21 145 1473 93 = true := by decide +kernel
private theorem group94 : groupTop 1444 1482 21 145 1473 94 = true := by decide +kernel
private theorem group95 : groupTop 1444 1482 21 145 1473 95 = true := by decide +kernel
private theorem group96 : groupTop 1444 1482 21 145 1473 96 = true := by decide +kernel
private theorem group97 : groupTop 1444 1482 21 145 1473 97 = true := by decide +kernel
private theorem group98 : groupTop 1444 1482 21 145 1473 98 = true := by decide +kernel
private theorem group99 : groupTop 1444 1482 21 145 1473 99 = true := by decide +kernel

theorem T090 : (List.range 10).all (fun i => groupTop 1444 1482 21 145 1473 (90+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group90
  · exact group91
  · exact group92
  · exact group93
  · exact group94
  · exact group95
  · exact group96
  · exact group97
  · exact group98
  · exact group99
end Triple1444
