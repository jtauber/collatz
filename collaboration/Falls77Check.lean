import EscapeCore

/- A dangerous fourth valley requires a rapid rise *and* three
short intervening falls. Group the first rise, then restore its
exact length only when a residue survives. -/
namespace Falls77
open Cycles Terras Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 20000

def restore (a b z : ℕ) : Bool :=
  (List.range (b-a+1)).all fun i =>
    let r := z / 3^i
    let h := 2^(a+i)*r
    decide (z ≠ 3^i*r ∨ 2^77 < h ∨ Escape.walk 10 (h-1) ≤ 2)

def test (a b m n : ℕ) : Bool :=
  let p := 101-b
  let M := 2^p
  let u := FullModulus.inverse (3^a) p (p.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) p (p.log2+1)*2^m)%M
  let v := (FullModulus.inverse (3^(a+m+n)) p (p.log2+1)*2^(m+n))%M
  let T := 3^(b-a)*2^(77-b)
  decide (u < M ∧ c < M ∧ v < M ∧ 3^a*u%M = 1%M ∧
    3^(a+m)*c%M = 2^m%M ∧ 3^(a+m+n)*v%M = 2^(m+n)%M) &&
    (List.range 8).all fun i =>
      let q := i+3
      let R := 2^(81+2*q-b)
      let x := u+(M-v)*2^q
      (List.range (q-2)).all fun j =>
        let y := x+(v+M-c)*2^(j+2)
        (List.range (j+1)).all fun h =>
          let z := (y+(c+M-u)*2^(h+1))%R
          decide (T < z) || restore a b z

def group (i : ℕ) : Bool :=
  let a := i*77/13+1
  let b := (i+1)*77/13
  decide (a ≤ b ∧ b ≤ 77 ∧ 3^(b-a)*2^(77-b) < 2^(87-b)) &&
    (List.range (87-a)).all fun j =>
      (List.range (87-a-(j+1))).all fun k => test a b (j+1) (k+1)

set_option Elab.async false
set_option maxHeartbeats 600000000

theorem check0 : group 0 = true := by decide +kernel
theorem check1 : group 1 = true := by decide +kernel
theorem check2 : group 2 = true := by decide +kernel
theorem check3 : group 3 = true := by decide +kernel
theorem check4 : group 4 = true := by decide +kernel
theorem check5 : group 5 = true := by decide +kernel
theorem check6 : group 6 = true := by decide +kernel
theorem check7 : group 7 = true := by decide +kernel
theorem check8 : group 8 = true := by decide +kernel
theorem check9 : group 9 = true := by decide +kernel
theorem check10 : group 10 = true := by decide +kernel
theorem check11 : group 11 = true := by decide +kernel
theorem check12 : group 12 = true := by decide +kernel

end Falls77
