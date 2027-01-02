"""Check that every file the site links on GitHub exists at the commit it is pinned to.

    python3 -I -B site/check_refs.py

Results cards (site/data/results.json) and papers (site/data/papers.json) link their
files as GitHub blobs at their "ref". Each ref must be pushed to origin/main and must
contain every linked path, or the link is a 404. Exits 1 and lists the problems if not.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def main() -> None:
    entries = []
    for r in json.loads((ROOT / "site/data/results.json").read_text())["results"]:
        entries.append((f"results#{r['id']}", r["ref"], r.get("files", [])))
    for p in json.loads((ROOT / "site/data/papers.json").read_text())["papers"]:
        if p.get("ref"):
            entries.append((f"papers#paper-{p['number']}", p["ref"],
                            [f for f in (p.get("file"), p.get("artifact")) if f]))
        if "next_version" in p:
            v = p["next_version"]
            entries.append((f"papers#paper-{p['number']} version {v['version']}", v["ref"], [v["file"], v["artifact"]]))
    problems = []
    for name, ref, files in entries:
        full = git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").stdout.strip()
        if not full:
            problems.append(f"{name}: ref {ref} is not a commit here")
            continue
        if git("merge-base", "--is-ancestor", full, "origin/main").returncode != 0:
            problems.append(f"{name}: ref {ref[:10]} is not on origin/main")
        for f in files:
            if git("cat-file", "-e", f"{full}:{f}").returncode != 0:
                problems.append(f"{name}: {f} is missing at {ref[:10]}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"[refs] {len(entries)} pinned entries, all linked files present at their commits")


if __name__ == "__main__":
    main()
