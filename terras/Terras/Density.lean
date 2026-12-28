import Terras.Tail

/-!
# Terras's theorem (1976): almost every positive integer has finite stopping
time, i.e. the set of n with T^[j] n < n for some j ≥ 1 has natural density 1.

Proof.  Fix k ≥ 1.  If r < 2^k is good (3^(oddCount k r) < 2^k), the shift
lemma gives T^[k] (r + 2^k m) = T^[k] r + 3^(oddCount k r) m < r + 2^k m as
soon as m > T^[k] r.  So among the n < N, all but O(1) members of every good
class drop, and the density of dropping numbers is at least
goodCount k / 2^k ≥ 1 - ρ^k.  Let k → ∞.
-/

namespace Terras

open Finset Filter Topology

/-- `n` has finite stopping time: some later iterate is smaller than `n`. -/
def Drops (n : ℕ) : Prop := ∃ j, 0 < j ∧ T^[j] n < n

open scoped Classical in
/-- The number of `n < N` with finite stopping time. -/
noncomputable def dropCount (N : ℕ) : ℕ := #{n ∈ range N | Drops n}

/-- The number of good residues `r < 2^k`: those with `3^(oddCount k r) < 2^k`. -/
def goodCount (k : ℕ) : ℕ := #{r ∈ range (2 ^ k) | ¬ 2 ^ k ≤ 3 ^ oddCount k r}

lemma badCount_add_goodCount (k : ℕ) : badCount k + goodCount k = 2 ^ k := by
  rw [badCount, goodCount, card_filter_add_card_filter_not, card_range]

/-- A bound for `T^[k] r` over all `r < 2^k`. -/
def bigM (k : ℕ) : ℕ := ∑ r ∈ range (2 ^ k), (T^[k] r + 1)

lemma iterate_lt_bigM {k r : ℕ} (hr : r < 2 ^ k) : T^[k] r < bigM k := by
  have := single_le_sum (f := fun r => T^[k] r + 1) (fun _ _ => Nat.zero_le _) (mem_range.2 hr)
  unfold bigM
  omega

/-- In a good residue class, every member `r + 2^k m` with `m > T^[k] r` drops. -/
lemma drops_of_good {k r m : ℕ} (hk : 0 < k) (hgood : 3 ^ oddCount k r < 2 ^ k)
    (hm : T^[k] r < m) : Drops (r + 2 ^ k * m) := by
  refine ⟨k, hk, ?_⟩
  rw [iterate_shift]
  nlinarith [Nat.mul_le_mul_right m (Nat.succ_le_of_lt hgood)]

lemma dropCount_mono {N N' : ℕ} (h : N ≤ N') : dropCount N ≤ dropCount N' := by
  classical
  unfold dropCount
  exact card_le_card (filter_subset_filter _ (range_subset_range.2 h))

lemma dropCount_le (N : ℕ) : dropCount N ≤ N := by
  classical
  unfold dropCount
  exact (card_filter_le _ _).trans (card_range N).le

open scoped Classical in
lemma dropCount_split (k Q : ℕ) :
    dropCount (2 ^ k * (Q + 1)) =
      dropCount (2 ^ k * Q) + #{r ∈ range (2 ^ k) | Drops (2 ^ k * Q + r)} := by
  unfold dropCount
  simp only [card_filter]
  rw [mul_add, mul_one, sum_range_add]

/-- Counting: `dropCount (2^k Q) ≥ (Q - bigM k) * goodCount k`. -/
lemma dropCount_lower (k : ℕ) (hk : 0 < k) :
    ∀ Q, (Q - bigM k) * goodCount k ≤ dropCount (2 ^ k * Q)
  | 0 => by simp
  | Q + 1 => by
    classical
    have ih := dropCount_lower k hk Q
    rw [dropCount_split]
    by_cases hQ : bigM k ≤ Q
    · have hgood : goodCount k ≤ #{r ∈ range (2 ^ k) | Drops (2 ^ k * Q + r)} := by
        apply card_le_card
        intro r hr
        simp only [mem_filter, mem_range] at hr ⊢
        refine ⟨hr.1, ?_⟩
        have := drops_of_good hk (not_le.mp hr.2) (lt_of_lt_of_le (iterate_lt_bigM hr.1) hQ)
        rw [show 2 ^ k * Q + r = r + 2 ^ k * Q by ring]
        exact this
      have : Q + 1 - bigM k = (Q - bigM k) + 1 := by omega
      rw [this, add_mul, one_mul]
      omega
    · have : Q + 1 - bigM k = 0 := by omega
      rw [this, zero_mul]
      exact Nat.zero_le _

/-- **Terras's theorem.**  The set of `n` with finite stopping time has natural density 1. -/
theorem terras : Tendsto (fun N : ℕ => (dropCount N : ℝ) / N) atTop (𝓝 1) := by
  rw [tendsto_order]
  refine ⟨fun a ha => ?_, fun b hb => ?_⟩
  · -- lower bound: pick k with few bad residues, then N large
    have h1a : 0 < 1 - a := by linarith
    have hρk := tendsto_pow_atTop_nhds_zero_of_lt_one ρ_pos.le ρ_lt_one
    obtain ⟨k, ⟨hρa, hρh⟩, hk⟩ := (((hρk.eventually (gt_mem_nhds (half_pos h1a))).and
      (hρk.eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1 / 2)))).and
      (eventually_gt_atTop 0)).exists
    set G : ℝ := (goodCount k : ℝ) with hGdef
    set P : ℝ := (2 : ℝ) ^ k with hPdef
    set Mk : ℝ := (bigM k : ℝ) with hMdef
    have hP : 0 < P := by positivity
    have hGB : (badCount k : ℝ) + G = P := by
      rw [hGdef, hPdef]; exact_mod_cast badCount_add_goodCount k
    have hbad : (badCount k : ℝ) ≤ ρ ^ k * P := (div_le_iff₀ hP).mp (badCount_div_le k)
    have hGa : (1 + a) / 2 * P < G := by nlinarith
    have hG0 : 0 < G := by nlinarith
    obtain ⟨N0, hN0⟩ := exists_nat_gt (2 * (1 + Mk) * G / (1 - a))
    filter_upwards [eventually_ge_atTop (max N0 1)] with N hN
    have hN1 : (1 : ℝ) ≤ N := by exact_mod_cast le_of_max_le_right hN
    have hNN0 : (N0 : ℝ) ≤ N := by exact_mod_cast le_of_max_le_left hN
    have hv : 2 * (1 + Mk) * G < (1 - a) * N := by
      have := (div_lt_iff₀ h1a).mp hN0
      nlinarith
    -- the counting bound at Q = N / 2^k
    set Q := N / 2 ^ k with hQdef
    have hQ1 : (N : ℝ) < P * ((Q : ℝ) + 1) := by
      have := Nat.lt_mul_div_succ N (by positivity : 0 < 2 ^ k)
      rw [hPdef]; exact_mod_cast this
    have hcount : (((Q - bigM k : ℕ) : ℝ)) * G ≤ dropCount N := by
      have := (dropCount_lower k hk Q).trans (dropCount_mono (Nat.mul_div_le N (2 ^ k)))
      rw [hGdef]; exact_mod_cast this
    have hsub : (Q : ℝ) - Mk ≤ ((Q - bigM k : ℕ) : ℝ) := by
      have : Q ≤ Q - bigM k + bigM k := by omega
      have : (Q : ℝ) ≤ ((Q - bigM k : ℕ) : ℝ) + Mk := by rw [hMdef]; exact_mod_cast this
      linarith
    have hD : ((Q : ℝ) - Mk) * G ≤ dropCount N :=
      (mul_le_mul_of_nonneg_right hsub hG0.le).trans hcount
    rw [lt_div_iff₀ (by linarith)]
    -- P * D ≥ P (Q - M) G = P (Q+1) G - P (1+M) G > N G - P (1+M) G
    have e1 : (N : ℝ) * G < P * ((Q : ℝ) + 1) * G := mul_lt_mul_of_pos_right hQ1 hG0
    have e2 : (N : ℝ) * ((1 + a) / 2 * P) < N * G := mul_lt_mul_of_pos_left hGa (by linarith)
    have e3 : P * (2 * (1 + Mk) * G) < P * ((1 - a) * N) := mul_lt_mul_of_pos_left hv hP
    have e4 : P * (((Q : ℝ) - Mk) * G) ≤ P * dropCount N := mul_le_mul_of_nonneg_left hD hP.le
    have key : P * (a * N) < P * dropCount N := by nlinarith
    exact lt_of_mul_lt_mul_left key hP.le
  · -- upper bound: dropCount N ≤ N
    refine Eventually.of_forall fun N => lt_of_le_of_lt ?_ hb
    rcases Nat.eq_zero_or_pos N with rfl | hN
    · simp
    · rw [div_le_one (by exact_mod_cast hN)]
      exact_mod_cast dropCount_le N

end Terras
