"""Time the Lean `row B H` check from collaboration/CLAUDE_CODEX.md ("Lean mask lemma and numerical checks").

usage: python3 -B run_lean.py MODE B H [timeout_s]
  MODE = kernel : example : row B H = true := by decide +kernel
         eval   : #eval row B H          (IR interpreter; big-Nat ops are runtime primitives)
         defs   : definitions only (baseline: startup + import Std + elaboration of the defs)
Runs `lake env lean FILE` from the terras directory under /usr/bin/time -l and prints one JSON line.
"""
import os, re, signal, subprocess, sys, time, json

HERE = os.path.dirname(os.path.abspath(__file__))
LEANDIR = os.path.join(HERE, "lean")
TERRAS = "/Users/jtauber/Development/AI/collatz/terras"

DEFS = r"""import Std
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def inv3 (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv3 z D j
   let M := 2 ^ min D (2 ^ (j+1))
   u * (M+2-(z*u &&& (M-1))) &&& (M-1)
def live (D w u v : Nat) : Nat → Nat
 | 0 => 2^D-1
 | i+1 =>
   let c := (u <<< (w-i)) &&& (2^D-1)
   live D w u v i &&& (if v.testBit i then c else 2^D-1-c)

def ok (B H j : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let M := 2^D
 let T := 3^(b-a) <<< (B-b)
 let z := 3^a
 let u := inv3 z D (D.log2+1)
 let w := D-((3^(b-a)).log2+1+(B-b))
 let X := u >>> (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
def row (B H : Nat) : Bool :=
 decide (32 ≤ B ∧ B < H) && (List.range 32).all (ok B H)
"""


FIXDEFS = r"""
-- Fixed variant: identical to `ok`/`row` except that `(3^(b-a)).log2` (which the kernel evaluates by
-- unfolding `Nat.log2`, quadratic in the bit length) is replaced by a shift-based binary search `lg`.
def lgAux : Nat → Nat → Nat → Nat
  | 0, m, acc => acc + (if 2 ≤ m then 1 else 0)
  | k+1, m, acc => if m >>> 2^k = 0 then lgAux k m acc else lgAux k (m >>> 2^k) (acc + 2^k)
def lg (n : Nat) : Nat := lgAux 41 n 0
def okF (B H j : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let M := 2^D
 let T := 3^(b-a) <<< (B-b)
 let z := 3^a
 let u := inv3 z D (D.log2+1)
 let w := D-(lg (3^(b-a))+1+(B-b))
 let X := u >>> (D-w)
 decide (485*b ≤ 306*(H-1-B)) ||
 (decide (z*u &&& (M-1) = 1) &&
   if D ≤ 256 then
     (List.range D).all fun l => decide (T < ((M+u-((u <<< (l+1)) &&& (M-1))) &&& (M-1)))
   else decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0)
def rowF (B H : Nat) : Bool :=
 decide (32 ≤ B ∧ B < H) && (List.range 32).all (okF B H)
"""


CHAINDEFS = r"""
-- Chain prototype (timing only; soundness proof not written): one inverse per row, then
-- u_j = 3^-(a_j) mod 2^D_j obtained by multiplying by the small power 3^(a_{j+1}-a_j).
def inv3m (z D : Nat) : Nat → Nat
 | 0 => 1
 | j+1 =>
   let u := inv3m z D j
   let M := 2 ^ min D (2 ^ (j+1))
   u * (M+2-((z &&& (M-1))*u &&& (M-1))) &&& (M-1)
def okMask (B H j u : Nat) : Bool :=
 let a := j*B/32+1
 let b := (j+1)*B/32
 let D := H-b
 let T := 3^(b-a) <<< (B-b)
 let w := D-(lg (3^(b-a))+1+(B-b))
 let X := u >>> (D-w)
 decide (0<w ∧ T < 2^(D-w) ∧ 1<X) && live D w u X w == 0 && live D w u (X-1) w == 0
-- checks groups k-1, ..., 0 given V = 3^-(a_{k-1}) mod 2^D0
def chainGo (B H D0 : Nat) : Nat → Nat → Bool
 | 0, _ => true
 | k+1, V =>
   let b := (k+1)*B/32
   let D := H-b
   (decide (485*b ≤ 306*(H-1-B)) || okMask B H k (V &&& (2^D-1))) &&
   chainGo B H D0 k (V * 3^(k*B/32 - (k-1)*B/32) &&& (2^D0-1))
def rowC (B H : Nat) : Bool :=
 let D0 := H - B/32
 let am := 31*B/32+1
 let z := 3^am &&& (2^D0-1)
 let V := inv3m z D0 (D0.log2+1)
 decide (32 ≤ B ∧ B < H ∧ 256 < H - B) && decide (z*V &&& (2^D0-1) = 1) && chainGo B H D0 32 V
"""


def body(mode, B, H):
    if mode == "kernelC":
        return FIXDEFS + CHAINDEFS + f"\nexample : rowC {B} {H} = true := by decide +kernel\n"
    if mode == "evalC":
        return FIXDEFS + CHAINDEFS + f"\n#eval rowC {B} {H}\n"
    if mode == "kernelF":
        return FIXDEFS + f"\nexample : rowF {B} {H} = true := by decide +kernel\n"
    if mode == "evalF":
        return FIXDEFS + f"\n#eval rowF {B} {H}\n"
    if mode == "kernel":
        return f"\nexample : row {B} {H} = true := by decide +kernel\n"
    if mode == "eval":
        return f"\n#eval row {B} {H}\n"
    return "\n"


def run(mode, B, H, timeout, extra="", envx=None):
    os.makedirs(LEANDIR, exist_ok=True)
    fn = os.path.join(LEANDIR, f"row_{mode}_{B}_{H}.lean")
    with open(fn, "w") as f:
        f.write(DEFS + extra + body(mode, B, H))
    env = dict(os.environ)
    env["PATH"] = os.path.expanduser("~/.elan/bin") + ":" + env["PATH"]
    if envx:
        env.update(envx)
    t0 = time.time()
    p = subprocess.Popen(["/usr/bin/time", "-l", "lake", "env", "lean", fn], cwd=TERRAS, env=env,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        out, err = p.communicate(timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
        timed_out = True
    rec = dict(mode=mode, B=B, H=H, timed_out=timed_out, returncode=p.returncode, wall_outer=round(time.time()-t0, 3))
    m = re.search(r"([\d.]+) real\s+([\d.]+) user\s+([\d.]+) sys", err)
    if m:
        rec.update(real=float(m.group(1)), user=float(m.group(2)), sys=float(m.group(3)))
    m = re.search(r"(\d+)\s+maximum resident set size", err)
    if m:
        rec["maxrss_MB"] = round(int(m.group(1))/2**20, 1)
    m = re.search(r"(\d+)\s+peak memory footprint", err)
    if m:
        rec["peak_footprint_MB"] = round(int(m.group(1))/2**20, 1)
    msg = (out.strip() + " " + "\n".join(l for l in err.splitlines() if not re.match(r"^\s*\d+\s+[a-z]", l) and "real" not in l)).strip()
    rec["output"] = msg[-600:]
    return rec


if __name__ == "__main__":
    mode, B, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 1200
    print(json.dumps(run(mode, B, H, timeout)), flush=True)
