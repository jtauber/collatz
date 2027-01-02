"""Verify the frozen text, then replay each check in a clean temporary directory."""
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
files = set()
for line in (root / "SHA256SUMS").read_text().splitlines():
    digest, filename = line.split("  ")
    source = root / filename
    assert source.resolve().is_relative_to(root) and filename not in files
    files.add(filename)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == digest, filename

scripts = ["CutoffBound/first_windows", "cutoff-paper/check_prediction",
           "cutoff-paper/profile", "cutoff-paper/compare_targets", "cutoff-paper/band"]
assert files == {"replay.py", "first-visits.md"} | {
    "supplement/" + s + suffix for s in scripts for suffix in (".py", ".txt")}
text = (root / "first-visits.md").read_text()
assert list(map(int, re.findall(r"\\tag\{(\d+)\}", text))) == list(range(1, 24))
assert list(map(int, re.findall(r"^\[(\d+)\] ", text, re.M))) == list(range(1, 14))
assert text.count("$$") % 2 == 0
for i, paragraph in enumerate(text.split("$$")):
    if i % 2:
        assert "$" not in paragraph and paragraph.count("{") == paragraph.count("}"), i
    else:
        assert paragraph.count("$") % 2 == 0, i
        for math in paragraph.split("$")[1::2]:
            assert math.count("{") == math.count("}"), math

with tempfile.TemporaryDirectory() as tmp:
    for s in scripts:
        dest = Path(tmp) / (s + ".py")
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(root / "supplement" / (s + ".py"), dest)
    outputs = {}
    for s in scripts:
        result = subprocess.run([sys.executable, "-IB", s + ".py"], cwd=tmp,
                                check=True, stdout=subprocess.PIPE)
        assert result.stdout == (root / "supplement" / (s + ".txt")).read_bytes(), s
        outputs[s.split("/")[-1]] = result.stdout.decode().splitlines()
        print(s, "byte-exact", flush=True)

for m in (9, 12, 15, 17):
    def row(name):
        return [s.split() for s in outputs[name] if s.startswith(f"{m} {2*m} ")]
    opt, = row("first_windows")
    direct, = row("band")
    one, two = row("compare_targets")
    assert opt[4] == direct[-2] == one[-2] == two[-2]
    values = [int(opt[2])+int(opt[3]), int(direct[-3]), int(one[-3]),
              int(two[-3]), int(opt[4])]
    table = f"| {2**m:,} | {2*m-1}–{2*m} | " + " | ".join(f"{n:,}" for n in values) + " |"
    assert text.count(table) == 1, table
print("23 displays, 13 references, 4 numerical rows verified")
