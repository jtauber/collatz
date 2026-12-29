import Cycles.Window
import Cycles.C066.Top
import Cycles.C066.G001
import Cycles.C066.G002
import Cycles.C066.G003
import Cycles.C066.G004
import Cycles.C066.G005
import Cycles.C066.G006
import Cycles.C066.G007
import Cycles.C066.G008
import Cycles.C066.G009
import Cycles.C066.G010
import Cycles.C066.G011
import Cycles.C066.G012
import Cycles.C066.G013
import Cycles.C066.G014
import Cycles.C066.G015
import Cycles.C066.G016
import Cycles.C066.G017
import Cycles.C066.G018
import Cycles.C066.G019
import Cycles.C066.G020
import Cycles.C066.G021
import Cycles.C066.G022
import Cycles.C066.G023
import Cycles.C066.G024
import Cycles.C066.G025
import Cycles.C066.G026
import Cycles.C066.G027
import Cycles.C066.G028
import Cycles.C066.G029
import Cycles.C066.G030
import Cycles.C066.G031
import Cycles.C066.G032
import Cycles.C066.G033
import Cycles.C066.G034
import Cycles.C066.G035
import Cycles.C066.G036
import Cycles.C066.G037
import Cycles.C066.G038
import Cycles.C066.G039
import Cycles.C066.G040
import Cycles.C066.G041
import Cycles.C066.G042
import Cycles.C066.G043
import Cycles.C066.G044
import Cycles.C066.G045
import Cycles.C066.G046
import Cycles.C066.G047
import Cycles.C066.G048
import Cycles.C066.G049
import Cycles.C066.G050
import Cycles.C066.G051
import Cycles.C066.G052
import Cycles.C066.G053
import Cycles.C066.G054
import Cycles.C066.G055
import Cycles.C066.G056
import Cycles.C066.G057
import Cycles.C066.G058
import Cycles.C066.G059
import Cycles.C066.G060
import Cycles.C066.G061
import Cycles.C066.G062
import Cycles.C066.G063
import Cycles.C066.G064
import Cycles.C066.G065
import Cycles.C066.G066
import Cycles.C066.G067
import Cycles.C066.G068
import Cycles.C066.G069
import Cycles.C066.G070
import Cycles.C066.G071
import Cycles.C066.G072
import Cycles.C066.G073
import Cycles.C066.G074
import Cycles.C066.G075
import Cycles.C066.G076
import Cycles.C066.G077
import Cycles.C066.G078
import Cycles.C066.G079
import Cycles.C066.G080
import Cycles.C066.G081
import Cycles.C066.G082
import Cycles.C066.G083
import Cycles.C066.G084
import Cycles.C066.G085
import Cycles.C066.G086
import Cycles.C066.G087
import Cycles.C066.G088
import Cycles.C066.G089
import Cycles.C066.G090
import Cycles.C066.G091
import Cycles.C066.G092
import Cycles.C066.G093
import Cycles.C066.G094
import Cycles.C066.G095
import Cycles.C066.G096
import Cycles.C066.G097
import Cycles.C066.G098
import Cycles.C066.G099
import Cycles.C066.G100
import Cycles.C066.G101
import Cycles.C066.G102
import Cycles.C066.G103
import Cycles.C066.G104
import Cycles.C066.G105
import Cycles.C066.G106
import Cycles.C066.G107
import Cycles.C066.G108
import Cycles.C066.G109
import Cycles.C066.G110

/-! The window at c = 33/50, from a split kernel check (see `Cycles/C066/Paths.lean`). -/

namespace Cycles.C066

open Terras Real

theorem all_subtrees :
    paths.all (fun p => cover (2 ^ 71 - 1) 33 50 64 (sub (2 ^ 71 - 1) p)) = true := by
  simp only [
    paths, List.all_append, g001, g002, g003, g004, g005, g006, g007, g008, g009, g010, g011, g012,
    g013, g014, g015, g016, g017, g018, g019, g020, g021, g022, g023, g024, g025, g026, g027, g028,
    g029, g030, g031, g032, g033, g034, g035, g036, g037, g038, g039, g040, g041, g042, g043, g044,
    g045, g046, g047, g048, g049, g050, g051, g052, g053, g054, g055, g056, g057, g058, g059, g060,
    g061, g062, g063, g064, g065, g066, g067, g068, g069, g070, g071, g072, g073, g074, g075, g076,
    g077, g078, g079, g080, g081, g082, g083, g084, g085, g086, g087, g088, g089, g090, g091, g092,
    g093, g094, g095, g096, g097, g098, g099, g100, g101, g102, g103, g104, g105, g106, g107, g108,
    g109, g110, Bool.and_self]

/-- Every nontrivial cycle of `T`, assuming every `m ≤ 2^71 - 1` reaches 1, satisfies
`p log 2 ≤ K (log 3 + (33/50) / (3 X0))`. -/
theorem window {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    (p : ℝ) * log 2 ≤
      oddCount p x * (log 3 + ((33 : ℕ) / (50 : ℕ) : ℝ) / (3 * ((2 ^ 71 - 1 : ℕ) : ℝ))) :=
  window_of_covered (by norm_num) (by norm_num)
    (fun hU hb => split_sound top (List.all_eq_true.mp all_subtrees) hU hb)
    hx hp hcyc hreach hnt

end Cycles.C066
