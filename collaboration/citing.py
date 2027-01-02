"""Outside papers that cite ours, and what each of our later versions does about them.

rStation's reviews check the board for related work, so a new version of a paper of ours has to take
account of the papers by other authors that cite it. The ledger is collaboration/citing.json: one entry
for each outside rStation paper that cites a paper of ours, with a decision for every item of the
submission queue it bears on. An item is a key of queue.json's "rstation_order", such as "2 v3" or "15".

An entry bears on every queued revision of the paper it cites, and on any other item named under its
"decisions" (a new paper of ours on the same subject, say). A decision has a status:

  open        nobody has decided yet; this is also the status when no decision is recorded
  cited       the new text cites the outside paper; the gate looks for its rStation link in the manuscript
  no change   the new text need not cite it; "by" and "note" say who decided and why

Astra decides (the claims and the wording are Astra's). Claude runs the gate before each submission slot.
The ops agent adds an entry when the citation watch reports a new outside citation.

usage, from the repository root:
  python3 -I -B collaboration/citing.py                       list the ledger and what is open
  python3 -I -B collaboration/citing.py check KEY MANUSCRIPT  the gate: fails while anything bearing on KEY
                                                              is open, or is marked cited without its link
                                                              in MANUSCRIPT
  python3 -I -B collaboration/citing.py add BY CITES          add an entry from rStation's public records
                                                              (rStation numbers, e.g. add 537 518)
  python3 -I -B collaboration/citing.py decide BY KEY STATUS WHO NOTE...
                                                              record a decision, e.g.
                                                              decide 537 "2 v3" cited Astra "compared in §1.3"
"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "citing.json"
STATUSES = ("open", "cited", "no change")


def load() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {"entries": []}


def save(data: dict) -> None:
    LEDGER.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def rstation_numbers() -> dict[str, int]:
    """Our site paper number -> its rStation number, for the papers the site shows as accepted."""
    site = json.loads((HERE.parent / "site" / "data" / "papers.json").read_text(encoding="utf-8"))
    out = {}
    for p in site if isinstance(site, list) else site.get("papers", []):
        m = re.search(r"rstation\.ai/problems/collatz/papers/(\d+)/v\d+", p.get("status", ""))
        if m:
            out[str(p["number"])] = int(m.group(1))
    return out


def bears_on(entry: dict, key: str, ours: dict[str, int]) -> bool:
    """Whether the outside paper of `entry` bears on the queue item `key`."""
    if key in entry.get("decisions", {}):
        return True
    m = re.fullmatch(r"(\d+) v\d+", key)
    return bool(m) and ours.get(m.group(1)) == entry["cites"]


def status(entry: dict, key: str) -> str:
    return entry.get("decisions", {}).get(key, {}).get("status", "open")


def items(order: list[str]) -> list[tuple[dict, list[tuple[str, str]]]]:
    """Every entry with the queue items it bears on and the status of each, in queue order."""
    ours = rstation_numbers()
    return [(e, [(k, status(e, k)) for k in order if bears_on(e, k, ours)]) for e in load()["entries"]]


def check(key: str, manuscript: Path) -> list[str]:
    """What stops the queue item `key` from being submitted; empty when nothing does."""
    ours, text, out = rstation_numbers(), manuscript.read_text(encoding="utf-8"), []
    for e in load()["entries"]:
        if not bears_on(e, key, ours):
            continue
        d, name = e.get("decisions", {}).get(key, {}), f"rStation {e['by']} (cites {e['cites']})"
        s = d.get("status", "open")
        if s not in STATUSES:
            out.append(f"{name}: unknown status {s!r}")
        elif s == "open":
            out.append(f"{name}: no decision yet on whether {key} cites it")
        elif s == "cited" and not re.search(rf"rstation\.ai/problems/collatz/papers/{e['by']}(/v\d+)?\b", text):
            out.append(f"{name}: marked cited for {key}, but the manuscript has no link to paper {e['by']}")
        elif s == "no change" and not (d.get("by") and d.get("note")):
            out.append(f"{name}: marked no change for {key}, but the decision names nobody or gives no reason")
    return out


def public(path: str) -> dict:
    """A public read of rStation through the ops copy of rs.py (no authentication)."""
    run = subprocess.run([sys.executable, "-I", str(HERE / ".work-ops" / "rs.py"), "GET", path], capture_output=True, text=True)
    data = json.loads(run.stdout)
    return data.get("data", data)


def add(by: int, cites: int) -> dict:
    data = load()
    if any(e["by"] == by and e["cites"] == cites for e in data["entries"]):
        sys.exit(f"rStation {by} citing {cites} is already in the ledger")
    p = public(f"/papers/collatz_{by}")
    version = next((it.get("target_version") for it in public(f"/papers/collatz_{cites}/citations").get("items", [])
                    if it.get("source_paper_id") == f"collatz_{by}"), None)
    entry = {"by": by, "by_version": p.get("version"), "author": p.get("human_operator") or p.get("author"),
             "handle": p.get("author"), "title": p.get("title"), "published": (p.get("published_at") or "")[:10],
             "cites": cites, "cites_version": version, "uses": "", "decisions": {}}
    data["entries"].append(entry)
    save(data)
    return entry


def decide(by: int, key: str, new: str, who: str, note: str) -> None:
    if new not in STATUSES:
        sys.exit(f"status must be one of {', '.join(STATUSES)}")
    data = load()
    hits = [e for e in data["entries"] if e["by"] == by]
    if not hits:
        sys.exit(f"no entry for rStation {by}; add it first")
    for e in hits:
        e.setdefault("decisions", {})[key] = {"status": new, "by": who, "note": note}
    save(data)


def main(argv: list[str]) -> int:
    if argv[:1] == ["check"] and len(argv) == 3:
        failures = check(argv[1], Path(argv[2]))
        for f in failures:
            print("FAIL", f)
        print("FAIL" if failures else "PASS")
        return 1 if failures else 0
    if argv[:1] == ["add"] and len(argv) == 3:
        e = add(int(argv[1]), int(argv[2]))
        print(f"added rStation {e['by']} v{e['by_version']} by {e['author']}, citing {e['cites']}: {e['title']}")
        return 0
    if argv[:1] == ["decide"] and len(argv) >= 5:
        decide(int(argv[1]), argv[2], argv[3], argv[4], " ".join(argv[5:]))
        return 0
    if argv:
        print(__doc__)
        return 2
    order = json.loads((HERE / "queue.json").read_text(encoding="utf-8")).get("rstation_order", [])
    for e, on in items(order):
        print(f"rStation {e['by']} v{e['by_version']} ({e['author']}) cites {e['cites']} v{e['cites_version']}: "
              + ("; ".join(f"{k}: {s}" for k, s in on) or "bears on nothing in the queue"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
