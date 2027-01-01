import NineRise.Frontier

/-! A ten-rise window at the non-dyadic threshold 48 * 2^38.
Adapted from NineRise.Prefix. Only completeness of the list is left open here. -/
namespace TenRise
open Cycles Terras RunBridge Suffix Finset Trade Real
open NineRise (Seven)
set_option maxRecDepth 60000
set_option maxHeartbeats 32000000
set_option exponentiation.threshold 40000

abbrev cutoff : ℕ := 3 * 2^42

theorem upperHeight {x : ℕ} (h : x < cutoff) : Height x 13337 := by
  have he := Real.log_le_log (by positivity)
    (show (x:ℝ)+1 ≤ 3*2^42 by exact_mod_cast (show x+1 ≤ 3*2^42 from h))
  rw [Real.log_mul (by norm_num) (by positivity), Real.log_pow] at he
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  unfold Height
  norm_num at he ⊢
  linarith only [he,hl,hh]

def xs : List ℕ :=
  [823602900991, 1111025893375, 1280345972479, 1336416403455,
   1369600618495, 1518572929023, 1647205801983, 1666538840063,
   1704456654847, 2004624605183, 2143211412735, 2222051786751,
   2319860408319, 2414805571327, 2471608981503, 2499808260095,
   2556684982271, 2560691944959, 2672832806911, 2696265334783,
   2739201236991, 2957716855807, 3194099812095, 3277446342655,
   3333077680127, 3337771479039, 3611035549695, 3639598619647,
   3707413472255, 3835027473407, 3900957859839, 3997498118143,
   4009249210367, 4044398002175, 4436575283711, 4455065516191,
   4491844381183, 4555718787071, 4573100458623, 4636780947967,
   4639720816639, 4794228303871, 4829611142655, 4856525135871,
   4873366300671, 4916169513983, 4961549460927, 4999616520191,
   5006657218559, 5147588796159, 5345665613823, 5362502449663,
   5366671810303, 5392530669567, 5416553324543, 5459397929471,
   5561120208383, 5660814665727, 5752541210111, 5851436789759,
   5915433711615, 5996247177215, 6066597003263, 6193299324927,
   6232042392063, 6388199624191, 6526345439231, 6554892685311,
   6579638782191, 6649113591807, 6675542958079, 6682598274287,
   6698947671279, 6809799215263, 6859650687935, 6871113426943,
   6955171421951, 6992610033663, 7019474612223, 7222071099391,
   7279197239295, 7311254609343, 7363374252031, 7374254270975,
   7397132241375, 7511629365247, 7522377269247, 7638708245919,
   7653703935423, 7880430923623, 8005643508735, 8018498420735,
   8043753674495, 8088796004351, 8124829986815, 8160401058303,
   8295583884735, 8365390303231, 8428873318399, 8478355646463,
   8491221998591, 8538394984447, 8591903817727, 8628811815167,
   8676026819583, 8721109544959, 8777155184639, 8797654802047,
   8873150567423, 8875297245663, 8891723153407, 8910131032383,
   8938125848191, 8983688762367, 9064521631743, 9111092985855,
   9125130249663, 9146200917247, 9273561895935, 9299068863487,
   9328335809023, 9348063588095, 9361995492991, 9375765505471,
   9440197096959, 9487652962047, 9587678572543, 9588456607743,
   9687942101151, 9713050271743, 9724439459055, 9746732601343,
   9789518158847, 9810643185663, 9832339027967, 9909777243135,
   9923098921855, 9973670387711, 10012893015679, 10013314437119,
   10295177592319, 10295884212735, 10306670140415, 10432757132927,
   10570401474559, 10691331227647, 10725004899327, 10733177953999,
   10733343620607, 10785061339135, 10833106649087, 10918795858943,
   10966881914015, 11044274625311, 11045061378047, 11092076158671,
   11096633569279, 11156095572127, 11183612851647, 11234904162303,
   11250858373119, 11257153056383, 11267444047871, 11283565903871,
   11321629331455, 11367033602047, 11413723491775, 11448304992255,
   11458062368879, 11525073743719, 11526300242431, 11590194995199,
   11742982553599, 11744301837951, 11782330316959, 11801701385599,
   11820646385435, 11861393162239, 11953032963519, 12008465263103,
   12065630511743, 12133194006527, 12187530420463, 12242214183871,
   12307493690367, 12386598649855, 12464084784127, 12502477832191,
   12508834299903, 12548085454847, 12643309977599, 12717533469695,
   12794389841983, 12807592476671, 12848229032095, 12943217722751,
   13014040229375, 13052690878463, 13054345478143, 13060552422639,
   13081664317439, 13157198096895, 13159277564383, 13161330740863,
   13165732776959]

theorem escapes : xs.all (fun x => decide (Escape.walk 10 x ≤ 2)) = true := by
  decide +kernel

def Window (x : ℕ) : Prop :=
  cutoff ≤ start x 1 ∧ cutoff ≤ start x 2 ∧ ∀ i : ℕ, 3 ≤ i → i ≤ 9 → 2^46 ≤ start x i

def Cover : Prop :=
  ∀ x : ℕ, x%2 = 1 → 2^38 ≤ x → x < cutoff → Window x →
    RunBridge.count 7 x ≤ 59 → 69 < RunBridge.count 10 x → x ∈ xs

theorem price (seven : Seven) (ten : Cover) {x : ℕ} (hx : x%2 = 1)
    (hu : Unreachable (2^38-1) x) (ht : x < cutoff) (hw : Window x) :
    RunBridge.count 10 x ≤ 69 := by
  have h7 : RunBridge.count 7 x ≤ 59 := by
    by_contra! h
    obtain ⟨j,hj⟩ := seven x hx (ht.trans (by decide)) h
    have := hu.floor j
    omega
  by_contra! h
  have lo : 2^38-1 < x := hu.floor 0
  have e := List.all_eq_true.mp escapes x (ten x hx (by omega) ht hw h7 h)
  rw [decide_eq_true_eq, Escape.walk_eq] at e
  have := hu.floor (2^10)
  omega

theorem prices (seven : Seven) (ten : Cover) {y : ℕ} {z : ℕ → ℕ}
    (hy : y%2 = 1) (hu : Unreachable (2^38-1) y) (Z : Envelope y 74 z) :
    Envelope y 46 (fun j => 59 + z (j-7)) ∧
    ∀ a j, start y a < cutoff → Window (start y a) →
      ∑ i ∈ range j, klen y (a+i) ≤ 69 + z (j-10) := by
  have hn : 1024 ≤ 2^38 := by decide
  have ft : Fine y (306*74) z := fun a j hs => Z a j (height_pow hs le_rfl)
  have D := prunePrefix (e:=306*46) hy hn hu seven le_rfl (by decide) ft
  refine ⟨fun a j hs => D a j (height_of_lt hs), ?_⟩
  intro a j hs hw
  have q := price seven ten (start_odd hy a) (hu.shift (pos y a)) hs hw
  rw [count_eq hy] at q
  by_cases hj : j ≤ 10
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (q.trans (Nat.le_add_right _ _))
  have hs0 := upperHeight hs
  have hu9 : Height (start y (a+10)) (306*74) := by
    have hq : (↑(∑ i ∈ range 10, klen y (a+i) : ℕ):ℝ) ≤ 69 := by exact_mod_cast q
    unfold Height at hs0 ⊢
    have hp := Real.log_pos (by norm_num : (1:ℝ) < 2)
    have gr := grow hy hn hu a 10
    push_cast at hs0 gr hq ⊢
    linarith only [hs0, gr, mul_le_mul_of_nonneg_right hq hp.le, hp]
  have sp := sum_range_add (fun i => klen y (a+i)) 10 (j-10)
  rw [Nat.add_sub_of_le (by omega)] at sp
  simp only [← Nat.add_assoc] at sp
  rw [sp]
  exact Nat.add_le_add q (ft (a+10) (j-10) hu9)

/-- The full-period cap handles the large branch. The two cuts in the single
multiple case give a cap exactly 50 short of the proposed odd count. -/
theorem lowEnd (seven : Seven) (ten : Cover) {y p s : ℕ} (hy : y%2 = 1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : runs p y ≤ s+70)
    (hs : 0 < s) (Z : Envelope y 74 (shift74 s)) (b : ℕ)
    (hb : start y b < cutoff) (hw : Window (start y b)) :
    oddCount p y ≤ 65853838901 ∧
    (p = 10439860591 → ∀ a h : ℕ, 4 ≤ h → h ≤ 6 → h ≤ runs p y →
      b = a+h+1 → start y (a+1) < cutoff → oddCount p y ≤ 6586818620) := by
  let m := runs p y
  have rot (a : ℕ) : ∑ i ∈ range m, klen y (a+i) = oddCount p y := by
    have per (i : ℕ) : klen y (m+i) = klen y i := by
      rw [add_comm]
      simp only [klen, m, start_period hy hp hc he]
    have e := sum_range_add (klen y) a m
    rw [add_comm a m, sum_range_add] at e
    simp only [per] at e
    rw [← sum_klen hy hp hc he]
    exact Nat.add_left_cancel (e.symm.trans (Nat.add_comm _ _))
  have J := (prices seven ten hy hu Z).2 b
  have fixed (k : ℕ) : shift74 s (s+55+k) = shift74 35 (35+55+k) := by
    simp only [shift74, shiftCost, tail]
    rw [ite_eq_right (by omega), ite_eq_right (by omega),
        show s+55+k-5-50-s = 35+55+k-5-50-35 by omega]
  have cost : 69 + shift74 s (s+70-10) = 65853838901 := by
    rw [show s+70-10 = s+55+5 by omega, fixed 5]
    decide +kernel
  have cut : 2644 + shift74 s 5 + (2644 + (69 + shift74 s (s+65-10))) = 6586818620 := by
    rw [show s+65-10 = s+55+0 by omega, fixed 0,
        show shift74 s 5 = 2972509 by simp [shift74, shiftCost, tail]]
    decide +kernel
  have pad (a j t : ℕ) (h : j ≤ t) :
      ∑ i ∈ range j, klen y (a+i) ≤ ∑ i ∈ range t, klen y (a+i) :=
    sum_le_sum_of_subset_of_nonneg (range_mono h) (by intros; omega)
  constructor
  · rw [← rot b]
    exact (pad b m (s+70) hm).trans ((J (s+70) hb hw).trans cost.le)
  intro ep a h h4 h5 hle eb ha
  have inc (i t : ℕ) (hi : start y (i+1) < cutoff) :
      ∑ j ∈ range (1+t), klen y (i+j) ≤ 2644 + ∑ j ∈ range t, klen y (i+1+j) := by
    rw [sum_range_add, sum_range_one, Nat.add_zero]
    simp only [← Nat.add_assoc]
    exact Nat.add_le_add (Nat.le_of_lt_succ
      (Descent.short_landing hy hp hc ep.le (hi.trans (by decide)))) le_rfl
  have l := (pad a h (1+5) (by omega)).trans ((inc a 5 ha).trans
    (Nat.add_le_add_left (Z (a+1) 5 (ha.trans (by decide))) _))
  subst b
  have r := (pad (a+h) (m-h) (1+(s+65)) (by unfold m; omega)).trans
    ((inc (a+h) (s+65) hb).trans (Nat.add_le_add_left (J (s+65) hb hw) _))
  have sp := sum_range_add (fun j => klen y (a+j)) h (m-h)
  rw [Nat.add_sub_of_le hle] at sp
  simp only [← Nat.add_assoc] at sp
  rw [← rot a, sp]
  exact (Nat.add_le_add l r).trans cut.le

#print axioms escapes
#print axioms lowEnd
end TenRise
