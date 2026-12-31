"""Kernel cost vs number of groups checked: rowN n := (List.range n).all (ok B H), and single groups.
usage: python3 -B kexp2.py B H spec   spec = 'n:8' (first 8 groups) | 'j:16' (group 16 only) | 'and:1,16' (two groups via &&)"""
import sys, json
import run_lean
from run_lean import run
B, H, spec = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
kind, val = spec.split(":")
if kind == "n":
    body = f"example : (List.range {val}).all (ok {B} {H}) = true := by decide +kernel"
elif kind == "j":
    body = f"example : ok {B} {H} {val} = true := by decide +kernel"
elif kind == "and":
    js = val.split(",")
    body = "example : (" + " && ".join(f"ok {B} {H} {x}" for x in js) + ") = true := by decide +kernel"
elif kind == "sep":   # separate examples, one per group
    js = val.split(",")
    body = "\n".join(f"example : ok {B} {H} {x} = true := by decide +kernel" for x in js)
run_lean.body = lambda m, B_, H_: "\n" + body + "\n"
rec = run("kexp2_" + kind, B, H, 1500)
rec.update(spec=spec)
print(json.dumps({k: rec[k] for k in ("spec", "B", "real", "user", "sys", "maxrss_MB", "returncode", "output")}))
