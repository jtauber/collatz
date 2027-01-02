#!/usr/bin/env python3
"""Parallel Lean 4 kernel builder for Five202 (NextRise.complete202 + Cycle100: 100/143 runs).

Respects collaboration/MACHINE.md: defaults to --jobs 8, LEAN_NUM_THREADS=1 per worker,
nice -n 10, -R collaboration, and logs per-module wall/user time and peak footprint/RSS.
"""

import argparse
import glob
import os
import re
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
    env["LEAN_NUM_THREADS"] = "1"
    return env


def parse_peak_gib(stderr_text: str):
    fp = re.search(r"(\d+)\s+peak memory footprint", stderr_text)
    rss = re.search(r"(\d+)\s+maximum resident set size", stderr_text)
    fp_gb = int(fp.group(1)) / (1024**3) if fp else None
    rss_gb = int(rss.group(1)) / (1024**3) if rss else None
    return fp_gb, rss_gb


def build_one(mod: str, env: dict, force: bool = False):
    src = os.path.join(ROOT, mod.replace(".", "/") + ".lean")
    out = os.path.join(WORK, mod.replace(".", "/") + ".olean")
    log = os.path.join(WORK, mod.replace(".", "/") + ".log")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not force and os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
        return (mod, 0, 0.0, None, None, "cached")
    t0 = time.time()
    cmd = ["nice", "-n", "10", "/usr/bin/time", "-l", LEAN_BIN, "-R", ROOT, "-o", out, src]
    p = subprocess.run(
        cmd,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    dt = time.time() - t0
    fp_gb, rss_gb = parse_peak_gib(p.stderr)
    with open(log, "w") as f:
        f.write(p.stdout)
        f.write(p.stderr)
    return (mod, p.returncode, dt, fp_gb, rss_gb, (p.stdout + p.stderr).strip())


def run_wave(mods, env, jobs, force=False):
    t0 = time.time()
    failed = []
    max_fp = 0.0
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(build_one, m, env, force): m for m in mods}
        for fut in as_completed(futs):
            mod, rc, dt, fp_gb, rss_gb, msg = fut.result()
            status = "OK" if rc == 0 else f"FAIL({rc})"
            mem_s = ""
            if fp_gb is not None:
                max_fp = max(max_fp, fp_gb)
                mem_s = f"  fp={fp_gb:.2f}GiB"
                if rss_gb is not None:
                    mem_s += f" rss={rss_gb:.2f}GiB"
            err_s = f"  ({msg[:120]})" if msg and rc != 0 else ""
            print(f"  [{status:7s}] {mod:22s} {dt:6.1f}s{mem_s}{err_s}", flush=True)
            if rc != 0:
                failed.append((mod, msg))
    print(
        f"Wave done in {time.time() - t0:.1f}s ({len(mods) - len(failed)}/{len(mods)} OK"
        + (f", max_fp={max_fp:.2f}GiB)" if max_fp > 0 else ")"),
        flush=True,
    )
    if failed:
        for mod, msg in failed[:3]:
            print(f"\n--- {mod} ---\n{msg}", file=sys.stderr)
        sys.exit(1)


def all_modules(slices_only: bool):
    w1 = ["Five202.Kernel", "Five202.Loader"]
    w2 = ["Five202.Data"]
    w3 = (
        [f"Five202.Stage2_{i:02d}" for i in range(32)]
        + [f"Five202.Stage3_{i:02d}" for i in range(16)]
        + [f"Five202.Stage1_{i:02d}" for i in range(16)]
        + ["Five202.Boundary"]
    )
    w4 = ["Five202.Slices"]
    if slices_only:
        return [("Wave 1: Kernel + Loader", w1, 2), ("Wave 2: Data", w2, 1),
                ("Wave 3: Boundary + 64 slices", w3, None), ("Wave 4: Slices", w4, 1)]
    return [
        ("Wave 1: Kernel + Loader", w1, 2),
        ("Wave 2: Data", w2, 1),
        ("Wave 3: Boundary + 64 parallel slices", w3, None),
        ("Wave 4: Slices", w4, 1),
        ("Wave 5: NextRise + Bridge", ["NextRise", "Five202.Bridge"], 1),
        ("Wave 6: Complete (NextRise.complete202)", ["Five202.Complete"], 1),
        ("Wave 7: Cycle100 (100 unconditional / 143 conditional runs)", ["Five202.Cycle100"], 1),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=8, help="Parallel workers (<= 8 per MACHINE.md)")
    ap.add_argument("--slices-only", action="store_true")
    ap.add_argument("--only", type=str, default="", help="Comma-separated list of specific modules to build sequentially")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="Verify all source files exist without running Lean")
    args = ap.parse_args()

    if args.only:
        mods = [m.strip() for m in args.only.split(",") if m.strip()]
        env = make_env()
        for m in mods:
            run_wave([m], env, 1, args.force)
        return

    waves = all_modules(args.slices_only)
    if args.dry_run:
        total = 0
        missing = []
        for label, mods, _ in waves:
            print(f"{label}: {len(mods)} module(s)")
            for m in mods:
                src = os.path.join(ROOT, m.replace(".", "/") + ".lean")
                total += 1
                if not os.path.exists(src):
                    missing.append(src)
        if missing:
            print("MISSING FILES:", missing, file=sys.stderr)
            sys.exit(1)
        print(f"DRY RUN PASS: all {total} Lean source modules exist.")
        return

    env = make_env()
    t_all = time.time()
    for label, mods, cap_jobs in waves:
        j = min(cap_jobs, args.jobs) if cap_jobs is not None else args.jobs
        print(f"{label} ({j} worker(s))", flush=True)
        run_wave(mods, env, j, args.force)
    print(f"ALL WAVES COMPLETE in {time.time() - t_all:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
