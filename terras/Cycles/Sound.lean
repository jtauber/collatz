import Cycles.Checker

/-!
# Soundness of the checker

`check_sound`: if `check X0 cn cd depth = true`, then every odd `n0` with `Unreachable X0 n0`
is `Covered`: some prefix of its trajectory of positive length ends just before an odd step
and is good.
-/

namespace Cycles

open Terras

/-! ### States -/

/-- `s` describes the first `s.M` steps of `n0`. -/
def Inv (s : St) (n0 : ℕ) : Prop :=
  s.K = oddCount s.M n0 ∧ s.g = gOf s.M n0 ∧ s.res = n0 % 2 ^ s.M ∧ s.v = T^[s.M] s.res

lemma push_inv {s : St} {n0 b : ℕ} (h : Inv s n0) (hb : T^[s.M] n0 % 2 = b) :
    Inv (push s b) n0 := by
  obtain ⟨hK, hg, hres, hv⟩ := h
  have hdec := (Nat.mod_add_div n0 (2 ^ s.M)).symm
  have hoc : oddCount s.M (n0 % 2 ^ s.M) = s.K := by
    have := oddCount_add_pow_mul (n0 % 2 ^ s.M) (n0 / 2 ^ s.M) s.M s.M le_rfl
    rw [← hdec] at this
    rw [hK, this]
  have hsh : T^[s.M] n0 = s.v + 3 ^ s.K * (n0 / 2 ^ s.M) := by
    have := iterate_shift (n0 % 2 ^ s.M) (n0 / 2 ^ s.M) s.M
    rw [← hdec, hoc] at this
    rw [this, hv, hres]
  have h3 : 3 ^ s.K * (n0 / 2 ^ s.M) % 2 = n0 / 2 ^ s.M % 2 := by
    rw [Nat.mul_mod, Nat.pow_mod]; norm_num
  have hmod : n0 % 2 ^ (s.M + 1) = n0 % 2 ^ s.M + 2 ^ s.M * (n0 / 2 ^ s.M % 2) :=
    Nat.mod_pow_succ
  have hpar : (s.v + n0 / 2 ^ s.M) % 2 = b := by
    have e1 := Nat.add_mod s.v (3 ^ s.K * (n0 / 2 ^ s.M)) 2
    have e2 := Nat.add_mod s.v (n0 / 2 ^ s.M) 2
    rw [← hb, hsh]; omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · change s.K + b = oddCount (s.M + 1) n0
    rw [oddCount_succ, ← hK, hb]
  · change (if b = 1 then 3 * s.g + 2 ^ s.M else s.g) = gOf (s.M + 1) n0
    rw [gOf_succ, hb, hg]
  · change (if s.v % 2 = b then s.res else s.res + 2 ^ s.M) = n0 % 2 ^ (s.M + 1)
    rw [hmod, ← hres]
    split_ifs with hf
    · rw [show n0 / 2 ^ s.M % 2 = 0 by omega, mul_zero, add_zero]
    · rw [show n0 / 2 ^ s.M % 2 = 1 by omega, mul_one]
  · change T (if s.v % 2 = b then s.v else s.v + 3 ^ s.K) =
      T^[s.M + 1] (if s.v % 2 = b then s.res else s.res + 2 ^ s.M)
    rw [Function.iterate_succ_apply']
    congr 1
    split_ifs
    · exact hv
    · have := iterate_shift s.res 1 s.M
      rw [mul_one, mul_one, hres, hoc, ← hres] at this
      rw [this, hv]

lemma pushN_M (s : St) (b : ℕ) : ∀ j, (pushN s b j).M = s.M + j
  | 0 => rfl
  | j + 1 => by simp only [pushN, push, pushN_M s b j]; rfl

lemma pushN_inv {s : St} {n0 b : ℕ} (h : Inv s n0) :
    ∀ j, (∀ i < j, T^[s.M + i] n0 % 2 = b) → Inv (pushN s b j) n0
  | 0, _ => h
  | j + 1, hb => by
    apply push_inv (pushN_inv h j (fun i hi => hb i (by omega)))
    rw [pushN_M]
    exact hb j (by omega)

lemma need_le {s : St} {n0 B : ℕ} (h : Inv s n0) (hB : B ≤ T^[s.M] n0) : need B s ≤ n0 := by
  obtain ⟨hK, hg, -, -⟩ := h
  have ha := affine n0 s.M
  rw [← hK, ← hg] at ha
  have h1 : B * 2 ^ s.M ≤ 2 ^ s.M * T^[s.M] n0 := by
    rw [mul_comm]; exact Nat.mul_le_mul_left _ hB
  have hp : 0 < 3 ^ s.K := by positivity
  unfold need
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hp,
    show n0.succ * 3 ^ s.K = 3 ^ s.K * n0 + 3 ^ s.K by rw [Nat.succ_mul, mul_comm]]
  omega

lemma n0min_le {lb M res n0 : ℕ} (hres : res = n0 % 2 ^ M) (hlb : lb ≤ n0) :
    n0min lb M res ≤ n0 := by
  subst hres
  unfold n0min
  have hdec := Nat.mod_add_div n0 (2 ^ M)
  have hp : 0 < 2 ^ M := by positivity
  split_ifs with h
  · exact Nat.mod_le _ _
  · have hq : (lb - n0 % 2 ^ M + 2 ^ M - 1) / 2 ^ M ≤ n0 / 2 ^ M := by
      rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hp,
        show (n0 / 2 ^ M).succ * 2 ^ M = 2 ^ M * (n0 / 2 ^ M) + 2 ^ M by
          rw [Nat.succ_mul, mul_comm]]
      omega
    calc n0 % 2 ^ M + 2 ^ M * ((lb - n0 % 2 ^ M + 2 ^ M - 1) / 2 ^ M)
        ≤ n0 % 2 ^ M + 2 ^ M * (n0 / 2 ^ M) := by gcongr
      _ = n0 := hdec

/-! ### Cuts -/

section

variable {X0 cn cd : ℕ}

lemma good_mono {g o m n : ℕ} (h : good X0 cn cd g o m = true) (hmn : m ≤ n) :
    good X0 cn cd g o n = true := by
  simp only [good, decide_eq_true_eq] at h ⊢
  exact h.trans (Nat.mul_le_mul_left _ hmn)

variable (X0 cn cd) in
/-- Some prefix of positive length, ending just before an odd step, is good. -/
def Covered (n0 : ℕ) : Prop :=
  ∃ t, 0 < t ∧ T^[t] n0 % 2 = 1 ∧ good X0 cn cd (gOf t n0) (oddCount t n0) n0 = true

/-- A good cut anywhere extends to the next odd step. -/
lemma covered_of_cut {n0 t : ℕ} (hU : Unreachable X0 n0) (ht : 0 < t)
    (hg : good X0 cn cd (gOf t n0) (oddCount t n0) n0 = true) : Covered X0 cn cd n0 := by
  obtain ⟨j, hj, hodd⟩ := next_odd (iterate_pos hU.1 t)
  obtain ⟨h1, h2⟩ := even_run hj
  exact ⟨t + j, by omega, hodd, by rw [h1, h2]; exact hg⟩

def BestOK (best : Option (ℕ × ℕ)) (n0 : ℕ) : Prop :=
  ∀ g o, best = some (g, o) → ∃ t, 0 < t ∧ gOf t n0 = g ∧ oddCount t n0 = o

lemma better_ok {best : Option (ℕ × ℕ)} {n0 t : ℕ} (hb : BestOK best n0) (ht : 0 < t) :
    BestOK (better best (gOf t n0) (oddCount t n0)) n0 := by
  intro g o h
  rcases best with _ | ⟨g', o'⟩
  · simp only [better, Option.some.injEq, Prod.mk.injEq] at h
    exact ⟨t, ht, h.1, h.2⟩
  · simp only [better] at h
    split_ifs at h
    · simp only [Option.some.injEq, Prod.mk.injEq] at h
      exact ⟨t, ht, h.1, h.2⟩
    · exact hb g o h

lemma covered_of_check {best : Option (ℕ × ℕ)} {s : St} {n0 lb t : ℕ}
    (hU : Unreachable X0 n0) (hb : BestOK best n0) (hinv : Inv s n0) (hlb : lb ≤ n0)
    (ht : 0 < t)
    (h : (goodBest X0 cn cd best (n0min lb s.M s.res) ||
      good X0 cn cd (gOf t n0) (oddCount t n0) (n0min lb s.M s.res)) = true) :
    Covered X0 cn cd n0 := by
  have hn := n0min_le hinv.2.2.1 hlb
  rcases Bool.or_eq_true_iff.mp h with h | h
  · rcases best with _ | ⟨g, o⟩
    · simp [goodBest] at h
    · obtain ⟨t', ht', rfl, rfl⟩ := hb g o rfl
      exact covered_of_cut hU ht' (good_mono h hn)
  · exact covered_of_cut hU ht (good_mono h hn)

/-! ### Nodes -/

/-- `n0` lies below node `nd`: it has the node's bits, the next step is odd, and the bound and
the best cut are valid for it. -/
structure NodeOK (nd : Node) (n0 : ℕ) : Prop where
  inv : Inv nd.s n0
  lb : nd.lb ≤ n0
  odd : T^[nd.s.M] n0 % 2 = 1
  best : BestOK nd.best n0

lemma root_ok {n0 : ℕ} (hU : Unreachable X0 n0) (hodd : n0 % 2 = 1) :
    NodeOK (root X0) n0 where
  inv := ⟨rfl, rfl, by simp [root, Nat.mod_one], rfl⟩
  lb := hU.floor 0
  odd := hodd
  best := by simp [BestOK, root]

lemma evalKlump_sound {nd : Node} {n0 k : ℕ} (hU : Unreachable X0 n0) (hnd : NodeOK nd n0)
    (hk : 1 ≤ k) (h1s : ∀ i < k, T^[nd.s.M + i] n0 % 2 = 1)
    (h : evalKlump X0 cn cd nd k = true) : Covered X0 cn cd n0 := by
  have hinv := pushN_inv hnd.inv k h1s
  have hlb : max nd.lb (need (X0 + 1) nd.s) ≤ n0 :=
    max_le hnd.lb (need_le hnd.inv (hU.floor _))
  simp only [evalKlump] at h
  rw [hinv.1, hinv.2.1] at h
  exact covered_of_check hU hnd.best hinv hlb (by rw [pushN_M]; omega) h

/-- What a block `1^k 0^l` gives: the new state and the new lower bound. -/
lemma block_facts {nd : Node} {n0 k l : ℕ} (hU : Unreachable X0 n0) (hnd : NodeOK nd n0)
    (hk : 1 ≤ k) (h1s : ∀ i < k, T^[nd.s.M + i] n0 % 2 = 1)
    (h0s : ∀ i < l, T^[nd.s.M + k + i] n0 % 2 = 0) :
    Inv (pushN (pushN nd.s 1 k) 0 l) n0 ∧ (pushN (pushN nd.s 1 k) 0 l).M = nd.s.M + k + l ∧
      max (max nd.lb (need (bnd X0 l) nd.s)) (need (X0 + 1) (pushN (pushN nd.s 1 k) 0 l))
        ≤ n0 := by
  have hinv1 := pushN_inv hnd.inv k h1s
  have hM1 := pushN_M nd.s 1 k
  have hinv2 := pushN_inv hinv1 l (by rw [hM1]; exact h0s)
  have hM2 : (pushN (pushN nd.s 1 k) 0 l).M = nd.s.M + k + l := by rw [pushN_M, hM1]
  refine ⟨hinv2, hM2, max_le (max_le hnd.lb (need_le hnd.inv ?_)) (need_le hinv2 ?_)⟩
  · unfold bnd
    split_ifs with h2
    · refine (hU.shift nd.s.M).floor2 hk (fun i hi => ?_) ?_ ?_
      · rw [iter_add]; exact h1s i hi
      · rw [iter_add, ← add_zero (nd.s.M + k)]; exact h0s 0 (by omega)
      · rw [iter_add, ← add_assoc]; exact h0s 1 (by omega)
    · exact hU.floor _
  · exact hU.floor _

lemma evalBlock_sound {nd : Node} {n0 k l : ℕ} {tail : Bool} (hU : Unreachable X0 n0)
    (hnd : NodeOK nd n0) (hk : 1 ≤ k) (h1s : ∀ i < k, T^[nd.s.M + i] n0 % 2 = 1)
    (h0s : ∀ i < l, T^[nd.s.M + k + i] n0 % 2 = 0)
    (htail : tail = true → T^[nd.s.M + k + l] n0 % 2 = 1)
    (h : evalBlock X0 cn cd nd k l tail = true) : Covered X0 cn cd n0 := by
  obtain ⟨hinv, hM, hlb⟩ := block_facts hU hnd hk h1s h0s
  cases tail
  · simp only [evalBlock, Bool.false_eq_true, ↓reduceIte] at h
    rw [hinv.1, hinv.2.1] at h
    exact covered_of_check hU hnd.best hinv hlb (by rw [hM]; omega) h
  · simp only [evalBlock, ↓reduceIte] at h
    have hinv3 := push_inv hinv (b := 1) (by rw [hM]; exact htail rfl)
    rw [hinv.1, hinv.2.1] at h
    exact covered_of_check hU hnd.best hinv3 hlb (by rw [hM]; omega) h

lemma child_ok {nd : Node} {n0 k l : ℕ} (hU : Unreachable X0 n0) (hnd : NodeOK nd n0)
    (hk : 1 ≤ k) (h1s : ∀ i < k, T^[nd.s.M + i] n0 % 2 = 1)
    (h0s : ∀ i < l, T^[nd.s.M + k + i] n0 % 2 = 0) (hend : T^[nd.s.M + k + l] n0 % 2 = 1) :
    NodeOK (child X0 nd k l) n0 := by
  obtain ⟨hinv, hM, hlb⟩ := block_facts hU hnd hk h1s h0s
  refine ⟨hinv, hlb, by simp only [child]; rw [hM]; exact hend, ?_⟩
  simp only [child]
  rw [hinv.1, hinv.2.1, hM]
  exact better_ok hnd.best (by omega)

/-! ### Loops -/

lemma lLoop_sound {rec : Node → Bool} {nd : Node} {n0 k : ℕ}
    (hrec : ∀ nd', NodeOK nd' n0 → rec nd' = true → Covered X0 cn cd n0)
    (hU : Unreachable X0 n0) (hnd : NodeOK nd n0) (hk : 1 ≤ k)
    (h1s : ∀ i < k, T^[nd.s.M + i] n0 % 2 = 1) :
    ∀ f l, (∀ i < l, T^[nd.s.M + k + i] n0 % 2 = 0) →
      lLoop X0 cn cd rec nd k l f = true → Covered X0 cn cd n0 := by
  intro f
  induction f with
  | zero => intro l _ h; simp [lLoop] at h
  | succ f ih =>
    intro l h0s h
    simp only [lLoop, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at h
    rcases h with ⟨-, hlm⟩ | ⟨hex, hnext⟩
    · exact evalBlock_sound hU hnd hk h1s h0s (by simp) hlm
    · rcases Nat.mod_two_eq_zero_or_one (T^[nd.s.M + k + l] n0) with he | ho
      · refine ih (l + 1) (fun i hi => ?_) hnext
        rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | rfl
        · exact h0s i hi
        · exact he
      · rcases hex with hex | hex
        · exact evalBlock_sound hU hnd hk h1s h0s (fun _ => ho) hex
        · exact hrec _ (child_ok hU hnd hk h1s h0s ho) hex

lemma kLoop_sound {rec : Node → Bool} {nd : Node} {n0 : ℕ}
    (hrec : ∀ nd', NodeOK nd' n0 → rec nd' = true → Covered X0 cn cd n0)
    (hU : Unreachable X0 n0) (hnd : NodeOK nd n0) :
    ∀ f k, 1 ≤ k → (∀ i < k, T^[nd.s.M + i] n0 % 2 = 1) →
      kLoop X0 cn cd rec nd k f = true → Covered X0 cn cd n0 := by
  intro f
  induction f with
  | zero => intro k _ _ h; simp [kLoop] at h
  | succ f ih =>
    intro k hk h1s h
    simp only [kLoop, Bool.or_eq_true, Bool.and_eq_true] at h
    rcases h with hkl | ⟨hex, hnext⟩
    · exact evalKlump_sound hU hnd hk h1s hkl
    · rcases Nat.mod_two_eq_zero_or_one (T^[nd.s.M + k] n0) with he | ho
      · have h0s : ∀ i < 1, T^[nd.s.M + k + i] n0 % 2 = 0 := by
          intro i hi; rw [Nat.lt_one_iff.mp hi, add_zero]; exact he
        rcases hex with hex | hex
        · exact evalBlock_sound hU hnd hk h1s h0s (by simp) hex
        · exact lLoop_sound hrec hU hnd hk h1s lmax 1 h0s hex
      · refine ih (k + 1) (by omega) (fun i hi => ?_) hnext
        rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | rfl
        · exact h1s i hi
        · exact ho

theorem cover_sound {n0 : ℕ} (hU : Unreachable X0 n0) :
    ∀ d nd, NodeOK nd n0 → cover X0 cn cd d nd = true → Covered X0 cn cd n0
  | 0, _, _, h => by simp [cover] at h
  | d + 1, nd, hnd, h => by
    simp only [cover] at h
    refine kLoop_sound (fun nd' hnd' h' => cover_sound hU d nd' hnd' h') hU hnd kmax 1 le_rfl
      (fun i hi => ?_) h
    rw [Nat.lt_one_iff.mp hi, add_zero]
    exact hnd.odd

theorem check_sound {depth : ℕ} (h : check X0 cn cd depth = true) {n0 : ℕ}
    (hU : Unreachable X0 n0) (hodd : n0 % 2 = 1) : Covered X0 cn cd n0 :=
  cover_sound hU depth (root X0) (root_ok hU hodd) h

theorem coverWith_sound {S : List Node} {n0 : ℕ} (hU : Unreachable X0 n0)
    (hS : ∀ nd ∈ S, NodeOK nd n0 → Covered X0 cn cd n0) :
    ∀ d nd, NodeOK nd n0 → coverWith X0 cn cd S d nd = true → Covered X0 cn cd n0
  | 0, _, _, h => by simp [coverWith] at h
  | d + 1, nd, hnd, h => by
    simp only [coverWith, Bool.or_eq_true, decide_eq_true_eq] at h
    rcases h with hmem | h
    · exact hS nd hmem hnd
    · refine kLoop_sound (fun nd' hnd' h' => coverWith_sound hU hS d nd' hnd' h') hU hnd kmax 1
        le_rfl (fun i hi => ?_) h
      rw [Nat.lt_one_iff.mp hi, add_zero]
      exact hnd.odd

/-- A split check: the top of the tree with the subtrees at `paths` taken as checked, and each
of those subtrees checked by `cover`. -/
theorem split_sound {paths : List (List (ℕ × ℕ))} {depth depth' : ℕ}
    (htop : coverWith X0 cn cd (paths.map (sub X0)) depth (root X0) = true)
    (hsub : ∀ p ∈ paths, cover X0 cn cd depth' (sub X0 p) = true)
    {n0 : ℕ} (hU : Unreachable X0 n0) (hodd : n0 % 2 = 1) : Covered X0 cn cd n0 :=
  coverWith_sound hU (fun nd hnd hok => by
      obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hnd
      exact cover_sound hU depth' _ hok (hsub p hp))
    depth (root X0) (root_ok hU hodd) htop

end

end Cycles
