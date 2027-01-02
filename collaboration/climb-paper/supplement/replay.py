#!/usr/bin/env python3
"""Self-contained verification and certificate-regeneration replay for the climbs paper supplement."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent

TIERS = {
    "Five122": {
        "prefix": "Five122/",
        "readme_post_audit": False,
        "workdir_rel": "Five122",
        "args": [],
    },
    "Five202": {
        "prefix": "",
        "readme_post_audit": False,
        "workdir_rel": "collaboration/Five202",
        "args": ["--emit"],
    },
    "Five329": {
        "prefix": "",
        "readme_post_audit": True,
        "workdir_rel": "Five329",
        "args_target": True,
    },
    "NineCert": {
        "prefix": "",
        "readme_post_audit": True,
        "workdir_rel": "collaboration/NineCert",
        "args": ["--emit"],
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_manifest(path: Path) -> list[tuple[str, str]]:
    entries = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        digest, rel = raw.split("  ", 1)
        entries.append((digest, rel))
    return entries


def check_shipped_manifests() -> None:
    for mpath in (HERE / "SHA256SUMS", HERE / "NineRise" / "SHA256SUMS"):
        entries = parse_manifest(mpath)
        for digest, rel in entries:
            target = mpath.parent / rel
            if not target.is_file():
                raise RuntimeError(f"{mpath.relative_to(HERE)}: missing {rel}")
            got = sha256_file(target)
            if got != digest:
                raise RuntimeError(f"{mpath.relative_to(HERE)}: mismatch on {rel}: {got} != {digest}")
        print(f"[OK] {mpath.relative_to(HERE)}: {len(entries)}/{len(entries)} digests verified")


def check_arithmetic() -> None:
    py = HERE / "climb-paper" / "arithmetic.py"
    txt = HERE / "climb-paper" / "arithmetic.txt"
    out = subprocess.check_output([sys.executable, "-B", str(py)], cwd=py.parent)
    expected = txt.read_bytes()
    if out != expected:
        raise RuntimeError("climb-paper/arithmetic.py stdout does not match climb-paper/arithmetic.txt")
    print(f"[OK] climb-paper/arithmetic.py == climb-paper/arithmetic.txt ({len(out)} bytes, byte-exact)")


def check_escape_scan() -> None:
    banned = re.compile(
        r"\b(sorry|admit|native_decide|unsafe|implemented_by|extern|opaque|axiom|trustCompiler|ofReduceBool)\b"
    )
    lean_files = sorted(HERE.rglob("*.lean"))
    for lf in lean_files:
        rel = str(lf.relative_to(HERE))
        # Strip line comments (-- ...) and block comments (/- ... -/)
        src = lf.read_text(encoding="utf-8")
        src = re.sub(r"/-.*?-/", " ", src, flags=re.S)
        src = re.sub(r"--[^\n]*", "", src)
        hits = banned.findall(src)
        if hits:
            raise RuntimeError(f"escape-hatch token(s) {hits} in {rel}")
        if "partial def" in src and lf.name != "Loader.lean":
            raise RuntimeError(f"unexpected partial def in {rel}")
    print(f"[OK] static escape-hatch scan: {len(lean_files)} Lean files clean")


def check_hand_against_audit() -> None:
    for name, cfg in TIERS.items():
        tdir = HERE / name
        entries = parse_manifest(tdir / "AUDIT.sha256")
        checked = 0
        for digest, rel in entries:
            local_rel = rel[len(cfg["prefix"]):] if cfg["prefix"] and rel.startswith(cfg["prefix"]) else rel
            shipped = tdir / local_rel
            if not shipped.is_file():
                continue
            if local_rel == "README.md" and cfg["readme_post_audit"]:
                continue
            got = sha256_file(shipped)
            if got != digest:
                raise RuntimeError(f"{name}/AUDIT.sha256: shipped {local_rel} mismatch")
            checked += 1
        print(f"[OK] {name}/AUDIT.sha256: {checked} shipped source files match frozen audit manifest")


def check_ninerise_c(cc: str) -> None:
    with tempfile.TemporaryDirectory(prefix="climb_ninerise_") as tmp:
        work = Path(tmp)
        exe = work / "replay"
        subprocess.run(
            [cc, "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror",
             str(HERE / "NineRise" / "replay.c"), "-o", str(exe)],
            check=True,
        )
        outs = {}
        for cut in (0, 3, 5, 6):
            outs[cut] = subprocess.check_output([str(exe), str(cut)], cwd=work)
        if outs[0] != outs[3]:
            raise RuntimeError("NineRise/replay.c cuts 0 and 3 disagree")
        if outs[5] != outs[6]:
            raise RuntimeError("NineRise/replay.c cuts 5 and 6 disagree")
        starts = [int(line) for line in outs[0].decode("utf-8").splitlines()]
        if len(starts) != 3185:
            raise RuntimeError(f"expected 3185 seven-rise starts, got {len(starts)}")
        # Check SevenData.lean block lists directly against replay.c output
        seven_src = (HERE / "NineRise" / "SevenData.lean").read_text(encoding="utf-8")
        lean_starts = []
        for blk in re.findall(r"private def block\d+ : List ℕ :=\s*\[([^\]]+)\]", seven_src, re.S):
            lean_starts.extend(int(n) for n in re.findall(r"\d+", blk))
        if starts != lean_starts:
            raise RuntimeError(f"NineRise/SevenData.lean mismatch ({len(lean_starts)} vs {len(starts)})")
        # Check Prefix.lean xs list (21 nine-rise starts)
        xs = [int(line) for line in outs[5].decode("utf-8").splitlines()]
        prefix_src = (HERE / "NineRise" / "Prefix.lean").read_text(encoding="utf-8")
        listing = prefix_src.split("def xs : List ℕ :=", 1)[1].split("]", 1)[0]
        lean_xs = [int(n) for n in re.findall(r"\d+", listing)]
        if xs != lean_xs or len(xs) != 21:
            raise RuntimeError("NineRise/Prefix.lean nine-rise xs list mismatch")
    print("[OK] NineRise/replay.c: 3,185 seven-rise starts (SevenData.lean exact) & 21 nine-rise starts (Prefix.lean exact)")


def regen_tier(name: str, cc: str) -> None:
    cfg = TIERS[name]
    tdir = HERE / name
    entries = parse_manifest(tdir / "AUDIT.sha256")
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix=f"climb_regen_{name}_") as tmp:
        root = Path(tmp)
        target_dir = root / cfg["workdir_rel"]
        (target_dir / "bin").mkdir(parents=True, exist_ok=True)
        exe = root / f"gen_{name}"
        flags = ["-std=c11", "-O3"]
        if name in ("Five329", "NineCert"):
            flags += ["-Wall", "-Wextra", "-Werror"]
        subprocess.run([cc, *flags, str(tdir / "gen_cert.c"), "-o", str(exe)], check=True)
        if cfg.get("args_target"):
            cmd = [str(exe), "--emit", str(target_dir)]
        else:
            cmd = [str(exe), *cfg["args"]]
        subprocess.run(cmd, cwd=root, check=True, stdout=subprocess.DEVNULL)

        # Verify every generated file (not shipped in supplement) matches AUDIT.sha256 byte-exact
        n_bin = 0
        n_lean = 0
        total_bytes = 0
        for digest, rel in entries:
            local_rel = rel[len(cfg["prefix"]):] if cfg["prefix"] and rel.startswith(cfg["prefix"]) else rel
            if (tdir / local_rel).is_file():
                continue
            gen_path = target_dir / local_rel
            if not gen_path.is_file():
                raise RuntimeError(f"{name}: generator did not emit expected {local_rel}")
            got = sha256_file(gen_path)
            if got != digest:
                raise RuntimeError(f"{name}: regenerated {local_rel} hash mismatch: {got} != {digest}")
            total_bytes += gen_path.stat().st_size
            if local_rel.endswith(".bin"):
                n_bin += 1
            elif local_rel.endswith(".lean"):
                n_lean += 1
    dt = time.monotonic() - t0
    print(f"[OK] {name}: regenerated {n_bin} bin tables + {n_lean} Lean slices "
          f"({total_bytes / 1e6:.2f} MB) byte-exact to AUDIT.sha256 in {dt:.2f}s")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-regen", action="store_true", help="skip C certificate regeneration")
    parser.add_argument("--only", help="comma-separated subset of tiers to regenerate (e.g. Five122,NineCert)")
    args = parser.parse_args()

    check_shipped_manifests()
    check_arithmetic()
    check_escape_scan()
    check_hand_against_audit()

    cc = os.environ.get("CC") or shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc:
        if args.no_regen:
            print("[WARN] no C compiler found; skipping NineRise/replay.c (--no-regen)")
            return 0
        raise RuntimeError("no C compiler found (set CC or pass --no-regen)")

    check_ninerise_c(cc)

    if not args.no_regen:
        selected = [t.strip() for t in args.only.split(",")] if args.only else list(TIERS)
        for name in selected:
            if name not in TIERS:
                raise RuntimeError(f"unknown tier {name!r}; expected subset of {list(TIERS)}")
            regen_tier(name, cc)

    print("ALL CLIMBS SUPPLEMENT CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
