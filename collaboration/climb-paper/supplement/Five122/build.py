#!/usr/bin/env python3
"""Parallel Lean 4 kernel builder for Five122 (Cap 5 122 145)."""

import argparse
import glob
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work-lean")
LEAN_BIN = os.environ.get(
    "LEAN_BIN",
    os.path.expanduser("~/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean"),
)


def make_env():
    terras = os.path.join(os.path.dirname(ROOT), "terras")
    paths = [WORK, os.path.join(terras, ".lake/build/lib/lean")]
    paths.extend(sorted(glob.glob(os.path.join(terras, ".lake/packages/*/.lake/build/lib/lean"))))
    env = os.environ.copy()
    env["LEAN_PATH"] = ":".join(paths)
    return env


def build_one(mod: str, env: dict, force: bool = False):
    src = os.path.join(ROOT, mod.replace(".", "/") + ".lean")
    out = os.path.join(WORK, mod.replace(".", "/") + ".olean")
    log = os.path.join(WORK, mod.replace(".", "/") + ".log")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not force and os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
        return (mod, 0, 0.0, "cached")
    t0 = time.time()
    p = subprocess.run(
        [LEAN_BIN, "-o", out, src],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    dt = time.time() - t0
    with open(log, "w") as f:
        f.write(p.stdout)
        f.write(p.stderr)
    return (mod, p.returncode, dt, (p.stdout + p.stderr).strip())


def run_wave(mods, env, jobs, force=False):
    t0 = time.time()
    failed = []
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(build_one, m, env, force): m for m in mods}
        for fut in as_completed(futs):
            mod, rc, dt, msg = fut.result()
            status = "OK" if rc == 0 else f"FAIL({rc})"
            print(f"  [{status:7s}] {mod:22s} {dt:6.1f}s" + (f"  ({msg[:120]})" if msg and rc != 0 else ""), flush=True)
            if rc != 0:
                failed.append((mod, msg))
    print(f"Wave done in {time.time() - t0:.1f}s ({len(mods) - len(failed)}/{len(mods)} OK)", flush=True)
    if failed:
        for mod, msg in failed[:3]:
            print(f"\n--- {mod} ---\n{msg}", file=sys.stderr)
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--slices-only", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    env = make_env()

    print("Wave 1: Kernel + Loader", flush=True)
    run_wave(["Five122.Kernel", "Five122.Loader"], env, min(2, args.jobs), args.force)

    print("Wave 2: Data", flush=True)
    run_wave(["Five122.Data"], env, 1, args.force)

    print(f"Wave 3: Boundary + 36 parallel slices ({args.jobs} workers)", flush=True)
    slices = (
        ["Five122.Boundary"]
        + [f"Five122.Stage1_{i:02d}" for i in range(12)]
        + [f"Five122.Stage2_{i:02d}" for i in range(16)]
        + [f"Five122.Stage3_{i:02d}" for i in range(8)]
    )
    run_wave(slices, env, args.jobs, args.force)

    print("Wave 4: Slices", flush=True)
    run_wave(["Five122.Slices"], env, 1, args.force)

    if args.slices_only:
        return

    print("Wave 5: Bridge", flush=True)
    run_wave(["Five122.Bridge"], env, 1, args.force)

    print("Wave 6: Complete (Cap 5 122 145)", flush=True)
    mod, rc, dt, msg = build_one("Five122.Complete", env, force=True)
    print(f"  [{'OK' if rc == 0 else 'FAIL':7s}] {mod:22s} {dt:6.1f}s", flush=True)
    if msg:
        print(msg, flush=True)
    if rc != 0:
        sys.exit(rc)

    print("Wave 7: Cycle99 (99 unconditional / 142 conditional runs)", flush=True)
    mod, rc, dt, msg = build_one("Five122.Cycle99", env, force=args.force)
    print(f"  [{'OK' if rc == 0 else 'FAIL':7s}] {mod:22s} {dt:6.1f}s", flush=True)
    if msg:
        print(msg, flush=True)
    if rc != 0:
        sys.exit(rc)


if __name__ == "__main__":
    main()
