import TenRise.Prefix

/-! Clear a terminal window in a three- or seven-position complement. -/
namespace TenRise
open Cycles Terras RunBridge Suffix Finset Trade Real
open NineRise (Seven High)
set_option maxHeartbeats 6000000
set_option maxRecDepth 20000

def Clear (y m t : ℕ) := ∃ a : ℕ, ∀ i < m-t, cutoff ≤ start y (a+i)

theorem clear {y p t r : ℕ} (seven : Seven) (ten : Cover) (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ 106)
    (Z : Envelope y 74 (shift74 36)) (D : High y (runs p y) 46 t)
    (cases' : (t=3 ∧ r=0 ∧ 72057431991 ≤ oddCount p y) ∨
      (t=7 ∧ r=4 ∧ p=10439860591 ∧ oddCount p y=6586818670)) :
    Clear y (runs p y) r := by
  obtain ⟨a,H⟩ := D
  let m := runs p y
  let u := a + (m-t)
  have ht : t ≤ 7 := by omega
  have up : 0 < u := by unfold u m; omega
  have high (i : ℕ) (hi : t ≤ i) (im : i < m) : 2^46 ≤ start y (u+i) := by
    rw [show u+i = a+(i-t)+runs p y by unfold u m; omega, start_period hy hp hc he]
    exact H _ (by unfold m at im; omega)
  let lows := (range m).filter fun i => start y (u+i) < cutoff
  have isLow (i : ℕ) : i ∈ lows ↔ i < m ∧ start y (u+i) < cutoff := by
    simp [lows]
  by_cases ne : lows.Nonempty
  · let b := lows.max' ne
    obtain ⟨bm,bl⟩ := (isLow b).mp (Finset.max'_mem lows ne)
    have bt : b < t := by
      by_contra! h
      exact bl.not_ge (le_trans (by decide : cutoff ≤ 2^46) (high b h bm))
    have after (j : ℕ) (hj : b < j) (jm : j < m) : cutoff ≤ start y (u+j) := by
      by_contra! l
      have : j ≤ b := Finset.le_max' lows j ((isLow j).mpr ⟨jm,l⟩)
      omega
    refine ⟨u+(b+1), fun i hi => ?_⟩
    rw [Nat.add_assoc]
    by_cases small : b+1+i < m
    · exact after _ (by omega) small
    let j := b+1+i-m
    have jb : j+r ≤ b := by change i < m-r at hi; unfold j; omega
    rw [show u+(b+1+i)=u+j+runs p y by change i < m-r at hi; unfold j; omega,start_period hy hp hc he]
    by_contra! l
    have shift (i : ℕ) : start (start y (u+b)) i = start y (u+(b+i)) := by
      induction i with
      | zero => rw [start_zero,Nat.add_zero]
      | succ i ih => rw [start_succ, ih, ← Nat.add_assoc b i 1, ← Nat.add_assoc u (b+i) 1, start_succ]
    have bw : Window (start y (u+b)) := by
      refine ⟨?_,?_,?_⟩
      · rw [shift]; exact after _ (by omega) (by unfold m; omega)
      · rw [shift]; exact after _ (by omega) (by unfold m; omega)
      · intro w hw hw'
        rw [shift]
        exact high _ (by omega) (by unfold m; omega)
    have cap := lowEnd seven ten hy hu hp hc he (s:=36) hn (by decide) Z (u+b) bl bw
    rcases cases' with big | one
    · have := cap.1; omega
    · have := cap.2 one.2.2.1 (u+j-1) (b-j) (by omega) (by omega) (by omega) (by omega)
        (by rwa [Nat.sub_add_cancel (by omega)])
      omega
  · refine ⟨u,fun i hi => ?_⟩
    by_contra! l
    exact ne ⟨i,(isLow i).mpr ⟨by unfold m; omega,l⟩⟩

#print axioms clear
end TenRise
