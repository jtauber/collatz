#!/usr/bin/env python3
"""Build the self-contained supplement directory and supplement.zip for the climbs paper (99–106 & 144).

Includes:
  - arithmetic.py & arithmetic.txt (independent Python arithmetic checks for plans, witnesses & arcs)
  - NextRise.lean and all NineRise/ sources (with NineRise/SHA256SUMS intact)
  - Hand-written Lean sources, build scripts, READMEs, C certificate generators (gen_cert.c),
    and frozen audit checksum manifests (AUDIT.sha256) for Five122 (99/142), Five202 (100/143),
    Five329 (101/144), and NineCert (105/106) — omitting the ~742 MB of binary tables and
    324 generated Lean slice files, all of which gen_cert.c regenerates byte-for-byte.
  - Top-level README.md, replay.py (verifying all manifests, arithmetic.txt, NineRise/replay.c,
    static escape-hatch scan, and full C regeneration against AUDIT.sha256), and SHA256SUMS.

Usage:
  python3 -B collaboration/climb-paper/build_supplement.py
"""

from __future__ import annotations

import hashlib
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COL = ROOT / "collaboration"
HERE = Path(__file__).resolve().parent
SUPP = HERE / "supplement"
ZIP_PATH = HERE / "supplement.zip"
LIMIT_BYTES = 2_000_000

CERT_TIERS = [
    ("Five122", "Cycle99.lean"),
    ("Five202", "Cycle100.lean"),
    ("Five329", "Cycle101.lean"),
    ("NineCert", "Cycle106.lean"),
]

HAND_COMMON = [
    "Kernel.lean",
    "Loader.lean",
    "Bridge.lean",
    "Complete.lean",
    "build.py",
    "gen_cert.c",
    "README.md",
]

NINERISE_FILES = [
    "Arcs.lean",
    "Compare.lean",
    "Cycle.lean",
    "Frontier.lean",
    "Layers.lean",
    "Prefix.lean",
    "Results.lean",
    "SevenData.lean",
    "Split.lean",
    "README.md",
    "SearchesReview.md",
    "SHA256SUMS",
    "check.sh",
    "generate.py",
    "replay.c",
]

README_TEXT = """# Supplement for the Collatz cycle climbs paper (99–106 unconditional, 144 given 2^71)

This archive ships the independent Python arithmetic checks, the `NextRise` and `NineRise` Lean
framework files, and the hand-written Lean proof machinery, C certificate generators (`gen_cert.c`),
build scripts, and frozen audit checksum manifests (`AUDIT.sha256`) for all four audited certificate
tiers:

| Tier | Bounds proved (Lean 4.38.0-rc2) | Audit pass | Regenerated tables + Lean slices |
|---|---|---|---:|
| `Five122/` | `99` unconditional / `142` given $2^{71}$ (`Five122.cap5_122`) | Pass 14 | 10 `.bin` (`7.5 MB`) + 39 `.lean` |
| `Five202/` | `100` unconditional / `143` given $2^{71}$ (`Five202.complete202`) | Pass 15 | 10 `.bin` (`70 MB`) + 67 `.lean` |
| `Five329/` | `101` unconditional / `144` given $2^{71}$ (`Five329.complete329`) | Pass 16 | 10 `.bin` (`466 MB`) + 131 `.lean` |
| `NineCert/` | `105` & `106` unconditional (`NineRise.test7`, `NineRise.test53`) | Pass 17 | 8 `.bin` (`199 MB`) + 87 `.lean` |

To stay well below the 2 MB archive limit, the ~742 MB of binary certificate tables (`bin/*.bin`)
and 324 mechanical Lean slice files are omitted; each tier's `gen_cert.c` regenerates all of them
byte-for-byte against its frozen `AUDIT.sha256` manifest in seconds on a single CPU core.

## Quick verification

Run from this extracted supplement directory using Python 3.9+ and a C11 compiler (`cc`):

```sh
python3 -IB replay.py
```

This single command checks:
1. Self-contained `SHA256SUMS` (every file in this archive) and `NineRise/SHA256SUMS`.
2. `python3 -B climb-paper/arithmetic.py` matches `climb-paper/arithmetic.txt` byte-for-byte.
3. Static escape-hatch scan across all shipped Lean files (no `sorry`, `native_decide`, `unsafe`,
   `extern`, `implemented_by`, `opaque`, or custom `axiom`; only `Loader.lean` defines the untrusted
   elaboration-time `binNat%` literal loader).
4. Hand-written source hashes match each tier's frozen `AUDIT.sha256` (noting that `Five329/README.md`
   and `NineCert/README.md` were updated post-audit solely to document table regeneration).
5. `NineRise/replay.c` (cuts `0, 3, 5, 6`) reproduces all `3,185` seven-rise starts in `NineRise/SevenData.lean`
   and all `21` nine-rise starts in `NineRise/Prefix.lean`.
6. Compiles and runs all four `gen_cert.c` generators one at a time in isolated temporary
   directories (~25–35 s total, single-threaded, < 600 MB RAM) and verifies every regenerated binary
   table (38 `.bin` files) and every generated Lean slice file (324 `.lean` files) byte-for-byte
   against `AUDIT.sha256`.

Use `python3 -IB replay.py --no-regen` to skip C table regeneration, or
`python3 -IB replay.py --only Five122,NineCert` to regenerate specific tiers.

## Full Lean 4 kernel build

The Lean modules build on top of the audited Paper 1 (`rStation 517 v1`) closure (`EscapeCore`,
`FullBounds`, `RunBridge`, `RiseSource.*`, `Cycles.Reach38`, `Cycles.Quads`) using stock
Lean `4.38.0-rc2` (`LEAN_NAT_MAX_SIZE` default). See each tier's `README.md` and `build.py` for
exact build commands, timings, and memory budgets.
"""

REPLAY_TEXT = r'''#!/usr/bin/env python3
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
'''


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    if SUPP.exists():
        shutil.rmtree(SUPP)
    SUPP.mkdir(parents=True)

    # 1. Python arithmetic check & transcript (in climb-paper/ so parents[1] is supplement root)
    cp_dst = SUPP / "climb-paper"
    cp_dst.mkdir()
    for fn in ("arithmetic.py", "arithmetic.txt"):
        shutil.copy2(HERE / fn, cp_dst / fn)

    # 2. NextRise.lean
    shutil.copy2(COL / "NextRise.lean", SUPP / "NextRise.lean")

    # 3. NineRise/ (all 15 files)
    nr_dst = SUPP / "NineRise"
    nr_dst.mkdir()
    for fn in NINERISE_FILES:
        shutil.copy2(COL / "NineRise" / fn, nr_dst / fn)

    # 4. Certificate tiers (hand-written sources + C generator + frozen AUDIT.sha256)
    for tier, cycle_lean in CERT_TIERS:
        src = COL / tier
        dst = SUPP / tier
        dst.mkdir()
        for fn in [*HAND_COMMON, cycle_lean]:
            shutil.copy2(src / fn, dst / fn)
        shutil.copy2(src / "SHA256SUMS", dst / "AUDIT.sha256")

    # 5. Top-level README.md and replay.py
    (SUPP / "README.md").write_text(README_TEXT, encoding="utf-8")
    (SUPP / "replay.py").write_text(REPLAY_TEXT, encoding="utf-8")

    # 6. Self-contained top-level SHA256SUMS (all shipped files except itself)
    all_files = sorted(p for p in SUPP.rglob("*") if p.is_file() and p != SUPP / "SHA256SUMS")
    lines = [f"{sha256_bytes(p.read_bytes())}  {p.relative_to(SUPP).as_posix()}" for p in all_files]
    (SUPP / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 7. Deterministic supplement.zip
    zip_files = sorted(p for p in SUPP.rglob("*") if p.is_file())
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in zip_files:
            rel = p.relative_to(SUPP).as_posix()
            info = zipfile.ZipInfo(rel, date_time=(2027, 1, 2, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            z.writestr(info, p.read_bytes())

    comp = ZIP_PATH.stat().st_size
    exp = sum(p.stat().st_size for p in zip_files)
    zsha = sha256_bytes(ZIP_PATH.read_bytes())
    assert comp < LIMIT_BYTES, f"compressed {comp} >= {LIMIT_BYTES}"
    assert exp < LIMIT_BYTES, f"expanded {exp} >= {LIMIT_BYTES}"
    print(f"Built {ZIP_PATH}: {len(zip_files)} files, {comp:,} B compressed, {exp:,} B expanded")
    print(f"SHA-256: {zsha}")


if __name__ == "__main__":
    main()
