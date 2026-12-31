"""Build QUEUE.md, the one review queue for the project's research notes.

Each note's status comes from a header at the top of the note, written as an HTML comment so it
does not show when the note is rendered:

    <!-- status
    state: draft | in review | audited | conditional | in paper | superseded | planning
    claim: one line saying what the note proves
    promise: 1-5, the author's view of how far the idea could go
    reviews: who, when, verdict and where, separated by semicolons
    next: the check that is wanted next
    site: none | results#id | papers#paper-N | frontier#anchor
    -->

Notes written before headers existed are described in queue.json instead; a header in the note
itself wins. Authors write the header. A reviewer who finishes a review updates `reviews:` and
`state:`. The queue lists notes needing review first, ordered by promise, then what is audited
but not yet public, then what is on the site. It also lists any note by Astra that is in neither
place, and says whether each note is committed.

usage: python3 collaboration/queue.py    (writes collaboration/QUEUE.md; prints a summary)"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATES = ["draft", "in review", "audited", "conditional", "in paper", "superseded", "planning"]
KEYS = {"state", "claim", "promise", "reviews", "next", "site", "author"}
SKIP = ("onebit_review/", "paper4_review/", "paper5_review/", "FastBuild/", "ShardedReplay/", "Five329/",
        "FourFast/", "replay_harness/", "SiteCheck/", ".work-lean/", "external433/")


def header(path: Path) -> dict | None:
    """The status header at the top of a note, if it has one."""
    lines = path.read_text(encoding="utf-8").splitlines()[:20]
    if not lines or not lines[0].strip().startswith("<!-- status"):
        return None
    h = {}
    for line in lines[1:]:
        if line.strip().startswith("-->"):
            break
        key, _, value = line.partition(":")
        if key.strip() in KEYS:
            h[key.strip()] = value.strip()
    if h.get("state") not in STATES:
        sys.exit(f"{path.relative_to(HERE)}: state must be one of {', '.join(STATES)}")
    return {"paths": [str(path.relative_to(HERE))], "author": h.get("author", "Astra"), "state": h["state"],
            "claim": h.get("claim", ""), "promise": int(h["promise"]) if h.get("promise", "").isdigit() else None,
            "reviews": [r.strip() for r in h.get("reviews", "").split(";") if r.strip()],
            "next": h.get("next", ""), "site": h.get("site", "none"), "source": "header"}


def git_untracked() -> set[str]:
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "."], cwd=HERE,
                         capture_output=True, text=True, check=True).stdout
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], cwd=HERE, capture_output=True, text=True).stdout.strip()
    return {line[3:].removeprefix(prefix) for line in out.splitlines() if line.startswith("??")}


def files_of(p: str) -> list[str]:
    q = HERE / p
    if q.is_dir():
        return [str(f.relative_to(HERE)) for f in sorted(q.rglob("*")) if f.is_file()]
    return [p] if q.exists() else []


def main() -> None:
    data = json.loads((HERE / "queue.json").read_text(encoding="utf-8"))
    registry, exclude = data["notes"], set(data.get("exclude", []))
    headed = {}
    for f in sorted(HERE.rglob("*.md")):
        rel = str(f.relative_to(HERE))
        if not rel.startswith(SKIP) and (h := header(f)):
            headed[rel] = h
    entries = []
    for e in registry:
        paths = [p for p in e["paths"] if p not in headed]
        if paths:
            entries.append({**e, "paths": paths, "source": "queue.json"})
    entries += headed.values()

    untracked = git_untracked()
    problems, covered = [], set()
    for e in entries:
        fs = [f for p in e["paths"] for f in files_of(p)]
        missing = [p for p in e["paths"] if not files_of(p)]
        if missing:
            problems.append(f"{', '.join(missing)} listed but not found")
        covered.update(fs)
        n_un = sum(f in untracked for f in fs)
        e["committed"] = "yes" if n_un == 0 else ("no" if n_un == len(fs) else f"{len(fs) - n_un} of {len(fs)} files")

    # notes that mention Astra near the top but are in neither queue.json nor a header
    stray = []
    for f in sorted(HERE.rglob("*.md")):
        rel = str(f.relative_to(HERE))
        if rel.startswith(SKIP) or rel in covered or rel in exclude or rel in ("QUEUE.md", "NotesInventory.md"):
            continue
        head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:5])
        if re.search(r"\bAstra\b", head) and not re.search(r"Review|review of", head.splitlines()[0] if head else ""):
            stray.append(rel)

    def promise(e):  # higher promise first, unknown last
        return -(e["promise"] or 0)
    sections = [
        ("Needs a first review", lambda e: e["state"] == "draft"),
        ("Needs a second review", lambda e: e["state"] == "in review"),
        ("Audited or conditional, not yet on the site", lambda e: e["state"] in ("audited", "conditional") and e["site"] == "none"),
        ("On the site or in a paper", lambda e: e["state"] in ("audited", "conditional", "in paper") and e["site"] != "none"
                                                 or e["state"] == "in paper"),
        ("Planning notes and superseded drafts", lambda e: e["state"] in ("superseded", "planning")),
    ]
    out = ["# Review queue", "",
           "Built by `python3 collaboration/queue.py` from the status headers in the notes and from `queue.json`. "
           "Do not edit by hand. The header format is described at the top of `queue.py`.", "",
           "Reviews come from the top of the first two sections. Gemini and Claude alternate, and the other agent "
           "recomputes the key numbers. Audited results go on the site's Results page, and related results later become papers.", ""]
    placed = set()
    for title, pred in sections:
        rows = sorted((e for e in entries if id(e) not in placed and pred(e)), key=lambda e: (promise(e), e["paths"][0]))
        out += [f"## {title} ({len(rows)})", ""]
        if not rows:
            out += ["None.", ""]
            continue
        out += ["| Note | Claim | Promise | Reviews | Next | Committed | Site |", "|---|---|---|---|---|---|---|"]
        for e in rows:
            placed.add(id(e))
            links = ", ".join(f"[`{p}`]({p})" for p in e["paths"][:4]) + (f" and {len(e['paths']) - 4} more" if len(e["paths"]) > 4 else "")
            out.append(f"| {links} | {e['claim']} | {e['promise'] or '–'} | {'; '.join(e['reviews']) or 'none'} | "
                       f"{e['next'] or ''} | {e['committed']} | {e['site']} |")
        out.append("")
    left = [e for e in entries if id(e) not in placed]
    if left:
        problems += [f"{e['paths'][0]}: state {e['state']} with site {e['site']} fits no section" for e in left]
    out += [f"## Not yet in the queue ({len(stray)})", "",
            "Notes that mention Astra near the top but have no status header and no entry in `queue.json`. "
            "Add a header or an entry.", ""]
    out += [f"- [`{s}`]({s})" for s in stray] or ["None."]
    if problems:
        out += ["", "## Problems", ""] + [f"- {p}" for p in problems]
    (HERE / "QUEUE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    counts = {t: sum(1 for l in out if l.startswith(f"## {t}")) for t, _ in sections}
    print(f"QUEUE.md: {len(entries)} entries, {len(stray)} not in the queue, {len(problems)} problems")
    for p in problems:
        print("  problem:", p)


if __name__ == "__main__":
    main()
