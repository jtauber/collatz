"""Time the same eight, sixteen and thirty-two groups in Lean's kernel.
Run from collaboration/ with LEAN_PATH set as in check.sh. Set LEAN_BIN to
the repository's lean executable if it is not on PATH.
"""
import os
import resource
import subprocess
import time


def bench(name, body, bits, height, groups):
    source = f"""import StridePair
open Suffix
set_option Elab.async false
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
theorem test : {body} := by decide +kernel
#print axioms test
"""
    before = resource.getrusage(resource.RUSAGE_CHILDREN).ru_utime
    start = time.monotonic()
    subprocess.run([os.environ.get("LEAN_BIN", "lean"), "-j1", "--stdin"],
                   input=source, text=True, check=True)
    cpu = resource.getrusage(resource.RUSAGE_CHILDREN).ru_utime - before
    print(name, bits, height, groups, f"user {cpu:.3f}s",
          f"wall {time.monotonic()-start:.3f}s", flush=True)


if __name__ == "__main__":
    t = 65536
    for g in (8, 16, 32):
        b = g*t
        h = b + (485*t+305)//306 + 60
        bench("base", "True", b, h, g)
        bench("stride", f"Stride.check {t} {h} {g} = true", b, h, g)
        bench("direct", f"(List.range {g}).all (ScalePair.fast {b} {h} {g}) = true", b, h, g)
