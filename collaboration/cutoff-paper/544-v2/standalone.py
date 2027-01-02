"""Proposed optional-text replay for 544. Only temporary test layouts are written."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap
import zipfile

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
src = here.parent / "release"
submission = here.parents[2] / "paper" / "submission"
python = [sys.executable, "-IB"]
digest = lambda data: sha256(data).hexdigest()


def replace_once(text, old, new):
    assert text.count(old)==1, old
    return text.replace(old, new)


previous = subprocess.check_output(python + [str(here/"revision.py"), "--show"]).decode()
assert digest(previous.encode()).startswith("cdd3b0115d29")
old = ("The replay directory needs `SHA256SUMS`, `replay.py`, `supplement/` "
       "and the matching manuscript as `first-visits.md`, without the separate abstract. "
       "Run `python3 -IB replay.py` from that directory.")
new = ("Extract the supplement and run `python3 -IB replay.py` in the directory "
       "containing `SHA256SUMS`. This checks all five outputs and the four rows above "
       "using only the archive contents. If the matching manuscript is present as `../paper.md` "
       "or `first-visits.md`, the script also checks its digest, equations, references "
       "and table.")
body = replace_once(previous,old,new).encode()
assert replace_once(body.decode(),new,old)==previous
rows = re.findall(r"^\| [0-9,]+ \| \d+–\d+ \|.*$", body.decode(), re.M)
assert len(rows)==len(set(rows))==4

original = (src/"replay.py").read_bytes()
assert digest(original).startswith("cb120442a159")
script = replace_once(original.decode(), "Verify the frozen text, then replay each check",
                      "Verify the supplement and any accompanying text, then replay each check")
script = replace_once(script, '{"replay.py", "first-visits.md"}', '{"replay.py"}')
pre, rest = script.split('text = (root / "first-visits.md").read_text()\n')
check, tail = rest.split("with tempfile.TemporaryDirectory() as tmp:")
optional = '''expected = %r
rows = %r
texts = []
for document in (root.parent / "paper.md", root / "first-visits.md"):
    if not document.exists():
        continue
    raw = document.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, "manuscript digest mismatch: " + document.name
    text = raw.decode("utf-8")
    texts.append(text)
''' % (digest(body), rows)
script = pre + optional + textwrap.indent(check, "    ") + "with tempfile.TemporaryDirectory() as tmp:" + tail
script = replace_once(script, "    assert text.count(table) == 1, table",
                      "    assert rows.count(table) == 1, table\n    for text in texts:\n        assert text.count(table) == 1, table")
script = replace_once(script, 'print("23 displays, 13 references, 4 numerical rows verified")',
                      'print("4 numerical rows verified")\nif texts:\n    print("23 displays, 13 references and manuscript table verified")\nelse:\n    print("No manuscript supplied. Text checks skipped.")')
replay = script.encode()
compile(replay, "replay.py", "exec")
files = {}
for line in (src/"SHA256SUMS").read_text().splitlines():
    h,name = line.split("  ")
    data = (src/name).read_bytes()
    assert digest(data)==h
    if name!="first-visits.md":
        assert name not in files
        files[name] = replay if name=="replay.py" else data
assert len(files)==11 and files["replay.py"]==replay
manifest = "".join(f"{digest(data)}  {name}\n" for name,data in sorted(files.items())).encode()
files["SHA256SUMS"] = manifest


def test():
    # Keep the manuscript outside the archive. Run the independent reviewer-layout
    # tool once with this sibling and once without any manuscript in the fixture.
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        bundle = root/"test"
        bundle.mkdir()
        with zipfile.ZipFile(bundle/"supplement.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
            for name,data in sorted(files.items()):
                z.writestr(name,data)
        check = python+[str(submission/"check_supplement.py"), str(bundle)]
        subprocess.run(check,check=True)
        manuscript = bundle/"manuscript.md"
        manuscript.write_bytes(body)
        subprocess.run(python+[str(submission/"check_self_refs.py"),str(manuscript)],check=True)
        subprocess.run(check,check=True)
        # Negative controls for both possible locations, plus a changed log.
        folder = root/"supplement"
        with zipfile.ZipFile(bundle/"supplement.zip") as z:
            z.extractall(folder)
        for target in [root/"paper.md",folder/"first-visits.md",folder/"supplement/cutoff-paper/band.txt"]:
            changed = target.with_suffix(".original")
            if target.exists():
                target.rename(changed)
            target.write_bytes(b"modified\n")
            result = subprocess.run(python+["replay.py"],cwd=folder,capture_output=True)
            reason = b"manuscript digest mismatch" if target.suffix==".md" else b"band.txt"
            assert result.returncode and reason in result.stderr, result.stderr
            target.rename(target.with_suffix(".invalid"))
            if changed.exists():
                changed.rename(target)
        print("PASS both layouts, two changed manuscript controls and one changed log rejected")


parser = argparse.ArgumentParser(description=__doc__)
actions = parser.add_mutually_exclusive_group()
actions.add_argument("--show",choices=("body","replay","manifest"))
actions.add_argument("--test",action="store_true")
args = parser.parse_args()
parts = {"body":body,"replay":replay,"manifest":manifest}
if args.show:
    sys.stdout.buffer.write(parts[args.show])
else:
    for name,data in parts.items():
        print(name,digest(data),flush=True)
    if args.test:
        test()
