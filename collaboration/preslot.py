"""One check before a submission slot: may this item of the rStation queue be submitted now?

It gathers the checks that were run by hand before each slot, so that Claude's timers and the ops agent
run the same thing and nothing is left out:

  1. the item has a row in .work-ops/CLEARED.md (Claude adds a row only after the bundle check and
     Gemini's replay of the exact bundle);
  2. the bundle's three files still have the checksums pinned when it was cleared;
  3. it has not been submitted already (no receipt);
  4. the self-citation and reference gate passes (paper/submission/check_self_refs.py);
  5. every outside paper that cites the paper being revised has a decision (collaboration/citing.py);
  6. it is the next item in queue.json's "rstation_order", and no paper of ours is still under review.

usage, from the repository root:
  python3 -I -B collaboration/preslot.py KEY      KEY as in rstation_order, e.g. 13 or "2 v3"

It prints one line for each check and ends with PASS or FAIL (exit status 0 or 1). It changes nothing
and submits nothing.
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OPS = HERE / ".work-ops"


def cleared_row(key: str) -> list[str] | None:
    """The cells of the item's row in CLEARED.md: key, bundle, checksum file, receipt, note."""
    for line in (OPS / "CLEARED.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0] == key:
            return cells
    return None


def gate(script: str, *args: str) -> tuple[bool, str]:
    """Run one of the gates; it passes when its last line is PASS. Returns that and its warnings and failures."""
    run = subprocess.run([sys.executable, "-I", "-B", str(ROOT / script), *args], capture_output=True, text=True, cwd=ROOT)
    lines = [l for l in (run.stdout + run.stderr).splitlines() if l.strip()]
    notes = "; ".join(l for l in lines if l.startswith(("FAIL ", "warn ")))
    return bool(lines) and lines[-1] == "PASS", notes


def main(key: str) -> int:
    ok = True

    def say(passed: bool | None, what: str) -> None:
        nonlocal ok
        ok = ok and passed is not False
        print({True: "ok  ", False: "FAIL", None: "note"}[passed], what)

    row = cleared_row(key)
    if not row:
        say(False, f"no row for {key} in collaboration/.work-ops/CLEARED.md")
        print("FAIL")
        return 1
    bundle, pins, receipt = ROOT / row[1], ROOT / row[2], OPS / row[3]
    say(True, f"cleared row: {row[1]}")

    wrong = []
    for line in pins.read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        if hashlib.sha256((ROOT / name.strip()).read_bytes()).hexdigest() != digest:
            wrong.append(name.strip())
    say(not wrong, "pinned checksums match" if not wrong else f"changed since it was cleared: {', '.join(wrong)}")
    say(not receipt.exists(), "not submitted yet" if not receipt.exists() else f"a receipt already exists: {row[3]}")

    passed, notes = gate("paper/submission/check_self_refs.py", str(bundle / "manuscript.md"))
    say(passed, "self-citation and reference gate" + (f" ({notes})" if notes else ""))
    passed, notes = gate("collaboration/citing.py", "check", key, str(bundle / "manuscript.md"))
    say(passed, "outside papers citing ours all have a decision" if passed else f"citing ledger: {notes}")

    queue = json.loads((HERE / "queue.json").read_text(encoding="utf-8"))
    order = queue.get("rstation_order", [])
    say(bool(order) and order[0] == key, "next in the queue" if order[:1] == [key] else f"not next in the queue: the order is {', '.join(order)}")
    site = json.loads((ROOT / "site" / "data" / "papers.json").read_text(encoding="utf-8"))
    waiting = [str(p["number"]) for p in (site if isinstance(site, list) else site["papers"]) if p.get("badge") == "review"]
    say(not waiting, "no paper of ours is under review" if not waiting else f"Paper {', '.join(waiting)} is still under review on the site's record")
    say(None, f"slot on the board: {queue.get('rstation_slot', 'none recorded')}")
    meta = json.loads((bundle / "metadata.json").read_text(encoding="utf-8"))
    title = re.sub(r"\s+", " ", meta.get("title", ""))
    say(None, ("revision of " + meta["paper_id"] + ": " if meta.get("paper_id") else "new paper: ") + title)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
