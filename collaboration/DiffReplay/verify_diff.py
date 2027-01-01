#!/usr/bin/env python3
"""
Independent differential sharded replay verifier for Lean 4 exports.

Pure Python stdlib; leaves `collaboration/ShardedReplay/` untouched.

Verifies that a NEW `leanexport` NDJSON file is 100% kernel-verified from
Lean's three standard axioms `{propext, Classical.choice, Quot.sound}` alone,
given:
  - A previously verified OLD `leanexport` file + its passed shard manifest/logs
    (fully re-verified here from scratch: export integrity, standard axioms +
    pinned shapes, acyclicity, cryptographic START bindings, 100% theorem coverage);
  - A differential replay of NEW covering EVERY theorem of NEW whose canonical
    Merkle-DAG hash is absent from or differs from OLD (plus at least one passing
    shard of NEW whenever NEW introduces any new/changed non-theorem, so every
    non-theorem of NEW is kernel-checked directly).

Soundness: by strong induction over a topological ordering of NEW's acyclic
dependency DAG, every non-theorem is kernel-checked in NEW (or Merkle-identical
to OLD), every fresh theorem is kernel-checked in an accepting shard of NEW, and
every reused theorem has an identical Merkle-DAG hash in OLD — meaning its entire
transitive dependency subgraph (every constant name, levelParams, type, value,
hints, safety, inductive block, ctor, rec, quot, and standard axiom) is
structurally isomorphic to OLD's verified subgraph.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from typing import Any

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import export_diff as _ed  # noqa: E402

START_RE = re.compile(
    r"^\[[^\]]+\]\s+START\s+"
    r"(?:parse_ms=\d+\s+)?"
    r"total_consts=(\d+)\s+"
    r"shard_thms=(\d+)\s+"
    r"assumed_thms=(\d+)\s+"
    r"shard_list_bytes=(\d+)\s+"
    r"shard_list_sha256=([0-9a-f]{64})\s+"
    r"export_bytes=(\d+)\s+"
    r"export_sha256=([0-9a-f]{64})\s*$"
)
END_RE = re.compile(
    r"^\[[^\]]+\]\s+END\s+.*added=(\d+)\s+thms_checked=(\d+)/(\d+)\s*$"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def parse_shard_list_file(path: str) -> tuple[set[str], dict[str, str], int, str]:
    with open(path, "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    sha_hex = sha256_bytes(raw)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        raise ValueError(f"{path}: invalid UTF-8: {e}") from e

    keys: set[str] = set()
    key_to_human: dict[str, str] = {}
    for lineno, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "\t" in line:
            parts = line.split("\t")
            if len(parts) != 2:
                raise ValueError(f"{path}:{lineno}: expected at most one tab")
            payload = parts[1].strip()
        else:
            payload = line
        try:
            comps = json.loads(payload)
        except json.JSONDecodeError as e:
            raise ValueError(f"{path}:{lineno}: invalid JSON: {e}") from e
        if not isinstance(comps, list) or not comps:
            raise ValueError(f"{path}:{lineno}: expected non-empty JSON array")
        for c in comps:
            if isinstance(c, bool) or not (isinstance(c, str) or (isinstance(c, int) and c >= 0)):
                raise ValueError(f"{path}:{lineno}: invalid Name component {c!r}")
        key = _ed.canonical_name_key(comps)
        if key in keys:
            raise ValueError(f"{path}:{lineno}: duplicate theorem '{_ed.human_name(comps)}'")
        keys.add(key)
        key_to_human[key] = _ed.format_lean_name(comps)
    return keys, key_to_human, byte_len, sha_hex


def verify_shard_log(
    log_path: str,
    expected_thms: int,
    expected_total_thms: int,
    expected_total_consts: int,
    expected_list_bytes: int,
    expected_list_sha256: str,
    expected_export_bytes: int,
    expected_export_sha256: str,
) -> list[str]:
    errs: list[str] = []
    if not os.path.isfile(log_path):
        return [f"missing shard log: {log_path}"]
    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
        lines = [ln.rstrip("\r\n") for ln in f]

    saw_accept = False
    saw_reject = False
    start_count = 0
    end_count = 0

    for ln in lines:
        if ln == "Lean default kernel accepts the solution":
            saw_accept = True
        if "Lean default kernel rejects the solution" in ln:
            saw_reject = True
        m = START_RE.match(ln)
        if m:
            start_count += 1
            if int(m.group(1)) != expected_total_consts:
                errs.append(
                    f"{log_path}: START total_consts={m.group(1)} != export total_consts {expected_total_consts}"
                )
            if int(m.group(2)) != expected_thms:
                errs.append(
                    f"{log_path}: START shard_thms={m.group(2)} != list count {expected_thms}"
                )
            if int(m.group(3)) != expected_total_thms - expected_thms:
                errs.append(
                    f"{log_path}: START assumed_thms={m.group(3)} != expected {expected_total_thms - expected_thms}"
                )
            if int(m.group(4)) != expected_list_bytes:
                errs.append(
                    f"{log_path}: START shard_list_bytes={m.group(4)} != {expected_list_bytes}"
                )
            if m.group(5) != expected_list_sha256:
                errs.append(
                    f"{log_path}: START shard_list_sha256={m.group(5)} != {expected_list_sha256}"
                )
            if int(m.group(6)) != expected_export_bytes:
                errs.append(
                    f"{log_path}: START export_bytes={m.group(6)} != {expected_export_bytes}"
                )
            if m.group(7) != expected_export_sha256:
                errs.append(
                    f"{log_path}: START export_sha256={m.group(7)} != {expected_export_sha256}"
                )
        m = END_RE.match(ln)
        if m:
            end_count += 1
            checked = int(m.group(2))
            total = int(m.group(3))
            if checked != expected_thms or total != expected_thms:
                errs.append(
                    f"{log_path}: END thms_checked={checked}/{total}, expected {expected_thms}/{expected_thms}"
                )

    if saw_reject:
        errs.append(f"{log_path}: kernel rejection line present")
    if not saw_accept:
        errs.append(f"{log_path}: missing 'Lean default kernel accepts the solution'")
    if start_count == 0:
        errs.append(f"{log_path}: missing valid START line")
    elif start_count > 1:
        errs.append(f"{log_path}: multiple START lines ({start_count})")
    if end_count == 0:
        errs.append(f"{log_path}: missing END line")
    elif end_count > 1:
        errs.append(f"{log_path}: multiple END lines ({end_count})")
    return errs


def load_manifest_specs(
    manifest_path: str | None, explicit_shards: list[str]
) -> tuple[list[dict[str, Any]], str | None, int | None, list[str]]:
    shard_specs: list[dict[str, Any]] = []
    expected_sha: str | None = None
    expected_bytes: int | None = None
    targets: list[str] = []

    if manifest_path:
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)
        mdir = os.path.dirname(os.path.abspath(manifest_path))
        expected_sha = manifest.get("export_sha256")
        expected_bytes = manifest.get("export_bytes")
        targets.extend(manifest.get("targets", []))
        if not explicit_shards:
            for s in manifest.get("shards", []):
                lp = s["list_path"]
                lg = s["log_path"]
                if not os.path.isabs(lp):
                    lp = os.path.join(mdir, lp)
                if not os.path.isabs(lg):
                    lg = os.path.join(mdir, lg)
                shard_specs.append(
                    {
                        "id": s["id"],
                        "list_path": lp,
                        "log_path": lg,
                        "list_sha256": s.get("list_sha256"),
                    }
                )

    if explicit_shards:
        for idx, item in enumerate(explicit_shards):
            if ":" not in item:
                raise ValueError(f"invalid --shard '{item}', expected LIST:LOG")
            lp, lg = item.split(":", 1)
            shard_specs.append({"id": f"shard_{idx:02d}", "list_path": lp, "log_path": lg})

    return shard_specs, expected_sha, expected_bytes, targets


def _verify_shard_set(
    label: str,
    info: dict[str, Any],
    shard_specs: list[dict[str, Any]],
    expected_sha: str | None,
    expected_bytes: int | None,
) -> tuple[set[str], int, list[str]]:
    errors: list[str] = []
    if expected_sha and info["export_sha256"] != expected_sha:
        errors.append(
            f"[{label}] export SHA-256 mismatch: actual {info['export_sha256']} != manifest {expected_sha}"
        )
    if expected_bytes is not None and info["export_bytes"] != expected_bytes:
        errors.append(
            f"[{label}] export byte size mismatch: actual {info['export_bytes']} != manifest {expected_bytes}"
        )

    all_thms: dict[str, str] = info["thms"]
    covered: set[str] = set()
    passed_shards = 0

    for spec in shard_specs:
        sid = spec["id"]
        try:
            keys, key_to_human, list_bytes, list_sha = parse_shard_list_file(spec["list_path"])
        except (OSError, ValueError) as e:
            errors.append(f"[{label}:{sid}] shard list error: {e}")
            continue

        if spec.get("list_sha256") and list_sha != spec["list_sha256"]:
            errors.append(
                f"[{label}:{sid}] shard list SHA-256 mismatch: actual {list_sha} != manifest {spec['list_sha256']}"
            )

        unknown = [key_to_human[k] for k in keys if k not in all_thms]
        if unknown:
            errors.append(
                f"[{label}:{sid}] shard list references {len(unknown)} non-theorem(s) in export: {unknown[:5]}"
            )

        log_errs = verify_shard_log(
            log_path=spec["log_path"],
            expected_thms=len(keys),
            expected_total_thms=len(all_thms),
            expected_total_consts=info["total_consts"],
            expected_list_bytes=list_bytes,
            expected_list_sha256=list_sha,
            expected_export_bytes=info["export_bytes"],
            expected_export_sha256=info["export_sha256"],
        )
        if log_errs:
            errors.extend(f"[{label}:{sid}] {e}" for e in log_errs)
            continue

        covered.update(keys)
        passed_shards += 1

    return covered, passed_shards, errors


def verify_differential(
    old_export: str,
    old_shard_specs: list[dict[str, Any]],
    new_export: str,
    new_shard_specs: list[dict[str, Any]],
    old_expected_sha: str | None = None,
    old_expected_bytes: int | None = None,
    new_expected_sha: str | None = None,
    new_expected_bytes: int | None = None,
    required_decls: list[str] | None = None,
    always_kahn: bool = False,
) -> tuple[bool, dict[str, Any], list[str]]:
    errors: list[str] = []

    try:
        old_info = _ed.analyze_export_merkle(old_export, always_kahn=always_kahn)
    except ValueError as e:
        return False, {}, [f"OLD export audit failed: {e}"]

    try:
        new_info = _ed.analyze_export_merkle(new_export, always_kahn=always_kahn)
    except ValueError as e:
        return False, {}, [f"NEW export audit failed: {e}"]

    # 1. Fully verify OLD (100% theorem coverage + all shard cryptographic bindings)
    if not old_shard_specs:
        errors.append("[OLD] no shards provided for OLD export")
    old_covered, old_passed, old_errs = _verify_shard_set(
        "OLD", old_info, old_shard_specs, old_expected_sha, old_expected_bytes
    )
    errors.extend(old_errs)
    old_uncovered = [old_info["thms"][k] for k in old_info["thms"] if k not in old_covered]
    if old_uncovered:
        errors.append(
            f"[OLD] incomplete theorem coverage: {len(old_uncovered)}/{len(old_info['thms'])} "
            f"theorem(s) uncovered (first 10: {old_uncovered[:10]})"
        )

    # 2. Compute exact Merkle-DAG diff between OLD and NEW
    diff = _ed.diff_exports(old_info, new_info)
    fresh_thms: list[str] = diff["fresh_thms"]
    reused_thms: list[str] = diff["reused_thms"]
    fresh_non_thms: list[str] = diff["fresh_non_thms"]

    # 3. Verify NEW shards
    new_covered, new_passed, new_errs = _verify_shard_set(
        "NEW", new_info, new_shard_specs, new_expected_sha, new_expected_bytes
    )
    errors.extend(new_errs)

    # Every fresh theorem in NEW must be covered by a passing shard of NEW
    uncovered_fresh = [new_info["thms"][k] for k in fresh_thms if k not in new_covered]
    if uncovered_fresh:
        errors.append(
            f"[NEW] incomplete fresh theorem coverage: {len(uncovered_fresh)}/{len(fresh_thms)} "
            f"fresh theorem(s) uncovered (first 10: {uncovered_fresh[:10]})"
        )

    # If NEW introduces ANY new/changed non-theorem (def/inductive/opaque/quot/axiom),
    # at least one passing shard of NEW must have executed to kernel-check all non-theorems!
    if fresh_non_thms and new_passed == 0:
        errors.append(
            f"[NEW] {len(fresh_non_thms)} new/changed non-theorem declaration(s) require at least one "
            f"passing NEW shard (first 5: {fresh_non_thms[:5]})"
        )

    # 4. Check required target declarations in NEW
    for decl in required_decls or []:
        try:
            decl_key = _ed.parse_decl_key(decl)
        except ValueError as e:
            errors.append(str(e))
            continue
        if decl_key not in new_info["safe_decls"]:
            errors.append(
                f"[NEW] required declaration '{decl}' (key={decl_key}) not found as a safe declaration"
            )

    summary = {
        "old_sha256": old_info["export_sha256"],
        "old_bytes": old_info["export_bytes"],
        "old_thms": len(old_info["thms"]),
        "old_shards_passed": old_passed,
        "old_axioms": old_info["axioms"],
        "old_acyclic": old_info["acyclicity_method"],
        "new_sha256": new_info["export_sha256"],
        "new_bytes": new_info["export_bytes"],
        "new_thms": len(new_info["thms"]),
        "new_safe_consts": new_info["safe_consts"],
        "new_shards_passed": new_passed,
        "new_axioms": new_info["axioms"],
        "new_acyclic": new_info["acyclicity_method"],
        "reused_thms": len(reused_thms),
        "fresh_thms": len(fresh_thms),
        "fresh_thms_covered": len([k for k in fresh_thms if k in new_covered]),
        "fresh_non_thms": len(fresh_non_thms),
        "reused_non_thms": diff["reused_non_thms_count"],
    }
    return (len(errors) == 0), summary, errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Independent verifier for differential sharded Lean 4 kernel replays."
    )
    ap.add_argument("--old-export", required=True, help="Path to verified OLD leanexport NDJSON file")
    ap.add_argument("--old-manifest", help="Path to OLD manifest.json")
    ap.add_argument(
        "--old-shard",
        action="append",
        default=[],
        metavar="LIST:LOG",
        help="Explicit OLD shard list:log pair (repeatable; overrides --old-manifest shards)",
    )
    ap.add_argument("--new-export", required=True, help="Path to NEW leanexport NDJSON file")
    ap.add_argument("--new-manifest", help="Path to NEW differential manifest.json")
    ap.add_argument(
        "--new-shard",
        action="append",
        default=[],
        metavar="LIST:LOG",
        help="Explicit NEW shard list:log pair (repeatable; overrides --new-manifest shards)",
    )
    ap.add_argument(
        "--require-decl",
        action="append",
        default=[],
        help="Require declaration to exist as a safe declaration in NEW export",
    )
    ap.add_argument(
        "--always-kahn",
        action="store_true",
        help="Run Pass-2 Kahn topological sort on both exports even when file order is topological",
    )
    args = ap.parse_args(argv)

    try:
        old_specs, old_sha, old_bytes, _ = load_manifest_specs(args.old_manifest, args.old_shard)
        new_specs, new_sha, new_bytes, new_targets = load_manifest_specs(args.new_manifest, args.new_shard)
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"DIFF VERIFY FAIL: {e}", file=sys.stderr)
        return 1

    required = list(args.require_decl)
    for t in new_targets:
        if t not in required:
            required.append(t)

    ok, summary, errors = verify_differential(
        old_export=args.old_export,
        old_shard_specs=old_specs,
        new_export=args.new_export,
        new_shard_specs=new_specs,
        old_expected_sha=old_sha,
        old_expected_bytes=old_bytes,
        new_expected_sha=new_sha,
        new_expected_bytes=new_bytes,
        required_decls=required,
        always_kahn=args.always_kahn,
    )

    if not ok:
        print(f"DIFF VERIFY FAIL ({len(errors)} error(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"DIFF VERIFY PASS: new_sha256={summary['new_sha256']} new_bytes={summary['new_bytes']} "
        f"new_thms={summary['new_thms']} (reused_from_old={summary['reused_thms']}, "
        f"fresh_verified={summary['fresh_thms_covered']}/{summary['fresh_thms']}) "
        f"old_shards={summary['old_shards_passed']} new_shards={summary['new_shards_passed']} "
        f"axioms={','.join(summary['new_axioms']) or 'none'} "
        f"acyclic=old:{summary['old_acyclic']}/new:{summary['new_acyclic']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
