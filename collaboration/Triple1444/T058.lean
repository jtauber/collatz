import Top2pCheck

namespace Triple1444
open Top2p
set_option maxHeartbeats 320000000
set_option maxRecDepth 30000
set_option Elab.async false

private theorem group58 : groupTop 1444 1482 21 145 1473 58 = true := by decide +kernel
private theorem group59 : groupTop 1444 1482 21 145 1473 59 = true := by decide +kernel
private theorem group60 : groupTop 1444 1482 21 145 1473 60 = true := by decide +kernel
private theorem group61 : groupTop 1444 1482 21 145 1473 61 = true := by decide +kernel
private theorem group62 : groupTop 1444 1482 21 145 1473 62 = true := by decide +kernel

theorem T058 : (List.range 5).all (fun i => groupTop 1444 1482 21 145 1473 (58+i)) = true := by
  simp only [List.all_eq_true,List.mem_range]
  intro i hi
  interval_cases i
  · exact group58
  · exact group59
  · exact group60
  · exact group61
  · exact group62
end Triple1444
