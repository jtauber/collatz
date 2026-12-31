"""Kernel sub-experiments: where do the kernel's time and memory go?
usage: python3 -B kexp.py NAME B H j    NAME in {row, ok, inv, invmask, pow3, mask}"""
import sys, json
from run_lean import run, DEFS
name, B, H, j = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
a, b = j*B//32 + 1, (j+1)*B//32
D = H - b
bodies = {
  "row": f"example : row {B} {H} = true := by decide +kernel",
  "ok": f"example : ok {B} {H} {j} = true := by decide +kernel",
  # the inverse and its check only (no masks)
  "inv": f"example : (3^{a} * inv3 (3^{a}) {D} ({D}.log2+1)) &&& (2^{D}-1) = 1 := by decide +kernel",
  # inverse with z masked to D bits first (what a leaner formulation would do)
  "invmask": f"example : ((3^{a} &&& (2^{D}-1)) * inv3 (3^{a} &&& (2^{D}-1)) {D} ({D}.log2+1)) &&& (2^{D}-1) = 1 := by decide +kernel",
  # just the power 3^a
  "pow3": f"example : 3^{a} % 4 = {pow(3, a, 4)} := by decide +kernel",
}
import run_lean
mode = "kexp_" + name
run_lean.body = lambda m, B_, H_: "\n" + bodies[name] + "\n"
rec = run(mode, B, H, 1500, extra="")
rec.update(exp=name, j=j, a=a, D=D)
print(json.dumps(rec))
