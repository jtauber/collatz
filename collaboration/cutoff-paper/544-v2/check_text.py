"""Test proposed prose against the complete local sources. No archive is built."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
src = here.parent / "release"
command = [sys.executable, "-IB"]
subprocess.run(command + [str(here / "revision.py")], check=True)
body = subprocess.check_output(command + [str(here / "revision.py"), "--show"])
with tempfile.TemporaryDirectory() as work:
    dest = Path(work)
    shutil.copyfile(src / "replay.py", dest / "replay.py")
    shutil.copytree(src / "supplement", dest / "supplement")
    (dest / "first-visits.md").write_bytes(body)
    lines = (src / "SHA256SUMS").read_text().splitlines()
    assert lines[0] == sha256((src / "first-visits.md").read_bytes()).hexdigest() + "  first-visits.md"
    lines[0] = sha256(body).hexdigest() + "  first-visits.md"
    (dest / "SHA256SUMS").write_text("\n".join(lines) + "\n")
    for line in lines:
        digest, name = line.split("  ")
        assert sha256((dest / name).read_bytes()).hexdigest() == digest
    subprocess.run(command + ["replay.py"], cwd=dest, check=True)
print("Local sources plus the proposed text passed. Distribution layout untested.")
