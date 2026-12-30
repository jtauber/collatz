import EscapeCore

/- A dangerous fourth valley requires a rapid rise *and* three
short intervening falls. Group the first rise, then restore its
exact length only when a residue survives. -/
namespace ShortFalls
open Cycles Terras Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 20000

def restore (a b z : ℕ) : Bool :=
  (List.range (b-a+1)).all fun i =>
    let r := z / 3^i
    let h := 2^(a+i)*r
    decide (z ≠ 3^i*r ∨ 2^76 < h ∨ Escape.walk 10 (h-1) ≤ 2)

def test (a b m n : ℕ) : Bool :=
  let p := 101-b
  let M := 2^p
  let u := FullModulus.inverse (3^a) p (p.log2+1)
  let c := (FullModulus.inverse (3^(a+m)) p (p.log2+1)*2^m)%M
  let v := (FullModulus.inverse (3^(a+m+n)) p (p.log2+1)*2^(m+n))%M
  let T := 3^(b-a)*2^(76-b)
  decide (u < M ∧ c < M ∧ v < M ∧ 3^a*u%M = 1%M ∧
    3^(a+m)*c%M = 2^m%M ∧ 3^(a+m+n)*v%M = 2^(m+n)%M) &&
    (List.range 7).all fun i =>
      let q := i+3
      let R := 2^(83+2*q-b)
      let x := u+(M-v)*2^q
      (List.range (q-2)).all fun j =>
        let y := x+(v+M-c)*2^(j+2)
        (List.range (j+1)).all fun h =>
          let z := (y+(c+M-u)*2^(h+1))%R
          decide (T < z) || restore a b z

def group (i : ℕ) : Bool :=
  let a := i*76/13+1
  let b := (i+1)*76/13
  decide (a ≤ b ∧ b ≤ 76 ∧ 3^(b-a)*2^(76-b) < 2^(89-b)) &&
    (List.range (87-a)).all fun j =>
      (List.range (87-a-(j+1))).all fun k => test a b (j+1) (k+1)

end ShortFalls
