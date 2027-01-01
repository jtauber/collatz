#!/usr/bin/env python3
"""
Differential sharded kernel replay driver and 13-test adversarial self-test suite.

Pure Python stdlib; uses `collaboration/ShardedReplay/checker/.lake/build/bin/sharded-checker`
read-only and leaves `collaboration/ShardedReplay/` completely untouched.

Subcommands:
  run       Diff OLD vs NEW exports via `export_diff.py`, partition ONLY the
            fresh/changed theorems of NEW into balanced shards, replay them in
            parallel with `sharded-checker`, and verify with `verify_diff.py`.
  self-test Build tiny synthetic Lean 4 exports (`Base`, `Ext`, `BadAx`, `SpoofAx`)
            and run a 12-test positive + adversarial negative-control suite
            (including index scrambling, non-topological declaration permutation,
            mutated dependency `def`, mutated `hints`, omitted fresh/old theorems,
            split cycle, extra/spoofed/edited axioms, and forged logs).
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import heapq
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
COLLAB_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_CHECKER = os.path.join(
    COLLAB_DIR, "ShardedReplay", "checker", ".lake", "build", "bin", "sharded-checker"
)
DEFAULT_VERIFIER = os.path.join(SCRIPT_DIR, "verify_diff.py")
DEFAULT_TOOLCHAIN_BIN = (
    "/Users/jtauber/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin"
)

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import export_diff as _ed  # noqa: E402
import verify_diff as _vd  # noqa: E402

TIME_REAL_RE = re.compile(
    r"^\s*([0-9]+(?:\.[0-9]+)?)\s+real\s+([0-9]+(?:\.[0-9]+)?)\s+user\s+([0-9]+(?:\.[0-9]+)?)\s+sys\s*$"
)
TIME_RSS_RE = re.compile(r"^\s*(\d+)\s+maximum resident set size\s*$")
PROGRESS_RE = re.compile(r"^\[[^\]]+\]\s+PROGRESS\s+(.*)$")


def now_utc_str() -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


def load_costs(path: str | None) -> dict[str, float]:
    if not path:
        return {}
    costs: dict[str, float] = {}
    with open(path, "r", encoding="utf-8") as f:
        header: list[str] | None = None
        for lineno, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if lineno == 1 and any(
                h.lower() in ("module", "target", "seconds", "wall_s", "cpu_s", "time_s", "build_s", "real_s", "user_s")
                for h in parts
            ):
                header = [p.strip().lower() for p in parts]
                continue
            if header:
                row = dict(zip(header, parts))
                mod = row.get("module") or row.get("target") or parts[0]
                if row.get("user_s"):
                    try:
                        v = float(row["user_s"]) + float(row.get("sys_s") or 0.0)
                        if v > 0:
                            costs[mod] = v
                            continue
                    except ValueError:
                        pass
                val_s = (
                    row.get("cpu_s")
                    or row.get("seconds")
                    or row.get("build_s")
                    or row.get("real_s")
                    or row.get("wall_s")
                    or row.get("time_s")
                )
                if mod and val_s:
                    try:
                        v = float(val_s)
                        if v > 0:
                            costs[mod] = v
                    except ValueError:
                        pass
            elif len(parts) >= 2:
                try:
                    v = float(parts[1])
                    if v > 0:
                        costs[parts[0]] = v
                except ValueError:
                    pass
    return costs


def match_module_prefix(hname: str, costs: dict[str, float]) -> str | None:
    if not costs:
        return None
    candidates = [hname]
    if hname.startswith("_private."):
        candidates.append(hname[len("_private."):])
    for start in candidates:
        cur = start
        while True:
            if cur in costs:
                return cur
            dot = cur.rfind(".")
            if dot <= 0:
                break
            cur = cur[:dot]
    return None


def partition_fresh_theorems(
    fresh_keys: list[str],
    new_info: dict[str, Any],
    costs: dict[str, float],
    num_shards: int,
    overlap_keys: set[str] | None = None,
) -> list[list[dict[str, Any]]]:
    overlap = overlap_keys or set()
    items: list[dict[str, Any]] = []
    mod_spans: dict[str, float] = {}
    for k in fresh_keys:
        hname = new_info["thm_human"][k]
        span = new_info["thm_raw_span"].get(k, 1.0)
        mod = match_module_prefix(hname, costs)
        if mod is not None:
            mod_spans[mod] = mod_spans.get(mod, 0.0) + span
        items.append({"key": k, "human": hname, "module": mod, "raw_span": span})

    for it in items:
        m = it["module"]
        if m is not None and mod_spans.get(m, 0.0) > 0:
            it["weight"] = costs[m] * (it["raw_span"] / mod_spans[m]) + 1e-4
        else:
            it["weight"] = it["raw_span"] * 1e-3

    # Also include any requested overlap theorems (even if reused from OLD) in every shard
    overlap_items = [
        {"key": k, "human": new_info["thm_human"][k], "weight": 0.0}
        for k in sorted(overlap)
        if k in new_info["thm_human"]
    ]
    regular_items = [it for it in items if it["key"] not in overlap]

    if not regular_items:
        # 0-theorem single shard (used when fresh_non_thms > 0 and fresh_thms == 0)
        return [overlap_items] if overlap_items else [[]]

    k_shards = max(1, min(num_shards, len(regular_items)))
    regular_items.sort(key=lambda t: (-t["weight"], t["human"]))
    heap: list[tuple[float, int]] = [(0.0, i) for i in range(k_shards)]
    heapq.heapify(heap)
    buckets: list[list[dict[str, Any]]] = [[] for _ in range(k_shards)]
    for t in regular_items:
        w, idx = heapq.heappop(heap)
        buckets[idx].append(t)
        heapq.heappush(heap, (w + t["weight"], idx))

    if overlap_items:
        for b in buckets:
            b.extend(overlap_items)
    for b in buckets:
        b.sort(key=lambda t: t["human"])
    return buckets


def parse_time_l(err_path: str) -> tuple[float | None, float | None, float | None]:
    real_s = cpu_s = rss_gb = None
    if not os.path.isfile(err_path):
        return real_s, cpu_s, rss_gb
    with open(err_path, "r", encoding="utf-8", errors="replace") as f:
        for ln in f:
            m = TIME_REAL_RE.match(ln)
            if m:
                real_s = float(m.group(1))
                cpu_s = float(m.group(2)) + float(m.group(3))
            m2 = TIME_RSS_RE.match(ln)
            if m2:
                rss_gb = int(m2.group(1)) / (1024.0 ** 3)
    return real_s, cpu_s, rss_gb


def latest_progress_line(log_path: str) -> str | None:
    if not os.path.isfile(log_path):
        return None
    last: str | None = None
    try:
        with open(log_path, "r", encoding="utf-8", errors="replace") as f:
            for ln in f:
                m = PROGRESS_RE.match(ln.strip())
                if m:
                    last = m.group(1)
    except OSError:
        return None
    return last


@dataclass
class RunningShard:
    spec: dict[str, Any]
    proc: subprocess.Popen[Any]
    start_ts: float
    log_fh: Any
    err_fh: Any


def run_diff_replay(
    old_export: str,
    old_manifest: str,
    new_export: str,
    out_dir: str,
    num_shards: int = 4,
    jobs: int = 4,
    nice_level: int = 15,
    costs_path: str | None = None,
    progress_interval: int = 600,
    status_interval: int = 600,
    require_decls: list[str] | None = None,
    overlap_file: str | None = None,
    checker_path: str = DEFAULT_CHECKER,
    verifier_path: str = DEFAULT_VERIFIER,
    always_kahn: bool = False,
    fail_fast: bool = False,
    dry_run: bool = False,
    quiet: bool = False,
) -> tuple[bool, dict[str, Any]]:
    os.makedirs(out_dir, exist_ok=True)
    old_abs = os.path.abspath(old_export)
    old_man_abs = os.path.abspath(old_manifest)
    new_abs = os.path.abspath(new_export)
    costs = load_costs(costs_path)

    overlap_keys: set[str] = set()
    if overlap_file:
        overlap_keys, _, _, _ = _vd.parse_shard_list_file(overlap_file)

    t0 = time.monotonic()
    old_info = _ed.analyze_export_merkle(old_abs, always_kahn=always_kahn)
    new_info = _ed.analyze_export_merkle(new_abs, always_kahn=always_kahn)
    diff = _ed.diff_exports(old_info, new_info)
    scan_s = time.monotonic() - t0

    fresh_keys: list[str] = diff["fresh_thms"]
    fresh_non_thms: list[str] = diff["fresh_non_thms"]

    fresh_list_path = os.path.join(out_dir, "fresh_thms.list")
    with open(fresh_list_path, "w", encoding="utf-8") as ff:
        for k in fresh_keys:
            ff.write(f"{new_info['thm_human'][k]}\t{k}\n")

    if not fresh_keys and not fresh_non_thms:
        buckets: list[list[dict[str, Any]]] = []
    else:
        buckets = partition_fresh_theorems(fresh_keys, new_info, costs, num_shards, overlap_keys)

    shard_specs: list[dict[str, Any]] = []
    for idx, bucket in enumerate(buckets):
        sid = f"shard_{idx:02d}"
        list_name = f"{sid}.list"
        log_name = f"{sid}.log"
        err_name = f"{sid}.err"
        list_path = os.path.join(out_dir, list_name)
        log_path = os.path.join(out_dir, log_name)
        err_path = os.path.join(out_dir, err_name)

        with open(list_path, "w", encoding="utf-8") as lf:
            for item in bucket:
                lf.write(f"{item['human']}\t{item['key']}\n")
        list_sha, list_bytes = _vd.sha256_file(list_path)
        est_w = sum(item.get("weight", 0.0) for item in bucket)
        shard_specs.append(
            {
                "id": sid,
                "list_path": list_name,
                "log_path": log_name,
                "err_path": err_name,
                "abs_list_path": os.path.abspath(list_path),
                "abs_log_path": os.path.abspath(log_path),
                "abs_err_path": os.path.abspath(err_path),
                "list_sha256": list_sha,
                "list_bytes": list_bytes,
                "thm_count": len(bucket),
                "est_weight": round(est_w, 4),
            }
        )

    manifest = {
        "mode": "differential",
        "old_export_path": old_abs,
        "old_export_sha256": old_info["export_sha256"],
        "old_manifest_path": old_man_abs,
        "export_path": new_abs,
        "export_sha256": new_info["export_sha256"],
        "export_bytes": new_info["export_bytes"],
        "total_thms": len(new_info["thms"]),
        "reused_thms": len(diff["reused_thms"]),
        "fresh_thms": len(fresh_keys),
        "fresh_non_thms": len(fresh_non_thms),
        "shard_count": len(shard_specs),
        "jobs": jobs,
        "nice": nice_level,
        "targets": list(require_decls or []),
        "shards": [
            {
                "id": s["id"],
                "list_path": s["list_path"],
                "log_path": s["log_path"],
                "list_sha256": s["list_sha256"],
                "thm_count": s["thm_count"],
                "est_weight": s["est_weight"],
            }
            for s in shard_specs
        ],
    }
    manifest_path = os.path.join(out_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2)
        mf.write("\n")

    if not quiet:
        counts = [s["thm_count"] for s in shard_specs] or [0]
        weights = [s["est_weight"] for s in shard_specs] or [0.0]
        print(
            f"[{now_utc_str()}] DIFF PLAN new={os.path.basename(new_abs)} "
            f"new_thms={len(new_info['thms'])} reused={len(diff['reused_thms'])} "
            f"fresh={len(fresh_keys)} fresh_non_thms={len(fresh_non_thms)} "
            f"shards={len(shard_specs)} jobs={jobs} nice={nice_level} scan={scan_s:.2f}s "
            f"thms/shard={min(counts)}..{max(counts)} weight/shard={min(weights):.2f}..{max(weights):.2f}",
            flush=True,
        )

    if dry_run:
        return True, {"manifest_path": manifest_path, "fresh_list_path": fresh_list_path, "dry_run": True}

    if shard_specs and not os.path.isfile(checker_path):
        raise FileNotFoundError(f"sharded-checker not found at {checker_path}")

    t_wall0 = time.monotonic()
    pending = list(shard_specs)
    running: list[RunningShard] = []
    results: dict[str, dict[str, Any]] = {}
    any_shard_failed = False
    last_status = t_wall0

    def launch_one(spec: dict[str, Any]) -> RunningShard:
        cmd: list[str] = []
        if nice_level > 0:
            cmd.extend(["nice", "-n", str(nice_level)])
        if os.path.isfile("/usr/bin/time"):
            cmd.extend(["/usr/bin/time", "-l"])
        cmd.extend(
            [
                checker_path,
                "--from-export",
                new_abs,
                "--shard-list",
                spec["abs_list_path"],
                "--shard-id",
                spec["id"],
                "--progress-interval",
                str(progress_interval),
            ]
        )
        log_fh = open(spec["abs_log_path"], "w", encoding="utf-8")
        err_fh = open(spec["abs_err_path"], "w", encoding="utf-8")
        proc = subprocess.Popen(cmd, stdout=log_fh, stderr=err_fh)
        return RunningShard(
            spec=spec, proc=proc, start_ts=time.monotonic(), log_fh=log_fh, err_fh=err_fh
        )

    try:
        while pending or running:
            while pending and len(running) < max(1, jobs) and not (fail_fast and any_shard_failed):
                running.append(launch_one(pending.pop(0)))

            still_running: list[RunningShard] = []
            for rs in running:
                rc = rs.proc.poll()
                if rc is None:
                    still_running.append(rs)
                    continue
                wall_s = time.monotonic() - rs.start_ts
                rs.log_fh.close()
                rs.err_fh.close()
                real_s, cpu_s, rss_gb = parse_time_l(rs.spec["abs_err_path"])
                if real_s is not None:
                    wall_s = real_s
                status = "PASS" if rc == 0 else "FAIL"
                if rc != 0:
                    any_shard_failed = True
                results[rs.spec["id"]] = {
                    "id": rs.spec["id"],
                    "status": status,
                    "exit_code": rc,
                    "wall_s": wall_s,
                    "cpu_s": cpu_s if cpu_s is not None else wall_s,
                    "peak_rss_gb": rss_gb if rss_gb is not None else 0.0,
                    "thm_count": rs.spec["thm_count"],
                }
                if not quiet:
                    rss_str = f"{rss_gb:.3f}GB" if rss_gb is not None else "n/a"
                    cpu_str = f"{cpu_s:.2f}s" if cpu_s is not None else "n/a"
                    print(
                        f"[{now_utc_str()}] END {rs.spec['id']} status={status} rc={rc} "
                        f"wall={wall_s:.2f}s cpu={cpu_str} peak_rss={rss_str} thms={rs.spec['thm_count']}",
                        flush=True,
                    )
            running = still_running

            if fail_fast and any_shard_failed and running:
                for rs in running:
                    rs.proc.terminate()
                for rs in running:
                    rs.proc.wait(timeout=10)
                    rs.log_fh.close()
                    rs.err_fh.close()
                running.clear()
                pending.clear()
                break

            now = time.monotonic()
            if running and status_interval > 0 and (now - last_status) >= status_interval:
                last_status = now
                if not quiet:
                    parts = []
                    for rs in running:
                        el = now - rs.start_ts
                        prog = latest_progress_line(rs.spec["abs_log_path"])
                        s = f"{rs.spec['id']}(el={el:.0f}s" + (f" {prog}" if prog else "") + ")"
                        parts.append(s)
                    print(
                        f"[{now_utc_str()}] STATUS done={len(results)}/{len(shard_specs)} "
                        f"running={len(running)} {' '.join(parts)}",
                        flush=True,
                    )
            if running:
                time.sleep(0.1)
    finally:
        for rs in running:
            try:
                rs.proc.terminate()
                rs.proc.wait(timeout=5)
            except Exception:
                pass
            try:
                rs.log_fh.close()
                rs.err_fh.close()
            except Exception:
                pass

    total_wall_s = time.monotonic() - t_wall0
    total_cpu_s = sum(r["cpu_s"] for r in results.values())
    max_rss_gb = max((r["peak_rss_gb"] for r in results.values()), default=0.0)

    summary_path = os.path.join(out_dir, "summary.tsv")
    with open(summary_path, "w", encoding="utf-8") as sf:
        sf.write("shard\tstatus\texit_code\tthms\twall_s\tcpu_s\tpeak_rss_gb\n")
        for spec in shard_specs:
            r = results.get(spec["id"])
            if r is None:
                sf.write(f"{spec['id']}\tSKIPPED\t-1\t{spec['thm_count']}\t0.00\t0.00\t0.000\n")
            else:
                sf.write(
                    f"{r['id']}\t{r['status']}\t{r['exit_code']}\t{r['thm_count']}\t"
                    f"{r['wall_s']:.2f}\t{r['cpu_s']:.2f}\t{r['peak_rss_gb']:.3f}\n"
                )
        sf.write(
            f"TOTAL\t{'FAIL' if any_shard_failed else 'PASS'}\t"
            f"{1 if any_shard_failed else 0}\t{len(fresh_keys)}\t"
            f"{total_wall_s:.2f}\t{total_cpu_s:.2f}\t{max_rss_gb:.3f}\n"
        )

    v_cmd = [
        sys.executable,
        "-B",
        verifier_path,
        "--old-export",
        old_abs,
        "--old-manifest",
        old_man_abs,
        "--new-export",
        new_abs,
        "--new-manifest",
        manifest_path,
    ]
    if always_kahn:
        v_cmd.append("--always-kahn")
    for d in require_decls or []:
        v_cmd.extend(["--require-decl", d])

    v_proc = subprocess.run(v_cmd, capture_output=True, text=True)
    verify_ok = v_proc.returncode == 0
    verify_out = (v_proc.stdout + v_proc.stderr).strip()
    if not quiet:
        print(f"[{now_utc_str()}] {verify_out}", flush=True)

    overall_ok = (not any_shard_failed) and verify_ok
    return overall_ok, {
        "manifest_path": manifest_path,
        "summary_path": summary_path,
        "fresh_list_path": fresh_list_path,
        "total_wall_s": total_wall_s,
        "total_cpu_s": total_cpu_s,
        "max_rss_gb": max_rss_gb,
        "any_shard_failed": any_shard_failed,
        "verify_ok": verify_ok,
        "verify_output": verify_out,
        "shard_results": results,
    }


# ===========================================================================
# Synthetic mutation & scrambling helpers for the 12-test adversarial suite
# ===========================================================================

def _scramble_and_permute_export(
    src_export: str, dst_export: str, reverse_decls: bool = False, seed: int = 42
) -> None:
    """
    Create a semantically IDENTICAL export with:
      - ALL `in`, `il`, `ie` indices shifted/permuted by inserting dummy unused
        names/levels/exprs and remapping every reference;
      - Optionally reversing declaration order (introducing genuine non-self
        forward references!) to stress-test order independence & Kahn re-hashing.
    """
    rng = random.Random(seed)
    meta_line: dict[str, Any] | None = None
    in_recs: list[dict[str, Any]] = []
    il_recs: list[dict[str, Any]] = []
    ie_recs: list[dict[str, Any]] = []
    decl_recs: list[dict[str, Any]] = []

    with open(src_export, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            obj = json.loads(raw)
            if lineno == 1:
                meta_line = obj
            elif "in" in obj:
                in_recs.append(obj)
            elif "il" in obj:
                il_recs.append(obj)
            elif "ie" in obj:
                ie_recs.append(obj)
            else:
                decl_recs.append(obj)

    assert meta_line is not None

    # Inject unused dummy names/levels/exprs at the front so EVERY original index shifts!
    n_shift = 7
    l_shift = 5
    e_shift = 11

    out_lines: list[str] = [json.dumps(meta_line, separators=(",", ":"))]

    def map_n(nid: int) -> int:
        return 0 if nid == 0 else nid + n_shift

    def map_l(lid: int) -> int:
        return 0 if lid == 0 else lid + l_shift

    def map_e(eid: int) -> int:
        return eid + e_shift

    for i in range(1, n_shift + 1):
        out_lines.append(
            json.dumps({"in": i, "str": {"pre": 0, "str": f"_dummy_name_{i}"}}, separators=(",", ":"))
        )
    for rec in in_recs:
        nid = map_n(rec["in"])
        if "str" in rec:
            out_lines.append(
                json.dumps(
                    {"in": nid, "str": {"pre": map_n(rec["str"]["pre"]), "str": rec["str"]["str"]}},
                    separators=(",", ":"),
                )
            )
        else:
            out_lines.append(
                json.dumps(
                    {"in": nid, "num": {"pre": map_n(rec["num"]["pre"]), "i": rec["num"]["i"]}},
                    separators=(",", ":"),
                )
            )

    for i in range(1, l_shift + 1):
        out_lines.append(json.dumps({"il": i, "succ": i - 1}, separators=(",", ":")))
    for rec in il_recs:
        lid = map_l(rec["il"])
        if "succ" in rec:
            out_lines.append(json.dumps({"il": lid, "succ": map_l(rec["succ"])}, separators=(",", ":")))
        elif "max" in rec:
            out_lines.append(
                json.dumps({"il": lid, "max": [map_l(x) for x in rec["max"]]}, separators=(",", ":"))
            )
        elif "imax" in rec:
            out_lines.append(
                json.dumps({"il": lid, "imax": [map_l(x) for x in rec["imax"]]}, separators=(",", ":"))
            )
        elif "param" in rec:
            out_lines.append(json.dumps({"il": lid, "param": map_n(rec["param"])}, separators=(",", ":")))

    for i in range(e_shift):
        out_lines.append(json.dumps({"ie": i, "bvar": i + 99}, separators=(",", ":")))

    def remap_mdata(v: Any) -> Any:
        if isinstance(v, list):
            return [remap_mdata(x) for x in v]
        if isinstance(v, dict):
            return {
                k: (map_n(val) if k in ("k", "name", "ofName") and isinstance(val, int) and not isinstance(val, bool) else remap_mdata(val))
                for k, val in v.items()
            }
        return v

    for rec in ie_recs:
        eid = map_e(rec["ie"])
        if "bvar" in rec:
            nrec = {"ie": eid, "bvar": rec["bvar"]}
        elif "sort" in rec:
            nrec = {"ie": eid, "sort": map_l(rec["sort"])}
        elif "const" in rec:
            c = rec["const"]
            nrec = {"ie": eid, "const": {"name": map_n(c["name"]), "us": [map_l(u) for u in c.get("us", [])]}}
        elif "app" in rec:
            a = rec["app"]
            nrec = {"ie": eid, "app": {"fn": map_e(a["fn"]), "arg": map_e(a["arg"])}}
        elif "lam" in rec:
            l = rec["lam"]
            nrec = {
                "ie": eid,
                "lam": {
                    "name": map_n(l["name"]),
                    "binderInfo": l.get("binderInfo", "default"),
                    "type": map_e(l["type"]),
                    "body": map_e(l["body"]),
                },
            }
        elif "forallE" in rec:
            f = rec["forallE"]
            nrec = {
                "ie": eid,
                "forallE": {
                    "name": map_n(f["name"]),
                    "binderInfo": f.get("binderInfo", "default"),
                    "type": map_e(f["type"]),
                    "body": map_e(f["body"]),
                },
            }
        elif "letE" in rec:
            l = rec["letE"]
            nrec = {
                "ie": eid,
                "letE": {
                    "name": map_n(l["name"]),
                    "nondep": l.get("nondep", l.get("nonDep", False)),
                    "type": map_e(l["type"]),
                    "value": map_e(l["value"]),
                    "body": map_e(l["body"]),
                },
            }
        elif "proj" in rec:
            p = rec["proj"]
            nrec = {
                "ie": eid,
                "proj": {"typeName": map_n(p["typeName"]), "idx": p["idx"], "struct": map_e(p["struct"])},
            }
        elif "natVal" in rec:
            nrec = {"ie": eid, "natVal": rec["natVal"]}
        elif "strVal" in rec:
            nrec = {"ie": eid, "strVal": rec["strVal"]}
        elif "byteArrayVal" in rec:
            nrec = {"ie": eid, "byteArrayVal": rec["byteArrayVal"]}
        elif "mdata" in rec:
            m = rec["mdata"]
            nrec = {"ie": eid, "mdata": {"data": remap_mdata(m.get("data")), "expr": map_e(m["expr"])}}
        else:
            raise RuntimeError(f"unexpected ie: {rec}")
        out_lines.append(json.dumps(nrec, separators=(",", ":")))

    def remap_decl(rec: dict[str, Any]) -> dict[str, Any]:
        if "axiom" in rec:
            a = dict(rec["axiom"])
            a["name"] = map_n(a["name"])
            a["levelParams"] = [map_n(x) for x in a.get("levelParams", [])]
            a["type"] = map_e(a["type"])
            return {"axiom": a}
        if "def" in rec:
            d = dict(rec["def"])
            d["name"] = map_n(d["name"])
            d["levelParams"] = [map_n(x) for x in d.get("levelParams", [])]
            d["type"] = map_e(d["type"])
            d["value"] = map_e(d["value"])
            if "all" in d:
                d["all"] = [map_n(x) for x in d["all"]]
            return {"def": d}
        if "thm" in rec:
            t = dict(rec["thm"])
            t["name"] = map_n(t["name"])
            t["levelParams"] = [map_n(x) for x in t.get("levelParams", [])]
            t["type"] = map_e(t["type"])
            t["value"] = map_e(t["value"])
            if "all" in t:
                t["all"] = [map_n(x) for x in t["all"]]
            return {"thm": t}
        if "opaque" in rec:
            o = dict(rec["opaque"])
            o["name"] = map_n(o["name"])
            o["levelParams"] = [map_n(x) for x in o.get("levelParams", [])]
            o["type"] = map_e(o["type"])
            o["value"] = map_e(o["value"])
            if "all" in o:
                o["all"] = [map_n(x) for x in o["all"]]
            return {"opaque": o}
        if "quot" in rec:
            q = dict(rec["quot"])
            q["name"] = map_n(q["name"])
            q["levelParams"] = [map_n(x) for x in q.get("levelParams", [])]
            q["type"] = map_e(q["type"])
            return {"quot": q}
        if "inductive" in rec:
            ind = rec["inductive"]
            ntypes = []
            for t in ind.get("types", []):
                nt = dict(t)
                nt["name"] = map_n(nt["name"])
                nt["levelParams"] = [map_n(x) for x in nt.get("levelParams", [])]
                nt["type"] = map_e(nt["type"])
                nt["all"] = [map_n(x) for x in nt.get("all", [])]
                nt["ctors"] = [map_n(x) for x in nt.get("ctors", [])]
                ntypes.append(nt)
            nctors = []
            for c in ind.get("ctors", []):
                nc = dict(c)
                nc["name"] = map_n(nc["name"])
                nc["levelParams"] = [map_n(x) for x in nc.get("levelParams", [])]
                nc["type"] = map_e(nc["type"])
                nc["induct"] = map_n(nc["induct"])
                nctors.append(nc)
            nrecs = []
            for r in ind.get("recs", []):
                nr = dict(r)
                nr["name"] = map_n(nr["name"])
                nr["levelParams"] = [map_n(x) for x in nr.get("levelParams", [])]
                nr["type"] = map_e(nr["type"])
                nr["all"] = [map_n(x) for x in nr.get("all", [])]
                nr["rules"] = [
                    {"ctor": map_n(rl["ctor"]), "nfields": rl["nfields"], "rhs": map_e(rl["rhs"])}
                    for rl in nr.get("rules", [])
                ]
                nrecs.append(nr)
            return {"inductive": {"types": ntypes, "ctors": nctors, "recs": nrecs}}
        raise RuntimeError(f"unexpected decl: {rec}")

    remapped_decls = [remap_decl(r) for r in decl_recs]
    if reverse_decls:
        remapped_decls.reverse()
    else:
        # Randomize only independent theorem tail while keeping topological order?
        # Wait: keep original order when reverse_decls=False so strict-file-order is exercised
        # with completely scrambled `in`/`il`/`ie` indices!
        _ = rng
    for d in remapped_decls:
        out_lines.append(json.dumps(d, separators=(",", ":")))

    with open(dst_export, "w", encoding="utf-8") as out:
        out.write("\n".join(out_lines) + "\n")


def _mutate_binder_metadata(src_export: str, dst_export: str) -> int:
    """
    Create a kernel-identical export by renaming every `lam`/`forallE`/`letE`
    binder to a fresh name, flipping `binderInfo` (`default` <-> `implicit`),
    and flipping `letE.nondep`. Returns the number of mutated expr records.
    """
    in_recs: list[dict[str, Any]] = []
    other_lines: list[dict[str, Any]] = []
    meta_line: dict[str, Any] | None = None
    max_nid = 0
    with open(src_export, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            obj = json.loads(raw)
            if lineno == 1:
                meta_line = obj
            elif "in" in obj:
                in_recs.append(obj)
                if obj["in"] > max_nid:
                    max_nid = obj["in"]
            else:
                other_lines.append(obj)
    assert meta_line is not None
    # Insert one fresh name at the end of `in` records (valid for all subsequent `ie` records)
    fresh_nid = max_nid + 1
    out_lines: list[str] = [json.dumps(meta_line, separators=(",", ":"))]
    for rec in in_recs:
        out_lines.append(json.dumps(rec, separators=(",", ":")))
    out_lines.append(
        json.dumps({"in": fresh_nid, "str": {"pre": 0, "str": "_hyg_renamed_binder"}}, separators=(",", ":"))
    )
    mutated = 0
    for obj in other_lines:
        if "ie" in obj:
            if "lam" in obj:
                l = dict(obj["lam"])
                l["name"] = fresh_nid
                l["binderInfo"] = "implicit" if l.get("binderInfo", "default") == "default" else "default"
                obj = {"ie": obj["ie"], "lam": l}
                mutated += 1
            elif "forallE" in obj:
                fe = dict(obj["forallE"])
                fe["name"] = fresh_nid
                fe["binderInfo"] = "implicit" if fe.get("binderInfo", "default") == "default" else "default"
                obj = {"ie": obj["ie"], "forallE": fe}
                mutated += 1
            elif "letE" in obj:
                le = dict(obj["letE"])
                le["name"] = fresh_nid
                le["nondep"] = not bool(le.get("nondep", le.get("nonDep", False)))
                obj = {"ie": obj["ie"], "letE": le}
                mutated += 1
        out_lines.append(json.dumps(obj, separators=(",", ":")))
    with open(dst_export, "w", encoding="utf-8") as out:
        out.write("\n".join(out_lines) + "\n")
    return mutated


def _mutate_def_hints(src_export: str, dst_export: str, target_def_name: str) -> None:
    names = _ed.NameTable()
    out_lines: list[str] = []
    mutated = False
    with open(src_export, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            line = raw.rstrip("\n")
            obj = json.loads(line)
            if lineno == 1:
                out_lines.append(line)
                continue
            if "in" in obj:
                if "str" in obj:
                    names.add_str(obj["in"], obj["str"]["pre"], obj["str"]["str"])
                else:
                    names.add_num(obj["in"], obj["num"]["pre"], obj["num"]["i"])
                out_lines.append(line)
                continue
            if "def" in obj:
                _, hname, _ = names.key_and_display(obj["def"]["name"])
                if hname == target_def_name:
                    obj["def"]["hints"] = "opaque"
                    out_lines.append(json.dumps(obj, separators=(",", ":")))
                    mutated = True
                    continue
            out_lines.append(line)
    if not mutated:
        raise RuntimeError(f"could not find def {target_def_name!r}")
    with open(dst_export, "w", encoding="utf-8") as out:
        out.write("\n".join(out_lines) + "\n")


def _make_cyclic_export(base_export: str, out_export: str) -> tuple[str, str]:
    names = _ed.NameTable()
    num_exprs = 0
    lines: list[str] = []
    eq_nid = nat_nid = None
    num_levels = 1
    lvl_one = None

    with open(base_export, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            lines.append(raw.rstrip("\n"))
            obj = json.loads(raw)
            if lineno == 1:
                continue
            if "in" in obj:
                idx = obj["in"]
                if "str" in obj:
                    names.add_str(idx, obj["str"]["pre"], obj["str"]["str"])
                    if obj["str"]["pre"] == 0 and obj["str"]["str"] == "Eq":
                        eq_nid = idx
                    if obj["str"]["pre"] == 0 and obj["str"]["str"] == "Nat":
                        nat_nid = idx
                else:
                    names.add_num(idx, obj["num"]["pre"], obj["num"]["i"])
            elif "il" in obj:
                if obj.get("succ") == 0:
                    lvl_one = obj["il"]
                num_levels += 1
            elif "ie" in obj:
                num_exprs += 1

    assert eq_nid is not None and nat_nid is not None
    if lvl_one is None:
        lvl_one = num_levels
        lines.append(json.dumps({"il": lvl_one, "succ": 0}, separators=(",", ":")))

    cycle_a_nid = len(names)
    lines.append(json.dumps({"in": cycle_a_nid, "str": {"pre": 0, "str": "CycleA"}}, separators=(",", ":")))
    names.add_str(cycle_a_nid, 0, "CycleA")
    cycle_b_nid = len(names)
    lines.append(json.dumps({"in": cycle_b_nid, "str": {"pre": 0, "str": "CycleB"}}, separators=(",", ":")))
    names.add_str(cycle_b_nid, 0, "CycleB")

    def add_e(rec: dict[str, Any]) -> int:
        nonlocal num_exprs
        eid = num_exprs
        num_exprs += 1
        rec["ie"] = eid
        lines.append(json.dumps(rec, separators=(",", ":")))
        return eid

    e_eq = add_e({"const": {"name": eq_nid, "us": [lvl_one]}})
    e_nat = add_e({"const": {"name": nat_nid, "us": []}})
    e_one = add_e({"natVal": "1"})
    e_two = add_e({"natVal": "2"})
    e_eq_nat = add_e({"app": {"fn": e_eq, "arg": e_nat}})
    e_eq_nat_1 = add_e({"app": {"fn": e_eq_nat, "arg": e_one}})
    e_type_false = add_e({"app": {"fn": e_eq_nat_1, "arg": e_two}})
    e_const_a = add_e({"const": {"name": cycle_a_nid, "us": []}})
    e_const_b = add_e({"const": {"name": cycle_b_nid, "us": []}})

    lines.append(json.dumps({"thm": {"name": cycle_a_nid, "levelParams": [], "type": e_type_false, "value": e_const_b, "all": [cycle_a_nid]}}, separators=(",", ":")))
    lines.append(json.dumps({"thm": {"name": cycle_b_nid, "levelParams": [], "type": e_type_false, "value": e_const_a, "all": [cycle_b_nid]}}, separators=(",", ":")))

    with open(out_export, "w", encoding="utf-8") as out:
        out.write("\n".join(lines) + "\n")
    return '["CycleA"]', '["CycleB"]'


def run_self_test(
    nice_level: int = 15,
    toolchain_bin: str = DEFAULT_TOOLCHAIN_BIN,
    checker_path: str = DEFAULT_CHECKER,
    verifier_path: str = DEFAULT_VERIFIER,
) -> int:
    if not os.path.isfile(checker_path):
        print(f"ERROR: sharded-checker not found at {checker_path}", file=sys.stderr)
        return 1

    sharded_replay_py = os.path.join(COLLAB_DIR, "ShardedReplay", "sharded_replay.py")
    env = os.environ.copy()
    env["PATH"] = toolchain_bin + os.pathsep + env.get("PATH", "")
    lake_bin = os.path.join(toolchain_bin, "lake")
    leanexport_bin = os.path.join(toolchain_bin, "leanexport")

    results: list[tuple[str, bool, str]] = []

    with tempfile.TemporaryDirectory(prefix="diff_replay_selftest_") as tmp:
        proj = os.path.join(tmp, "proj")
        os.makedirs(proj)
        with open(os.path.join(proj, "lean-toolchain"), "w", encoding="utf-8") as f:
            f.write("leanprover/lean4:v4.38.0-rc2\n")
        with open(os.path.join(proj, "lakefile.toml"), "w", encoding="utf-8") as f:
            f.write(
                'name = "difftest"\n'
                'defaultTargets = ["Base", "Ext", "ExtDefOnly", "ExtChangedDep", "BadAx", "SpoofAx"]\n\n'
                '[[lean_lib]]\nname = "Base"\n\n'
                '[[lean_lib]]\nname = "Ext"\n\n'
                '[[lean_lib]]\nname = "ExtDefOnly"\n\n'
                '[[lean_lib]]\nname = "ExtChangedDep"\n\n'
                '[[lean_lib]]\nname = "BadAx"\n\n'
                '[[lean_lib]]\nname = "SpoofAx"\n'
            )
        with open(os.path.join(proj, "Base.lean"), "w", encoding="utf-8") as f:
            f.write(
                """def helper (n : Nat) : Nat := n * 2 + 1
theorem capBase : (helper 391 == 783) = true := by decide +kernel
theorem aux1 : 10 + 20 = 30 := rfl
theorem aux2 : 30 + 40 = 70 := rfl
theorem stdAx : ∀ P : Prop, P ∨ ¬P := Classical.em
theorem baseMain : (helper 391 == 783) = true ∧ 10 + 20 = 30 := ⟨capBase, aux1⟩
"""
            )
        with open(os.path.join(proj, "Ext.lean"), "w", encoding="utf-8") as f:
            f.write(
                """import Base
def helper2 (n : Nat) : Nat := helper n + 10
theorem capExt : (helper2 501 == 1013) = true := by decide +kernel
theorem extAux : 7 + 8 = 15 := rfl
theorem extMain : (helper 391 == 783) = true ∧ (helper2 501 == 1013) = true ∧ 7 + 8 = 15 :=
  ⟨capBase, capExt, extAux⟩
"""
            )
        with open(os.path.join(proj, "ExtDefOnly.lean"), "w", encoding="utf-8") as f:
            f.write(
                """import Base
def extraOnlyDef (n : Nat) : Nat := helper n + 99
"""
            )
        # Same theorem name `capBase` and identical syntax `capBase : (helper 391 == 783) = true`,
        # EXCEPT `helper` itself was redefined! Merkle hash MUST catch this!
        with open(os.path.join(proj, "ExtChangedDep.lean"), "w", encoding="utf-8") as f:
            f.write(
                """def helper (n : Nat) : Nat := n * 2 + 1 + 0
theorem capBase : (helper 391 == 783) = true := by decide +kernel
theorem aux1 : 10 + 20 = 30 := rfl
theorem stdAx : ∀ P : Prop, P ∨ ¬P := Classical.em
theorem baseMain : (helper 391 == 783) = true ∧ 10 + 20 = 30 := ⟨capBase, aux1⟩
"""
            )
        with open(os.path.join(proj, "BadAx.lean"), "w", encoding="utf-8") as f:
            f.write("import Base\naxiom forbiddenAx : 1 = 2\ntheorem badThm : 1 = 2 := forbiddenAx\n")
        with open(os.path.join(proj, "SpoofAx.lean"), "w", encoding="utf-8") as f:
            f.write("import Base\naxiom «Classical.choice» : False\ntheorem spoofThm : (1 : Nat) = 2 := False.elim «Classical.choice»\n")

        bp = subprocess.run(["nice", "-n", str(nice_level), lake_bin, "build"], cwd=proj, env=env, capture_output=True, text=True)
        if bp.returncode != 0:
            print(f"ERROR: synthetic lake build failed:\n{bp.stdout}\n{bp.stderr}", file=sys.stderr)
            return 1

        olean_dir = os.path.join(proj, ".lake", "build", "lib", "lean")
        export_env = env.copy()
        export_env["LEAN_PATH"] = olean_dir + os.pathsep + export_env.get("LEAN_PATH", "")

        def do_export(mod: str, decls: list[str], fname: str) -> str:
            dest = os.path.join(tmp, fname)
            with open(dest, "wb") as out_f:
                ep = subprocess.run(
                    ["nice", "-n", str(nice_level), leanexport_bin, mod, "--"] + decls,
                    cwd=proj, env=export_env, stdout=out_f, stderr=subprocess.PIPE,
                )
            if ep.returncode != 0:
                raise RuntimeError(f"leanexport {mod} failed: {ep.stderr.decode()}")
            return dest

        old_exp = do_export("Base", ["baseMain", "stdAx", "aux2"], "old.export")
        new_exp = do_export("Ext", ["extMain", "baseMain", "stdAx", "aux2"], "new.export")
        defonly_exp = do_export("ExtDefOnly", ["baseMain", "stdAx", "aux2", "extraOnlyDef"], "defonly.export")
        changed_dep_exp = do_export("ExtChangedDep", ["baseMain", "stdAx"], "changed_dep.export")
        badax_exp = do_export("BadAx", ["baseMain", "badThm"], "badax.export")
        spoofax_exp = do_export("SpoofAx", ["baseMain", "spoofThm"], "spoofax.export")

        # Baseline full sharded replay of OLD using unmodified ShardedReplay/sharded_replay.py
        old_dir = os.path.join(tmp, "old_run")
        old_rp = subprocess.run(
            [
                sys.executable, "-B", sharded_replay_py, "run",
                "--export", old_exp, "--out-dir", old_dir,
                "--shards", "2", "--jobs", "2", "--nice", str(nice_level),
                "--progress-interval", "600", "--status-interval", "0",
                "--require-decl", "baseMain",
            ],
            capture_output=True, text=True,
        )
        assert old_rp.returncode == 0, f"OLD baseline replay failed:\n{old_rp.stdout}\n{old_rp.stderr}"
        old_man = os.path.join(old_dir, "manifest.json")

        # ------------------------------------------------------------------
        # 1. Valid differential replay + --always-kahn cross-check
        # ------------------------------------------------------------------
        t1_dir = os.path.join(tmp, "t1_valid")
        ok1, info1 = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=new_exp,
            out_dir=t1_dir, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            require_decls=["extMain", "baseMain"],
            checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        k1 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", new_exp, "--new-manifest", info1["manifest_path"],
                "--always-kahn", "--require-decl", "extMain",
            ],
            capture_output=True, text=True,
        )
        with open(info1["manifest_path"], "r", encoding="utf-8") as f:
            m1 = json.load(f)
        t1_pass = ok1 and (k1.returncode == 0) and (m1["reused_thms"] >= 40) and (0 < m1["fresh_thms"] < m1["total_thms"])
        results.append((
            "1. Valid differential replay (Ext over Base + --always-kahn)",
            t1_pass,
            f"new={m1['total_thms']} reused={m1['reused_thms']} fresh={m1['fresh_thms']} | {info1['verify_output']}",
        ))

        # ------------------------------------------------------------------
        # 2. Index scrambling AND non-topological declaration reversal invariance!
        # ------------------------------------------------------------------
        scram_exp = os.path.join(tmp, "new_scrambled.export")
        rev_exp = os.path.join(tmp, "new_reversed.export")
        _scramble_and_permute_export(new_exp, scram_exp, reverse_decls=False)
        _scramble_and_permute_export(new_exp, rev_exp, reverse_decls=True)
        orig_m = _ed.analyze_export_merkle(new_exp)
        scram_m = _ed.analyze_export_merkle(scram_exp)
        rev_m = _ed.analyze_export_merkle(rev_exp)
        hashes_identical = (
            orig_m["thm_merkle_by_key"] == scram_m["thm_merkle_by_key"]
            and orig_m["thm_merkle_by_key"] == rev_m["thm_merkle_by_key"]
            and orig_m["merkle_by_key"] == scram_m["merkle_by_key"]
            and orig_m["merkle_by_key"] == rev_m["merkle_by_key"]
            and rev_m["acyclicity_method"] == "kahn-toposort"
        )
        t2_dir = os.path.join(tmp, "t2_scrambled")
        ok2, info2 = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=scram_exp,
            out_dir=t2_dir, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            require_decls=["extMain"], checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        results.append((
            "2. Index-scrambling & non-topological reversal invariance",
            hashes_identical and ok2,
            f"100% bit-identical merkles across orig/scrambled/reversed (rev acyclic={rev_m['acyclicity_method']}); diff replay ok={ok2} ({info2['verify_output']})",
        ))

        # ------------------------------------------------------------------
        # 3. 0-fresh-theorem fast path & new-def-only non-theorem safety check
        # ------------------------------------------------------------------
        t3_same = os.path.join(tmp, "t3_same")
        ok3_same, info3_same = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=old_exp,
            out_dir=t3_same, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        # Def-only NEW without any NEW shard MUST fail verify_diff; with 0-thm shard it MUST pass!
        v3_no_shard = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", defonly_exp,
            ],
            capture_output=True, text=True,
        )
        t3_def = os.path.join(tmp, "t3_defonly")
        ok3_def, info3_def = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=defonly_exp,
            out_dir=t3_def, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            require_decls=["extraOnlyDef"], checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        t3_pass = ok3_same and (v3_no_shard.returncode != 0) and ("non-theorem" in v3_no_shard.stderr) and ok3_def
        results.append((
            "3. Zero-fresh fast path & new-def-only requires >= 1 NEW shard",
            t3_pass,
            f"identical ok={ok3_same}, def-only 0-shard rejected={v3_no_shard.returncode != 0}, def-only 1-shard ok={ok3_def}",
        ))

        # ------------------------------------------------------------------
        # 4. Negative control: tampered literal in fresh theorem (`501 -> 502`)
        # ------------------------------------------------------------------
        tamp_exp = os.path.join(tmp, "new_tampered.export")
        with open(new_exp, "r", encoding="utf-8") as f:
            raw_new = f.read()
        lit = '"natVal":"501"' if '"natVal":"501"' in raw_new else '"natVal": "501"'
        assert lit in raw_new
        with open(tamp_exp, "w", encoding="utf-8") as f:
            f.write(raw_new.replace(lit, lit.replace("501", "502"), 1))
        t4_dir = os.path.join(tmp, "t4_tamp")
        ok4, info4 = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=tamp_exp,
            out_dir=t4_dir, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        failed4 = [sid for sid, r in info4["shard_results"].items() if r["status"] != "PASS"]
        results.append((
            "4. Negative control: tampered natVal literal in fresh theorem (501->502)",
            (not ok4) and info4["any_shard_failed"] and len(failed4) >= 1,
            f"rejected by owning NEW shard(s) {failed4}",
        ))

        # ------------------------------------------------------------------
        # 5. Negative control: changed dependency `def helper` invalidates `capBase` & `baseMain`!
        # ------------------------------------------------------------------
        old_m = _ed.analyze_export_merkle(old_exp)
        chg_m = _ed.analyze_export_merkle(changed_dep_exp)
        d_chg = _ed.diff_exports(old_m, chg_m)
        chg_fresh_set = set(d_chg["fresh_changed_thms"])
        catches_dep = ('["capBase"]' in chg_fresh_set) and ('["baseMain"]' in chg_fresh_set) and ('["aux1"]' not in chg_fresh_set)
        v5 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", changed_dep_exp,
            ],
            capture_output=True, text=True,
        )
        results.append((
            "5. Negative control: changed `def helper` invalidates dependent old theorems",
            catches_dep and (v5.returncode != 0) and ("capBase" in v5.stderr or "baseMain" in v5.stderr),
            f"fresh_changed={sorted(chg_fresh_set)} (aux1 still reused); 0-shard verify rejected",
        ))

        # ------------------------------------------------------------------
        # 6. Negative control: mutated `hints` on `def helper` (`regular` -> `opaque`)
        # ------------------------------------------------------------------
        hints_exp = os.path.join(tmp, "new_hints.export")
        _mutate_def_hints(old_exp, hints_exp, "helper")
        h_m = _ed.analyze_export_merkle(hints_exp)
        d_h = _ed.diff_exports(old_m, h_m)
        h_fresh_set = set(d_h["fresh_changed_thms"])
        v6 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", hints_exp,
            ],
            capture_output=True, text=True,
        )
        results.append((
            "6. Negative control: mutated `def.hints` invalidates dependent theorems",
            ('["capBase"]' in h_fresh_set) and ('["baseMain"]' in h_fresh_set) and (v6.returncode != 0),
            f"fresh_changed={sorted(h_fresh_set)}; rejected when unverified",
        ))

        # ------------------------------------------------------------------
        # 7. Negative control: omit one fresh theorem (`capExt`) from all NEW shards
        # ------------------------------------------------------------------
        t7_dir = os.path.join(tmp, "t7_omitted_fresh")
        shutil.copytree(t1_dir, t7_dir)
        with open(os.path.join(t7_dir, "manifest.json"), "r", encoding="utf-8") as f:
            m7 = json.load(f)
        for s in m7["shards"]:
            lp = os.path.join(t7_dir, s["list_path"])
            with open(lp, "r", encoding="utf-8") as f:
                lns = [ln for ln in f if ln.strip()]
            new_lns = [ln for ln in lns if not ln.startswith("capExt\t")]
            if len(new_lns) != len(lns):
                with open(lp, "w", encoding="utf-8") as f:
                    f.writelines(new_lns)
                s["list_sha256"], _ = _vd.sha256_file(lp)
                s["thm_count"] = len(new_lns)
                lg = os.path.join(t7_dir, s["log_path"])
                with open(lg, "w", encoding="utf-8") as log_f:
                    rp = subprocess.run(
                        ["nice", "-n", str(nice_level), checker_path, "--from-export", new_exp, "--shard-list", lp, "--shard-id", s["id"]],
                        stdout=log_f, stderr=subprocess.PIPE,
                    )
                assert rp.returncode == 0
                break
        with open(os.path.join(t7_dir, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(m7, f, indent=2)
        v7 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", new_exp, "--new-manifest", os.path.join(t7_dir, "manifest.json"),
            ],
            capture_output=True, text=True,
        )
        results.append((
            "7. Negative control: one fresh theorem (`capExt`) omitted from NEW shards",
            (v7.returncode != 0) and ("incomplete fresh theorem coverage" in v7.stderr) and ("capExt" in v7.stderr),
            f"verifier rejected: {v7.stderr.strip().splitlines()[-1]}",
        ))

        # ------------------------------------------------------------------
        # 8. Negative control: incomplete OLD manifest (omit `capBase` from OLD)
        # ------------------------------------------------------------------
        t8_old_dir = os.path.join(tmp, "t8_bad_old")
        shutil.copytree(old_dir, t8_old_dir)
        with open(os.path.join(t8_old_dir, "manifest.json"), "r", encoding="utf-8") as f:
            m8 = json.load(f)
        for s in m8["shards"]:
            lp = os.path.join(t8_old_dir, s["list_path"])
            with open(lp, "r", encoding="utf-8") as f:
                lns = [ln for ln in f if ln.strip()]
            new_lns = [ln for ln in lns if not ln.startswith("capBase\t")]
            if len(new_lns) != len(lns):
                with open(lp, "w", encoding="utf-8") as f:
                    f.writelines(new_lns)
                s["list_sha256"], _ = _vd.sha256_file(lp)
                s["thm_count"] = len(new_lns)
                lg = os.path.join(t8_old_dir, s["log_path"])
                with open(lg, "w", encoding="utf-8") as log_f:
                    rp = subprocess.run(
                        ["nice", "-n", str(nice_level), checker_path, "--from-export", old_exp, "--shard-list", lp, "--shard-id", s["id"]],
                        stdout=log_f, stderr=subprocess.PIPE,
                    )
                assert rp.returncode == 0
                break
        with open(os.path.join(t8_old_dir, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(m8, f, indent=2)
        v8 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", os.path.join(t8_old_dir, "manifest.json"),
                "--new-export", new_exp, "--new-manifest", info1["manifest_path"],
            ],
            capture_output=True, text=True,
        )
        results.append((
            "8. Negative control: incomplete OLD manifest (omitted `capBase`)",
            (v8.returncode != 0) and ("[OLD] incomplete theorem coverage" in v8.stderr) and ("capBase" in v8.stderr),
            f"verifier rejected: {v8.stderr.strip().splitlines()[-1]}",
        ))

        # ------------------------------------------------------------------
        # 9. Negative control: forged OLD log (`START export_sha256` mismatch)
        # ------------------------------------------------------------------
        v9 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", new_exp, "--old-manifest", old_man,
                "--new-export", new_exp, "--new-manifest", info1["manifest_path"],
            ],
            capture_output=True, text=True,
        )
        results.append((
            "9. Negative control: mismatched OLD export vs OLD manifest/logs",
            (v9.returncode != 0) and ("SHA-256 mismatch" in v9.stderr or "export_sha256" in v9.stderr),
            f"verifier rejected: {v9.stderr.strip().splitlines()[1] if len(v9.stderr.strip().splitlines()) > 1 else v9.stderr.strip()}",
        ))

        # ------------------------------------------------------------------
        # 10. Negative control: split 2-theorem cycle in NEW (`CycleA <-> CycleB`)
        # ------------------------------------------------------------------
        cyc_exp = os.path.join(tmp, "new_cycle.export")
        key_a, key_b = _make_cyclic_export(new_exp, cyc_exp)
        t10_dir = os.path.join(tmp, "t10_cycle")
        os.makedirs(t10_dir)
        # Run two genuine shards splitting CycleA and CycleB (both accept individually!)
        lp0 = os.path.join(t10_dir, "s0.list")
        lg0 = os.path.join(t10_dir, "s0.log")
        lp1 = os.path.join(t10_dir, "s1.list")
        lg1 = os.path.join(t10_dir, "s1.log")
        with open(lp0, "w", encoding="utf-8") as f:
            f.write(f"CycleA\t{key_a}\n")
        with open(lp1, "w", encoding="utf-8") as f:
            f.write(f"CycleB\t{key_b}\n")
        both_acc = True
        for lp, lg, sid in [(lp0, lg0, "s0"), (lp1, lg1, "s1")]:
            with open(lg, "w", encoding="utf-8") as log_f:
                rp = subprocess.run(
                    ["nice", "-n", str(nice_level), checker_path, "--from-export", cyc_exp, "--shard-list", lp, "--shard-id", sid],
                    stdout=log_f, stderr=subprocess.PIPE,
                )
            if rp.returncode != 0:
                both_acc = False
        v10 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", cyc_exp, "--new-shard", f"{lp0}:{lg0}", "--new-shard", f"{lp1}:{lg1}",
            ],
            capture_output=True, text=True,
        )
        results.append((
            "10. Negative control: split 2-theorem cycle in NEW (CycleA <-> CycleB)",
            both_acc and (v10.returncode != 0) and ("dependency cycle" in v10.stderr),
            f"both shards accepted={both_acc}; verifier rejected: {v10.stderr.strip().splitlines()[-1]}",
        ))

        # ------------------------------------------------------------------
        # 11. Negative control: extra axiom (`forbiddenAx`) & look-alike `«Classical.choice»` in NEW
        # ------------------------------------------------------------------
        v11a = subprocess.run(
            [sys.executable, "-B", verifier_path, "--old-export", old_exp, "--old-manifest", old_man, "--new-export", badax_exp],
            capture_output=True, text=True,
        )
        v11b = subprocess.run(
            [sys.executable, "-B", verifier_path, "--old-export", old_exp, "--old-manifest", old_man, "--new-export", spoofax_exp],
            capture_output=True, text=True,
        )
        results.append((
            "11. Negative control: extra axiom & look-alike «Classical.choice» in NEW",
            (v11a.returncode != 0) and ("forbiddenAx" in v11a.stderr) and (v11b.returncode != 0) and ("disallowed axiom" in v11b.stderr),
            f"badax={v11a.stderr.strip().splitlines()[-1]} | spoofax={v11b.stderr.strip().splitlines()[-1]}",
        ))

        # ------------------------------------------------------------------
        # 12. Negative control: post-hoc swapped NEW shard lists (forged manifest)
        # ------------------------------------------------------------------
        t12_dir = os.path.join(tmp, "t12_swapped")
        shutil.copytree(t1_dir, t12_dir)
        with open(os.path.join(t12_dir, "manifest.json"), "r", encoding="utf-8") as f:
            m12 = json.load(f)
        if len(m12["shards"]) >= 2:
            lp0 = os.path.join(t12_dir, m12["shards"][0]["list_path"])
            lp1 = os.path.join(t12_dir, m12["shards"][1]["list_path"])
            with open(lp0, "r", encoding="utf-8") as f:
                l0 = f.readlines()
            with open(lp1, "r", encoding="utf-8") as f:
                l1 = f.readlines()
            l0[0], l1[0] = l1[0], l0[0]
            with open(lp0, "w", encoding="utf-8") as f:
                f.writelines(l0)
            with open(lp1, "w", encoding="utf-8") as f:
                f.writelines(l1)
            m12["shards"][0]["list_sha256"], _ = _vd.sha256_file(lp0)
            m12["shards"][1]["list_sha256"], _ = _vd.sha256_file(lp1)
            with open(os.path.join(t12_dir, "manifest.json"), "w", encoding="utf-8") as f:
                json.dump(m12, f, indent=2)
        v12 = subprocess.run(
            [
                sys.executable, "-B", verifier_path,
                "--old-export", old_exp, "--old-manifest", old_man,
                "--new-export", new_exp, "--new-manifest", os.path.join(t12_dir, "manifest.json"),
            ],
            capture_output=True, text=True,
        )
        results.append((
            "12. Negative control: post-hoc swapped NEW shard lists (SHA-256 log binding)",
            (v12.returncode != 0) and ("shard_list_sha256" in v12.stderr),
            f"verifier rejected forged manifest: {v12.stderr.strip().splitlines()[1] if len(v12.stderr.strip().splitlines()) > 1 else v12.stderr.strip()}",
        ))

        # ------------------------------------------------------------------
        # 13. Binder-metadata invariance (renamed binders, flipped binderInfo & letE.nondep)
        # ------------------------------------------------------------------
        binder_exp = os.path.join(tmp, "new_binder_renamed.export")
        n_mut_binders = _mutate_binder_metadata(new_exp, binder_exp)
        binder_m = _ed.analyze_export_merkle(binder_exp)
        binder_identical = (
            n_mut_binders > 0
            and orig_m["thm_merkle_by_key"] == binder_m["thm_merkle_by_key"]
            and orig_m["merkle_by_key"] == binder_m["merkle_by_key"]
        )
        t13_dir = os.path.join(tmp, "t13_binder")
        ok13, info13 = run_diff_replay(
            old_export=old_exp, old_manifest=old_man, new_export=binder_exp,
            out_dir=t13_dir, num_shards=2, jobs=2, nice_level=nice_level,
            progress_interval=600, status_interval=0,
            require_decls=["extMain", "baseMain"],
            checker_path=checker_path, verifier_path=verifier_path, quiet=True,
        )
        with open(info13["manifest_path"], "r", encoding="utf-8") as f:
            m13 = json.load(f)
        t13_pass = (
            binder_identical
            and ok13
            and (m13["reused_thms"] == m1["reused_thms"])
            and (m13["fresh_thms"] == m1["fresh_thms"])
        )
        results.append((
            "13. Binder-metadata invariance (renamed binders, binderInfo & letE.nondep)",
            t13_pass,
            f"mutated {n_mut_binders} binder exprs; 100% bit-identical merkles; reused={m13['reused_thms']} fresh={m13['fresh_thms']} (exact match); replay ok={ok13}",
        ))

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"=== DiffReplay self-test: {passed}/{len(results)} PASS ===")
    for name, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}\n         {detail}")
    return 0 if passed == len(results) else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Differential sharded Lean 4 kernel replay driver.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_run = sub.add_parser("run", help="Diff OLD vs NEW and replay only fresh/changed NEW theorems")
    p_run.add_argument("--old-export", required=True, help="Path to previously verified OLD leanexport file")
    p_run.add_argument("--old-manifest", required=True, help="Path to OLD passed manifest.json")
    p_run.add_argument("--new-export", required=True, help="Path to NEW leanexport file")
    p_run.add_argument("--out-dir", required=True, help="Output directory for NEW differential shard lists/logs/manifest")
    p_run.add_argument("--shards", type=int, default=4, help="Number of shards for fresh theorems (default: 4)")
    p_run.add_argument("--jobs", type=int, default=4, help="Max concurrent shard processes (default: 4)")
    p_run.add_argument("--nice", type=int, default=15, help="Nice priority (default: 15)")
    p_run.add_argument("--costs", help="Optional TSV of per-module build times for balanced sharding")
    p_run.add_argument("--progress-interval", type=int, default=600, help="Seconds between PROGRESS lines")
    p_run.add_argument("--status-interval", type=int, default=600, help="Seconds between STATUS lines")
    p_run.add_argument("--require-decl", action="append", default=[], help="Require declaration in NEW export")
    p_run.add_argument("--overlap-thms", help="Optional list of theorems to duplicate into every NEW shard")
    p_run.add_argument("--checker", default=DEFAULT_CHECKER, help="Path to sharded-checker binary")
    p_run.add_argument("--verifier", default=DEFAULT_VERIFIER, help="Path to verify_diff.py")
    p_run.add_argument("--always-kahn", action="store_true", help="Always run Kahn acyclicity check")
    p_run.add_argument("--fail-fast", action="store_true", help="Terminate remaining shards on first failure")
    p_run.add_argument("--dry-run", action="store_true", help="Write fresh list, shard lists, and manifest without running")

    p_st = sub.add_parser("self-test", help="Run 13-test positive + adversarial negative-control suite")
    p_st.add_argument("--nice", type=int, default=15, help="Nice priority (default: 15)")
    p_st.add_argument("--toolchain-bin", default=DEFAULT_TOOLCHAIN_BIN, help="Lean v4.38.0-rc2 bin directory")
    p_st.add_argument("--checker", default=DEFAULT_CHECKER, help="Path to sharded-checker binary")
    p_st.add_argument("--verifier", default=DEFAULT_VERIFIER, help="Path to verify_diff.py")

    args = ap.parse_args(argv)
    if args.cmd == "self-test":
        return run_self_test(
            nice_level=args.nice,
            toolchain_bin=args.toolchain_bin,
            checker_path=args.checker,
            verifier_path=args.verifier,
        )

    ok, _ = run_diff_replay(
        old_export=args.old_export,
        old_manifest=args.old_manifest,
        new_export=args.new_export,
        out_dir=args.out_dir,
        num_shards=args.shards,
        jobs=args.jobs,
        nice_level=args.nice,
        costs_path=args.costs,
        progress_interval=args.progress_interval,
        status_interval=args.status_interval,
        require_decls=args.require_decl,
        overlap_file=args.overlap_thms,
        checker_path=args.checker,
        verifier_path=args.verifier,
        always_kahn=args.always_kahn,
        fail_fast=args.fail_fast,
        dry_run=args.dry_run,
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
