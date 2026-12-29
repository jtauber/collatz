import Grouped
namespace TripleCheck
open Cycles Terras
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem grouped_sound {B H L G P y j : ℕ} (hy : y%2=1) (hs : start y j < 2^B)
    (hg : 0 < G) (hp : klen y j + klen y (j+1) ≤ P) (ht : groups B H L G P = true) :
    klen y j + klen y (j+1) + klen y (j+2) < H := by
  let k := klen y j
  let m := klen y (j+1)
  obtain ⟨hk,hd,-⟩ := FullModulus.block_data hy j
  have hm := (FullModulus.block_data hy (j+1)).1
  have hkb : k ≤ B := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp
    ((Nat.le_of_dvd (by omega) hd).trans hs)
  change 1 ≤ k at hk
  change 1 ≤ m at hm
  change k+m ≤ P at hp
  have hG : G*B/G = B := Nat.mul_div_cancel_left B hg
  obtain ⟨i,hi,ha,hb⟩ := Suffix.bucket (B:=B) (g:=G) (G:=G) hk (hG.symm ▸ hkb)
  let a := i*B/G+1
  let b := (i+1)*B/G
  have hbB : b ≤ B := (Nat.div_le_div_right (Nat.mul_le_mul_right B hi)).trans hG.le
  change a ≤ k at ha
  change k ≤ b at hb
  simp only [groups,groupTest,List.all_eq_true,List.mem_range] at ht
  specialize ht i hi (m-1) (by omega)
  rw [Nat.sub_add_cancel hm] at ht
  let D := H-b
  let E := D+L
  let u := FullModulus.inverse (3^a) E (E.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) E (E.log2+1)*2^m)%2^E
  simp only [groupMiddle,Bool.and_eq_true,decide_eq_true_eq] at ht
  obtain ⟨⟨hmD,hu0,hc0,hu,hc,hdv⟩,checks⟩ := ht
  change 3^a*u ≡ 1 [MOD 2^E] at hu
  change 3^(a+m)*c ≡ 2^m [MOD 2^E] at hc
  by_contra! h
  obtain ⟨z,l,d,_,hz,hl,hd',_,_,hres⟩ :=
    TripleRuns.triple_condition (L:=L) hy hs ha hb hbB h
  have div : 2^(D+min (l+d) L) ∣ 2^E := pow_dvd_pow _ (by unfold E; omega)
  exact shifts_sound (D:=D) (L:=L) (m:=m) hm hmD hu0 hc0 hdv hz hl hd' checks
    (hres _ u c le_rfl (hu.of_dvd div) (hc.of_dvd div))

theorem pair131 : FullModulus.checkPair 131 146 = true := by decide +kernel

#print axioms grouped_sound
#print axioms pair131
end TripleCheck
