"""Compile the selected FourRise proofs in dependency order, outside Lake."""
import argparse
import os
import re
import subprocess
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--build", type=Path, default=Path(".work-lean"))
    parser.add_argument("--resume", action="store_true",
                        help="Reuse current objects with the same toolchain and mathlib")
    parser.add_argument("--through", type=int, choices=[333, 532, 852], default=333,
                        help="Largest bit width to include")
    parser.add_argument("--target", action="append",
                        help="Build just the named RiseSource module and its dependencies. Repeatable.")
    args = parser.parse_args()
    sources = {".".join(p.with_suffix("").parts): p
               for p in Path("RiseSource").rglob("*.lean")}
    deps = {name: set(re.findall(r"^import (RiseSource\.\S+)", p.read_text(), re.M))
            for name, p in sources.items()}
    roots = {"RiseSource.Cap125", "RiseSource.Cap203", "RiseSource.Size333.Complete"}
    for bits in (532, 852):
        if bits <= args.through:
            roots.add(f"RiseSource.Size{bits}.Complete")
    pending = args.target or list(roots)
    selected = set()
    while pending:
        name = pending.pop()
        if name not in selected:
            selected.add(name)
            pending.extend(deps.get(name, set()))
    missing = selected - sources.keys()
    sources = {n: sources[n] for n in selected if n in sources}
    deps = {n: deps[n] for n in sources}
    if missing:
        raise SystemExit(f"Missing sources: {sorted(missing)}")
    output = {name: args.build / p.with_suffix(".olean") for name, p in sources.items()}
    env = os.environ.copy()
    env["LEAN_PATH"] = str(args.build.resolve()) + os.pathsep + env.get("LEAN_PATH", "")
    lean = env.get("LEAN_BIN", "lean")

    def build(name):
        start = time.monotonic()
        out = output[name]
        out.parent.mkdir(parents=True, exist_ok=True)
        if args.resume and out.exists() and out.stat().st_mtime_ns >= max(
            t.stat().st_mtime_ns for t in [sources[name], *(output[d] for d in deps[name])]
        ):
            return True
        print("start", name, flush=True)
        log = out.with_suffix(".log")
        with log.open("w") as stream:
            result = subprocess.run([lean, "-j1", "-o", out, sources[name]],
                                    stdout=stream, stderr=subprocess.STDOUT, env=env)
        ok = result.returncode == 0
        if not ok:
            out.unlink(missing_ok=True)
            # check.sh removes its temporary directory on exit.
            print(log.read_text(errors="replace")[-3000:], flush=True)
        if not ok or log.stat().st_size:
            print(f"See {log}", flush=True)
        print("done" if ok else "FAILED", name, round(time.monotonic() - start, 1),
              flush=True)
        return ok

    todo = set(sources)
    success = set()
    active = {}
    weight = {n: sum(n in ds for ds in deps.values()) for n in todo}
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        while todo or active:
            ready = sorted((n for n in todo if deps[n] <= success),
                           key=lambda n: (-weight[n], n))
            for name in ready[:args.jobs - len(active)]:
                active[pool.submit(build, name)] = name
                todo.remove(name)
            if not active:
                break
            for job in wait(active, return_when=FIRST_COMPLETED).done:
                name = active.pop(job)
                if job.result():
                    success.add(name)
    print(f"{len(success)}/{len(sources)} checked")
    if len(success) != len(sources):
        raise SystemExit("Failed or blocked: " + ", ".join(sorted(sources.keys() - success)))


if __name__ == "__main__":
    main()
