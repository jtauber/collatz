import Top2pCheck

/- Verify disjoint intervals of middle lengths separately so the kernel
can release large intermediate integers between checks. -/
namespace Bands
open Top2p

def Span (B H G i lo hi : ℕ) : Prop :=
  ∀ m, lo ≤ m → m < hi →
    ∃ s n, s ≤ m ∧ m < s+n ∧ groupTopSlice B H 2 G i s n = true

variable {B H G i lo mid hi len : ℕ}

theorem one (h : groupTopSlice B H 2 G i lo len = true) :
    Span B H G i lo (lo+len) :=
  fun _ ha hb => ⟨_,_,ha,hb,h⟩

theorem join (a : Span B H G i lo mid) (b : Span B H G i mid hi) :
    Span B H G i lo hi := by
  intro m ha hb
  by_cases hm : m < mid
  · exact a m ha hm
  · exact b m (le_of_not_gt hm) hb

end Bands
