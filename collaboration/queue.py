"""Build QUEUE.md, the one review queue for the project's research notes.

Each note's status comes from a header at the top of the note, written as an HTML comment so it
does not show when the note is rendered:

    <!-- status
    state: in progress | draft | in review | audited | conditional | in paper | superseded | planning
    claim: one line saying what the note proves
    promise: 1-5 on the fixed scale below; 5 is a headline and is rationed
    reviews: who, when, verdict and where, separated by semicolons
    next: the check that is wanted next
    site: none | results#id | papers#paper-N | frontier#anchor
    kind: paper                (optional: a manuscript, not a note)
    collects: note paths       (optional, for a paper: the notes it gathers, separated by commas)
    number: N                  (optional, for a paper: its site paper number, once it has one)
    work: names                (optional: folders or words that MACHINE.md jobs on this note mention)
    problems: Q1, Q2           (optional: the open problems in problems/ that this note bears on)
    -->

Open problems (James, 1 January 2027, Decision D20270101-05) are the research agenda: what we still want
to prove. Each is a file problems/Q<n>.md with a `<!-- problem` header (id, title, state, importance,
tractability, last_investigated, why, obstacle, next); problems/README.md has the rules. The board and
QUEUE.md show them near the top, in the order the agenda picks them, with the notes that link to each
and how long since each was last investigated. A problem is no card: it has no stage, promise, reviewer
or place in any limit. The slot shown as due comes from the last **Research k/4.** marker in an hourly
Astra row of LOG*.md; building the board never advances it. For frozen notes or notes another
agent is editing, queue.json's problem_links maps note paths to additional lists of problem IDs.

Soft limits (James, 1 January 2027) keep the queue moving. At most WIP_AGENT cards should wait on one
agent, and each column in WIP_STAGE has its own limit. Going over blocks nothing: the board shows the
count in amber, and it is the cue to clear before adding. While a reviewer is over the limit, authors
hold new notes for that reviewer and work on review points, papers or research that needs no review
yet. Urgent work (a submission slot, an audit James has asked for) still jumps the queue.

Promise rates what is proved today, on a fixed scale (James, 1 January 2027: nearly every new card
was at 5, which hid what mattered). 5 is a headline: a result we would lead with, a proved statement
about Collatz or 3x+d orbits that an outside reader would cite, and the lead theorem of a paper. At
most HEADLINES cards that are not yet accepted on rStation may hold it. 4 is a paper's main theorem:
sharp and new, inside a line of questions we set up ourselves. 3 is a solid result: a section of a
paper (an extension, a sharper constant, a second method), or an open direction with a first theorem.
2 is a supporting step: a lemma, a certificate, a cross-check, or a revision of presentation only.
1 is a record: a negative result, a check or housekeeping. An open question takes the rating of what
it would add if it worked, at most 4. A revision is rated by what it adds. A note that a paper
collects is a section of it, so it is rated no higher than the paper. Anyone who disagrees with a
rating proposes another in queue.json's "promise_proposals" (path: {"to", "was", "why", "by"}); the
board shows the proposal with a "?" until the author changes the header's promise: line, which
settles it either way.

Notes written before headers existed are described in queue.json instead; a header in the note
itself wins. Authors write the header. `in progress` is work the author has started but not yet
offered for review; `draft` asks for a first review. A reviewer who finishes a review updates
`reviews:` and `state:`. The queue lists notes in progress, then notes needing review, ordered by
promise, then what is audited but not yet public, then what is public. Public notes are split by
how far they have gone, from the site's own data (site/data/papers.json): on the site (a Results
card or the Frontier page), in a paper posted as a preprint and awaiting rStation, or in a paper
published on rStation. A manuscript with `kind: paper` moves through the same columns as a note
while it is written and reviewed (In progress, First review, Second review, by its `state:` line).
Once both reviews pass it moves to its own column, "Bundle and replay", for the submission bundle
and Gemini's byte replay, until it is posted as a preprint. The notes it `collects:` say so on
their cards. A paper with a site number, from its
`number:` line or from a papers#paper-N on its site line, shows that number in a large circle.
On the board each card folds: click its number and claim to see only those, or use Collapse all;
the browser remembers which cards are folded. A strip at the top, "At work now", lists for each agent its running jobs (from MACHINE.md, and
cards being worked on), the rStation submissions it has scheduled, and tasks that are not notes,
kept under "tasks" in queue.json as {"agent", "task", "state": queued | waiting | scheduled, "when"}.
Under those it lists what each agent finished in the last RECENT_HOURS, from its own LOG.md rows (the
bold headline of each, timed by the commit that added the row), so quick work such as a review
that never shows as running still appears. A revision of an accepted paper (Paper 2 v3, Paper 9 v2) has
its own card: an entry with the paper's number and a version (queue.json "version", or a header's
version: line), shown with a "v2" chip. Accepted papers leave the board for the "On rStation" tab, which also
shows rStation's own figures for each (rstation_stats.py fetches them). The rStation queue is queue.json's "rstation_order", a list such as
["8", "10", "2 v3"], with "rstation_slot" the time of the next open slot; each listed card shows its place. Under the strip, "Decisions" lists James's standing decisions
from the LOG (rows starting **Decision D…**, see AGENTS.md) with who has acknowledged each (**Seen D…**). Queued tasks older than STALE_HOURS (by their "added" time)
are marked stale. Claude's column also lists other agents' changes left uncommitted for ARRIVAL_MINUTES,
except the paths queue.json lists under "keep_uncommitted". An agent listed under "away" in queue.json (out of quota, say) is flagged Away with the reason. An agent says what it is doing in now/<agent>.md (one line when it starts, `idle` when it stops); while that line is under four hours old the board shows it in place of its own guess, and a next: line that says running is believed only while the note’s files are under four hours old. An agent with nothing running is flagged Idle, with when it
last logged and the first thing it could pick up: the top of its list under "Waiting on each agent",
else its first queued task, else its first "When free" item; with none of those it is flagged as
needing a task. An agent seen in the last IDLE_GRACE minutes (a LOG row, or an edit to its notes, checks
file or folders) shows "Between tasks" instead. queue.py prints the same list, so whoever runs it can
hand out work.
The board has tabs (James, 1 January 2027: the single page had become too crowded). "Board" is the kanban, under
a brief of at most two lines per agent and one line for the decisions. "Activity" has the full lists behind that
brief (running, scheduled, queued, recently logged); "Open problems" the research agenda; "Decisions" every
standing decision in full. Each tab's label carries a count and an amber dot when something there wants a look
(an idle agent, the protected research slot, an unacknowledged decision), so nothing is lost by moving it off the
main view. The cards at promise 5 that are not yet on rStation are named in the Promise note under the filters.
Three more tabs hold the notes that are off the board because nobody is waiting on them (James, 1 January 2027:
the folded lists under the board became tabs): "On hold" (in progress but set aside or folded into another note),
"Reviewed once" (a second check is optional) and "Parked" (planning notes and superseded drafts).
The chosen tab survives the automatic reloads; queue.html#activity, #problems, #decisions, #onhold, #once or #parked
opens that tab.
A further tab is one more entry in the `tabs` list passed to board().
A note's `work:` folders link it to a MACHINE.md job that names them, so it pulses with that agent.
The number of the next paper due at rStation pulses on its own. A card that is being worked on pulses: its `next:`
line says the step is running ("Claude: first review (running)"), or one of its files has edits
from the last ACTIVE_MINUTES that are not yet committed; such a guess marks at most one card per
agent, the one edited most recently. Like everything on the board, this is as
of the moment queue.py last ran. It also lists any note by Astra that is in neither place, and says whether
each note is committed.

A note that a card on the site's Results page cites (site/data/results.json) counts as on the site
even if its own header still says `site: none`, so the queue follows the site without waiting for
the author to edit the header.

At the top, QUEUE.md files every note's next step under the agent it waits on: the first agent its
`next:` line names (not a possessive such as "Gemini's draft", nor "James approved"), or, for a
review that names nobody, the reviewer the alternation calls for. A `next:` line that starts with
"optional" waits on nobody: it lists improvements that block nothing, filed under the agent it
names as "When free". So any agent can be pointed at its own list in one line.

It also writes queue.html, the same queue as a board with one column per stage, which can be
filtered by author, by who the next step waits on, by promise and by text. Open it in any browser;
it loads nothing from the network.

usage: python3 collaboration/queue.py    (writes collaboration/QUEUE.md and queue.html; prints a summary)"""
import hashlib, html, importlib.util, json, math, posixpath, re, subprocess, sys, time
from datetime import timedelta
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def citing_rows(order: list[str]) -> list[tuple[dict, list[tuple[str, str]]]]:
    """The ledger of outside papers that cite ours (citing.py): each entry with the queue items it bears on
    and the status of each. Empty if the ledger cannot be read."""
    try:
        spec = importlib.util.spec_from_file_location("citing", HERE / "citing.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.items(order)
    except Exception:
        return []


def slot_ready(key: str, citing: list) -> tuple[bool, str]:
    """Whether a queue item is cleared for its slot, and if not, why: it needs a row in .work-ops/CLEARED.md
    whose pinned checksums still match, and no outside paper that cites it left undecided (citing.py).
    preslot.py is the full check, run before each submission."""
    why, row = [], None
    try:
        for line in (HERE / ".work-ops" / "CLEARED.md").read_text(encoding="utf-8").splitlines():
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0] == key:
                row = cells
    except OSError:
        pass
    if not row:
        why.append("no bundle check yet")
    else:
        try:
            for line in (HERE.parent / row[2]).read_text(encoding="utf-8").splitlines():
                digest, name = line.split(maxsplit=1)
                if hashlib.sha256((HERE.parent / name.strip()).read_bytes()).hexdigest() != digest:
                    why.append("bundle changed since it was cleared")
                    break
        except OSError:
            why.append("pinned checksums missing")
    undecided = [str(e["by"]) for e, on in citing for k, s in on if k == key and s == "open"]
    if undecided:
        why.append(("outside papers " if len(undecided) > 1 else "outside paper ") + ", ".join(undecided) + " undecided")
    return not why, "; ".join(why)
STATES = ["in progress", "draft", "in review", "audited", "conditional", "in paper", "superseded", "planning"]
# The promise scale (see the top of this file). RUBRIC is shown on the board and in QUEUE.md.
RUBRIC = [(5, "a headline: a result we would lead with"), (4, "a paper's main theorem"),
          (3, "a solid result: a section of a paper"), (2, "a supporting step"), (1, "a record")]
REVISION_TITLE = 70  # characters in the title of a revision's card (queue.json "claim"); the rest goes in "detail"
HEADLINES = 5  # at most this many cards at promise 5 that are not yet accepted on rStation
WIP_AGENT = 6  # soft limit: cards waiting on one agent
# soft limits: cards in one column (D20270101-15, James: tighter team limits; they replace 6 / 6 / 8)
WIP_STAGE = {"progress": 3, "held": 3, "first": 4, "second": 3, "audited": 5}
OPTIONAL_SECOND = re.compile(r"\boptional\b[^.]*\b(second|check|Gemini|Claude)\b", re.I)
# A note still "in progress" is one of three things, told apart by how its next: line begins or what it asks for.
SHELVED = re.compile(r"\A\s*(superseded by|on hold\b)", re.I)  # folded into another note, or set aside: nobody acts on it
HELD = re.compile(r"\bhold\b[^.]*\b(review|opening|checks?|Claude|Gemini)\b|\brequest(s|ed)? (a |an |independent |blind )?review"
                  r"|\bstanding request\b|\bfirst-review (slot|opening)\b|\bexploratory queue\b", re.I)  # written; waits for a reviewer


def progress_kind(e: dict) -> str:
    """'shelved', 'held' or 'progress' for a note whose state is in progress."""
    nxt = e["next"]
    if SHELVED.search(nxt):
        return "shelved"
    lead = re.match(r"\s*(Claude|Gemini)\b[^:.]{0,24}:", nxt)  # addressed first to a reviewer who is not the author
    if HELD.search(nxt) or (lead and lead.group(1) != e.get("author", "Astra")):
        return "held"
    return "progress"


def wip_count(key: str, rows: list) -> int:
    """How many of a column's cards count toward its soft limit. An exploratory note that has had one review
    needs a second only if it feeds a paper or the site (D20270101-07), so it does not count while its next:
    line says the second check is optional. Paper drafts always count."""
    if key != "second":
        return len(rows)
    return sum(1 for e in rows if e.get("kind", "note") == "paper" or not OPTIONAL_SECOND.search(e["next"]))


def over_limits(waits: dict, stages: dict) -> list[str]:
    """What is over a soft limit now, as short phrases."""
    out = [f"{a} has {len(rows)} cards waiting (limit {WIP_AGENT})" for a, rows in waits.items()
           if a in ("Astra", "Gemini", "Claude") and len(rows) > WIP_AGENT]
    out += [f"{SHORT[k]} holds {wip_count(k, stages[k][1])} cards (limit {n})" for k, n in WIP_STAGE.items()
            if k in stages and wip_count(k, stages[k][1]) > n]
    return out
KEYS = {"state", "claim", "promise", "reviews", "next", "site", "author", "kind", "collects", "number", "work", "version", "problems", "slot"}
SKIP = ("onebit_review/", "paper4_review/", "paper5_review/", "FastBuild/", "ShardedReplay/", "Five329/",
        "FourFast/", "replay_harness/", "SiteCheck/", ".work-lean/", ".work-ops/", "external433/", "reviews/", "problems/", "now/")
AGENTS = ("Astra", "Gemini", "Claude", "James")
NAMED = re.compile(r"\b(Astra|Gemini|Claude|James)\b(?!['’]s\b| approved)")
SITE_DATA = HERE.parent / "site" / "data"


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
            "next": h.get("next", ""), "site": h.get("site", "none"), "kind": h.get("kind", "note"),
            "collects": [c.strip() for c in h.get("collects", "").split(",") if c.strip()],
            "number": h.get("number", "") if h.get("number", "").isdigit() else "",
            "version": h.get("version", "") if h.get("version", "").isdigit() else "",
            "work": [w.strip() for w in h.get("work", "").split(",") if w.strip()],
            "problems": [q.strip() for q in h.get("problems", "").split(",") if q.strip()], "slot": h.get("slot", "").strip(),
            "source": "header"}


def site_cards() -> dict[str, list[str]]:
    """Each note a Results card cites, from the site's own data: note path -> [results#card, ...]."""
    found: dict[str, list[str]] = {}
    path = SITE_DATA / "results.json"
    if path.exists():
        for r in json.loads(path.read_text(encoding="utf-8"))["results"]:
            for f in r["files"]:
                if f.startswith("collaboration/"):
                    found.setdefault(f.removeprefix("collaboration/").rstrip("/"), []).append(f"results#{r['id']}")
    return found


REVIEW_SINCE: dict[str, str] = {}  # "paper-6" -> "23:31 UTC": when a paper under review at rStation went in


def paper_status() -> dict[str, tuple[str, str | None]]:
    """Each site paper's badge and rStation number, from the site's own data: "paper-6" -> ("preprint", None)."""
    found: dict[str, tuple[str, str | None]] = {}
    path = SITE_DATA / "papers.json"
    if path.exists():
        for p in json.loads(path.read_text(encoding="utf-8"))["papers"]:
            num = re.findall(r"rstation\.ai/problems/collatz/papers/(\d+)", p.get("status", ""))
            found[f"paper-{p['number']}"] = (p.get("badge", ""), num[0] if num else None)
            if p.get("badge") == "review" and (at := re.search(r"\bat (\d\d:\d\d) UTC", p.get("status", ""))):
                REVIEW_SINCE[f"paper-{p['number']}"] = at.group(1) + " UTC"
    return found


def where(e: dict, papers: dict) -> str:
    """How far a public note has gone: "rstation", "preprint" or "site"."""
    refs = [one.partition("#")[2] for one in e["site"].split(", ") if one.startswith("papers#")]
    e["papers"] = [(r, *papers.get(r, ("", None))) for r in refs]
    if any(badge == "accepted" for _, badge, _ in e["papers"]):
        return "rstation"
    return "preprint" if refs else "site"


def waiting_on(e: dict) -> str:
    """The agent the note's next step waits on, or "" if none is waiting (see the module docstring)."""
    nxt = e["next"]
    if not nxt or e["state"] in ("superseded", "planning", "in progress") or nxt.lower().startswith(("optional", "on hold")):
        return ""
    if m := NAMED.search(nxt):
        return m.group(1)
    if re.search(r"\breview\b", nxt, re.I):
        done = " ".join(e["reviews"])
        free = [a for a in ("Claude", "Gemini") if a not in done and a != e.get("author")]
        return free[0] if len(free) == 1 else "either reviewer"
    return ""


ACTIVE_MINUTES = 30  # uncommitted edits this recent mean someone is working on the note now
RUNNING_HOURS = 4  # a next: line that says (running) counts only while some file of the note is this fresh
STATED_HOURS = 4  # what an agent wrote in now/<agent>.md counts as current for this long


def git_changes() -> tuple[set[str], set[str]]:
    """Files here that git does not track, and tracked files with uncommitted edits."""
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "."], cwd=HERE,
                         capture_output=True, text=True, check=True).stdout
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], cwd=HERE, capture_output=True, text=True).stdout.strip()
    rows = [(line[:2], line[3:].split(" -> ")[-1].removeprefix(prefix)) for line in out.splitlines()]
    edited = {f for xy, f in rows if xy != "??" and not header_only(f, prefix)}
    return {f for xy, f in rows if xy == "??"}, edited


def body(text: str) -> str:
    """A note without its status header."""
    return re.sub(r"\A<!-- status.*?-->\n*", "", text, count=1, flags=re.S)


def header_only(f: str, prefix: str) -> bool:
    """True when a tracked note's uncommitted edits touch only its status header: bookkeeping
    (a next: or reviews: line), not work on the note itself."""
    if not f.endswith(".md") or not (HERE / f).exists():
        return False
    old = subprocess.run(["git", "show", f"HEAD:{prefix}{f}"], cwd=HERE, capture_output=True, text=True)
    return old.returncode == 0 and body(old.stdout) == body((HERE / f).read_text(encoding="utf-8"))


def plain(text: str) -> str:
    """Markdown table text as plain text: links to their words, no bold or code marks."""
    return re.sub(r"[*`]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)).strip()


def machine_rows() -> list[dict]:
    """The jobs under Running in MACHINE.md, where each agent records its heavy jobs: agent, job,
    cores and expected end. A row with no cores is a status line, not a job, and is skipped."""
    path = HERE / "MACHINE.md"
    if not path.exists():
        return []
    rows, part = [], path.read_text(encoding="utf-8").partition("## Running")[2]
    for line in part.splitlines():
        if line.startswith("## "):
            break
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if not line.startswith("|") or len(cells) < 6 or cells[0] not in AGENTS or plain(cells[2]) in ("0", "", "–", "-"):
            continue
        bold = re.match(r"\s*\*\*(.+?)\*\*", cells[1])
        rows.append({"agent": cells[0], "job": plain(cells[1]), "title": plain(bold.group(1) if bold else cells[1]),
                     "cores": plain(cells[2]), "end": plain(cells[5])})
    return rows


RECENT_HOURS = 12  # how far back the strip's "done" lines reach
RECENT_PER_AGENT = 5


def recent_log(now: float) -> dict[str, list[tuple[str, str, str, int]]]:
    """Each agent's LOG.md rows from the last RECENT_HOURS, newest first: (headline, full row, HH:MM, epoch).
    A row's time is when the commit that added it was made (git blame); a row not yet committed is
    taken to be new. The agent is the one the row's second cell starts with ("Gemini → Claude")."""
    path = HERE / "LOG.md"
    if not path.exists():
        return {}
    blame = subprocess.run(["git", "blame", "--line-porcelain", "LOG.md"], cwd=HERE, capture_output=True, text=True)
    times, when = [], None
    for line in blame.stdout.splitlines():
        if line.startswith("author-time "):
            when = int(line.split()[1])
        elif line.startswith("author-mail <not.committed.yet>"):
            when = int(now)
        elif line.startswith("\t"):
            times.append(when)
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(times) != len(lines):  # blame failed (no git, say): no times, so no done lines
        return {}
    out: dict[str, list[tuple[str, str, str]]] = {}
    for line, at in zip(lines, times):
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if not line.startswith("| 20") or len(cells) < 3 or at is None or now - at > RECENT_HOURS * 3600:
            continue
        who = re.match(r"(Astra|Gemini|Claude|James)\b", cells[1])
        if not who:
            continue
        text = " | ".join(cells[2:])
        bold = re.search(r"\*\*(.+?)\*\*", text)
        head = plain(bold.group(1) if bold else text)
        if len(head) < 30:  # a bare label such as "Split paper:" says too little; take the sentence on
            head = short(plain(text), 140)
        out.setdefault(who.group(1), []).append((head, plain(text), datetime.fromtimestamp(at, timezone.utc).strftime("%H:%M"), at))
    return {a: rows[::-1][:RECENT_PER_AGENT] for a, rows in out.items()}


def short(text: str, n: int = 110) -> str:
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"


DOING = [(r"\brecheck|\bre-?examin", "checking"), (r"\breview", "reviewing"), (r"\baudit", "auditing"), (r"\breplay", "replaying"), (r"\bsubmit", "submitting"),
         (r"\blean proofs?\b|\bbuild", "building"), (r"\bwrit|\bdraft|\bcombin|\brevis", "writing"), (r"\bcheck", "checking")]


def doing(text: str, default: str) -> str:
    """What kind of work a next: line or a job describes, as one verb: reviewing, auditing, writing..."""
    return next((verb for pat, verb in DOING if re.search(pat, text, re.I)), default)


STEP = re.compile(r"\b(Astra|Gemini|Claude|James)\b[^.:;]{0,24}:")


def own_step(text: str, who: str) -> str:
    """The part of a next: line addressed to one agent, from "Who:" up to the next agent's "Name:"; the whole
    line if it does not address that agent. "Astra: draft in v2/. Gemini: first review" is not Astra reviewing."""
    marks = list(STEP.finditer(text))
    mine = [text[m.start():(marks[i + 1].start() if i + 1 < len(marks) else len(text))] for i, m in enumerate(marks) if m.group(1) == who]
    return " ".join(mine) if mine else text


def own_verb(e: dict, who: str, text: str, default: str) -> str:
    """One verb for what `who` is doing on a card. Nobody reviews or audits their own note: an author at work on
    a note that is past its draft is revising it."""
    verb = doing(own_step(text, who), default)
    return "revising" if who == e.get("author", "Astra") and verb in ("reviewing", "auditing") else verb


def activity(e: dict, files: list[str], changed: set[str], now: float, machine: list[dict] = (),
             new: frozenset[str] | set[str] = frozenset()) -> tuple[str, str, bool]:
    """Why the note counts as being worked on right now ("" if it does not), who is at work, and
    whether that agent is only inferred. Also sets e["active_doing"], one verb for the kind of work.
    In order: a MACHINE.md job on one of the note's work: folders; a next: line that says running
    (the agent it names); recent uncommitted edits. Git cannot say who made those edits, so the
    agent is a guess: the one the next: line names (a reviewer, say), or else the note's author,
    who is then taken to be writing. `new` holds the files git does not track yet: a new file that
    is not a review is the author's, whoever the next: line names."""
    author = e.get("author", "Astra")
    named = NAMED.search(e["next"])
    if e["state"] in ("superseded", "planning"):
        return "", "", False
    for row in machine:  # a running job in MACHINE.md whose title (its bold part) names one of the note's work folders
        if any(w.lower() in row["title"].lower() for w in e.get("work", [])):
            e["active_job"], e["active_job_agent"] = row["job"], row["agent"]
            e["active_doing"] = doing(row["title"], "running")
            return short(row["job"], 90), row["agent"], False
    if re.search(r"\brunning\b", e["next"], re.I):
        step = re.split(r"\(running\)", e["next"], maxsplit=1, flags=re.I)[0]  # the running step itself
        who = named.group(1) if named else author
        seen = [(HERE / f).stat().st_mtime for f in files if (HERE / f).exists()]
        hours = (now - max(seen)) / 3600 if seen else 0
        if hours < RUNNING_HOURS:
            e["active_doing"] = own_verb(e, who, step, "working")
            return "next step running", who, not named
        e["stale_running"], e["stale_who"] = round(hours), who  # a claim nobody cleared is not work in progress
    recent = [(HERE / f).stat().st_mtime for f in files if f in changed]
    if recent and (age := (now - max(recent)) / 60) < ACTIVE_MINUTES:
        # Who made the edits: a reviewer's own review files name the reviewer; before any review has
        # started (in progress, draft) the note's files are the author's; otherwise the agent the
        # next: line names, if any. ("Astra or Claude: first review" on a draft is not Astra editing.)
        touched = [f for f in files if f in changed]
        reviewer = next((a for a in AGENTS for f in touched if f"reviews/{a.lower()}/" in f), "")
        fresh = [f for f in touched if f in new and not re.search(r"(^|/)reviews/|Review", f)]
        if reviewer:
            who, writing = reviewer, False
        elif e["state"] in ("in progress", "draft") or fresh:
            who, writing = author, True
        else:
            who, writing = (named.group(1) if named else author), False
        e["active_doing"] = "writing" if writing else own_verb(e, who, e["next"], "working")
        e["active_mtime"] = max(recent)
        return f"edited {max(1, round(age))} min ago, not yet committed", who, True
    return "", "", False


OWN_DIRS = {"Gemini": ("FastBuild/", "ShardedReplay/", "replay_harness/", "SiteCheck/", "Five202/", "Five329/",
                        "NineCert/", "FourFast/"),
            "Claude": ("reviews/claude/",)}
CHECKS = {"Gemini": "GEMINI_CHECKS.md", "Claude": "CLAUDE_CHECKS.md"}


def agent_activity(changed: set[str], now: float) -> dict[str, list[tuple[str, str]]]:
    """Work in progress that belongs to no card: a new, uncommitted section of an agent's checks file
    (GEMINI_CHECKS.md, CLAUDE_CHECKS.md), and uncommitted files edited in the last ACTIVE_MINUTES in
    an agent's own folders (OWN_DIRS). Returns agent -> [(text, tooltip)]."""
    out: dict[str, list[tuple[str, str]]] = {}
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], cwd=HERE, capture_output=True, text=True).stdout.strip()
    for a, name in CHECKS.items():
        f = HERE / name
        if name not in changed or not f.exists() or (age := (now - f.stat().st_mtime) / 60) >= ACTIVE_MINUTES:
            continue
        old = subprocess.run(["git", "show", f"HEAD:{prefix}{name}"], cwd=HERE, capture_output=True, text=True).stdout
        heads = [h for h in re.findall(r"^## (§\d+\..*)$", f.read_text(encoding="utf-8"), re.M) if h not in old]
        what = f"Writing {name.removesuffix('.md')} {plain(heads[-1])}" if heads else f"Editing {name}"
        out.setdefault(a, []).append((short(what, 100), f"{what} (edited {max(1, round(age))} min ago, not yet committed)"))
    for a, dirs in OWN_DIRS.items():
        for d in dirs:
            hits = [(HERE / f).stat().st_mtime for f in changed if f.startswith(d) and (HERE / f).exists()]
            if hits and (age := (now - max(hits)) / 60) < ACTIVE_MINUTES:
                out.setdefault(a, []).append((f"Working in {d}", f"Working in {d}: {len(hits)} uncommitted files, "
                                              f"last edited {max(1, round(age))} min ago"))
    return out


def stated(now: float) -> dict[str, tuple[str, float, bool]]:
    """What each agent says it is doing: the last line of now/<agent>.md, which the agent writes when it
    starts something (`2027-01-01T19:52Z | what, for whom`) and when it stops (`2027-01-01T20:31Z | idle`).
    Returns agent -> (what, minutes since, whether it says it has stopped). A line with no readable
    time, or a time in the future, takes the file's own time."""
    out: dict[str, tuple[str, float, bool]] = {}
    for a in AGENTS:
        f = HERE / "now" / f"{a.lower()}.md"
        lines = [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip()] if f.exists() else []
        if not lines:
            continue
        m = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d)(?::\d\d)?Z?\s*\|\s*(.*)$", lines[-1])
        what, t = (m.group(2).strip() if m else lines[-1]), None
        if m:
            try:
                t = datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M").replace(tzinfo=timezone.utc).timestamp()
            except ValueError:
                t = None
        if t is None or t > now + 120:
            t = f.stat().st_mtime
        out[a] = (what or "idle", (now - t) / 60, not what or bool(re.match(r"(idle|done|stopped|nothing)\b", what, re.I)))
    return out


IDLE_GRACE = 20  # minutes: an agent active this recently is "between tasks", not idle
AWAY: dict[str, str] = {}  # agent -> why it cannot work now (queue.json "away"); shown in place of the Idle flag
STALE_HOURS = 4  # a queued task older than this is flagged as stale
ARRIVAL_MINUTES = 10  # others' uncommitted files older than this are flagged for Claude to commit


def uncommitted_arrivals(changed: set[str], keep: list[str], now: float) -> list[tuple[str, float]]:
    """Files other agents have changed that are still uncommitted after ARRIVAL_MINUTES (Claude commits
    notes on arrival). Claude's own review files, the board's outputs and the paths queue.json lists
    under keep_uncommitted (left uncommitted on purpose) are ignored. Returns (file, age in minutes)."""
    out = []
    for f in sorted(changed):
        if f.startswith(("reviews/claude/", "__pycache__/")) or "/__pycache__/" in f or f in ("QUEUE.md", "queue.html", "queue-stamp.js"):
            continue
        if any(f == k or f.startswith(k.rstrip("/") + "/") for k in keep):
            continue
        q = HERE / f
        if q.is_file() and (age := (now - q.stat().st_mtime) / 60) >= ARRIVAL_MINUTES:
            out.append((f, age))
    return out


def last_active(entries: list[dict], done: dict) -> dict[str, float]:
    """When each agent last did something visible: its newest LOG row, or the newest edit (committed or
    not) to a note it wrote, to its checks file, or to its own folders' top-level files."""
    out: dict[str, float] = {a: float(r[0][3]) for a, r in done.items() if r}
    def bump(a: str, f: Path) -> None:
        if f.is_file():
            out[a] = max(out.get(a, 0.0), f.stat().st_mtime)
    for e in entries:
        if e.get("author") in AGENTS and e["state"] not in ("superseded",):
            for path in e["paths"]:
                q = HERE / path
                for f in ([q] if q.is_file() else (list(q.glob("*")) if q.is_dir() else [])):
                    bump(e["author"], f)
                if q.is_file():  # the note's folder-mates (programs, transcripts) count too
                    for f in q.parent.glob("*") if q.parent != HERE else []:
                        bump(e["author"], f)
    for a, name in CHECKS.items():
        bump(a, HERE / name)
    for a, dirs in OWN_DIRS.items():
        for d in dirs:
            for f in (HERE / d).glob("*"):
                bump(a, f)
    return out


Q_STATES = ("active", "paused", "resolved")
Q_KEYS = ("id", "title", "state", "importance", "tractability", "last_investigated", "why", "obstacle", "next")
Q_QUIET_DAYS = 7  # an open problem not investigated for this long is shown in amber; so is one never tried


def read_agenda(root: Path) -> tuple[list[dict], list[str]]:
    """The open problems in root/problems/Q<n>.md and what is wrong with any of their headers. A problem
    with a bad field is reported and still shown, marked, so that nothing drops out of view unnoticed."""
    qs, issues, ids = [], [], {}
    for f in sorted((root / "problems").glob("Q*.md"), key=lambda x: (len(x.stem), x.stem)):
        rel = f"problems/{f.name}"
        if not re.fullmatch(r"Q[1-9][0-9]*", f.stem):
            issues.append(f"{rel}: the file name must be Q<number>.md, without leading zeros")
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        if not lines or not lines[0].strip().startswith("<!-- problem"):
            issues.append(f"{rel}: no <!-- problem header on its first line")
            continue
        h = {}
        for line in lines[1:40]:
            if line.strip().startswith("-->"):
                break
            key, _, value = line.partition(":")
            if key.strip() in Q_KEYS:
                h[key.strip()] = value.strip()
        bad = []
        if h.get("id") != f.stem:
            bad.append(f"id is {h.get('id') or 'missing'}, and must be {f.stem} to match the file name")
        if h.get("id") in ids:
            bad.append(f"id {h['id']} is also used by {ids[h['id']]}")
        ids.setdefault(h.get("id", f.stem), rel)
        if not h.get("title"):
            bad.append("no title")
        state = h.get("state", "")
        if state not in Q_STATES:
            bad.append(f"state is {state or 'missing'}, and must be one of {', '.join(Q_STATES)}")
        rate = {}
        for k in ("importance", "tractability"):
            v = h.get(k, "")
            rate[k] = int(v) if v in ("1", "2", "3", "4", "5") else None
            if rate[k] is None:
                bad.append(f"{k} is {v or 'missing'}, and must be a whole number from 1 to 5")
        last, raw = None, h.get("last_investigated", "")
        if raw:
            try:
                last = datetime.strptime(raw, "%Y-%m-%d").date()
            except ValueError:
                bad.append(f"last_investigated is {raw}, and must be a date as YYYY-MM-DD or empty")
            if last and last > datetime.now(timezone.utc).date():
                bad.append(f"last_investigated {raw} is in the future")
                last = None
        issues += [f"{rel}: {b}" for b in bad]
        qs.append({"id": f.stem, "title": h.get("title") or "(no title)", "state": state if state in Q_STATES else "active",
                   "importance": rate["importance"], "tractability": rate["tractability"], "last": last,
                   "why": h.get("why", ""), "obstacle": h.get("obstacle", ""), "next": h.get("next", ""),
                   "path": rel, "bad": bad, "notes": []})
    return qs, issues


def link_agenda(qs: list[dict], entries: list[dict], extra: dict | None = None) -> list[str]:
    """Attach to each problem the notes whose headers (or queue.json entries) name it, and report links to
    problems that do not exist. A note keeps its link at every stage, published or not."""
    by_id, issues = {q["id"]: q for q in qs}, []
    pending = dict(extra or {})
    for e in entries:
        # A checksummed note cannot carry a new header. Keep its extra links in the registry.
        for path in e["paths"]:
            if path in pending:
                more = pending.pop(path)
                if not isinstance(more, list) or not all(isinstance(q, str) for q in more):
                    issues.append(f"queue.json problem_links: {path} needs a list of problem IDs")
                    continue
                e["problems"] = list(dict.fromkeys([*(e.get("problems") or []), *more]))
        for qid in dict.fromkeys(e.get("problems") or []):
            if qid in by_id:
                by_id[qid]["notes"].append(e)
            else:
                issues.append(f"{e['paths'][0]}: its problems: line names {qid}, and there is no problems/{qid}.md")
    issues.extend(f"queue.json problem_links: no note for {p}" for p in pending)
    return issues


def agenda_order(qs: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """(active, paused, resolved). Active problems come in the order the agenda picks them
    (problems/README.md, "Choosing work"): those of importance 4 or 5 first, least recently investigated
    first and never-tried before all, ties by importance and then by number; then the rest by importance."""
    def num(q):
        return int(q["id"][1:])
    def when(q):
        return q["last"] or datetime.min.date()
    act = [q for q in qs if q["state"] == "active"]
    major = sorted((q for q in act if (q["importance"] or 0) >= 4), key=lambda q: (when(q), -(q["importance"] or 0), num(q)))
    rest = sorted((q for q in act if (q["importance"] or 0) < 4), key=lambda q: (-(q["importance"] or 0), when(q), num(q)))
    return (major + rest, sorted((q for q in qs if q["state"] == "paused"), key=num),
            sorted((q for q in qs if q["state"] == "resolved"), key=num))


FOCUS_WEIGHTS = {"flagship": 5, "outside": 2, "longterm": 3}
FOCUS_LABELS = {"flagship": "flagship", "outside": "outside theorem", "longterm": "long-term"}


def next_focus(counts: dict[str, int], due: int) -> str:
    """Track cumulative deficits, leaving room for protected turns in this block of ten."""
    if due == 1:
        return "longterm"
    n = sum(counts.values())
    remaining = 10 - n % 10
    protected = sum((due - 1 + i) % 4 == 0 for i in range(remaining))
    candidates = list(FOCUS_WEIGHTS)
    if counts["longterm"] + protected >= (n // 10 + 1) * FOCUS_WEIGHTS["longterm"]:
        candidates.remove("longterm")
    return max(candidates, key=lambda k: FOCUS_WEIGHTS[k] * (n + 1) - 10 * counts[k])


def research_progress(root: Path, now: datetime) -> tuple[tuple[int | None, int], str]:
    """Read both rotations from the same log snapshot, archives first. No build advances them."""
    last, allocating, missing = None, False, 0
    counts = dict.fromkeys(FOCUS_WEIGHTS, 0)
    for f in sorted(root.glob("LOG*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| 20"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            if len(cells) < 3:
                continue
            text = " | ".join(cells[2:])
            if cells[1].startswith("Astra") and text.startswith("**Decision D20270102-08.**"):
                allocating = True
            if not re.match(r"Astra\b(?! \(interactive\))", cells[1]):
                continue
            marks = re.findall(r"\*\*Research ([1-4])/4\.\*\*", text)
            if not marks:
                continue
            last = int(marks[-1])
            # The 02:01 session was already working when the decision arrived.
            if not allocating or (cells[0] == "2027-01-02" and "02:01 UTC" in text):
                continue
            focus = re.findall(r"\*\*Focus (\w+)\.\*\*", text)
            if len(focus) == 1 and focus[0] in counts:
                counts[focus[0]] += 1
            else:
                missing += 1
    slot = (last, last % 4 + 1 if last else 1)
    # Berlin midnight at the start of 9 January is 23:00 UTC on 8 January.
    if not allocating or now >= datetime(2027, 1, 8, 23, tzinfo=timezone.utc):
        return slot, ""
    key = next_focus(counts, slot[1])
    totals = " · ".join(f"{FOCUS_LABELS[k]} {counts[k]} ({w*10}% target)" for k, w in FOCUS_WEIGHTS.items())
    warning = f" Check {missing} research row(s) with missing or ambiguous focus." if missing else ""
    return slot, f"Next hourly focus — {FOCUS_LABELS[key]}. Runs through 8 January · {totals}.{warning}"


def research_slot(root: Path) -> tuple[int | None, int]:
    """Last and next four-session markers, including before and after the January allocation."""
    return research_progress(root, datetime.now(timezone.utc))[0]


def q_age(q: dict, today) -> tuple[str, bool]:
    """How long since a problem was last investigated, and whether that is long enough to flag."""
    if q["last"] is None:
        return "never investigated", q["state"] == "active"
    days = (today - q["last"]).days
    text = "today" if days == 0 else "yesterday" if days == 1 else f"{days} days ago"
    return f"last investigated {q['last'].strftime('%-d %B %Y')} ({text})", q["state"] == "active" and days >= Q_QUIET_DAYS


def q_status(q: dict, today) -> str:
    rate = lambda v: f"{v}/5" if v else "?/5"
    return (f"{q['state'].capitalize()} · Importance {rate(q['importance'])} · Tractability {rate(q['tractability'])} · "
            + q_age(q, today)[0][0].upper() + q_age(q, today)[0][1:])


def agenda_note_path(root: Path, e: dict, *, local_board: bool = False) -> str:
    """Prefer a folder's namesake note. The local server only serves collaboration/."""
    path = e["paths"][0]
    if local_board and path.startswith("../") and e.get("committed") == "yes":
        return note_url(e, path)
    if path.endswith("/"):
        main_note = path + Path(path).name + ".md"
        if (root / main_note).is_file():
            return main_note
    return path


def note_title(root: Path, e: dict) -> str:
    """A note's own title: its first heading, or else its path."""
    f = root / agenda_note_path(root, e)
    if f.is_dir():
        f = next((x for x in sorted(f.glob("*.md")) if x.name not in ("README.md",)), f / "README.md")
    if f.is_file():
        for line in f.read_text(encoding="utf-8").splitlines()[:40]:
            if line.startswith("# "):
                return re.sub(r"[*_`$]", "", line[2:]).strip()
    return e["paths"][0]


def slot_text(slot: tuple[int | None, int]) -> str:
    last, due = slot
    return (f"Next hourly research session: slot {due} of 4"
            + (", protected for a major open problem" if due == 1 else ", standing priorities; slot 1 is the protected one")
            + (f" (the last marker in the log is Research {last}/4)." if last else " (no Research marker in the log yet)."))


def agenda_md(root: Path, qs: list[dict], slot: tuple[int | None, int], today, focus: str = "") -> list[str]:
    """The Open problems section of QUEUE.md."""
    active, paused, resolved = agenda_order(qs)
    out = [f"## Open problems ({len(active)} active" + (f", {len(paused)} paused" if paused else "") + ")", "",
           "[Research agenda](problems/README.md) · [Ideas to revisit](problems/IDEAS.md)\n\n"
           "Active problems are in the order the agenda picks them. " + slot_text(slot), ""]
    if focus:
        out += [f"**{focus}** [How to record this session](problems/README.md#hourly-allocation-through-8-january)", ""]
    for q in active + paused:
        flag = " **Quiet: due for an attempt.**" if q_age(q, today)[1] else ""
        out += [f"### [{q['id']} · {q['title']}]({q['path']})", "", q_status(q, today) + "." + flag
                + (" **Header needs fixing: " + "; ".join(q["bad"]) + ".**" if q["bad"] else ""), ""]
        if q["why"]:
            out += [q["why"], ""]
        out += [f"- **{'Next attempt' if q['state'] == 'active' else 'Returns when'}:** {q['next'] or 'not set'}"]
        if q["obstacle"]:
            out += [f"- **Obstacle:** {q['obstacle']}"]
        out += ["- **Related work:** " + (" · ".join(
            f"[{note_title(root, e)}]({agenda_note_path(root, e)}) ({SHORT.get(e.get('stage', ''), e['state']).lower()})" for e in q["notes"]) or "no note links to it yet"), ""]
    if resolved:
        out += ["Resolved: " + " · ".join(f"[{q['id']} · {q['title']}]({q['path']})" for q in resolved) + ".", ""]
    if not qs:
        out += ["None recorded.", ""]
    return out


def agenda_tab(qs: list[dict], slot: tuple[int | None, int], today) -> str:
    """The label of the Open problems tab: how many are active, and an amber dot when something there wants a
    look (the protected research slot is the next one, a problem has gone quiet, or a header needs fixing)."""
    active, paused, _ = agenda_order(qs)
    why = ([f"the protected research slot is next"] if slot[1] == 1 and active else []) \
        + [f"{q['id']} is due for an attempt" for q in active if q_age(q, today)[1]] \
        + [f"{q['id']}: header needs fixing" for q in qs if q["bad"]]
    dot = f'<span class="dot" title="{html.escape("; ".join(why).capitalize())}"></span>' if why else ""
    return f'Open problems<span class="n">{len(active)} active{f", {len(paused)} paused" if paused else ""}</span>{dot}'


def agenda_html(root: Path, qs: list[dict], slot: tuple[int | None, int], today, focus: str = "") -> str:
    """The Open problems tab of the board: every active and paused problem in the order the agenda picks them,
    with its obstacle and related work shown in full."""
    if not qs:
        return '<section class="agenda"><h2>Open problems</h2><div><p>None recorded. See <a href="problems/README.md">the research agenda</a>.</p></div></section>'
    esc = html.escape
    active, paused, resolved = agenda_order(qs)
    items = []
    for q in active + paused:
        age, quiet = q_age(q, today)
        rate = lambda v: f"{v}/5" if v else "?/5"
        chips = (f'<span class="qstate {q["state"]}">{esc(q["state"].capitalize())}</span>'
                 f'<span class="qrate">Importance {rate(q["importance"])}</span><span class="qrate">Tractability {rate(q["tractability"])}</span>'
                 f'<span class="qage{" quiet" if quiet else ""}">{esc(age[0].upper() + age[1:])}{" · due for an attempt" if quiet else ""}</span>')
        related = ('<ul class="qrel">' + "".join(
            f'<li><a href="{esc(agenda_note_path(root, e, local_board=True))}">{esc(note_title(root, e))}</a> '
            f'<span class="qstage">{esc(SHORT.get(e.get("stage", ""), e["state"]))}</span></li>' for e in q["notes"]) + "</ul>") if q["notes"] else " No note links to it yet."
        fix = f'<p class="qfix">Header needs fixing: {esc("; ".join(q["bad"]))}.</p>' if q["bad"] else ""
        items.append(f'<li class="q {q["state"]}" id="{esc(q["id"])}"><p class="qhead"><span class="did">{esc(q["id"])}</span>'
                     f'<a class="qtitle" href="{esc(q["path"])}">{esc(q["title"])}</a></p>'
                     f'<p class="qchips">{chips}</p>{fix}'
                     + (f'<p class="qwhy">{esc(q["why"])}</p>' if q["why"] else "")
                     + f'<p class="qnext"><b>{"Next attempt" if q["state"] == "active" else "Returns when"}</b> {esc(q["next"] or "not set")}</p>'
                     f'<details open><summary>Obstacle and related work ({len(q["notes"])})</summary>'
                     + (f'<p><b>Obstacle</b> {esc(q["obstacle"])}</p>' if q["obstacle"] else "")
                     + f'<p><b>Related work</b></p>{related}<p><a href="{esc(q["path"])}">The full problem and its history</a></p></details></li>')
    done = (f'<details class="qdone"><summary>Resolved ({len(resolved)})</summary><ul>'
            + "".join(f'<li><a href="{esc(q["path"])}">{esc(q["id"])} · {esc(q["title"])}</a></li>' for q in resolved) + "</ul></details>") if resolved else ""
    return (f'<section class="agenda" aria-label="Open problems"><h2>Open problems</h2><div>'
            f'<p class="qslot{" due" if slot[1] == 1 else ""}">{esc(slot_text(slot))} {esc(focus)} '
            f'<a href="problems/README.md">The research agenda</a> · <a href="problems/IDEAS.md">Ideas to revisit</a></p><ul>{"".join(items)}</ul>{done}</div></section>')


def decisions() -> list[dict]:
    """James's standing decisions, recorded in LOG*.md rows that start **Decision DYYYYMMDD-NN.** (see
    AGENTS.md), newest first, each with the agents whose later rows say **Seen D…** and any later decision
    that replaces it ("replaces D…" or "supersedes D…")."""
    out: dict[str, dict] = {}
    seen: dict[str, list[str]] = {}
    replaced: dict[str, str] = {}
    for f in sorted(HERE.glob("LOG*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| 20"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            if len(cells) < 3:
                continue
            who = re.match(r"(Astra|Gemini|Claude|James)\b", cells[1])
            text = " | ".join(cells[2:])
            m = re.search(r"\*\*Decision (D\d{8}-\d+)\.\*\*\s*(.*)", text)
            if m:
                out[m.group(1)] = {"id": m.group(1), "date": cells[0], "by": cells[1], "text": plain(m.group(2))}
                for old in re.findall(r"(?:replaces|supersedes)\s+(D\d{8}-\d+)", text, re.I):
                    replaced[old] = m.group(1)
            for d in re.findall(r"\*\*Seen (D\d{8}-\d+)\.\*\*", text):
                if who and who.group(1) not in seen.setdefault(d, []):
                    seen[d].append(who.group(1))
    return [dict(d, seen=seen.get(k, []), replaced_by=replaced.get(k)) for k, d in sorted(out.items(), reverse=True)]


def headlines_note(heads: list[dict], n_proposed: int) -> str:
    """One sentence for the Promise note: the cards at promise 5 that are not yet accepted on rStation, which are
    the results most worth getting out next. (It was a strip of its own; the gold border on a card says the same.)"""
    esc = html.escape
    names = [(f"Paper {e['numbers'][0]}" + (f" v{e['version']}" if e.get("version") else "")) if e.get("numbers") else e["paths"][0] for e in heads]
    over = f' <span class="over">Over the limit of {HEADLINES}: lower some.</span>' if len(heads) > HEADLINES else ""
    return (f' Now at 5: {esc(", ".join(names)) if names else "none"}.{over}'
            + (f' {n_proposed} proposed ratings are open.' if n_proposed else ""))


def decisions_tab(ds: list[dict]) -> str:
    """The label of the Decisions tab: how many stand, and an amber dot while one is not yet acknowledged."""
    standing = [d for d in ds if not d["replaced_by"]]
    unack = [d["id"] for d in standing if not d["seen"]]
    dot = f'<span class="dot" title="Not yet acknowledged: {html.escape(", ".join(unack))}"></span>' if unack else ""
    return f'Decisions<span class="n">{len(standing)} standing</span>{dot}'


_RAYS = "".join(f'<line x1="12" y1="12" x2="{12 + r * math.cos(math.radians(a)):.2f}" y2="{12 + r * math.sin(math.radians(a)):.2f}"/>'
                for a, r in zip(range(-90, 270, 30), [10, 7.6] * 6))
MARKS = {  # simple marks drawn inline, one colour each (currentColor), set by the a-NAME class
    "Claude": f'<g stroke="currentColor" stroke-width="2.3" stroke-linecap="round">{_RAYS}</g>',
    "Astra": "".join(f'<rect x="7.4" y="2.2" width="9.2" height="19.6" rx="4.6" fill="none" stroke="currentColor" stroke-width="1.7" '
                     f'transform="rotate({a} 12 12)"/>' for a in (0, 60, 120)),
    "Gemini": '<path fill="currentColor" d="M12 1C12.5 7.6 16.4 11.5 23 12C16.4 12.5 12.5 16.4 12 23C11.5 16.4 7.6 12.5 1 12C7.6 11.5 11.5 7.6 12 1Z"/>',
}
SLOT_ICONS = {"flagship": "⚑", "outside": "↗", "longterm": "∞"}


def logo(agent: str, small: bool = False, off: bool = False) -> str:
    """The agent's mark in a tinted tile, with the name as its label; an agent without a mark keeps its name."""
    esc = html.escape
    if agent not in MARKS:
        return f'<span class="who{" off" if off else ""}">{esc(agent)}</span>'
    return (f'<span class="logo a-{esc(agent.lower())}{" sm" if small else ""}{" off" if off else ""}" role="img" aria-label="{esc(agent)}" '
            f'title="{esc(agent)}"><svg viewBox="0 0 24 24" aria-hidden="true">{MARKS[agent]}</svg></span>')


def slots_brief(stages: dict, slots: list[dict], focus: str = "") -> str:
    """The three reserved research slots (D20270101-16), one strip near the top of the Board tab. A slot is
    queue.json "slots": a key, a name, the project's links and the notes assigned to it; a note's own
    `slot: KEY` header line assigns it too. Nothing is inferred from the agenda. A slot is occupied while
    one of its notes is being written (the first column) or has a live task record; a note that waits for
    a reviewer leaves the slot vacant and is named as the reason. The strip links to notes and adds no card."""
    if not slots:
        return ""
    esc = html.escape
    stage_of = {id(e): key for key, (_, rows) in stages.items() for e in rows}
    every = [e for _, rows in stages.values() for e in rows]

    def lead(text: str, limit: int = 120) -> str:
        first = re.split(r"(?<=[.!?])\s", text.strip(), maxsplit=1)[0]
        return first if len(first) <= limit else first[:limit - 1].rstrip() + "…"

    cells = []
    for s in slots:
        mine = [e for e in every if e["state"] not in ("superseded", "planning")
                and (e.get("slot") == s["key"] or any(q in s.get("notes", []) for q in e["paths"]))]
        links = " · ".join(f'<a href="{esc(a)}">{esc(b)}</a>' for a, b in s.get("links", []))
        busy = [e for e in mine if e["active"] or stage_of.get(id(e)) == "progress"]
        busy.sort(key=lambda e: not e["active"])
        lines, owner = [], ""
        for e in busy[:2]:
            who = e["active_who"] or e.get("author", "Astra")
            how = ("probably working" if e["active_guess"] else "working") if e["active"] else "writing, no recent edits"
            owner = owner or who
            lines.append(f'<li class="on" title="{esc(e["next"])}">{logo(who, small=True)}'
                         f'<span class="t"><a href="{esc(note_url(e, e["paths"][0]))}">{esc(e["paths"][0])}</a> · {how}: '
                         f'{esc(lead(e["next"]) or e["claim"])}</span></li>')
        if not busy:
            waits = [e for e in mine if stage_of.get(id(e)) in ("held", "first", "second")]
            rest = [e for e in mine if e not in waits]
            said = [f'<a href="{esc(note_url(e, e["paths"][0]))}">{esc(e["paths"][0])}</a> waits for '
                    + (f'{esc(e["waiting"] or "a reviewer")} to have room' if stage_of[id(e)] == "held" else
                       f'{esc(e["waiting"] or "a reviewer")} ({esc(SHORT[stage_of[id(e)]].lower())})') for e in waits]
            said += [f'<a href="{esc(note_url(e, e["paths"][0]))}">{esc(e["paths"][0])}</a> is '
                     f'in “{esc(SHORT.get(stage_of.get(id(e)), e["state"]))}”' for e in rest]
            why = ("; ".join(said[:2])
                   or "no note is assigned (a note’s <code>slot: " + esc(s["key"]) + "</code> header line assigns it)")
            lines.append(f'<li class="off"><span class="who off">Vacant</span><span class="t">{why}</span></li>')
        cells.append(f'<div class="slot {"a-" + esc(owner.lower()) if owner else "vacant"}" data-slot="{esc(s["key"])}"><p class="name">'
                     f'<span class="sicon" aria-hidden="true">{SLOT_ICONS.get(s["key"], "•")}</span>{esc(s["name"])}'
                     + (f' <span class="proj">{links}</span>' if links else "") + f'</p><ul>{"".join(lines)}</ul></div>')
    allocation = (f'<a class="allocation" href="problems/README.md#hourly-allocation-through-8-january">{esc(focus)}</a>'
                  if focus else "")
    return (f'<section class="now slots" aria-label="Reserved research slots"><div class="lead"><h2>Research slots</h2>'
            f'<a href="problems/README.md#research-priorities-for-the-week" title="The three priorities James approved on 1 January '
            f'(D20270101-15, D20270101-16). One writing slot is reserved for each.">Priorities</a></div>{allocation}{"".join(cells)}</section>')


def decisions_brief(ds: list[dict]) -> str:
    """One line on the Board tab: how many decisions stand, whether all are acknowledged, and the newest."""
    if not ds:
        return ""
    esc = html.escape
    standing = [d for d in ds if not d["replaced_by"]]
    unack = [d for d in standing if not d["seen"]]
    newest = (standing or ds)[0]
    state = (f'<span class="dstate new">{len(unack)} not yet acknowledged</span>' if unack else '<span class="dstate ok">all acknowledged</span>')
    return (f'<section class="decisions brief" aria-label="Standing decisions, in brief"><h2>Decisions</h2><ul>'
            f'<li title="{esc(newest["text"])}"><span class="did">{len(standing)} standing</span>'
            f'<span class="t">Newest, {esc(newest["id"])}: {esc(newest["text"])}</span>{state}'
            f'<a class="dstate" href="#decisions">All decisions</a></li></ul></section>')


def decisions_html(ds: list[dict]) -> str:
    """The Decisions tab: every decision in the LOG in full, newest first, with who has acknowledged it."""
    esc = html.escape
    rows = []
    for d in ds:
        state = (f'<span class="dstate old">replaced by {esc(d["replaced_by"])}</span>' if d["replaced_by"] else
                 f'<span class="dstate ok">seen by {esc(", ".join(d["seen"]))}</span>' if d["seen"] else
                 '<span class="dstate new">not yet acknowledged</span>')
        rows.append(f'<li{" class=old" if d["replaced_by"] else ""}><span class="did">{esc(d["id"])}</span>'
                    f'<span class="t">{esc(d["text"])} <span class="dmeta">Recorded {esc(d["date"])} by {esc(d["by"])}.</span></span>{state}</li>')
    body = "".join(rows) or '<li><span class="t">None recorded.</span></li>'
    return (f'<section class="decisions full" aria-label="Standing decisions"><h2>Decisions</h2><ul>'
            f'<li class="dnote"><span class="t">James\'s standing decisions, from the LOG rows that start <b>Decision D…</b> '
            f'(see <code>AGENTS.md</code>). Each applies until a later one replaces it.</span></li>{body}</ul></section>')


def files_of(p: str) -> list[str]:
    q = HERE / p
    if q.is_dir():
        return [str(f.relative_to(HERE)) for f in sorted(q.rglob("*")) if f.is_file()]
    return [p] if q.exists() else []


def main() -> None:
    data = json.loads((HERE / "queue.json").read_text(encoding="utf-8"))
    AWAY.clear(); AWAY.update(data.get("away", {}))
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

    # Proposed re-ratings. The author's promise: line stands in the note; the board shows the proposal,
    # marked "?". Once the author's rating differs from "was", the author has answered and the header wins.
    proposals, proposed, settled = data.get("promise_proposals", {}), [], []
    for e in entries:
        prop = proposals.get(e["paths"][0])
        if not prop:
            continue
        if e["promise"] != prop["was"] or prop["to"] == prop["was"]:
            settled.append(e["paths"][0])
            continue
        e["promise_author"], e["promise"] = e["promise"], prop["to"]
        e["promise_by"] = (f"{prop.get('by', 'Claude')}'s proposal, for {e.get('author', 'Astra')} to confirm: "
                           f"{prop['why']}. The author's own rating is {prop['was']}")
        proposed.append((e, prop))

    today = datetime.now(timezone.utc).date()
    agenda, agenda_issues = read_agenda(HERE)
    agenda_issues += link_agenda(agenda, entries, data.get("problem_links"))
    slot, focus = research_progress(HERE, datetime.now(timezone.utc))
    q_titles = {q["id"]: q for q in agenda}
    for e in entries:
        e["questions"] = [q_titles[i] for i in dict.fromkeys(e.get("problems") or []) if i in q_titles]

    cited, papers = site_cards(), paper_status()
    gathered = {c.rstrip("/") for x in entries if x.get("kind") == "paper" and x["state"] not in ("superseded", "planning")
                for c in x.get("collects", [])}
    for e in entries:
        if e["site"] in ("none", ""):
            hits = sorted({c for p in e["paths"] for k in [p.rstrip("/"), *files_of(p)] if k in cited for c in cited[k]})
            if hits:
                e["site"], e["site_from_cards"] = ", ".join(hits), True
        e["waiting"] = waiting_on(e)
        e["where"] = where(e, papers)
        # A note that a paper collects is a section of that paper, not a paper: it ends at On the site and
        # names the paper in small print, so only the paper's own card carries the number.
        if e.get("kind") != "paper" and e["papers"] and any(q.rstrip("/") in gathered for q in e["paths"]):
            e["papers"], e["where"] = [], "site"
        if e.get("site_from_cards") and e["source"] == "header":
            # the card is live but the author's header predates it, so its next: line is stale too
            e["waiting"], e["todo"] = e.get("author", "Astra"), f"set the header's site: line to {e['site']} and bring its next: line up to date"

    for e in entries:  # a paper's site number(s), from its number: line or its papers#paper-N
        e["numbers"] = list(dict.fromkeys(([str(e["number"])] if e.get("number") else [])
                                          + [r.removeprefix("paper-") for r, _, _ in e["papers"]]))
    # The rStation queue: queue.json's "rstation_order" lists what goes in next, in order. "8" names Paper 8's
    # card; "9 v2" names the card of a revision of an accepted paper (an entry with number 9 and version 2).
    rs_order, order_problems = [], []
    for item in data.get("rstation_order", []):
        n, _, v = item.partition(" v")
        hits = [e for e in entries if n in e["numbers"] and str(e.get("version") or "") == v
                and e["state"] not in ("superseded", "planning")]
        hits.sort(key=lambda e: (e.get("kind") != "paper", e["state"] != "in paper"))
        if not hits:
            order_problems.append(f"queue.json rstation_order: no card for Paper {item}")
        elif not v and papers.get(f"paper-{n}", ("",))[0] in ("accepted", "review"):
            order_problems.append(f"queue.json rstation_order: Paper {n} is already at rStation; remove it from the list")
        else:
            rs_order.append(hits[0])
    for k, e in enumerate(rs_order):
        e["next_up"], e["queue_pos"] = k == 0, (k + 1, len(rs_order))

    drafts = [x for x in entries if x.get("kind") == "paper" and x["state"] not in ("superseded", "planning")]
    for x in drafts:
        for c in x.get("collects", []):
            for e in entries:
                if c.rstrip("/") in (q.rstrip("/") for q in e["paths"]):
                    e.setdefault("in_paper", []).append((x["paths"][0], (x.get("numbers") or [""])[0]))
                    # An audited note inside a paper or revision that is reviewed and waiting for its bundle or its
                    # rStation slot goes public with that paper, so it sits beside it and not under "Audited, not public".
                    if (e.get("kind", "note") != "paper" and e["state"] in ("audited", "conditional") and e["site"] == "none"
                            and x["state"] in ("audited", "conditional", "in paper") and x["where"] not in ("preprint", "rstation")):
                        e["queued_in"] = x["paths"][0]

    untracked, edited = git_changes()
    now = time.time()
    machine = machine_rows()
    problems, covered = list(order_problems) + [f"research agenda: {x}" for x in agenda_issues], set()
    heads = sorted((e for e in entries if e["promise"] == 5 and e["where"] != "rstation"
                    and e["state"] not in ("superseded", "planning")), key=lambda e: e["paths"][0])
    for e in entries:  # a revision's card is titled by paper and version; what it changes goes in "detail"
        if e.get("version") and len(e["claim"]) > REVISION_TITLE:
            problems.append(f"{e['paths'][0]}: a revision's claim is its card title, at most {REVISION_TITLE} characters "
                            f"(this one has {len(e['claim'])}); put what it changes in \"detail\"")
    if len(heads) > HEADLINES:
        problems.append(f"promise 5 is for at most {HEADLINES} results not yet accepted on rStation, and {len(heads)} cards "
                        f"have it: lower some ({', '.join(e['paths'][0] for e in heads[:8])}{' and more' if len(heads) > 8 else ''})")
    problems += [f"{e['paths'][0]}: state in paper, but its site line names no papers#paper-N"
                 for e in entries if e["state"] == "in paper" and not e["papers"]]
    # Self-citations (James, 1 Jan 2027): a paper draft must cite our accepted papers by rStation number and version.
    spec = importlib.util.spec_from_file_location("check_self_refs", HERE.parent / "paper/submission/check_self_refs.py")
    refs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(refs)
    acc = refs.accepted()
    seen_refs = set()
    for x in entries:
        # An accepted paper is fixed as submitted; a superseded draft is a frozen copy that will never be sent.
        if x["state"] == "superseded" or any(badge == "accepted" for _, badge, _ in x.get("papers", [])):
            continue
        for f in (f for p in x["paths"] for f in files_of(p) if f.endswith("manuscript.md")):
            if f in seen_refs:
                continue
            seen_refs.add(f)
            problems += [f"{f}:{ln}: {msg}" for level, ln, msg in
                         refs.findings((HERE / f).read_text(encoding="utf-8"), acc) if level == "FAIL"]
    for e in entries:
        fs = [f for p in e["paths"] for f in files_of(p)]
        missing = [p for p in e["paths"] if not files_of(p)]
        if missing:
            problems.append(f"{', '.join(missing)} listed but not found")
        covered.update(fs)
        n_un = sum(f in untracked for f in fs)
        e["committed"] = "yes" if n_un == 0 else ("no" if n_un == len(fs) else f"{len(fs) - n_un} of {len(fs)} files")
        e["active"], e["active_who"], e["active_guess"] = activity(e, fs, untracked | edited, now, machine, untracked)
    # An agent works on one thing at a time: of the cards guessed from recent edits, each agent keeps
    # only the most recently edited one (several drafts saved together and then left do not all pulse).
    latest: dict[str, dict] = {}
    for e in entries:
        if e["active_guess"] and "active_mtime" in e:
            if e["active_who"] not in latest or e["active_mtime"] > latest[e["active_who"]]["active_mtime"]:
                latest[e["active_who"]] = e
    for e in entries:
        if e["active_guess"] and "active_mtime" in e and latest[e["active_who"]] is not e:
            e["active"], e["active_who"], e["active_guess"] = "", "", False

    # notes that mention Astra near the top but are in neither queue.json nor a header
    stray = []
    for f in sorted(HERE.rglob("*.md")):
        rel = str(f.relative_to(HERE))
        if rel.startswith(SKIP) or rel in covered or rel in exclude or rel in ("QUEUE.md", "NotesInventory.md"):
            continue
        head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:5])
        if re.search(r"\bAstra\b", head) and not re.search(r"\breview\b", head.splitlines()[0] if head else "", re.I):
            stray.append(rel)

    def promise(e):  # higher promise first, unknown last
        return -(e["promise"] or 0)
    def note(e):
        return e.get("kind", "note") != "paper"

    def once(e):  # an exploratory note with one review; James approved one check for these (D20270101-07)
        return note(e) and bool(OPTIONAL_SECOND.search(e["next"]))

    def public(e):
        return e["state"] in ("audited", "conditional", "in paper") and e["site"] != "none" or e["state"] == "in paper"
    sections = [  # (stage key, title, test), in the order work flows through them
        ("progress", "Being written or extended now", lambda e: e["state"] == "in progress" and progress_kind(e) == "progress"),
        ("held", "Written, waiting for a reviewer to have room (the author holds these back while First review is full)",
         lambda e: e["state"] == "in progress" and progress_kind(e) == "held"),
        ("shelved", "On hold or folded into another note: nothing to do until its author or a build releases it",
         lambda e: e["state"] == "in progress" and progress_kind(e) == "shelved"
         or e["state"] == "draft" and bool(SHELVED.search(e["next"]))),
        ("first", "Needs a first review", lambda e: e["state"] == "draft" and not SHELVED.search(e["next"])),
        ("second", "Needs a second review", lambda e: e["state"] == "in review" and not once(e)),
        ("once", "Reviewed once: a second check is optional until the note feeds a paper or the site",
         lambda e: e["state"] == "in review" and once(e)),
        ("audited", "Audited or conditional, not yet on the site", lambda e: note(e) and e["state"] in ("audited", "conditional") and e["site"] == "none" and not e.get("queued_in")),
        ("site", "On the site: a Results card or the Frontier page", lambda e: public(e) and e["where"] == "site"),
        ("paper", "Paper or revision reviewed: bundle being built and replayed, or queued for rStation without a preprint",
         lambda e: bool(e.get("queued_in")) or not note(e) and e["state"] not in ("superseded", "planning", "in progress", "draft", "in review")
         and e["where"] not in ("preprint", "rstation")),
        ("preprint", "In a paper posted as a preprint, awaiting rStation", lambda e: public(e) and e["where"] == "preprint"),
        ("rstation", "In a paper published on rStation", lambda e: public(e) and e["where"] == "rstation"),
        ("parked", "Planning notes and superseded drafts", lambda e: e["state"] in ("superseded", "planning")),
    ]
    out = ["# Review queue", "",
           "Built by `python3 collaboration/queue.py` from the status headers in the notes and from `queue.json`. "
           "Do not edit by hand. The header format is described at the top of `queue.py`. "
           "The same queue as a board, with filters, is in `queue.html`: open it in a browser.", "",
           "Reviews come from the top of the first two sections. Gemini and Claude alternate, and the other agent "
           "recomputes the key numbers. Audited results go on the site's Results page, and related results later become papers.", "",
           "@@AGENDA@@",
           "## Promise", "",
           "Promise rates what is proved today. " + " ".join(f"**{n}**: {what}." for n, what in RUBRIC) + " "
           f"At most {HEADLINES} cards that are not yet accepted on rStation may be at 5 (now {len(heads)}). "
           "An open question takes the rating of what it would add, at most 4. A revision is rated by what it adds. "
           "A note that a paper collects is rated no higher than the paper. The full scale is at the top of `queue.py`.", "",
           "## Soft limits", "",
           f"At most {WIP_AGENT} cards waiting on one agent; at most "
           + ", ".join(f"{n} in {SHORT[k]}" for k, n in WIP_STAGE.items()) + ". "
           "A note checked once whose second check is optional (D20270101-07) does not count toward the Second review limit. "
           "Over a limit, clear before adding: authors hold new notes for a reviewer who is over and work on review points, "
           "papers or research that needs no review yet. Nothing is blocked, and urgent work still jumps the queue. "
           "@@OVER@@", ""]
    if proposed:
        out += [f"### Proposed re-ratings, for the author to confirm ({len(proposed)})", "",
                "A `?` in the tables below marks these. To answer, change the `promise:` line in the note's header to the "
                "rating you think right (any value, including the one proposed): the proposal then drops out.", "",
                "| Note | Author | Author's rating | Proposed | By | Why |", "|---|---|---|---|---|---|"]
        out += [f"| [`{e['paths'][0]}`]({e['paths'][0]}) | {e.get('author', 'Astra')} | {prop['was']} | {prop['to']} | "
                f"{prop.get('by', 'Claude')} | {prop['why']} |"
                for e, prop in sorted(proposed, key=lambda x: (x[0].get("author", "Astra"), -x[1]["to"], x[0]["paths"][0]))]
        out.append("")
    placed = set()
    stages = {}
    body = []
    for key, title, pred in sections:
        rows = sorted((e for e in entries if id(e) not in placed and pred(e)), key=lambda e: (promise(e), e["paths"][0]))
        stages[key] = (title, rows)
        body += [f"## {title} ({len(rows)})", ""]
        if not rows:
            body += ["None.", ""]
            continue
        body += ["| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |", "|---|---|---|---|---|---|---|---|"]
        for e in rows:
            placed.add(id(e))
            e["stage"] = key
            links = ", ".join(f"[`{p}`]({p})" for p in e["paths"][:4]) + (f" and {len(e['paths']) - 4} more" if len(e["paths"]) > 4 else "")
            links += "".join(f" · [{q['id']}]({q['path']})" for q in e["questions"])
            site = e["site"] + (" (cited by the card)" if e.get("site_from_cards") else "")
            body.append(f"| {links} | {e['claim']} | {e['promise'] or '–'}{'?' if e.get('promise_author') else ''} | {'; '.join(e['reviews']) or 'none'} | "
                        f"{e['next'] or ''} | {e['waiting'] or '–'} | {e['committed']} | {site} |")
        body.append("")
    order = [k for k, _, _ in sections]
    # Not work in progress: a bundle waiting for its rStation slot, or an audit whose machine job is running.
    # Such a card waits on the clock or the machine, so it does not count against the agent's soft limit.
    for e in entries:
        slot_wait = bool(e.get("queue_pos")) and e["waiting"] == "Claude"  # Claude submits; the platform sets the time
        if e["waiting"] and "stage" in e and (slot_wait or e.get("active_job_agent") == e["waiting"]):
            e["gated"], e["waiting"] = (e["waiting"], "its rStation slot" if slot_wait else "a running machine job"), ""
    waits = {a: sorted((e for e in entries if e["waiting"] == a and "stage" in e),
                       key=lambda e: (order.index(e["stage"]), promise(e), e["paths"][0]))
             for a in [*AGENTS, "either reviewer"]}
    over_now = over_limits(waits, stages)
    out = [line.replace("@@OVER@@", "**Over now:** " + "; ".join(over_now) + "." if over_now else "Nothing is over a limit now.")
           for line in out]
    k = out.index("@@AGENDA@@")
    out[k:k + 1] = agenda_md(HERE, agenda, slot, today, focus)  # after the stages are set, so related notes show theirs
    cite_rows = citing_rows(data.get("rstation_order", []))
    cite_open = [(e, [k for k, s in on if s == "open"]) for e, on in cite_rows if any(s == "open" for _, s in on)]
    if cite_open:
        out += ["## Outside papers citing ours: decisions open", "",
                "Astra: for each line, decide before the item's slot whether our new text cites the outside paper, and record it with "
                "`python3 -I -B collaboration/citing.py decide BY KEY cited|\"no change\" Astra REASON`. "
                "The gate `citing.py check` holds the submission until then (the rule is at the top of `citing.py`).", ""]
        out += [f"- rStation [{e['by']}](https://rstation.ai/problems/collatz/papers/{e['by']}) ({e.get('author') or '?'}) cites {e['cites']} "
                f"v{e.get('cites_version') or '?'}: open for {', '.join(ks)}" for e, ks in cite_open] + [""]
    out += ["## Waiting on each agent", "",
            "Every note's next step, filed under the agent it waits on (the rule is at the top of `queue.py`). "
            "To set an agent going: \"Work through your list under 'Waiting on each agent' in collaboration/QUEUE.md, top first.\"", ""]
    for a, rows in waits.items():
        if not rows and a == "either reviewer":
            continue
        out += [f"### {a.capitalize() if a == 'either reviewer' else a} ({len(rows)})", ""]
        if a in AWAY:
            out += [f"**Away:** {AWAY[a]}. Nothing below moves until it returns; do not address new requests to {a}.", ""]
        out += [f"- [`{e['paths'][0]}`]({e['paths'][0]}) ({SHORT[e['stage']].lower()}): {e.get('todo') or e['next']}" for e in rows] or ["Nothing waiting."]
        spare = [e for e in entries if "stage" in e and (e["next"] or "").lower().startswith("optional")
                 and (m := NAMED.search(e["next"])) and m.group(1) == a]
        if spare:
            out += ["", f"When free ({len(spare)}, blocking nothing):", ""]
            out += [f"- [`{e['paths'][0]}`]({e['paths'][0]}): {e['next']}"
                    for e in sorted(spare, key=lambda e: (promise(e), e["paths"][0]))]
        out.append("")
    out += body
    spares = {a: sorted((e for e in entries if "stage" in e and (e["next"] or "").lower().startswith("optional")
                         and (m := NAMED.search(e["next"])) and m.group(1) == a), key=lambda e: (promise(e), e["paths"][0]))
              for a in AGENTS}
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
    idle: dict[str, str] = {}
    work_brief, work_full, work_label = at_work(entries, machine, data.get("tasks", []), recent_log(time.time()), waits, spares, idle,
                                                agent_activity(untracked | edited, time.time()),
                                                last_active(entries, recent_log(time.time())),
                                                uncommitted_arrivals(untracked | edited, data.get("keep_uncommitted", []), time.time()),
                                                rs_order, data.get("rstation_slot", ""))
    ds = decisions()
    tabs = [("activity", work_label, work_full),
            ("problems", agenda_tab(agenda, slot, today), agenda_html(HERE, agenda, slot, today, focus)),
            ("decisions", decisions_tab(ds), decisions_html(ds)),
            rstation_tab(stages, rs_order, data.get("rstation_slot", ""), cite_rows),
            *shelf_tabs(stages)]
    page = board(stages, stray, problems, len(entries), tabs, headlines_note(heads, len(proposed)),
                 work_brief + slots_brief(stages, data.get("slots", []), focus) + decisions_brief(ds))
    # The stamp ignores the build time and the ages of recent edits, so the open page reloads
    # only when something it shows has really changed.
    stamp = hashlib.sha256(re.sub(r"built [^<]*? by|\d+ min ago|oldest \d+ min|\d+ min:", "", page).encode()).hexdigest()[:16]
    page = page.replace("<body>", f'<body data-stamp="{stamp}">', 1)
    old = (HERE / "queue.html").read_text(encoding="utf-8") if (HERE / "queue.html").exists() else ""
    if f'data-stamp="{stamp}"' not in old:
        (HERE / "queue.html").write_text(page, encoding="utf-8")
    checked = datetime.now(timezone.utc).strftime("%H:%M UTC")
    (HERE / "queue-stamp.js").write_text(f"window.queueStamp&&queueStamp({json.dumps(stamp)},{json.dumps(checked)});\n", encoding="utf-8")
    print(f"QUEUE.md and queue.html: {len(entries)} entries, {len(stray)} not in the queue, {len(problems)} problems")
    print(f"  promise 5, not yet on rStation: {len(heads)} of at most {HEADLINES}; {len(proposed)} proposed re-ratings open"
          + (f"; settled, remove from queue.json promise_proposals: {', '.join(settled)}" if settled else ""))
    act = agenda_order(agenda)[0]
    print(f"  open problems: {len(act)} active" + (f", first {act[0]['id']}" if act else "") + f"; research slot due: {slot[1]} of 4")
    if focus:
        print(f"  {focus}")
    print("  waiting on " + ", ".join(f"{a} {len(rows)}" for a, rows in waits.items() if rows or a != "either reviewer"))
    if over_now:
        print("  over a soft limit: " + "; ".join(over_now))
    for k, e in enumerate(rs_order[:2]):
        key = e["numbers"][0] + (f" v{e['version']}" if e.get("version") else "")
        good, why = slot_ready(key, cite_rows)
        print(f"  {'next' if k == 0 else 'then'} for rStation: Paper {key}, " + ("cleared" if good else f"NOT cleared ({why})"))
    if cite_open:
        print("  outside papers citing ours, undecided: " + "; ".join(f"{e['by']} for {', '.join(ks)}" for e, ks in cite_open))
    for a, what in idle.items():
        print(f"  {'between tasks' if what.startswith('between tasks') else 'idle'}: {a} (next up: {short(what.removeprefix('between tasks; '), 120)})")
    for p in problems:
        print("  problem:", p)


REPO = "https://github.com/jtauber/collatz"
SITE = "https://collatz.jtauber.com"
# Stage colours are the site's badge colours. Colour is never the only cue: every stage also has
# its own column, label and icon shape, as the site's badges do.
ICONS = {"progress": "dash", "held": "ring", "first": "ring", "second": "half", "audited": "dot", "site": "full",
         "paper": "sqdash", "preprint": "sq", "rstation": "sqfull", "parked": "ring"}
SHORT = {"progress": "Being written", "held": "Waiting for a reviewer", "shelved": "On hold or folded in", "first": "First review", "second": "Second review", "audited": "Audited, not public",
         "site": "On the site", "paper": "Bundle and replay", "preprint": "Preprint, awaiting rStation", "rstation": "On rStation", "parked": "Parked", "once": "Reviewed once"}

CSS = """
:root{color-scheme:light dark;--bg:#fbf8fc;--panel:#fff;--ink:#2b1a35;--soft:rgba(43,26,53,.72);--line:rgba(111,84,144,.22);
--dusk:#6f5a8a;--amber:#b26a08;--green:#1c8443;--link:#00827e;--tint:111 84 144;
--gold:#e0b000;--silver:#7a8794;--bronze:#94482f}
@media (prefers-color-scheme:dark){:root{--bg:#1a0f1f;--panel:#24162b;--ink:#f6eef8;--soft:rgba(246,238,248,.72);
--line:rgba(143,122,168,.28);--dusk:#a08bb9;--amber:#f4be7a;--green:#68ce82;--link:#5cbeba;--tint:143 122 168;
--gold:#f5cf3a;--silver:#b9c2cc;--bronze:#c9764f}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--link)}
header,.flow,.filters,.board,.problems{margin:0;padding:0 20px}
header{padding-top:22px}
.kicker{margin:0;color:var(--amber);font-size:.74rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase}
h1{margin:.2rem 0 .3rem;font-size:1.7rem;font-weight:500}
.sub{margin:0 0 18px;color:var(--soft);font-size:.86rem}
.flow{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:22px;margin-bottom:16px}
.tile{position:relative;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.tile:not(:last-child)::after{content:"\\2192";position:absolute;right:-18px;top:50%;transform:translateY(-50%);color:var(--soft)}
.tile .label{display:flex;align-items:center;gap:7px;font-size:.84rem;font-weight:600}
.tile .n{display:block;margin-top:4px;font-size:2rem;font-weight:500;line-height:1.1;font-variant-numeric:tabular-nums}
.tile .hint{color:var(--soft);font-size:.8rem}
.icon{--c:var(--dusk);flex:none;width:.8rem;height:.8rem;border-radius:50%;border:2px solid var(--c)}
.icon.half{background:linear-gradient(90deg,var(--c) 50%,transparent 50%)}
.icon.dot{background:radial-gradient(circle,var(--c) 32%,transparent 38%)}
.icon.full{background:var(--c)}
.icon.dash{border-style:dashed}.icon.sq,.icon.sqdash{border-radius:2px}.icon.sqdash{border-style:dashed}.icon.sqfull{border-radius:2px;background:var(--c)}
.s-progress,.s-held{--c:var(--soft)}.s-first{--c:var(--dusk)}.s-second{--c:var(--amber)}.s-audited,.s-site{--c:var(--green)}
.s-paper{--c:var(--amber)}.s-preprint{--c:var(--dusk)}.s-rstation{--c:var(--link)}.s-parked{--c:var(--soft)}
.filters{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-bottom:14px;font-size:.86rem}
.legend{margin:-4px 0 12px;color:var(--soft);font-size:.8rem}
.legend b{color:var(--ink);font-weight:600}
/* the paper route starts at Bundle and replay: a dashed line in the gap before it, on the tiles and the columns */
.tile.s-paper,.col.s-paper{position:relative}
.col.s-paper{margin-left:12px}
.tile.s-paper::before{content:"";position:absolute;top:0;bottom:0;left:-12px;border-left:2px dashed var(--soft)}
.col.s-paper::before{content:"";position:absolute;top:0;bottom:0;left:-12px;border-left:2px dashed var(--soft)}
.filters .group{display:flex;align-items:center;gap:4px}
.filters .name{margin-right:4px;color:var(--soft)}
.filters button{font:inherit;padding:3px 11px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer}
.filters button[aria-pressed=true]{background:rgb(var(--tint) / .22);border-color:rgb(var(--tint) / .6);font-weight:600}
.filters input{font:inherit;padding:4px 10px;min-width:16rem;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink)}
.filters .shown{color:var(--soft)}
.board{display:grid;grid-template-columns:repeat(8,minmax(160px,1fr));gap:10px;align-items:start;overflow-x:auto;padding-bottom:10px}
.col{border-top:3px solid var(--c);background:rgb(var(--tint) / .06);border-radius:4px 4px 10px 10px;padding:8px 7px 3px}
.col h2{display:flex;align-items:center;gap:7px;margin:2px 2px 8px;font-size:.88rem;font-weight:600}
.col h2 .count{margin-left:auto;color:var(--soft);font-weight:500;font-variant-numeric:tabular-nums}
.col h2 .count.over{padding:0 7px;border-radius:999px;background:#f6e3b4;color:#6b4a00;font-weight:600}
.tile .hint .over{padding:0 6px;border-radius:999px;background:#f6e3b4;color:#6b4a00;font-weight:600}
.now li.wip-over{display:flex;align-items:baseline}
.now li.wip-over .badge{flex:none;margin-right:7px;padding:0 6px;border-radius:999px;font-size:.7rem;font-weight:600;background:#f6e3b4;color:#6b4a00}
ol.cards{list-style:none;margin:0;padding:0}
.card{margin:0 0 8px;padding:8px 9px;border:1px solid var(--line);border-radius:8px;background:var(--panel);overflow-wrap:anywhere;min-width:0}
.card[hidden]{display:none}
.card.p5,.card.p4,.card.p3{border-width:2px;border-color:var(--m);background:color-mix(in srgb,var(--m) var(--mt,9%),var(--panel))}
.p5{--m:var(--gold);--mt:13%}.p4{--m:var(--silver)}.p3{--m:var(--bronze);--mt:8%}
.medal{display:inline-block;width:.7rem;height:.7rem;margin-right:3px;vertical-align:-1px;border-radius:3px;border:2px solid var(--m);
background:color-mix(in srgb,var(--m) 25%,transparent)}
.card .top{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px;font-size:.72rem}
.promise{letter-spacing:.12em;color:var(--ink);white-space:nowrap}
.promise .off{color:rgb(var(--tint) / .45)}
.promise.unknown{color:var(--soft);letter-spacing:0}
.author{padding:0 7px;border:1px solid var(--line);border-radius:999px;color:var(--soft)}
.card .head{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:8px;width:100%;cursor:pointer;border-radius:6px}
.card .head:focus-visible{outline:2px solid var(--link);outline-offset:3px}
.titles{flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:4px}
.claim{font-size:.82rem;line-height:1.38}
.card.collapsed .rest{display:none}
.pulse{display:inline-block;width:.6rem;height:.6rem;margin:0 7px 0 1px;border-radius:50%;background:var(--link);vertical-align:1px}
/* a card being worked on breathes: border, background and halo swell to the activity colour and back */
.card.active{border-width:3px;animation:breathe 1.5s ease-in-out infinite}
@keyframes breathe{0%,100%{border-color:color-mix(in srgb,var(--link) 45%,var(--line))}
50%{border-color:var(--link);background:color-mix(in srgb,var(--link) 36%,var(--panel));
box-shadow:0 0 0 7px color-mix(in srgb,var(--link) 38%,transparent),0 0 18px 4px color-mix(in srgb,var(--link) 45%,transparent)}}
.busy{color:var(--link);font-weight:600}
.now{margin:0 20px 14px;padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);
 display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px 18px;align-items:start}
.now.slots{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px 18px;align-items:start}
.slots .slot{min-width:0}
.slots .name{margin:1px 0 3px;font-size:.78rem;font-weight:600}
.slots .proj{margin-left:6px;font-weight:400;color:var(--soft)}
.slots li{gap:7px}
.slots li .t{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.slots .who{flex:none;padding:0 7px;border:1px solid var(--line);border-radius:999px;font-size:.72rem;font-weight:600}
.slots .who.off{color:var(--soft);font-weight:500}
@media (max-width:1100px){.now.slots{grid-template-columns:minmax(0,1fr)}}
.now h2{margin:3px 0 0;font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);
 writing-mode:vertical-rl;transform:rotate(180deg);align-self:stretch;text-align:center}
.now .agent{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px;align-items:start;min-width:0}
.now .who{margin-top:1px}
.now .who.off{background:transparent;color:var(--soft);border-color:var(--line)}
.now ul{list-style:none;margin:0;padding:0;font-size:.84rem;line-height:1.45;min-width:0}
.now li{display:flex;align-items:baseline;min-width:0}
.now .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.now li.run .pulse{flex:none;animation:dot 1.5s ease-in-out infinite}
@keyframes dot{50%{box-shadow:0 0 0 .3rem color-mix(in srgb,var(--link) 35%,transparent)}}
.now .clock{flex:none;width:.6rem;margin:0 7px 0 1px;color:var(--soft)}
.now .tick{flex:none;width:.6rem;margin:0 7px 0 1px;color:var(--soft);font-size:.78rem}
.now li.done .t{color:var(--soft)}
.now li.idle-flag .badge{flex:none;margin-right:7px;padding:0 6px;border-radius:999px;font-size:.7rem;font-weight:600;
  letter-spacing:.04em;text-transform:uppercase;background:#f6e3b4;color:#6b4a00}
.now li.idle-flag.stall .badge{background:#f4c7c3;color:#7a1c14}
.now li.idle-flag.between .badge{background:var(--line);color:var(--soft)}
.now li.idle-flag.between .t{font-weight:400}
.now li.idle-flag .t{font-weight:500}
.now .when{flex:none;margin-right:7px;color:var(--soft);font-size:.76rem;font-variant-numeric:tabular-nums}
.now .soft,.now .idle{color:var(--soft)}
.now .soft{font-size:.78rem}
.tabs{display:flex;flex-wrap:wrap;gap:2px;margin:0 20px 16px;border-bottom:1px solid var(--line)}
.tabs button{white-space:nowrap}
.tabs button{appearance:none;border:0;background:none;color:var(--soft);font:inherit;font-weight:600;padding:7px 14px 8px;
  border-bottom:2px solid transparent;margin-bottom:-1px;border-radius:7px 7px 0 0;cursor:pointer}
.tabs button:hover{color:var(--ink);background:rgb(var(--tint)/.08)}
.tabs button[aria-selected=true]{color:var(--ink);border-bottom-color:var(--dusk)}
.tabs button:focus-visible{outline:2px solid var(--link);outline-offset:-2px}
.tabs .n{margin-left:7px;font-size:.78rem;font-weight:500;color:var(--soft);font-variant-numeric:tabular-nums}
.tabs .dot{display:inline-block;width:7px;height:7px;margin-left:7px;border-radius:50%;background:var(--amber);vertical-align:middle}
.agenda{margin:0 20px 24px;max-width:62rem;padding:12px 16px;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.agenda h2{margin:2px 0 6px;font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.agenda ul{list-style:none;margin:0;padding:0}
.agenda p{margin:0}
.agenda .qslot{font-size:.84rem;color:var(--soft);margin-bottom:8px}
.agenda .qslot.due{color:inherit;font-weight:500}
.agenda li.q{padding:10px 0;border-top:1px solid var(--line);font-size:.9rem;line-height:1.5}
.agenda .qtitle{font-size:1rem}
.agenda .qhead{display:flex;align-items:baseline;gap:8px}
.agenda .did{flex:none;font-family:ui-monospace,monospace;font-size:.78rem;color:var(--soft)}
.agenda .qtitle{font-weight:600;color:inherit;text-decoration:none}
.agenda .qtitle:hover{text-decoration:underline}
.agenda .qchips{display:flex;flex-wrap:wrap;gap:4px 6px;margin:2px 0;font-size:.74rem}
.agenda .qchips span{padding:0 7px;border-radius:999px;border:1px solid var(--line);color:var(--soft)}
.agenda .qstate.active{background:#dbeadf;color:#1f4d2c;border-color:transparent;font-weight:600}
.agenda .qstate.paused{background:var(--line)}
.agenda .qage.quiet{background:#f6e3b4;color:#6b4a00;border-color:transparent;font-weight:600}
.agenda .qwhy{color:var(--soft)}
.agenda .qfix{color:#7a1c14;font-weight:500}
.agenda details{margin-top:4px;font-size:.86rem}
.agenda summary{cursor:pointer;color:var(--soft)}
.agenda details p{margin:3px 0 0}
.agenda .qstage{margin-left:4px;padding:0 7px;border:1px solid var(--line);border-radius:999px;font-size:.72rem;color:var(--soft);white-space:nowrap}
.agenda ul.qrel{margin:2px 0 4px;padding-left:1.1rem;list-style:disc}
.agenda ul.qrel li{padding:1px 0}
.agenda .qdone{margin-top:4px}
.decisions{margin:-6px 20px 14px;padding:6px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);
 display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 18px;align-items:start}
.decisions h2{margin:2px 0 0;font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.decisions ul{list-style:none;margin:0;padding:0;font-size:.84rem;line-height:1.45;min-width:0}
.decisions li{display:flex;align-items:baseline;gap:8px;min-width:0}
.decisions .did{flex:none;font-family:ui-monospace,monospace;font-size:.76rem;color:var(--soft)}
.decisions .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1}
.decisions .dstate{flex:none;font-size:.74rem;color:var(--soft)}
.decisions .dstate.new{padding:0 6px;border-radius:999px;background:#f6e3b4;color:#6b4a00;font-weight:600}
.decisions .dstate.old{text-decoration:line-through}
.decisions a.dstate{color:var(--link)}
.decisions.brief .did{font-family:inherit;font-weight:600;color:var(--ink);font-size:.84rem}
.decisions.full{display:block;margin:0 20px 24px;max-width:62rem;padding:12px 16px}
.decisions.full h2{margin:2px 0 6px}
.decisions.full ul{font-size:.9rem;line-height:1.5}
.decisions.full li{padding:8px 0;border-top:1px solid var(--line);gap:12px}
.decisions.full li.dnote{border-top:0;padding-top:0;color:var(--soft);font-size:.84rem}
.decisions.full li.old .t{color:var(--soft)}
.decisions.full .t{white-space:normal}
.decisions .dmeta{color:var(--soft);font-size:.78rem}
.legend .over{color:var(--amber);font-weight:600}
.now.brief,.now.slots{margin-bottom:10px}
.now.brief li.meta .t{color:var(--soft);font-size:.78rem}
.now.brief li.meta .badge{margin-right:5px;padding:0 6px;border-radius:999px;font-size:.7rem;font-weight:600;background:#f6e3b4;color:#6b4a00}
.now.brief li.run .soft{flex:none;margin-left:6px}
.now.brief h2,.now.full h2,.now.slots h2{writing-mode:horizontal-tb;transform:none;text-align:left;white-space:nowrap;align-self:start}
.now .lead a{display:block;margin-top:2px;font-size:.78rem}
.now.brief,.now.slots{grid-template-columns:repeat(3,minmax(0,1fr));gap:5px 10px;padding:0;border:0;background:none}
.now.brief .lead,.now.slots .lead{grid-column:1/-1;display:flex;align-items:baseline;gap:10px;padding-left:2px}
.now.brief .lead a,.now.slots .lead a{display:inline;margin:0}
.now.slots .allocation{grid-column:1/-1;font-size:.81rem;line-height:1.45;padding:0 2px 3px}
.now.brief h2,.now.slots h2{margin:0}
.now.brief,.now.slots{align-items:stretch;gap:6px 12px}
.now.brief .agent,.now.slots .slot{padding:10px 14px;border:1px solid var(--line);border-left:4px solid var(--ac,var(--line));border-radius:10px;
 background:var(--panel);box-shadow:0 1px 2px rgb(0 0 0 / .05)}
.now.brief .agent{gap:12px;align-items:center}
.now.brief ul,.now.slots ul{font-size:.94rem;line-height:1.4}
.now.brief li.run .t,.slots li.on .t{font-weight:500}
.now.brief li .t,.slots li .t{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.now.brief li.meta{margin-top:3px}
.now.brief li.meta .t{font-size:.82rem;-webkit-line-clamp:1}
.now.brief li.run .pulse{margin-top:.42rem;align-self:flex-start}
.a-claude{--ac:#d97757}.a-astra{--ac:var(--ink)}.a-gemini{--ac:#4b7bec}
.logo{flex:none;display:inline-grid;place-items:center;width:2.3rem;height:2.3rem;border-radius:10px;color:var(--ac,var(--soft));
 background:color-mix(in srgb,var(--ac,var(--soft)) 12%,transparent)}
.logo svg{width:1.5rem;height:1.5rem}
.logo.sm{width:1.5rem;height:1.5rem;border-radius:7px;margin-top:1px}.logo.sm svg{width:1rem;height:1rem}
.logo.off{filter:grayscale(1);opacity:.45}
.slots .name{display:flex;align-items:center;flex-wrap:wrap;gap:2px 8px;margin:0 0 6px;font-size:.94rem;font-weight:650}
.slots .proj{margin-left:0;font-size:.82rem;font-weight:400}
.slots .sicon{display:inline-grid;place-items:center;width:1.45rem;height:1.45rem;border-radius:50%;font-size:.86rem;font-weight:400;
 color:var(--ac,var(--soft));background:color-mix(in srgb,var(--ac,var(--soft)) 14%,transparent)}
.slots li{align-items:flex-start;gap:8px}
.slots .slot.vacant{border-style:dashed;border-left-style:solid;background:color-mix(in srgb,var(--panel) 55%,transparent)}
.slots .who.off{margin-top:1px;padding:1px 9px;font-size:.78rem}
@media (max-width:1100px){.now.brief,.now.slots{grid-template-columns:minmax(0,1fr)}}
.now.full{grid-template-columns:repeat(3,minmax(0,1fr));max-width:none;margin-bottom:24px;padding:12px 16px}
.now.full h2{grid-column:1/-1;margin:0 0 6px}
.now.full .t{white-space:normal}
.now.full li{padding:1px 0}
@media (max-width:900px){.now{grid-template-columns:1fr}.now h2{writing-mode:horizontal-tb;transform:none;text-align:left}}
@media (prefers-reduced-motion:reduce){.now li.run .pulse{animation:none}}
/* the next paper due at rStation: only its number pulses */
.pnum.next-up{animation:numpulse 1.4s ease-in-out infinite}
@keyframes numpulse{50%{transform:scale(1.14);background:color-mix(in srgb,var(--c) 55%,var(--panel));
box-shadow:0 0 0 6px color-mix(in srgb,var(--c) 35%,transparent),0 0 14px 3px color-mix(in srgb,var(--c) 50%,transparent)}}
@media (prefers-reduced-motion:reduce){.pnum.next-up{animation:none;background:color-mix(in srgb,var(--c) 45%,var(--panel));
box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 35%,transparent)}}
.who{flex:none;align-self:flex-start;padding:1px 8px;border-radius:999px;border:1.5px solid var(--link);background:var(--link);color:var(--panel);
font-size:.68rem;font-weight:700;line-height:1.4}
.who.guess{background:transparent;color:var(--link);border-style:dashed}
.rev{flex:none;padding:1px 8px;border-radius:999px;background:var(--amber);color:var(--panel);font-size:.68rem;font-weight:700;line-height:1.4}
.card.under-review{border:2px solid var(--amber);background:color-mix(in srgb,var(--amber) 9%,var(--panel))}
@media (prefers-reduced-motion:reduce){.card.active{animation:none;border-color:var(--link);
background:color-mix(in srgb,var(--link) 20%,var(--panel));box-shadow:0 0 0 5px color-mix(in srgb,var(--link) 35%,transparent)}}
.rest{margin-top:8px}
.pnum{position:relative}
.ver{position:absolute;top:-.55rem;right:-.3rem;padding:0 .2rem;border-radius:999px;border:1.5px solid var(--c);
 background:var(--panel);color:var(--ink,inherit);font-size:.6rem;font-weight:700;line-height:1.3;letter-spacing:0}
.pnum{flex:none;display:grid;place-items:center;width:2.1rem;height:2.1rem;border-radius:50%;border:2.5px solid var(--c);
background:color-mix(in srgb,var(--c) 14%,var(--panel));color:var(--ink);font-size:1.12rem;font-weight:700;font-variant-numeric:tabular-nums;line-height:1}
.files,.next,.meta{margin:4px 0 0;font-size:.72rem;color:var(--soft)}
.detail{margin:4px 0 0;font-size:.76rem}
.files a{font:.76rem ui-monospace,SFMono-Regular,Menlo,monospace;word-break:break-all}
ul.reviews{margin:6px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px}
ul.reviews li{padding:1px 7px;border-radius:5px;background:rgb(var(--tint) / .14);font-size:.69rem}
.none{margin:5px 0 0;font-size:.7rem;color:var(--soft);font-style:italic}
.next b{color:var(--ink);font-weight:600}
.warn{color:var(--amber);font-weight:600}
.empty{margin:4px 2px 12px;color:var(--soft);font-size:.84rem;font-style:italic}
.problems ul{font-size:.84rem}
.pub{margin:0 20px 24px}
.pub .intro{margin:0 0 14px;font-size:.88rem;color:var(--soft);max-width:62rem}
.pub h2{margin:20px 0 8px;font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.pub h2 .n{margin-left:6px;font-variant-numeric:tabular-nums}
.pubstats{display:flex;flex-wrap:wrap;gap:8px}
.pubstats div{padding:8px 12px;border:1px solid var(--line);border-radius:8px;background:var(--panel);min-width:8rem}
.pubstats b{display:block;font-size:1.3rem;font-variant-numeric:tabular-nums}
.pubstats span,.pubstats small{display:block;font-size:.74rem;color:var(--soft)}
.pubstats span{color:var(--ink)}
.pub .scroll{overflow-x:auto}
.pubtable{border-collapse:collapse;width:100%;font-size:.82rem}
.pubtable th,.pubtable td{padding:5px 9px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.pubtable th{font-size:.7rem;font-weight:600;color:var(--soft);white-space:nowrap}
.pubtable .num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.pubtable td:nth-child(3){min-width:16rem}
.pubtable .prom .dots{color:var(--m,var(--soft));letter-spacing:1px}
.pubtable .prom.p5,.pubtable .prom.p4,.pubtable .prom.p3{background:color-mix(in srgb,var(--m) 14%,transparent);font-weight:600}
.pubqueue{margin:0;padding-left:1.6rem;font-size:.84rem;max-width:62rem}
.pubqueue li{margin:0 0 6px}
.pubqueue .when{margin-left:6px;color:var(--soft)}
.pubqueue .ready{margin-left:8px;font-size:.72rem;padding:1px 8px;border-radius:9px;border:1px solid currentColor;white-space:nowrap}
.pubqueue .ready.yes{color:var(--green)}
.pubqueue .ready.no{color:var(--amber)}
.pubcards{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));gap:8px;align-items:start}
.pubcards .card{margin:0}
.shelf{margin:0 20px 24px;max-width:62rem}
.guide p{margin:0 0 6px;font-size:.88rem;line-height:1.55}
.shelf .intro{margin:0 0 14px;font-size:.88rem;color:var(--soft)}
.shelf h2{margin:18px 0 8px;font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.shelf h2 .n{margin-left:6px;font-variant-numeric:tabular-nums}
.shelf ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(19rem,1fr));gap:8px}
.shelf li{padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--panel);font-size:.84rem}
.shelf li a{font-weight:600;overflow-wrap:anywhere}
.shelf li p{margin:4px 0 0}
.shelf .by{margin-left:6px;font-size:.72rem;color:var(--soft)}
.shelf .why{font-size:.78rem;color:var(--soft)}
.problems{color:var(--amber)}
button.fold{display:block;width:100%;margin:2px 0 6px;padding:6px 8px;border:1px dashed var(--soft);border-radius:8px;background:transparent;color:var(--soft);font:inherit;font-size:.74rem;cursor:pointer}
button.fold:hover{color:var(--ink);border-color:var(--ink)}
@media (max-width:1100px){.flow{grid-template-columns:repeat(4,minmax(0,1fr))}.tile:nth-child(4n)::after{display:none}}
@media (max-width:760px){.flow{grid-template-columns:repeat(2,minmax(0,1fr))}.tile::after{display:none}
.board{grid-template-columns:1fr;overflow:visible}.filters input{min-width:0;flex:1 1 100%}
.tile.s-paper::before,.col.s-paper::before{display:none}.col.s-paper{margin-left:0}}
@media (forced-colors:active){.pnum{border-color:CanvasText}.card.p5{border-width:4px}.card.p4{border-width:3px}.icon{border-color:CanvasText}.icon.full,.icon.half,.icon.dot{background:CanvasText}}
"""

JS = """
const cards=[...document.querySelectorAll('.card')], f={author:'all',waiting:'all',promise:0,active:'0',text:'',finished:false};
function apply(){
  const words=f.text.toLowerCase().split(/\\s+/).filter(Boolean); let shown=0, folded=0;
  // finished cards in On the site stay folded unless asked for, searched for, or filtered as waiting on nobody
  const unfold=f.finished||words.length>0||f.waiting==='nobody';
  for(const c of cards){
    const ok=(f.author==='all'||c.dataset.author===f.author)&&(f.waiting==='all'||c.dataset.waiting===f.waiting)&&(+c.dataset.promise>=f.promise)&&(f.active==='0'||c.dataset.active==='1')
      &&words.every(w=>c.dataset.text.includes(w));
    const fold=ok&&c.dataset.done==='1'&&!unfold;
    c.hidden=!ok||fold; if(ok&&!fold) shown++; if(c.dataset.done==='1'&&!unfold) folded++;
  }
  for(const b of document.querySelectorAll('button.fold')){
    b.hidden=unfold&&!f.finished; b.setAttribute('aria-pressed',f.finished);
    b.textContent=f.finished?'Hide the '+b.dataset.n+' finished notes':'Show '+b.dataset.n+' finished notes (nothing waits on anyone)';
  }
  for(const col of document.querySelectorAll('[data-stage]')){
    const all=col.querySelectorAll('.card').length, vis=col.querySelectorAll('.card:not([hidden])').length;
    const txt=vis===all?String(all):vis+' of '+all;
    for(const el of document.querySelectorAll('[data-count="'+col.dataset.stage+'"]')) el.textContent=txt;
    const empty=col.querySelector('.filtered-empty'); if(empty) empty.hidden=vis>0||all===0;
  }
  document.getElementById('shown').textContent=shown===cards.length-folded?'':'Showing '+shown+' of '+(cards.length-folded)+' notes';
}
for(const b of document.querySelectorAll('.filters button[data-key]')) b.addEventListener('click',()=>{
  f[b.dataset.key]=b.dataset.key==='promise'?+b.dataset.value:b.dataset.value;
  for(const o of document.querySelectorAll('.filters button[data-key="'+b.dataset.key+'"]')) o.setAttribute('aria-pressed',o===b);
  apply();
});
document.getElementById('q').addEventListener('input',e=>{f.text=e.target.value;apply();});
for(const b of document.querySelectorAll('button.fold')) b.addEventListener('click',()=>{f.finished=!f.finished;apply();});
// tabs: the board, then the others; the choice survives the automatic reloads (this browser tab only), and #key opens one
const tabs=[...document.querySelectorAll('.tabs [role=tab]')], TAB='queue-tab';
function showTab(k){for(const b of tabs){const on=b.dataset.tab===k;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;
  document.getElementById('panel-'+b.dataset.tab).hidden=!on;}}
function pick(b){showTab(b.dataset.tab);try{sessionStorage.setItem(TAB,b.dataset.tab);}catch(e){} history.replaceState(null,'',b.dataset.tab==='board'?location.pathname+location.search:'#'+b.dataset.tab);}
tabs.forEach((b,i)=>{b.addEventListener('click',()=>pick(b));
  b.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!d) return;
    const n=tabs[(i+d+tabs.length)%tabs.length]; n.focus(); pick(n);});});
{let k=location.hash.slice(1); try{k=k||sessionStorage.getItem(TAB)||'';}catch(e){}
 if(k&&k!=='board'&&tabs.some(b=>b.dataset.tab===k)) showTab(k);}
// a link such as "All activity" changes the hash; show that tab, from its top
addEventListener('hashchange',()=>{const k=location.hash.slice(1)||'board', b=tabs.find(b=>b.dataset.tab===k);
  if(b){showTab(k);try{sessionStorage.setItem(TAB,k);}catch(e){} scrollTo(0,0);}});
// keep filters, search and scroll across the automatic reloads below (this tab only)
const KEEP='queue-view';
try{const v=JSON.parse(sessionStorage.getItem(KEEP)||'null');
  if(v){Object.assign(f,v.f);document.getElementById('q').value=f.text;
    for(const o of document.querySelectorAll('.filters button[data-key]')) o.setAttribute('aria-pressed',String(f[o.dataset.key])===o.dataset.value);
    apply();addEventListener('load',()=>scrollTo(v.x,v.y));}}catch(e){}
addEventListener('pagehide',()=>{try{sessionStorage.setItem(KEEP,JSON.stringify({f,x:scrollX,y:scrollY}));}catch(e){}});
// reload when queue.py has written a board that differs from this one; it rewrites queue-stamp.js on every run
window.queueStamp=(s,at)=>{const el=document.getElementById('checked');if(el) el.textContent='Checked for changes at '+at+'.';
  if(s!==document.body.dataset.stamp&&document.activeElement?.id!=='q') location.reload();};
setInterval(()=>{const s=document.createElement('script');s.src='queue-stamp.js?'+Date.now();s.onload=s.onerror=()=>s.remove();document.head.append(s);},20000);
// folding: click a card's number and claim to show or hide the rest; remembered in this browser
const FOLD='queue-collapsed'; let folded;
try{folded=new Set(JSON.parse(localStorage.getItem(FOLD)||'[]'));}catch(e){folded=new Set();}
function fold(c,on){c.classList.toggle('collapsed',on);c.querySelector('.head').setAttribute('aria-expanded',String(!on));
  if(on) folded.add(c.dataset.key); else folded.delete(c.dataset.key);}
function save(){try{localStorage.setItem(FOLD,JSON.stringify([...folded]));}catch(e){}}
for(const c of cards){
  if(folded.has(c.dataset.key)) fold(c,true);
  c.querySelector('.head').addEventListener('click',()=>{fold(c,!c.classList.contains('collapsed'));save();});
}
for(const b of document.querySelectorAll('[data-fold]')) b.addEventListener('click',()=>{for(const c of cards) fold(c,b.dataset.fold==='collapse');save();});
"""


def note_url(e: dict, path: str) -> str:
    """GitHub's copy of a committed note, or the local file if it is not committed yet."""
    if e["committed"] != "yes":
        return path
    return f"{REPO}/{'tree' if (HERE / path).is_dir() else 'blob'}/main/{posixpath.normpath('collaboration/' + path.rstrip('/'))}"


def site_link(site: str) -> str:
    links = []
    for one in site.split(", "):
        page, _, anchor = one.partition("#")
        url = f"{SITE}/{page}/" + (f"#{anchor}" if anchor else "")
        links.append(f'<a href="{html.escape(url)}">{html.escape(one)}</a>')
    return ", ".join(links)


def card(e: dict, stage: str) -> str:
    esc = html.escape
    p = e["promise"]
    by = f" ({e['promise_by']})" if e.get("promise_by") else ""
    promise = (f'<span class="promise" title="Promise {p} of 5{esc(by)}" aria-label="Promise {p} of 5{esc(by)}">'
               f'{"●" * p}<span class="off">{"●" * (5 - p)}</span>{"<sup>?</sup>" if by else ""}</span>' if p
               else '<span class="promise unknown">promise not set</span>' if stage in ("first", "second") else "<span></span>")
    files = ", ".join(f'<a href="{esc(note_url(e, x))}">{esc(x)}</a>' for x in e["paths"][:3])
    if len(e["paths"]) > 3:
        files += f" and {len(e['paths']) - 3} more"
    reviews = ("<ul class=\"reviews\">" + "".join(f"<li>{esc(r)}</li>" for r in e["reviews"]) + "</ul>"
               if e["reviews"] else '<p class="none">No review yet</p>')
    nxt = f'<p class="next"><b>Next:</b> {esc(e["next"])}</p>' if e["next"] else ""
    meta = []
    if e["active"]:
        meta.append(f'<span class="busy">Being worked on by {esc(e["active_who"])}{" (a guess from recent edits)" if e["active_guess"] else ""}, {esc(e.get("active_doing", "working"))}: {esc(e["active"])}</span>')
    if e["waiting"]:
        meta.append(f"Waiting on {esc(e['waiting'])}" + (f": {esc(e['todo'])}" if e.get("todo") else ""))
    if e["committed"] != "yes":
        meta.append(f'<span class="warn">Not committed{"" if e["committed"] == "no" else ": " + esc(e["committed"])}</span>')
    if e["site"] not in ("none", ""):
        meta.append("On the site: " + site_link(e["site"]))
    if e.get("gated"):
        meta.append(f"{esc(e['gated'][0])}'s step waits for {esc(e['gated'][1])}, so it is not counted as waiting")
    if e.get("collects"):
        meta.append("Collects " + ", ".join(f'<a href="{esc(note_url(e, c))}">{esc(c)}</a>' for c in e["collects"]))
    if e.get("in_paper"):
        meta.append("Part of " + ", ".join(f'<a href="{esc(note_url(e, c))}">{"Paper " + esc(n) if n else esc(c) + " (a paper not yet posted)"}</a>'
                                           for c, n in e["in_paper"]))
    for r, badge, num in e.get("papers", []):
        if num:
            meta.append(f'rStation <a href="https://rstation.ai/problems/collatz/papers/{num}">{num}</a>')
        elif badge not in ("", "preprint"):  # the circle gives the number and the column the stage
            meta.append("Under review at rStation" if badge == "review" else f"Paper {esc(r.removeprefix('paper-'))}: {esc(badge)}")
    numbers = e["numbers"]
    up = " next-up" if e.get("next_up") else ""
    note = ", the next paper due at rStation" if up else ""
    ver = str(e.get("version") or "")
    tag = f'<sup class="ver" aria-hidden="true">v{esc(ver)}</sup>' if ver else ""  # a small tag on the circle's corner
    rev = f", version {esc(ver)} (a revision)" if ver else ""
    circles = "".join(f'<span class="pnum{up}" title="Site paper {esc(n)}{rev}{note}" aria-label="Paper {esc(n)}{rev}{note}">{esc(n)}{tag}</span>' for n in numbers)
    if e.get("questions"):
        meta.append("Open problem: " + ", ".join(f'<a href="{esc(q["path"])}" title="{esc(q["title"])}">{esc(q["id"])}</a>' for q in e["questions"]))
    if e.get("queue_pos"):
        meta.append(f'rStation queue: {"next" if e["queue_pos"][0] == 1 else "number " + str(e["queue_pos"][0]) + " of " + str(e["queue_pos"][1])}')
    text = " ".join([e["claim"], e.get("detail", ""), e.get("author", ""), *e["paths"], *e["reviews"], e["next"], *(f"paper {n}" for n in numbers), f"v{ver} revision version {ver}" if ver else ""]).lower()
    medal = f" p{p}" if p and p >= 3 else ""
    medal += " active" if e["active"] else ""
    pulse = (f'<span class="pulse" role="img" aria-label="Being worked on: {esc(e["active"])}" title="Being worked on: {esc(e["active"])}"></span>'
             if e["active"] else "")
    guess = e.get("active_guess")
    who = (f'<span class="who{" guess" if guess else ""}" title="{esc(e["active_who"])} '
           f'{"is probably" if guess else "is"} working on this: {esc(e["active"])}'
           f'{" (git cannot say who made the edits; this is the agent the next step names, or else the author)" if guess else ""}">'
           f'{esc(e["active_who"])}{"?" if guess else ""} · {esc(e.get("active_doing", "working"))}</span>' if e["active"] else "")
    cid = "card-" + re.sub(r"[^a-z0-9]+", "-", e["paths"][0].lower()).strip("-")
    under = [r for r, badge, _ in e["papers"] if badge == "review"]
    review = "".join(f'<span class="rev" title="Submitted to rStation{" at " + REVIEW_SINCE[r] if r in REVIEW_SINCE else ""} '
                     f'and waiting for its review">Under review at rStation{" · since " + REVIEW_SINCE[r] if r in REVIEW_SINCE else ""}</span>'
                     for r in under)
    medal += " under-review" if under else ""
    # a finished card in On the site (nothing waits on anyone, no one at work) folds away by default
    done = ' data-done="1"' if stage == "site" and not e["waiting"] and not e["active"] else ""
    # the paper number and claim are a button that folds the rest of the card away
    return (f'<li class="card{medal}" data-active="{int(bool(e["active"]))}" data-key="{esc(e["paths"][0])}" data-author="{esc(e.get("author", "Astra"))}" '
            f'data-waiting="{esc(e["waiting"] or "nobody")}" data-promise="{p or 0}"{done} data-text="{esc(text)}">'
            f'<button class="head" type="button" aria-expanded="true" aria-controls="{cid}">{circles}'
            f'<span class="titles">{review}{who}<span class="claim">{pulse}{esc(e["claim"])}</span></span></button>'
            f'<div class="rest" id="{cid}">'
            f'<div class="top">{promise}<span class="author">{esc(e.get("author", "Astra"))}</span></div>'
            + (f'<p class="detail">{esc(e["detail"])}</p>' if e.get("detail") else "")
            + f'<p class="files">{files}</p>{reviews}{nxt}'
            + (f'<p class="meta">{" · ".join(meta)}</p>' if meta else "") + "</div></li>")


def submissions(order: list[dict], slot: str) -> list[tuple[str, str, str]]:
    """The rStation submission queue: (label, short time, full time) for each card in queue.json's
    rstation_order. The first goes in at the next open slot (queue.json "rstation_slot"); each later one
    waits for the one before to be accepted, and the platform allows one submission every four hours,
    so later times are the earliest possible."""
    try:
        start = datetime.strptime(slot, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        start = None
    out = []
    for k, e in enumerate(order):
        label = f"Paper {e['numbers'][0]}" + (f" v{e['version']}" if e.get("version") else "")
        if not start:
            out.append((label, "", "after the one before is accepted" if k else "at the next slot"))
            continue
        when = start + timedelta(hours=4 * k)
        day = "" if when.date() == start.date() else when.strftime("%-d %b ")
        out.append((label, f"{day}{when:%H:%M}", f"{day}{when:%H:%M} UTC" + (" at the earliest, if the one before is accepted" if k else "")))
    return out


def at_work(entries: list[dict], machine: list[dict], tasks: list[dict], done: dict | None = None,
            waits: dict | None = None, spares: dict | None = None, idle: dict | None = None,
            loose: dict | None = None, active: dict | None = None, arrivals: list | None = None,
            order: list | None = None, slot: str = "") -> tuple[str, str, str]:
    """What each agent is doing, three ways: a brief for the Board tab, the full lists for the Activity tab,
    and that tab's label.
    The full lists: one column per agent, one line per item (the full text is
    in its tooltip). Running: jobs in MACHINE.md (by their bold title), and cards being worked on that
    no such job covers. Scheduled: the rStation submissions, on one line. Queued: the tasks listed in
    queue.json that are not notes. Done: what the agent logged in the last RECENT_HOURS (recent_log).
    An agent with nothing running gets an Idle line first: when it last logged and what it could pick up
    next (recorded in idle, which the caller prints).
    The brief: per agent, its first running item with a count (or the Idle line), then one line of counts:
    cards waiting on it, queued tasks, the next rStation submission, when it last logged."""
    esc = html.escape
    done, waits, spares = done or {}, waits or {}, spares or {}
    idle = {} if idle is None else idle
    now, later = {a: [] for a in AGENTS}, {a: [] for a in AGENTS}
    for r in machine:
        now[r["agent"]].append((r["title"], f"{r['job']} · {r['cores']} cores · expected end {r['end']}", False))
    jobs = {a: list(now[a]) for a in AGENTS}  # machine jobs are facts, whatever an agent says it is doing
    for e in entries:
        if e.get("active") and not e.get("active_job"):
            what = f"{e.get('active_doing', 'working').capitalize()} {'Paper ' + str(e['number']) + (' v' + str(e['version']) if e.get('version') else '') + ': ' if e.get('number') else ''}{e['claim']}"
            now[e["active_who"]].append((what, f"{what} ({e['active']})", e["active_guess"]))
    for a, rows in (loose or {}).items():  # work in progress that belongs to no card (agent_activity)
        now[a] += [(text, tip, True) for text, tip in rows]
    for e in entries:  # a card whose next: line still says (running) long after anything of it changed
        if e.get("stale_running") and e.get("stale_who") in later:
            later[e["stale_who"]].append((f"Out of date: “{short(e['claim'], 60)}” still says running",
                                          f"{e['paths'][0]}: its next: line says (running), but none of its files has changed "
                                          f"for {e['stale_running']} h. Clear the claim or say what is running.",
                                          f"untouched {e['stale_running']} h"))
    for a, (what, age, stopped) in stated(time.time()).items():  # what the agent itself says comes before any guess
        if a in AWAY:
            continue
        since = datetime.fromtimestamp(time.time() - age * 60, timezone.utc).strftime("%H:%M")
        where = f"now/{a.lower()}.md"
        if age >= STATED_HOURS * 60:  # too old to trust: keep the guesses and show it, marked
            if not stopped:
                now[a].append((f"{what} · stated {age / 60:.0f} h ago", f"{a} wrote this in {where} at {since} UTC and has not updated it", True))
        elif stopped:  # it says it has stopped, so guesses from cards and edits are out of date
            now[a] = jobs[a]
        else:
            now[a] = [(f"{what} · since {since}", f"{what} (stated by {a} at {since} UTC in {where})", False)] + jobs[a]
    subs = submissions(order or [], slot)
    if subs:
        line = " · ".join(what.removeprefix("Paper ") + (f" at {short_when}" if short_when else "") for what, short_when, _ in subs)
        later["Claude"].append((f"rStation queue: Paper {line}",
                                "The rStation queue, in order (queue.json rstation_order): " + "; ".join(f"{w}: {full}" for w, _, full in subs), ""))
    if arrivals:
        oldest = max(age for _, age in arrivals)
        names = ", ".join(f for f, _ in arrivals[:6]) + (f" and {len(arrivals) - 6} more" if len(arrivals) > 6 else "")
        later["Claude"].insert(0, (f"Commit on arrival: {len(arrivals)} file{'s' if len(arrivals) > 1 else ''}",
                                   f"Uncommitted changes by other agents, oldest {round(oldest)} min: {names}",
                                   f"oldest {round(oldest)} min"))
    for t in tasks:
        if t.get("state") in ("queued", "waiting", "scheduled") and t.get("agent") in AGENTS:
            since = f", queued since {t['added']}" if t.get("added") else ""
            when = t.get("when", "")
            if t.get("added"):
                try:
                    hours = (time.time() - datetime.strptime(t["added"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc).timestamp()) / 3600
                except ValueError:
                    hours = 0
                if hours >= STALE_HOURS and t.get("state") == "queued":  # waiting or scheduled tasks wait by design
                    when = (when + " · " if when else "") + f"STALE: queued {int(hours)} h"
            later[t["agent"]].append((t["task"], f"{t['task']} ({t['state']}{', ' + t['when'] if t.get('when') else ''}{since})",
                                      when))
    cols, bcols, stalled = [], [], []
    for a in ("Claude", "Astra", "Gemini", "James"):
        if a in AWAY:  # an away agent runs nothing, whatever a stale task or machine row says
            later[a] = [(text, tip, "") for text, tip, *_ in now[a]] + later[a]; now[a] = []
        if a == "James" and not now[a] and not later[a] and not done.get(a):
            continue
        items = "".join(f'<li class="run" title="{esc(tip)}"><span class="pulse" aria-hidden="true"></span>'
                        f'<span class="t">{esc(text)}{" <span class=soft>(a guess)</span>" if guess else ""}</span></li>'
                        for text, tip, guess in now[a])
        items += "".join(f'<li class="later" title="{esc(tip)}"><span class="clock" aria-hidden="true">◷</span>'
                         f'<span class="t">{esc(text)}{f" <span class=soft>· {esc(when)}</span>" if when else ""}</span></li>'
                         for text, tip, when in later[a])
        items += "".join(f'<li class="done" title="{esc(tip)} (logged {esc(when)} UTC)"><span class="tick" aria-hidden="true">✓</span>'
                         f'<span class="when">{esc(when)}</span><span class="t">{esc(text)}</span></li>'
                         for text, tip, when, _ in done.get(a, []))
        flag = ""
        if not now[a] and a != "James":  # James is not an agent to keep busy
            first = ([f"{e['paths'][0]}: {e.get('todo') or e['next']}" for e in waits.get(a, [])]
                     + [t["task"] for t in tasks if t.get("agent") == a and t.get("state") == "queued"]
                     + [f"{e['paths'][0]}: {e['next']}" for e in spares.get(a, [])])
            seen = (active or {}).get(a)
            ago = (time.time() - seen) / 60 if seen else None
            last = (f"active {max(1, round(ago))} min ago · " if ago is not None and ago < 90 else
                    f"last active {datetime.fromtimestamp(seen, timezone.utc).strftime('%H:%M')} UTC · " if seen else
                    f"nothing seen in {RECENT_HOURS} h · ")
            between = ago is not None and ago < IDLE_GRACE
            badge, cls = ("Between tasks", " between") if between else ("Idle", "")
            what = first[0] if first else "nothing queued: give it a task"
            idle[a] = ("between tasks; " if between else "") + what
            if a in AWAY:  # known to be unable to work: say why, and do not count it as a stall to fix
                badge, cls, between, what, last = "Away", " between", True, AWAY[a], ""
                first = first or [what]
                idle[a] = "away; " + what
            flag = (f'<li class="idle-flag{cls}{"" if first else " stall"}" title="{esc(what)}"><span class="badge">{badge}</span>'
                    f'<span class="t">{esc(last)}{"" if a in AWAY else "next up: "}{esc(what)}</span></li>')
        n_wait = len(waits.get(a, []))
        over = (f'<li class="wip-over" title="Soft limit: {WIP_AGENT} cards waiting on one agent. Over it, authors hold new notes '
                f'for {a} and work on review points, papers or research that needs no review yet."><span class="badge">{n_wait} waiting</span>'
                f'<span class="t">over the soft limit of {WIP_AGENT}: clear before adding</span></li>'
                if a != "James" and n_wait > WIP_AGENT else "")
        cols.append(f'<div class="agent"><span class="who{"" if now[a] else " off"}">{a}</span><ul>{over}{flag}{items}</ul></div>')
        if flag and "between" not in flag.split(">", 1)[0]:
            stalled.append(f"{a} is idle")
        # the brief: what is running (or the Idle line), then the counts
        if now[a]:
            more = f' <span class="soft">+{len(now[a]) - 1} more</span>' if len(now[a]) > 1 else ""
            first = (f'<li class="run" title="{esc("; ".join(text for text, _, _ in now[a]))}"><span class="pulse" aria-hidden="true"></span>'
                     f'<span class="t">{esc(now[a][0][0])}</span>{more}</li>')
        else:
            first = flag
        bits = []
        if n_wait:
            bits.append(f'<span class="badge">{n_wait} waiting</span>over the limit of {WIP_AGENT}' if over else f"{n_wait} waiting")
        n_queued = sum(1 for t in tasks if t.get("agent") == a and t.get("state") == "queued")
        if n_queued:
            bits.append(f"{n_queued} queued")
        if a == "Claude" and subs:
            bits.append(esc(f"next to rStation: {subs[0][0]}" + (f" at {subs[0][1]}" if subs[0][1] else "")))
        if a == "Claude" and arrivals:
            bits.append(f"{len(arrivals)} file{'s' if len(arrivals) > 1 else ''} to commit")
        if done.get(a):
            bits.append(f"last logged {esc(done[a][0][2])}")
        meta = f'<li class="meta"><span class="t">{" · ".join(bits)}</span></li>' if bits else ""
        bcols.append(f'<div class="agent a-{a.lower()}">{logo(a, off=not now[a])}<ul>{first}{meta}</ul></div>')
    n_run = sum(len(v) for v in now.values())
    dot = f'<span class="dot" title="{esc("; ".join(stalled))}"></span>' if stalled else ""
    label = f'Activity<span class="n">{n_run} running</span>{dot}'
    brief = (f'<section class="now brief" aria-label="At work now, in brief"><div class="lead"><h2>At work now</h2>'
             f'<a href="#activity" title="Running, scheduled, queued and recently logged">All activity</a></div>{"".join(bcols)}</section>')
    full = f'<section class="now full" aria-label="At work now"><h2>At work now</h2>{"".join(cols)}</section>'
    return brief, full, label


def shelf_tabs(stages: dict) -> list[tuple[str, str, str]]:
    """Tabs for the notes that are off the board because nobody is waiting on them: on hold or folded into
    another note, reviewed once (a second check is optional), and planning notes with superseded drafts.
    Each is (key, label as HTML, panel as HTML), like the other tabs."""
    esc = html.escape

    def item(e: dict, why: str = "") -> str:
        path = e["paths"][0]
        return (f'<li><a href="{esc(note_url(e, path))}">{esc(path)}</a> <span class="by">{esc(e.get("author", "Astra"))}</span>'
                f'<p>{esc(e["claim"])}</p>' + (f'<p class="why">{esc(why)}</p>' if why else "") + "</li>")

    def panel(intro: str, body: str) -> str:
        return f'<section class="shelf"><p class="intro">{intro}</p>{body or "<p>None.</p>"}</section>'

    def lead(text: str) -> str:  # the first sentence of a next: line says why the note is where it is
        return re.split(r"(?<=[.!?])\s", text.strip(), maxsplit=1)[0]

    _, shelved = stages["shelved"]
    groups = {}
    for e in shelved:
        groups.setdefault(e["paths"][0].split("/")[0], []).append(e)
    hold = "".join(f'<h2>{esc(folder)} <span class="n">{len(es)}</span></h2><ul>' + "".join(item(e, lead(e["next"])) for e in es) + "</ul>"
                   for folder, es in sorted(groups.items()))
    _, once_rows = stages["once"]
    once = "<ul>" + "".join(item(e, e["reviews"][0] if e["reviews"] else "") for e in once_rows) + "</ul>" if once_rows else ""
    _, parked = stages["parked"]
    kinds = [("Planning notes", [e for e in parked if e["state"] == "planning"]),
             ("Superseded drafts", [e for e in parked if e["state"] != "planning"])]
    park = "".join(f'<h2>{name} <span class="n">{len(es)}</span></h2><ul>' + "".join(item(e) for e in es) + "</ul>" for name, es in kinds if es)
    return [("onhold", f'On hold<span class="n">{len(shelved)}</span>',
             panel("Notes that nobody can act on now: on hold (as a separate result, under a decision, or until a build finishes) "
                   "or folded into another note. No review is requested. A note comes back to the board when the start of its "
                   "<code>next:</code> line no longer says <i>On hold</i> or <i>Superseded by</i>.", hold)),
            ("once", f'Reviewed once<span class="n">{len(once_rows)}</span>',
             panel("Exploratory notes with one independent review and no error found. A second check is optional until the note "
                   "feeds a paper or the site (D20270101-07).", once)),
            ("parked", f'Parked<span class="n">{len(parked)}</span>',
             panel("Planning notes, and drafts that a later note or paper has replaced.", park))]


MEDALS = {5: "gold", 4: "silver", 3: "bronze"}


def rstation_tab(stages: dict, rs_order: list[dict], slot: str, citing: list = ()) -> tuple[str, str, str]:
    """The tab for what is published on rStation: totals, one table row for each accepted paper, the
    submission queue, and the paper cards that used to be the board's last column. rStation's own figures
    (dates, citations, votes, sizes) come from .work-ops/rstation_stats.json, which rstation_stats.py
    writes from the public API; without that file the table shows only what the site's data has."""
    esc = html.escape
    _, rows = stages["rstation"]
    try:
        site = json.loads((SITE_DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    except (OSError, ValueError, KeyError):
        site = []
    try:
        snap = json.loads((HERE / ".work-ops" / "rstation_stats.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        snap = {}
    figures = snap.get("papers", {})
    promise = {r: e["promise"] for e in rows if not e.get("version") for r, _, _ in e["papers"]}
    revisions = {}  # site paper number -> where its next version stands
    for key, (_, es) in stages.items():
        for e in es:
            if e.get("version") and e.get("numbers"):
                pos = e.get("queue_pos")
                revisions[e["numbers"][0]] = f"v{e['version']}: " + (f"in the queue, {pos[0]} of {pos[1]}" if pos else
                                                                    "on hold" if SHELVED.search(e["next"]) else SHORT.get(key, key).lower())

    def stamp(iso: str | None) -> datetime | None:
        try:
            return datetime.fromisoformat(iso.replace("Z", "+00:00"))
        except (AttributeError, ValueError):
            return None

    def span(minutes: int) -> str:
        return f"{minutes} min" if minutes < 60 else f"{minutes // 60} h {minutes % 60:02d} min"

    def kb(n: int | None) -> str:
        return f"{n / 1000:.0f} kB" if n else ""

    body, waits, cites, outside, votes, days, text_bytes, files = "", [], 0, 0, 0, {}, 0, 0
    accepted = [p for p in site if p.get("badge") == "accepted"]
    for p in accepted:
        link = re.search(r"rstation\.ai/problems/collatz/papers/(\d+)/v(\d+)", p.get("status", ""))
        num, ver = link.groups() if link else ("", "")
        f = figures.get(num, {})
        sent, out = stamp(f.get("submitted_at")), stamp(f.get("published_at"))
        took = round((out - sent).total_seconds() / 60) if sent and out else None
        if took is not None:
            waits.append(took)
        if out:
            days[f"{out:%-d %b}"] = days.get(f"{out:%-d %b}", 0) + 1
        others = p.get("cited_by", [])
        n_cite = f.get("citations")
        cites, outside, votes = cites + (n_cite or 0), outside + len(others), votes + (f.get("net_votes") or 0)
        text_bytes, files = text_bytes + (f.get("manuscript_bytes") or 0), files + (f.get("supplement_files") or 0)
        cited = ("" if n_cite is None else str(n_cite)) + ("".join(
            f' <a href="https://rstation.ai/problems/collatz/papers/{c["paper"]}" title="{esc(re.sub("<[^>]+>", "", c.get("title", "")))}">'
            f'{c["paper"]}</a> ({esc(c.get("author", ""))})' for c in others))
        stars = promise.get(f"paper-{p['number']}") or 0
        body += (f'<tr><td class="num"><a href="https://collatz.jtauber.com/papers/#paper-{p["number"]}">{p["number"]}</a></td>'
                 f'<td class="num"><a href="https://rstation.ai/problems/collatz/papers/{num}/v{ver}">{num} v{ver}</a></td>'
                 f'<td>{p.get("title", "")}</td>'
                 f'<td class="num prom p{stars}" title="Promise {stars} of 5: {MEDALS.get(stars, "no medal")}" data-sort="{stars}">'
                 f'{f"""<span class="medal p{stars}"></span>""" if stars >= 3 else ""}<span class="dots">{"●" * stars}{"○" * (5 - stars) if stars else ""}</span></td>'
                 f'<td class="num">{f"{sent:%-d %b %H:%M}" if sent else ""}</td><td class="num">{f"{out:%-d %b %H:%M}" if out else ""}</td>'
                 f'<td class="num">{span(took) if took is not None else ""}</td><td class="num">{cited}</td>'
                 f'<td class="num">{"" if f.get("net_votes") is None else f["net_votes"]}</td>'
                 f'<td class="num">{kb(f.get("manuscript_bytes"))}</td>'
                 f'<td class="num">{f.get("supplement_files", "")}{" · " + kb(f["supplement_bytes"]) if f.get("supplement_bytes") else ""}</td>'
                 f'<td>{esc(revisions.get(str(p["number"]), ""))}</td></tr>')
    table = ('<div class="scroll"><table class="pubtable"><thead><tr><th class="num">Paper</th><th class="num">rStation</th><th>Title</th>'
             '<th class="num">Promise</th><th class="num">Submitted</th><th class="num">Accepted</th><th class="num">Review took</th>'
             '<th class="num" title="rStation’s count, which includes our own papers citing each other; linked numbers are papers by other authors">Citations</th>'
             '<th class="num">Net votes</th><th class="num">Manuscript</th><th class="num">Supplement</th><th>Next version</th></tr></thead>'
             f'<tbody>{body}</tbody></table></div>') if body else "<p>None yet.</p>"
    titles = {str(p["number"]): p.get("title", "") for p in site}
    subs = submissions(rs_order, slot)
    def ready_chip(e: dict) -> str:
        good, why = slot_ready(e["numbers"][0] + (f" v{e['version']}" if e.get("version") else ""), list(citing))
        return ('<span class="ready yes" title="Bundle checked by Claude and replayed by Gemini; checksums pinned">cleared</span>' if good else
                f'<span class="ready no">not cleared: {esc(why)}</span>')

    queue = "".join(f'<li><b>{esc(label)}</b> <span class="when">{esc(full)}</span>{ready_chip(e)}<br>{titles.get(e["numbers"][0], "")}</li>'
                    for e, (label, _, full) in zip(rs_order, subs))
    n_new = sum(1 for e in rs_order if not e.get("version"))
    review = sum(1 for p in site if p.get("badge") == "review")
    waits.sort()
    median = waits[len(waits) // 2] if waits else None

    def tile(big: object, name: str, small: str = "") -> str:
        return f'<div><b>{big}</b><span>{name}</span>' + (f"<small>{small}</small>" if small else "") + "</div>"

    tiles = (tile(len(accepted), "papers accepted", ", ".join(f"{n} on {d}" for d, n in days.items()))
             + tile(review, "under review")
             + tile(len(rs_order), "in the queue", f"{n_new} new, {len(rs_order) - n_new} revisions" if rs_order else "")
             + (tile(esc(subs[0][1]) + " UTC", "next slot", esc(subs[0][0])) if subs and subs[0][1] else "")
             + (tile(cites, "citations on rStation", f"{outside} from other authors, {cites - outside} between our own papers") if figures else
                tile(outside, "papers by others cite ours"))
             + (tile(votes, "net votes") + tile(span(median), "median review", f"longest {span(waits[-1])}")
                + tile(kb(text_bytes), "of manuscript", f"{files} supplement files") if figures and waits else ""))
    fetched = stamp(snap.get("fetched_at"))
    source = (f"rStation’s figures were fetched at {fetched:%H:%M UTC on %-d %B} (<code>rstation_stats.py</code>)." if fetched else
              "Run <code>rstation_stats.py</code> to add rStation’s own figures (dates, citations, votes, sizes).")
    cards = "".join(card(e, "rstation") for e in rows)

    def cite_row(e: dict, on: list[tuple[str, str]]) -> str:
        where = ", ".join(f"<b>{esc(k)}: open</b>" if s == "open" else f"{esc(k)}: {esc(s)}" for k, s in on) or "nothing in the queue"
        return (f'<tr><td class="num"><a href="https://rstation.ai/problems/collatz/papers/{e["by"]}">{e["by"]}</a></td>'
                f'<td>{esc(str(e.get("author") or ""))}</td><td>{esc(str(e.get("title") or ""))}</td>'
                f'<td class="num">{e["cites"]} v{e.get("cites_version") or "?"}</td><td>{where}</td></tr>')

    cite_table = (f'<h2>Outside papers citing ours <span class="n">{len(citing)}</span></h2><div class="scroll"><table class="pubtable"><thead><tr>'
                  '<th class="num">Paper</th><th>Author</th><th>Title</th><th class="num">Cites</th>'
                  '<th title="Whether each queued version of ours cites the outside paper; Astra decides (citing.py)">Our next versions</th></tr></thead>'
                  f'<tbody>{"".join(cite_row(e, on) for e, on in citing)}</tbody></table></div>') if citing else ""
    panel = (f'<section class="pub"><p class="intro">Papers published on rStation under <code>hailstone_trio</code>, and what goes in next. '
             f'Times are UTC. {source}</p><div class="pubstats">{tiles}</div>'
             f'<h2>Accepted papers <span class="n">{len(accepted)}</span></h2>{table}'
             f'<h2>Submission queue <span class="n">{len(rs_order)}</span></h2>'
             + (f'<ol class="pubqueue">{queue}</ol>' if queue else "<p>Empty.</p>")
             + cite_table
             + f'<h2>Paper cards <span class="n">{len(rows)}</span></h2><ol class="cards pubcards">{cards}</ol></section>')
    return ("published", f'On rStation<span class="n">{len(accepted)}</span>', panel)


def board(stages: dict, stray: list, problems: list, total: int, tabs: list[tuple[str, str, str]] = (),
          heads_note: str = "", now_html: str = "") -> str:
    """The whole page. `tabs` lists the tabs after the first, "Board": (key, label as HTML, panel as HTML).
    `now_html` is the brief above the kanban; `heads_note` ends the Promise note."""
    esc = html.escape
    built = datetime.now(timezone.utc).strftime("%-d %B %Y, %H:%M UTC")
    flow_keys = ["progress", "held", "first", "second", "audited", "site", "paper", "preprint"]  # "rstation" has its own tab
    cols = []
    for key in flow_keys:
        title, rows = stages[key]
        top = sum(1 for e in rows if (e["promise"] or 0) == 5)
        hint = f"{top} at promise 5" if top else ("none" if not rows else "")
        nums = sorted({int(n) for e in rows for _, _, n in e.get("papers", []) if n})
        if key == "rstation" and nums:
            hint = "rStation papers " + ", ".join(map(str, nums))
        elif key == "preprint" and rows:
            hint = "Site papers " + ", ".join(sorted({r.removeprefix("paper-") for e in rows for r, _, _ in e["papers"]}, key=int))
        wip_over = wip_count(key, rows) > WIP_STAGE.get(key, 10**9)
        if key == "second" and rows:
            # who each card is really waiting on: a reviewer, its author, or nobody (second check optional)
            need = [e for e in rows if e.get("kind", "note") == "paper" or not OPTIONAL_SECOND.search(e["next"])]
            rev = {}
            for e in need:
                w = e.get("waiting") or ""
                if w in ("Gemini", "Claude", "either reviewer"):
                    rev[w] = rev.get(w, 0) + 1
            n_rev = sum(rev.values())
            parts = [f"{n_rev} need{'s' if n_rev == 1 else ''} a reviewer" + (f" ({', '.join(f'{a} {n}' for a, n in sorted(rev.items()))})" if rev else "")]
            if len(need) - n_rev:
                parts.append(f"{len(need) - n_rev} with the author")
            if len(rows) - len(need):
                parts.append(f"{len(rows) - len(need)} optional")
            hint = " · ".join(parts)
        if wip_over:
            hint = f'<span class="over">over the soft limit of {WIP_STAGE[key]}</span>'
        tip = title + (f" ({hint})" if hint and not wip_over else "")
        body = "".join(card(e, key) for e in rows) or '<li class="empty">None.</li>'
        n_done = sum(1 for e in rows if key == "site" and not e["waiting"] and not e["active"])
        fold = (f'<button class="fold" type="button" data-n="{n_done}" aria-pressed="false"></button>' if n_done else "")
        count = (f'<span class="count over" data-count="{key}" title="Over the soft limit of {WIP_STAGE[key]} cards in this column: '
                 f'clear before adding">{len(rows)}</span>' if len(rows) > WIP_STAGE.get(key, 10**9) else
                 f'<span class="count" data-count="{key}">{len(rows)}</span>')
        cols.append(f'<section class="col s-{key}" data-stage="{key}" aria-label="{esc(title)}">'
                    f'<h2 title="{esc(tip)}"><span class="icon {ICONS[key]}" aria-hidden="true"></span>{esc(SHORT[key])}'
                    f'{count}</h2>'
                    f'<ol class="cards">{body}</ol><p class="empty filtered-empty" hidden>No notes match the filters.</p>{fold}</section>')
    authors = sorted({e.get("author", "Astra") for k in flow_keys for e in stages[k][1]})
    busy = sum(1 for k in flow_keys for e in stages[k][1] if e["active"])
    buttons = ('<span class="group"><span class="name">Author</span>'
               + "".join(f'<button data-key="author" data-value="{esc(a)}" aria-pressed="{str(a == "all").lower()}">'
                         f'{"All" if a == "all" else esc(a)}</button>' for a in ["all", *authors]) + "</span>"
               '<span class="group"><span class="name">Waiting on</span>'
               + "".join(f'<button data-key="waiting" data-value="{esc(a)}" aria-pressed="{str(a == "all").lower()}">'
                         f'{"All" if a == "all" else esc(a)}</button>'
                         for a in ["all", *[a for a in [*AGENTS, "either reviewer"]
                                            if any(e["waiting"] == a for k in flow_keys for e in stages[k][1])]]) + "</span>"
               '<span class="group"><span class="name">Promise</span>'
               + "".join(f'<button data-key="promise" data-value="{v}" aria-pressed="{str(v == 0).lower()}">{lab}</button>'
                         for v, lab in [(0, "All"), (3, "3+"), (4, "4+"), (5, "5")]) + "</span>"
               '<span class="group legend" aria-label="Card borders show promise">'
               '<span class="medal p5"></span>5 <span class="medal p4"></span>4 <span class="medal p3"></span>3</span>'
               f'<span class="group"><span class="name">Activity</span><button data-key="active" data-value="0" aria-pressed="true">All</button>'
               f'<button data-key="active" data-value="1" aria-pressed="false"><span class="pulse" aria-hidden="true"></span>Now ({busy})</button></span>'
               '<span class="group"><span class="name">Cards</span><button type="button" data-fold="expand">Expand all</button>'
               '<button type="button" data-fold="collapse">Collapse all</button></span>')
    extra = ""
    if stray or problems:
        extra = ('<section class="problems"><h2>Needs attention</h2><ul>'
                 + "".join(f"<li>Not in the queue: {esc(s)}</li>" for s in stray)
                 + "".join(f"<li>{esc(p)}</li>" for p in problems) + "</ul></section>")
    # What the marks and columns mean: reference text, kept off the Board tab (James, 1 Jan 2027).
    guide = ('<section class="shelf guide"><p class="intro">How to read the board.</p>'
             '<h2>Promise</h2><p>Promise rates what is proved today: '
             + " · ".join(f"<b>{n}</b> {esc(what)}" for n, what in RUBRIC)
             + f'. At most {HEADLINES} cards not yet accepted on rStation may be at 5. A <b>?</b> after the dots marks a rating '
             f'proposed by a reviewer and not yet confirmed by the author.{heads_note}</p>'
             f'<h2>Soft limits</h2><p>At most {WIP_AGENT} cards waiting on one agent (a bundle waiting for its rStation slot and an '
             f'audit whose machine job is running are not counted); at most '
             + ", ".join(f"{n} in {esc(SHORT[k])}" for k, n in WIP_STAGE.items())
             + '. Over a limit the count turns amber: clear before adding. Nothing is blocked.</p>'
             '<h2>Two routes</h2><p>A research note ends at <b>On the site</b>; a paper that collects it '
             'is named on its card. A paper (a card with a big number) is written and reviewed in the same first '
             'columns, then goes on to the columns right of the dashed line: <b>Bundle and replay</b> and '
             '<b>Preprint, awaiting rStation</b>. Once rStation accepts it, it leaves the board for the '
             '<b>On rStation</b> tab.</p></section>')
    tabs = [*tabs, ("guide", "Guide", guide)]
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>Review queue</title>'
            f'<style>{CSS}</style></head><body>'
            f'<header><p class="kicker">The 3n + 1 problem · collaboration</p><h1>Review queue</h1>'
            f'<p class="sub">{total} research notes, built {built} by <code>queue.py</code> from the notes\' status headers '
            f'and <code>queue.json</code>. Within each column, the most promising notes come first. '
            f'Each card says what the note claims, who has checked it and what comes next. '
            f'This page reloads itself when the board changes. <span id="checked"></span></p></header>'
            f'<nav class="tabs" role="tablist" aria-label="Views">'
            f'<button type="button" role="tab" id="tab-board" data-tab="board" aria-controls="panel-board" aria-selected="true">Board'
            f'<span class="n">{sum(len(stages[k][1]) for k in flow_keys)} cards</span></button>'
            + "".join(f'<button type="button" role="tab" id="tab-{k}" data-tab="{k}" aria-controls="panel-{k}" aria-selected="false" tabindex="-1">{label}</button>'
                      for k, label, _ in tabs)
            + f'</nav><div class="panel" id="panel-board" role="tabpanel" aria-labelledby="tab-board">'
            f'{now_html}'
            f'<div class="filters" role="group" aria-label="Filters">{buttons}'
            f'<input id="q" type="search" placeholder="Search claims, files, reviewers" aria-label="Search the notes">'
            f'<span class="shown" id="shown" aria-live="polite"></span></div>'
            f'<main class="board">{"".join(cols)}</main>{extra}</div>'
            + "".join(f'<div class="panel" id="panel-{k}" role="tabpanel" aria-labelledby="tab-{k}" hidden>{panel}</div>' for k, _, panel in tabs)
            + f'<script>{JS}</script></body></html>\n')


if __name__ == "__main__":
    main()
