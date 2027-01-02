"""Replay the polished text with the original five checks and no changes to the freeze."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
src = here.parent / "candidate"
manifest = (src / "SHA256SUMS").read_bytes()
assert sha256(manifest).hexdigest().startswith("7e33f0218a25")
old = (src / "first-visits.md").read_bytes()
new = (here / "first-visits.md").read_bytes()
assert sha256(old).hexdigest().startswith("0739265c9e91")
assert sha256(new).hexdigest().startswith("1f5e6ebce9ea")
before, after = old.splitlines(keepends=True), new.splitlines(keepends=True)
assert len(before) == len(after)
assert [i for i, (a, b) in enumerate(zip(before, after), 1) if a != b] == [273, 681]
for line in manifest.decode().splitlines():
    digest, path = line.split("  ")
    assert sha256((src / path).read_bytes()).hexdigest() == digest, path

with tempfile.TemporaryDirectory() as work:
    # Only the first digest changes in the temporary copy.
    root = Path(work)
    doc = root / "first-visits.md"
    doc.write_bytes(new)
    (root / "SHA256SUMS").write_bytes(sha256(new).hexdigest().encode() + manifest[64:])
    shutil.copyfile(src / "replay.py", root / "replay.py")
    shutil.copytree(src / "supplement", root / "supplement")
    refs = here.parents[2] / "paper/submission/check_self_refs.py"
    for script in ([str(refs), str(doc)], ["replay.py"]):
        subprocess.run([sys.executable, "-IB", *script], cwd=root, check=True)
print("Revised manuscript verified with the frozen supplement.")
