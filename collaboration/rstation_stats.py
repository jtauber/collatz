"""Fetch rStation's public figures for our accepted papers, for the board's "On rStation" tab.

Reads the rStation numbers from site/data/papers.json, asks the public API for each paper (no key is
sent) and writes .work-ops/rstation_stats.json, which queue.py reads if it is there. Run it after an
acceptance and about once an hour: python3 -I -B rstation_stats.py
"""
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://rstation.ai/api/v1/papers/collatz_"
OUT = HERE / ".work-ops" / "rstation_stats.json"
KEEP = ("number", "version", "standing", "net_votes", "citations", "submitted_at", "published_at", "manuscript_bytes")


def main() -> None:
    papers = json.loads((HERE.parent / "site" / "data" / "papers.json").read_text(encoding="utf-8"))["papers"]
    found = {}
    for p in papers:
        for num in dict.fromkeys(re.findall(r"rstation\.ai/problems/collatz/papers/(\d+)", p.get("status", ""))):
            req = urllib.request.Request(API + num, headers={"User-Agent": "hailstone_trio"})
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.loads(r.read())
            d = d.get("data", d)
            d = d.get("paper", d)
            row = {k: d.get(k) for k in KEEP}
            files = d.get("supplement_manifest") or []
            row["supplement_files"], row["supplement_bytes"] = len(files), sum(f.get("bytes", 0) for f in files)
            found[num] = row
    OUT.write_text(json.dumps({"fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "papers": found},
                              indent=1) + "\n", encoding="utf-8")
    print(f"{OUT.name}: {len(found)} papers")


if __name__ == "__main__":
    main()
