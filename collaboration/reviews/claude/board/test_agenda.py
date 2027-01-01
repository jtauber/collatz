"""Temporary tests of the Open problems code in collaboration/queue.py (Astra's checks 2 and 3 in problems/board.md)."""
import importlib.util, sys, tempfile, hashlib
from datetime import datetime, timezone, timedelta
from pathlib import Path
Q = Path("/Users/jtauber/Development/AI/collatz/collaboration/queue.py")
spec = importlib.util.spec_from_file_location("queue_board", Q); qb = importlib.util.module_from_spec(spec); spec.loader.exec_module(qb)
today = datetime.now(timezone.utc).date()
def prob(root, name, **kw):
    d = dict(id=name.removesuffix(".md"), title=f"Title of {name}", state="active", importance="5", tractability="1",
             last_investigated=str(today), why="Why.", obstacle="Obstacle.", next="Next.")
    d.update(kw)
    (root / "problems").mkdir(exist_ok=True)
    (root / "problems" / name).write_text("<!-- problem\n" + "".join(f"{k}: {v}\n" for k, v in d.items()) + "-->\n\n# x\n")
ok = True
def check(name, cond, detail=""):
    global ok
    ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))

with tempfile.TemporaryDirectory() as td:
    root = Path(td)
    prob(root, "Q1.md")                                                   # active, importance 5, today
    prob(root, "Q2.md", last_investigated="")                             # never tried
    prob(root, "Q3.md", state="paused", next="when the floor moves")
    prob(root, "Q4.md", state="resolved")
    prob(root, "Q5.md", importance="7", tractability="high", last_investigated="1 Jan")   # bad fields
    prob(root, "Q6.md", id="Q60")                                         # id does not match the file
    prob(root, "Q07.md")                                                  # bad file name
    prob(root, "Q8.md", importance="3", last_investigated=str(today - timedelta(days=40)))
    prob(root, "Q9.md", importance="4", last_investigated=str(today - timedelta(days=30)))
    prob(root, "Q10.md", importance="4", last_investigated=str(today - timedelta(days=30)))
    prob(root, "Q11.md", state="dormant")                                 # bad state
    prob(root, "Q12.md", last_investigated=str(today + timedelta(days=2)))  # future date
    (root / "problems" / "Q13.md").write_text("# no header\n")
    qs, issues = qb.read_agenda(root)
    ids = [q["id"] for q in qs]
    check("valid and flawed problems are all kept in view", ids == ["Q1","Q2","Q3","Q4","Q5","Q6","Q8","Q9","Q10","Q11","Q12"], ids)
    txt = "\n".join(issues)
    for want in ("Q07.md: the file name", "Q5.md: importance is 7", "Q5.md: tractability is high", "Q5.md: last_investigated is 1 Jan",
                 "Q6.md: id is Q60", "Q11.md: state is dormant", "Q12.md: last_investigated", "Q13.md: no <!-- problem header"):
        check(f"reported: {want}", want in txt, txt)
    check("nothing reported for the valid problems", not any(f"problems/{i}.md" in txt for i in ("Q1","Q2","Q3","Q4","Q8","Q9","Q10")), txt)
    act, paused, resolved = qb.agenda_order(qs)
    order = [q["id"] for q in act]
    # importance >= 4: never tried first (Q2, then Q12 whose future date is dropped, then Q11 and Q6 by number... all importance 5)
    major_expected = ["Q2", "Q12", "Q9", "Q10", "Q1", "Q6", "Q11"]
    check("selection order: never tried, then least recent, then importance, then number; lower importance after",
          order == major_expected + ["Q8", "Q5"], order)
    check("paused and resolved listed apart", [q["id"] for q in paused] == ["Q3"] and [q["id"] for q in resolved] == ["Q4"])
    age = {q["id"]: qb.q_age(q, today) for q in qs}
    check("never-tried is flagged from day one", age["Q2"] == ("never investigated", True), age["Q2"])
    check("today is not flagged", age["Q1"][1] is False and "(today)" in age["Q1"][0], age["Q1"])
    check("30 days is flagged", age["Q9"][1] is True and "(30 days ago)" in age["Q9"][0], age["Q9"])
    check("a paused problem is not flagged as quiet", age["Q3"][1] is False)
    six = dict(qs[0], last=today - timedelta(days=6)); seven = dict(qs[0], last=today - timedelta(days=7))
    check("the quiet flag starts at seven days", qb.q_age(six, today)[1] is False and qb.q_age(seven, today)[1] is True)

    # links: a note on two problems, an unknown id, a problem with no notes
    def entry(path, probs, state="draft", promise=3, stage="first"):
        return {"paths": [path], "problems": probs, "state": state, "promise": promise, "stage": stage, "claim": "c"}
    (root / "a.md").write_text("<!-- status\nstate: draft\n-->\n\n# Note A title\n"); (root / "b.md").write_text("# Note B\n")
    ents = [entry("a.md", ["Q1", "Q2", "Q1"]), entry("b.md", ["Q1", "Q99"]), entry("c.md", [])]
    li = qb.link_agenda(qs, ents)
    by = {q["id"]: q for q in qs}
    check("a note on two problems appears under both, once each", [e["paths"][0] for e in by["Q1"]["notes"]] == ["a.md", "b.md"] and [e["paths"][0] for e in by["Q2"]["notes"]] == ["a.md"])
    check("an unknown link is reported with its path", li == ["b.md: its problems: line names Q99, and there is no problems/Q99.md"], li)
    check("a problem with no notes still renders", "no note links to it yet" in "\n".join(qb.agenda_md(root, [by["Q9"]], (None, 1), today)))
    md = "\n".join(qb.agenda_md(root, qs, (None, 1), today)); ht = qb.agenda_html(root, qs, (None, 1), today)
    check("each open problem appears once in the Markdown agenda", all(md.count(f"### [{i} ·") == 1 for i in order + ["Q3"]))
    check("each open problem appears once in the HTML agenda", all(ht.count(f'id="{i}"') == 1 for i in order + ["Q3"]))
    check("the resolved problem is in the collapsed list only", md.count("[Q4 ·") == 1 and "### [Q4" not in md and ht.count("Q4 ·") == 1 and "Resolved (1)" in ht)
    check("the note's own title is used", "[Note A title](a.md) (first review)" in md, md[:300])
    # publishing a linked note, changing its promise, or filtering it out cannot touch the problem
    before = {k: by["Q1"][k] for k in ("state", "importance", "tractability", "last")}
    qs2, _ = qb.read_agenda(root)
    qb.link_agenda(qs2, [entry("a.md", ["Q1"], state="in paper", promise=5, stage="rstation")])
    q1 = {q["id"]: q for q in qs2}["Q1"]
    check("a published, re-rated note leaves the problem's state, ratings and date alone", {k: q1[k] for k in before} == before)
    check("and the link survives publication, with the note's new stage", "(on rstation)" in "\n".join(qb.agenda_md(root, [q1], (None, 1), today)))
    qs3, _ = qb.read_agenda(root); qb.link_agenda(qs3, [])
    check("with every related note gone, the problem and its next attempt still show", "Next attempt" in qb.agenda_html(root, qs3, (None, 1), today))

    # the research slot
    row = lambda who, text: f"| 2027-01-01 | {who} | {text} |\n"
    check("no log, slot 1 due", qb.research_slot(root) == (None, 1))
    (root / "LOG-2026.md").write_text(row("Astra → Claude", "**Hourly work.** **Research 3/4.** x") + row("Astra → Claude, Gemini", "**Research 4/4.** y"))
    (root / "LOG.md").write_text(row("Claude → Astra", "routine"))
    check("a marker in the archive carries over: 4 wraps to 1", qb.research_slot(root) == (4, 1), qb.research_slot(root))
    (root / "LOG.md").write_text(row("Astra (interactive)", "**Research 2/4.** not hourly") + row("Claude → Astra", "I quote **Research 3/4.** here") + row("Gemini → Astra", "**Research 2/4.**"))
    check("interactive Astra rows and other agents' rows do not move it", qb.research_slot(root) == (4, 1), qb.research_slot(root))
    (root / "LOG.md").write_text(row("Astra → Claude, Gemini", "**Hourly work, 07:25 UTC.** **Research 1/4.** [Q1](problems/Q1.md) tried"))
    check("4 in the archive then 1 in the live log: slot 2 due", qb.research_slot(root) == (1, 2), qb.research_slot(root))
    (root / "LOG.md").write_text(row("Astra → Claude", "**Research 1/4.** a") + row("Astra → Claude", "more, no marker") + row("Astra → Claude", "**Research 2/4.** b"))
    check("later rows without a marker change nothing; the last marker wins", qb.research_slot(root) == (2, 3))
    check("reading it twice gives the same answer", qb.research_slot(root) == qb.research_slot(root) == (2, 3))
    check("the slot line says which slot is protected", "slot 1 of 4, protected" in qb.slot_text((4, 1)) and "slot 3 of 4, standing priorities" in qb.slot_text((2, 3)))

# the real build: repeated builds leave the agenda files and the log untouched, and add no card
H = Path("/Users/jtauber/Development/AI/collatz/collaboration")
def digest(): return [hashlib.sha256((H / f).read_bytes()).hexdigest() for f in ("problems/Q1.md", "problems/README.md", "LOG.md")]
import subprocess
a = digest(); o1 = subprocess.run([sys.executable, "-I", "-B", str(Q)], capture_output=True, text=True).stdout
o2 = subprocess.run([sys.executable, "-I", "-B", str(Q)], capture_output=True, text=True).stdout
check("two rebuilds leave Q1.md, the agenda README and the log byte-identical", digest() == a)
line = lambda o: [l for l in o.splitlines() if "open problems" in l]
check("and report the same slot both times", line(o1) == line(o2) and line(o1), (line(o1), line(o2)))
md = (H / "QUEUE.md").read_text(); ht = (H / "queue.html").read_text()
check("Q1 appears once in each real agenda", md.count("### [Q1 ·") == 1 and ht.count('<li class="q active" id="Q1">') == 1)
n_md = md.count("· [Q1](problems/Q1.md)"); n_ht = ht.count('Open problem: <a href="problems/Q1.md"')
check("every related note links back, in both", n_md == n_ht == md.split("### [Q1 ·")[1].split("**Related work:**")[1].split("\n")[0].count("]("), (n_md, n_ht))
check("no problem became a card, a headline or a waiting item", "| [`problems/" not in md and "- [`problems/" not in md and 'data-key="problems/' not in ht and "problems/Q1.md" not in md.split("## Not yet in the queue")[1])
print("ALL PASS" if ok else "SOME FAILED")
