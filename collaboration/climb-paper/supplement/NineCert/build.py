#!/usr/bin/env python3
"""Parallel Lean 4 kernel builder for NineCert (NineRise.test7 + test53 -> unconditional 105/106 runs).

Respects collaboration/MACHINE.md: defaults to --jobs 6, LEAN_NUM_THREADS=1 per worker,
nice -n 10, -R collaboration, LPT Wave 3 scheduling, and logs per-module wall/CPU time
and peak footprint/RSS.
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


def parse_metrics(stderr_text: str):
    fp = re.search(r"(\d+)\s+peak memory footprint", stderr_text)
    rss = re.search(r"(\d+)\s+maximum resident set size", stderr_text)
    ut = re.search(r"([\d.]+)\s+user", stderr_text)
    st = re.search(r"([\d.]+)\s+sys", stderr_text)
    fp_gb = int(fp.group(1)) / (1024**3) if fp else None
    rss_gb = int(rss.group(1)) / (1024**3) if rss else None
    cpu_s = (float(ut.group(1)) if ut else 0.0) + (float(st.group(1)) if st else 0.0)
    return fp_gb, rss_gb, cpu_s


def build_one(mod: str, env: dict, force: bool = False):
    src = os.path.join(ROOT, mod.replace(".", "/") + ".lean")
    out = os.path.join(WORK, mod.replace(".", "/") + ".olean")
    log = os.path.join(WORK, mod.replace(".", "/") + ".log")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not force and os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
        return (mod, 0, 0.0, 0.0, None, None, "cached")
    t0 = time.time()
    cmd = ["nice", "-n", "10", "/usr/bin/time", "-l", LEAN_BIN, "-R", ROOT, "-o", out, src]
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    dt = time.time() - t0
    fp_gb, rss_gb, cpu_s = parse_metrics(p.stderr)
    with open(log, "w") as f:
        f.write(p.stdout)
        f.write(p.stderr)
    return (mod, p.returncode, dt, cpu_s, fp_gb, rss_gb, (p.stdout + p.stderr).strip())


def run_wave(mods, env, jobs, force=False):
    t0 = time.time()
    failed = []
    max_fp = 0.0
    tot_cpu = 0.0
    done = 0
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(build_one, m, env, force): m for m in mods}
        for fut in as_completed(futs):
            mod, rc, dt, cpu_s, fp_gb, rss_gb, msg = fut.result()
            done += 1
            tot_cpu += cpu_s
            status = "OK" if rc == 0 else f"FAIL({rc})"
            mem_s = ""
            if fp_gb is not None:
                max_fp = max(max_fp, fp_gb)
                mem_s = f"  fp={fp_gb:.2f}GiB"
                if rss_gb is not None:
                    mem_s += f" rss={rss_gb:.2f}GiB"
            err_s = f"  ({msg[:120]})" if msg and rc != 0 else ""
            el = time.time() - t0
            print(
                f"  [{status:7s}] {mod:22s} {dt:6.1f}s{mem_s}  ({done}/{len(mods)} el={el:.0f}s cpu={tot_cpu:.0f}s){err_s}",
                flush=True,
            )
            if rc != 0:
                failed.append((mod, msg))
    print(
        f"Wave done in {time.time() - t0:.1f}s, cpu={tot_cpu:.1f}s ({len(mods) - len(failed)}/{len(mods)} OK"
        + (f", max_fp={max_fp:.2f}GiB)" if max_fp > 0 else ")"),
        flush=True,
    )
    if failed:
        for mod, msg in failed[:3]:
            print(f"\n--- {mod} ---\n{msg}", file=sys.stderr)
        sys.exit(1)


def all_waves(slices_only: bool, with_106: bool):
    w1 = ["NineCert.Kernel", "NineCert.Loader"]
    w2 = ["NineCert.Data"]
    # LPT order: heaviest slices first
    w3 = (
        [f"NineCert.Left53_{i:02d}" for i in range(16)]
        + [f"NineCert.Stage1_7_{i:02d}" for i in range(8)]
        + [f"NineCert.Right53_{i:02d}" for i in range(8)]
        + [f"NineCert.Stage2_7_{i:02d}" for i in range(32)]
        + [f"NineCert.Stage3_7_{i:02d}" for i in range(8)]
        + [f"NineCert.Direct53_{i:02d}" for i in range(8)]
        + [f"NineCert.Direct7_{i:02d}" for i in range(4)]
        + ["NineCert.Heads"]
    )
    w4 = ["NineCert.Slices"]
    if slices_only:
        return [
            ("Wave 1: Kernel + Loader", w1, 2),
            ("Wave 2: Data", w2, 1),
            ("Wave 3: Heads + 84 parallel slices", w3, None),
            ("Wave 4: Slices", w4, 1),
        ]
    ninerise = [
        "NineRise.Split", "NineRise.Prefix", "NineRise.Arcs", "NineRise.Layers",
        "NineRise.Compare", "NineRise.Cycle", "NineRise.SevenData",
        "NineRise.Results", "NineRise.Frontier",
    ]
    waves = [
        ("Wave 0: NineRise dependencies (read-only)", ninerise, 1),
        ("Wave 1: Kernel + Loader", w1, 2),
        ("Wave 2: Data", w2, 1),
        ("Wave 3: Heads + 84 parallel slices", w3, None),
        ("Wave 4: Slices", w4, 1),
        ("Wave 5: Bridge", ["NineCert.Bridge"], 1),
        ("Wave 6: Complete (test7 + test53 -> unconditional 105 runs)", ["NineCert.Complete"], 1),
    ]
    if with_106:
        waves.append(("Wave 7: Cycle106 (unconditional 106 runs with Five329)", ["NineCert.Cycle106"], 1))
    return waves


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6, help="Parallel workers (<= 8 per MACHINE.md)")
    ap.add_argument("--slices-only", action="store_true")
    ap.add_argument("--with-106", action="store_true", help="Also build Cycle106 (requires Five329.Complete)")
    ap.add_argument("--only", type=str, default="", help="Comma-separated modules to build sequentially")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="Verify all source files exist without running Lean")
    args = ap.parse_args()

    if args.only:
        mods = [m.strip() for m in args.only.split(",") if m.strip()]
        env = make_env()
        for m in mods:
            run_wave([m], env, 1, args.force)
        return

    with_106 = args.with_106 or os.path.exists(os.path.join(WORK, "Five329/Complete.olean"))
    waves = all_waves(args.slices_only, with_106)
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
