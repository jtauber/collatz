"""Verify the extracted supplement with the Python standard library."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    jobs = [
        (["universal.py"], "quick.txt"),
        (["universal.py", "--examples"], "universal.txt"),
        (["illustrations.py"], "illustrations.txt"),
        (["widths.py"], "widths.txt"),
    ]
    expected = {"LICENSE", "README.md", "blocks.txt", "fourteen.hex", "verify.py",
                "universal.py", "illustrations.py", "widths.py"} | {name for _, name in jobs}
    manifest = (root / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    for entry in manifest:
        digest, name = entry.split("  ", 1)
        if name not in expected or sha256((root / name).read_bytes()).hexdigest() != digest:
            raise SystemExit("Unexpected file or digest mismatch: " + name)
        expected.remove(name)
    if expected:
        raise SystemExit("Missing from SHA256SUMS: " + ", ".join(sorted(expected)))
    print("PASS  SHA256SUMS", flush=True)
    for args, transcript in jobs:
        output = subprocess.check_output([sys.executable, "-B", *args], cwd=root,
                                         encoding="utf-8")
        if output != (root / transcript).read_text(encoding="utf-8"):
            raise SystemExit("Output differs from " + transcript)
        print("PASS  " + " ".join(args), flush=True)


if __name__ == "__main__":
    main()
