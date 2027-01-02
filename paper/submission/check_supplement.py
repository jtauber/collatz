"""Isolated distributed-layout check and replay for an rStation submission bundle.

Simulates the exact rStation reviewer layout in a fresh temporary directory:

    <tmp>/
      paper.md        (copy of bundle's manuscript.md, NOT named after a local file)
      metadata.json   (copy of bundle's metadata.json, if present)
      supplement/     (ONLY the extracted contents of supplement.zip)

Checks:
  1. Zip size limits (< 2,000,000 bytes compressed and expanded) and safe relative paths.
  2. Every SHA256SUMS manifest inside supplement.zip is self-contained: every listed file
     exists inside supplement/ (no missing external files such as a local manuscript name)
     and matches its SHA-256 digest.
  3. Replays the supplement strictly from inside <tmp>/supplement/ with `python3 -IB`:
     - If a top-level replay.py or verify.py exists, runs it directly.
     - Otherwise, for every paired (foo.py, foo.txt) inside supplement/, runs foo.py in its
       directory and requires stdout to match foo.txt byte-for-byte.
     (Use --manifest-only to skip running scripts, e.g. for long C/Lean audits.)

Usage:
  python3 -IB paper/submission/check_supplement.py paper/submission/<paper> [--manifest-only]
"""

import argparse
import hashlib
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

LIMIT_SUPPLEMENT = 2_000_000


def verify_zip_structure(zip_path: Path) -> tuple[int, int, list[str]]:
    compressed = zip_path.stat().st_size
    if compressed >= LIMIT_SUPPLEMENT:
        raise RuntimeError(f"supplement.zip compressed size {compressed} >= {LIMIT_SUPPLEMENT}")
    with zipfile.ZipFile(zip_path, "r") as z:
        infos = z.infolist()
        expanded = sum(i.file_size for i in infos)
        if expanded >= LIMIT_SUPPLEMENT:
            raise RuntimeError(f"supplement.zip expanded size {expanded} >= {LIMIT_SUPPLEMENT}")
        names = []
        for info in infos:
            p = Path(info.filename)
            if p.is_absolute() or ".." in p.parts:
                raise RuntimeError(f"unsafe zip member path: {info.filename!r}")
            if not info.is_dir():
                names.append(info.filename)
    return compressed, expanded, names


def verify_sha256sums(supp_dir: Path) -> list[tuple[str, int]]:
    """Verify every SHA256SUMS file inside supp_dir is self-contained and exact."""
    results = []
    for manifest in sorted(supp_dir.rglob("SHA256SUMS")):
        base = manifest.parent
        checked = 0
        seen = set()
        for raw in manifest.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line:
                continue
            parts = raw.split("  ", 1)
            if len(parts) != 2:
                raise RuntimeError(f"{manifest.relative_to(supp_dir)}: malformed line: {raw!r}")
            digest, filename = parts
            if filename in seen:
                raise RuntimeError(f"{manifest.relative_to(supp_dir)}: duplicate entry {filename!r}")
            seen.add(filename)
            target = (base / filename).resolve()
            if not target.is_relative_to(supp_dir.resolve()):
                raise RuntimeError(
                    f"{manifest.relative_to(supp_dir)}: entry escapes supplement/: {filename!r}"
                )
            if not target.is_file():
                raise RuntimeError(
                    f"{manifest.relative_to(supp_dir)}: listed file missing from distributed "
                    f"supplement.zip: {filename!r}"
                )
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual != digest:
                raise RuntimeError(
                    f"{manifest.relative_to(supp_dir)}: digest mismatch for {filename!r}: "
                    f"expected {digest}, got {actual}"
                )
            checked += 1
        results.append((str(manifest.relative_to(supp_dir)), checked))
    return results


def readme_script_args(directory: Path) -> dict[str, list[str]]:
    """Extract extra CLI flags documented for python3 scripts in README.md, if present."""
    readme = directory / "README.md"
    if not readme.is_file():
        return {}
    found: dict[str, list[str]] = {}
    for line in readme.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s.startswith("python3 "):
            continue
        try:
            tokens = shlex.split(s)
        except ValueError:
            continue
        for idx, tok in enumerate(tokens[1:], start=1):
            if tok.endswith(".py"):
                extra = []
                for arg in tokens[idx + 1 :]:
                    if arg in ("|", ">", ">>", "&&", ";") or arg.startswith(">"):
                        break
                    extra.append(arg)
                found.setdefault(Path(tok).name, extra)
                break
    return found


def replay_distributed(supp_dir: Path, timeout: int) -> list[str]:
    """Run replay.py / verify.py if present, else replay every paired (*.py, *.txt)."""
    ran = []
    for top in ("replay.py", "verify.py"):
        runner = supp_dir / top
        if runner.is_file():
            res = subprocess.run(
                [sys.executable, "-IB", top],
                cwd=supp_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=timeout,
            )
            if res.returncode != 0:
                err = (res.stderr + res.stdout).decode("utf-8", "replace").strip()
                raise RuntimeError(f"{top} failed in distributed layout (rc={res.returncode}):\n{err}")
            ran.append(f"{top} (PASS)")
            return ran

    pairs = []
    for py in sorted(supp_dir.rglob("*.py")):
        txt = py.with_suffix(".txt")
        if txt.is_file():
            pairs.append((py, txt))

    clean_env = {"PATH": os.environ.get("PATH", ""), "PYTHONNOUSERSITE": "1"}
    args_cache: dict[Path, dict[str, list[str]]] = {}
    for py, txt in pairs:
        rel = str(py.relative_to(supp_dir))
        doc_args = args_cache.setdefault(py.parent, readme_script_args(py.parent)).get(py.name, [])
        res = subprocess.run(
            [sys.executable, "-B", py.name, *doc_args],
            cwd=py.parent,
            env=clean_env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
        )
        if res.returncode != 0:
            err = res.stderr.decode("utf-8", "replace").strip()
            raise RuntimeError(f"{rel} failed in distributed layout (rc={res.returncode}):\n{err}")
        actual = res.stdout.replace(b"\r\n", b"\n")
        expected = txt.read_bytes().replace(b"\r\n", b"\n")
        if actual != expected:
            raise RuntimeError(
                f"{rel} output mismatch against {txt.name} "
                f"({len(actual)} B actual vs {len(expected)} B expected)"
            )
        suffix = (" " + " ".join(doc_args)) if doc_args else ""
        ran.append(f"{rel}{suffix} == {txt.name} (byte-exact)")
    return ran


def check_bundle(bundle_dir: Path, manifest_only: bool = False, timeout: int = 300) -> None:
    zip_path = bundle_dir / "supplement.zip"
    if not zip_path.is_file():
        raise RuntimeError(f"missing {zip_path}")
    compressed, expanded, names = verify_zip_structure(zip_path)
    print(f"bundle: {bundle_dir}")
    print(f"supplement.zip: {len(names)} files, {compressed:,} B compressed, {expanded:,} B expanded")

    with tempfile.TemporaryDirectory(prefix="rstation_dist_") as tmp:
        tmp_path = Path(tmp)
        # Mirror rStation reviewer layout: paper.md + metadata.json beside supplement/
        manuscript = bundle_dir / "manuscript.md"
        if manuscript.is_file():
            shutil.copyfile(manuscript, tmp_path / "paper.md")
        metadata = bundle_dir / "metadata.json"
        if metadata.is_file():
            shutil.copyfile(metadata, tmp_path / "metadata.json")

        supp_dir = tmp_path / "supplement"
        supp_dir.mkdir()
        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(supp_dir)

        manifests = verify_sha256sums(supp_dir)
        for mpath, count in manifests:
            print(f"  {mpath}: {count}/{count} self-contained digests OK")
        if not manifests:
            print("  (no SHA256SUMS manifest in supplement.zip)")

        if manifest_only:
            print("PASS (manifest-only)")
            return

        ran = replay_distributed(supp_dir, timeout=timeout)
        if ran:
            for item in ran:
                print(f"  replay: {item}")
        else:
            print("  replay: no replay.py/verify.py or paired (*.py, *.txt) scripts found")
    print("PASS")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundles", nargs="+", type=Path, help="submission bundle directory(ies)")
    parser.add_argument("--manifest-only", action="store_true", help="verify zip & SHA256SUMS without executing scripts")
    parser.add_argument("--timeout", type=int, default=300, help="per-script timeout in seconds (default 300)")
    args = parser.parse_args()

    failed = 0
    for bundle in args.bundles:
        try:
            check_bundle(bundle, manifest_only=args.manifest_only, timeout=args.timeout)
        except Exception as exc:
            print(f"FAIL {bundle}: {exc}", file=sys.stderr)
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
