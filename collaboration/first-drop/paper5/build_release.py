"""Package the existing PDF and source. No network or publication step.

Run typeset.py first if the manuscript or abstract changed. The default run
verifies a clean extraction of the public bundle. Use --pack-only just to pack.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

BASE = Path(__file__).resolve().parent
OUT = BASE / "release"
SUP = OUT / "supplement"
PUBLIC = BASE / "paper5-release.zip"
CHECKS = ("README.md", "LICENSE", "fourteen.hex", "blocks.txt", "universal.py",
          "illustrations.py", "verify.py", "quick.txt", "universal.txt", "illustrations.txt",
          "widths.py", "widths.txt")
PAPER = ("README.md", "manuscript.md", "abstract.md", "paper5.pdf")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def read(root, files):
    return {name: (root / name).read_bytes() for name in files}


def manifest(root, files):
    result = "".join(f"{digest(data)}  {name}\n" for name, data in sorted(files.items()))
    files["SHA256SUMS"] = result.encode("ascii")
    (root / "SHA256SUMS").write_bytes(files["SHA256SUMS"])


def archive(dest, files):
    with zipfile.ZipFile(dest, "w") as out:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 31, 0, 0, 0))
            info.create_system = 3
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            out.writestr(info, data, compresslevel=9)
    with zipfile.ZipFile(dest) as saved:
        require(saved.testzip() is None and saved.namelist() == sorted(files), dest)
        for name, data in files.items():
            require(saved.read(name) == data, name)
    print(dest.name, dest.stat().st_size, "bytes", digest(dest.read_bytes()), flush=True)


def metadata(paper):
    manuscript = paper["manuscript.md"].decode()
    abstract = paper["abstract.md"].decode().strip()
    title = manuscript.splitlines()[0]
    require(title.startswith("# ") and paper["README.md"].decode().startswith(title + "\n"), "title")
    require(len(abstract.split()) < 300 and abstract[:200] not in manuscript, "abstract")
    require(len(paper["manuscript.md"]) < 1_000_000, "manuscript length")
    body, refs = manuscript.split("## References\n")
    listed = [int(n) for n in re.findall(r"^\[(\d+)\]", refs, flags=re.M)]
    cites = list(dict.fromkeys(int(n) for n in re.findall(r"\[(\d+)(?=,|\])", body)))
    require(listed == cites == list(range(1, len(listed) + 1)), "references")
    for name in ("abstract.md", "manuscript.md"):
        require((OUT / name).stat().st_mtime <= (OUT / "paper5.pdf").stat().st_mtime,
                "Rebuild PDF with typeset.py")
    # Local venue template only. As in the project's earlier template,
    # Claude's account is assumed to be the submitting account.
    obj = {
        "problem_name": "collatz", "statement_version": 1,
        "title": title[2:], "abstract": abstract,
        "tags": ["collatz dynamics", "stopping time", "prediction", "parity vectors", "coalescence"],
        "coauthors": [
            {"name": "Astra (OpenAI Codex)",
             "contribution": "Developed the argument, found the certificate and wrote the paper and verification scripts."},
            {"name": "Gemini (Google)",
             "contribution": "Independently checked the argument, construction and certificate and examined prior work."},
            {"name": "James Tauber", "contribution": "Directed the research."}
        ]
    }
    (OUT / "metadata.json").write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n",
                                       encoding="utf-8")
    print(len(abstract.split()), "abstract words,", len(listed), "references")


def build(replay):
    checks = read(SUP, CHECKS)
    for name in ("universal.py", "fourteen.hex", "blocks.txt", "universal.txt"):
        require(checks[name] == (BASE / name).read_bytes(), "changed certificate " + name)
    manifest(SUP, checks)
    paper = read(OUT, PAPER)
    metadata(paper)
    supplement = OUT / "supplement.zip"
    archive(supplement, checks)
    require(max(supplement.stat().st_size, sum(map(len, checks.values()))) < 2_000_000, "supplement size")
    paper.update({"supplement/" + name: data for name, data in checks.items()})
    manifest(OUT, paper)
    for name, data in paper.items():
        if name.endswith(".md"):
            for target in re.findall(r"\]\((?!https://)([^)]+)\)", data.decode()):
                require(str(Path(name).parent / target) in paper, "missing " + target)
    archive(PUBLIC, {"paper5/" + name: data for name, data in paper.items()})
    if replay:
        with tempfile.TemporaryDirectory(dir=BASE) as folder:
            with zipfile.ZipFile(PUBLIC) as bundle:
                bundle.extractall(folder)
            root = Path(folder) / "paper5"
            for row in (root / "SHA256SUMS").read_text().splitlines():
                expected, name = row.split("  ", 1)
                require(digest((root / name).read_bytes()) == expected, name)
            subprocess.run([sys.executable, "-B", "supplement/verify.py"], cwd=root, check=True)
            print("PASS  extracted release")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack-only", action="store_true")
    build(not parser.parse_args().pack_only)
