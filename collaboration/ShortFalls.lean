import ShortFall0
import ShortFall1
import ShortFall2
import ShortFall3
import ShortFallCheck
import HeightProfile

namespace ShortFalls
open Cycles Terras Suffix RunBridge Real
set_option maxHeartbeats 32000000
set_option maxRecDepth 20000

private theorem residue {R M z l d q u c v : ℕ} (hm : R ∣ M)
    (hu : u < M) (hc : c < M) (hv : v < M)
    (h : z+u*2^l+c*2^d+v*2^q ≡ u+c*2^l+v*2^d [MOD R]) :
    u+(M-v)*2^q+(v+M-c)*2^d+(c+M-u)*2^l ≡ z [MOD R] := by
  apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl (u*2^l+c*2^d+v*2^q))
  have e : u+(M-v)*2^q+(v+M-c)*2^d+(c+M-u)*2^l+(u*2^l+c*2^d+v*2^q) =
      u+c*2^l+v*2^d+M*(2^l+2^d+2^q) := by
    have e1 := congrArg (fun t => t*2^q) (Nat.sub_add_cancel hv.le)
    have e2 := congrArg (fun t => t*2^d) (Nat.sub_add_cancel (by omega : c ≤ v+M))
    have e3 := congrArg (fun t => t*2^l) (Nat.sub_add_cancel (by omega : u ≤ c+M))
    nlinarith only [e1,e2,e3]
  rw [e, ← add_assoc z, ← add_assoc z]
  exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hm _)).add_left _).trans h.symm

private theorem recover {x a b k r : ℕ} (ha : a ≤ k) (hb : k ≤ b)
    (hr : x+1=2^k*r) (hx : x < 2^76)
    (h : restore a b (3^(k-a)*r) = true) :
    T^[2^10] x ≤ 2 := by
  simp only [restore,List.all_eq_true,List.mem_range,decide_eq_true_eq] at h
  specialize h (k-a) (by omega)
  rw [Nat.mul_div_cancel_left _ (by positivity : 0 < 3^(k-a)),
    Nat.add_sub_of_le ha,←hr,Nat.add_sub_cancel,Escape.walk_eq] at h
  omega

private theorem small {x a b k r : ℕ} (ha : a ≤ k) (hb : k ≤ b) (hB : b ≤ 76)
    (hr : x+1=2^k*r) (hx : x < 2^76) :
    3^(k-a)*r ≤ 3^(b-a)*2^(76-b) := by
  have he : r ≤ 2^(76-k) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.two_pow_pos k)
    rw [←hr,←pow_add,Nat.add_sub_of_le (by omega : k ≤ 76)]
    omega
  have he' : r ≤ 3^(b-k)*2^(76-b) := by
    rw [show 76-k = b-k+(76-b) by omega,pow_add] at he
    exact he.trans (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by decide) _))
  apply (Nat.mul_le_mul_left (3^(k-a)) he').trans_eq
  rw [←mul_assoc, ←pow_add, show k-a+(b-k)=b-a by omega]

/-- The weaker exponent 83+2q-b avoids taking any logarithms
inside the finite search. -/
theorem screen {a b k m n w l d f r s t x y z u : ℕ}
    (ha : a ≤ k) (hb : k ≤ b) (hB : b ≤ 76)
    (htop : 3^(b-a)*2^(76-b) < 2^(89-b))
    (hr : x+1=2^k*r) (hx : x < 2^76)
    (hl : 1 ≤ l) (hd : 1 ≤ d) (hf : 1 ≤ f)
    (h1 : 3^k*r=2^l*y+1) (hs : y+1=2^m*s)
    (h2 : 3^m*s=2^d*z+1) (ht : z+1=2^n*t)
    (h3 : 3^n*t=2^f*u+1) (hw : 2^w ∣ u+1)
    (hc : k+m+n+w ≤ 97)
    (big : 306*46+305*(l+d+f+1) < 179*(k+m+n+w))
    (pass : test a b m n = true) : T^[2^10] x ≤ 2 := by
  let q := l+d+f
  have hq : 3 ≤ q ∧ q ≤ 9 := by unfold q; omega
  have hlen : 83+q ≤ k+m+n+w := by unfold q; omega
  let p := 101-b
  let E := 83+2*q-b
  let M := 2^p
  let v0 := FullModulus.inverse (3^a) p (p.log2+1)
  let v1 := (FullModulus.inverse (3^(a+m)) p (p.log2+1)*2^m)%M
  let v2 := (FullModulus.inverse (3^(a+m+n)) p (p.log2+1)*2^(m+n))%M
  have dv : 2^E ∣ M := pow_dvd_pow 2 (show E ≤ p by unfold E p; omega)
  simp only [test,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at pass
  have red := QuadRuns.residue4 (a:=a) (k:=k) (u0:=v0) (u1:=v1) (u2:=v2) (E:=E)
    ha (by unfold E q; unfold q at hlen; omega) h1 hs h2 ht h3 hw
    (Nat.ModEq.of_dvd dv pass.1.2.2.2.1)
    (Nat.ModEq.of_dvd dv pass.1.2.2.2.2.1)
    (Nat.ModEq.of_dvd dv pass.1.2.2.2.2.2)
  have he := residue dv pass.1.1 pass.1.2.1 pass.1.2.2.1 red
  have heq : (v0+(M-v2)*2^q+(v2+M-v1)*2^(l+d)+(v1+M-v0)*2^l)%2^E =
      3^(k-a)*r := by
    have low := (small ha hb hB hr hx).trans_lt htop
    exact Eq.trans he (Nat.mod_eq_of_lt (low.trans_le
      (Nat.pow_le_pow_right (by decide : 0 < 2) (show 89-b ≤ E by unfold E; omega))))
  have check := pass.2 (q-3) (by omega)
  rw [Nat.sub_add_cancel hq.1] at check
  specialize check (l+d-2) (by unfold q; omega) (l-1) (by omega)
  rw [Nat.sub_add_cancel (by omega : 2 ≤ l+d),Nat.sub_add_cancel hl] at check
  rw [heq] at check
  exact recover ha hb hr hx (check.resolve_left (not_lt_of_ge (small ha hb hB hr hx)))

private theorem all_groups (i : ℕ) (hi : i < 13) : group i = true := by
  interval_cases i
  · exact check0
  · exact check1
  · exact check2
  · exact check3
  · exact check4
  · exact check5
  · exact check6
  · exact check7
  · exact check8
  · exact check9
  · exact check10
  · exact check11
  · exact check12

theorem land_four : LandsOn 4 (2^76) := by
  intro x hx hs hu
  have high : 1024 ≤ 2^71 := by decide
  obtain ⟨hk,r,l,hl,hr,h1⟩ := TripleRuns.data hx 0
  obtain ⟨hm,s,d,hd,hs1,h2⟩ := TripleRuns.data hx 1
  obtain ⟨hn,t,f,hf,hs2,h3⟩ := TripleRuns.data hx 2
  obtain ⟨_,hw,_⟩ := FullModulus.block_data hx 3
  have h0 : start x 0 < 2^76 := by rwa [start_zero]
  have h77 := h0.trans (by decide : (2:ℕ)^76 < 2^77)
  have hc := QuadRect.cap4_iff_upper.mp Quad77.upper hx h77
  have hp := WindowTriple.upper77 hx h77
  change klen x 0 + klen x 1 + klen x 2 ≤ 87 at hp
  change klen x 0 + klen x 1 + klen x 2 + klen x 3 ≤ 97 at hc
  have hbound : 179*(klen x 0+klen x 1+klen x 2+klen x 3) ≤ 306*46+305*(l+d+f+1) := by
    by_contra! big
    have hk76 : klen x 0 ≤ 76 := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
      ((Nat.le_of_dvd (by omega : 0 < start x 0+1)
        (show 2^klen x 0 ∣ start x 0+1 from ⟨r,hr⟩)).trans h0)
    obtain ⟨i,hi,ha,hb⟩ := bucket (B:=76) (g:=13) (G:=13) hk hk76
    have g := all_groups i hi
    simp only [group,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at g
    have htest := g.2 (klen x 1-1) (by omega) (klen x 2-1) (by omega)
    rw [Nat.sub_add_cancel hm,Nat.sub_add_cancel hn] at htest
    have hit := screen ha hb g.1.2.1 g.1.2.2 hr h0 hl hd hf h1 hs1 h2 hs2 h3 hw hc big htest
    rw [start_zero] at hit
    have low := hu.floor (2^10)
    omega
  have A := Escape.loss (by have := start_floor hu (0+1); omega) hl hr h1
  have B := Escape.loss (by have := start_floor hu (1+1); omega) hd hs1 h2
  have C := Escape.loss (by have := start_floor hu (2+1); omega) hf hs2 h3
  have D := growth hx high hu 3
  have he : (179:ℝ)*(klen x 0+(klen x 1:ℝ)+klen x 2+klen x 3) ≤
      306*46+305*((l:ℝ)+d+f+1) := by exact_mod_cast hbound
  have hh : Height (start x 0) (306*76) := height_of_lt h0
  apply height_pow (h:=306*122) _ le_rfl
  unfold Height at hh ⊢
  push_cast at hh ⊢
  linarith only [hh,A,B,C,D,mul_le_mul_of_nonneg_right he
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le]

/-- The only new arithmetic hypothesis beyond Common is the
classification of high starts in five runs at 74 bits. -/
theorem runs_ge_141 (data : Common) (five : Five74)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x := by
  exact runs_ge_141_of_five74 data (fun y hy hs => land_four y hy
    (hs.trans (by decide : 7*2^73 < (2:ℕ)^76))) five hx hp hcyc hreach hnt

#print axioms land_four
#print axioms runs_ge_141
end ShortFalls
