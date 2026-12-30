import HeightRestart
import Triple1444.T000
import Triple1444.T003
import Triple1444.T006
import Triple1444.T009
import Triple1444.T012
import Triple1444.T015
import Triple1444.T018
import Triple1444.T021
import Triple1444.T024
import Triple1444.T028
import Triple1444.T032
import Triple1444.T036
import Triple1444.T040
import Triple1444.T044
import Triple1444.T048
import Triple1444.T053
import Triple1444.T058
import Triple1444.T063
import Triple1444.T069
import Triple1444.T075
import Triple1444.T082
import Triple1444.T090
import Triple1444.T100
import Triple1444.T113
import Triple1444.T128

namespace Suffix
open Cycles Terras Top2p Triple1444

theorem longCheck : LongCheck := by
  unfold LongCheck
  refine all_range_add (a:=128) (b:=17) ?_ T128
  refine all_range_add (a:=113) (b:=15) ?_ T113
  refine all_range_add (a:=100) (b:=13) ?_ T100
  refine all_range_add (a:=90) (b:=10) ?_ T090
  refine all_range_add (a:=82) (b:=8) ?_ T082
  refine all_range_add (a:=75) (b:=7) ?_ T075
  refine all_range_add (a:=69) (b:=6) ?_ T069
  refine all_range_add (a:=63) (b:=6) ?_ T063
  refine all_range_add (a:=58) (b:=5) ?_ T058
  refine all_range_add (a:=53) (b:=5) ?_ T053
  refine all_range_add (a:=48) (b:=5) ?_ T048
  refine all_range_add (a:=44) (b:=4) ?_ T044
  refine all_range_add (a:=40) (b:=4) ?_ T040
  refine all_range_add (a:=36) (b:=4) ?_ T036
  refine all_range_add (a:=32) (b:=4) ?_ T032
  refine all_range_add (a:=28) (b:=4) ?_ T028
  refine all_range_add (a:=24) (b:=4) ?_ T024
  refine all_range_add (a:=21) (b:=3) ?_ T021
  refine all_range_add (a:=18) (b:=3) ?_ T018
  refine all_range_add (a:=15) (b:=3) ?_ T015
  refine all_range_add (a:=12) (b:=3) ?_ T012
  refine all_range_add (a:=9) (b:=3) ?_ T009
  refine all_range_add (a:=6) (b:=3) ?_ T006
  refine all_range_add (a:=3) (b:=3) ?_ T003
  simpa only [Nat.zero_add] using T000

theorem runs_ge_86_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 86 ≤ runs p x :=
  long38 longCheck hx hp hc hnt

theorem runs_ge_129_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 129 ≤ runs p x :=
  long71 longCheck hx hp hc hreach hnt

#print axioms longCheck
#print axioms runs_ge_86_at_38
#print axioms runs_ge_129_at_71
end Suffix
