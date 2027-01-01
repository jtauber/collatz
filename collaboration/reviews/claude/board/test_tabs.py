"""Tests for the board's tabs. Run after queue.py has built queue.html: python3 -I -B test_tabs.py"""
import datetime, importlib.util, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("queue_board", HERE / "queue.py")
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
fails = 0


def check(label, ok, detail=""):
    global fails
    fails += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}{' ' + detail if detail and not ok else ''}")


page = (HERE / "queue.html").read_text(encoding="utf-8")
tabs = re.findall(r'<button type="button" role="tab" id="tab-([a-z]+)" data-tab="\1" aria-controls="panel-\1" aria-selected="(true|false)"', page)
check("one tab list, Board first and selected", page.count('role="tablist"') == 1 and tabs[:1] == [("board", "true")], str(tabs))
check("Open problems is a tab, not selected at first", ("problems", "false") in tabs, str(tabs))
check("every tab has exactly one panel", all(page.count(f'id="panel-{k}"') == 1 for k, _ in tabs))
def panel(k):
    start = page.index(f'id="panel-{k}"')
    ends = [page.index(f'id="panel-{j}"') for j, _ in tabs if page.index(f'id="panel-{j}"') > start] + [page.index("<script>", start)]
    return page[start:min(ends)]


board, probs = panel("board"), panel("problems")
check("tabs in order: Board, Activity, Open problems, Decisions", [k for k, _ in tabs] == ["board", "activity", "problems", "decisions"], str(tabs))
check("the board panel starts visible and the others hidden",
      'id="panel-board" role="tabpanel" aria-labelledby="tab-board">' in page
      and all(f'id="panel-{k}" role="tabpanel" aria-labelledby="tab-{k}" hidden>' in page for k, _ in tabs[1:]))
check("the agenda is on the problems tab only", 'class="agenda"' in probs and 'class="agenda"' not in board)
check("the board tab has the kanban under two briefs, and no stage tiles",
      all(s in board for s in ('class="board"', 'class="now brief"', 'class="decisions brief"', 'class="filters"'))
      and 'class="tile' not in page and 'class="flow"' not in page)
check("the full activity lists are on the Activity tab only", 'class="now full"' in panel("activity") and 'class="now full"' not in board)
check("every decision is on the Decisions tab only", 'class="decisions full"' in panel("decisions") and 'class="decisions full"' not in board)
check("the briefs link to their tabs", 'href="#activity"' in board and 'href="#decisions"' in board)
check("each column header still carries its count", board.count('class="count') >= 8)

today = datetime.date(2027, 1, 1)
real = q.read_agenda(HERE)[0] if hasattr(q, "read_agenda") else []
if real:  # use a real problem's own fields, so the test follows the agenda's schema
    base = dict(real[0], bad=[], state="active")
    label = q.agenda_tab([base], (1, 2), today)
    check("label counts active problems", "1 active" in label, label)
    check("no dot when the next slot is not the protected one and nothing is quiet",
          ('class="dot"' in label) == bool(q.q_age(base, today)[1]), label)
    check("a dot when the protected slot is next", 'class="dot"' in q.agenda_tab([base], (4, 1), today))
    check("a dot when a header needs fixing", 'class="dot"' in q.agenda_tab([dict(base, bad=["importance is missing"])], (1, 2), today))
    check("paused problems are counted apart", "1 paused" in q.agenda_tab([base, dict(base, id="Q2", state="paused")], (1, 2), today))
import json
revs = [e for e in json.loads((HERE / "queue.json").read_text(encoding="utf-8"))["notes"] if e.get("version")]
check("every revision card has a short title and says what it changes inside the card",
      revs and all(len(e["claim"]) <= q.REVISION_TITLE and e.get("detail") and f'<p class="detail">{q.html.escape(e["detail"])}</p>' in page for e in revs),
      str([(e["paths"][0], len(e["claim"])) for e in revs]))
m = re.search(r'\(Site papers ([0-9, ]+)\)"><span class="icon[^>]*></span>Preprint, awaiting rStation<span class="count[^>]*>(\d+)<', page)
check("a note that a paper collects is not a paper card: the preprint column has one card per paper",
      bool(m) and len(m.group(1).split(", ")) == int(m.group(2)) and "Part of <a" in page, m.group(0)[:120] if m else "no preprint header")
gated = len(re.findall(r"step waits for (?:its rStation slot|a running machine job), so it is not counted as waiting", page))
check("cards waiting on a slot or a running job say so and are not tagged as waiting on the agent", gated >= 1 and
      not re.search(r'data-waiting="Claude"[^>]*>(?:(?!<li class="card).)*?step waits for', page, re.S), str(gated))
check("no problems at all still gives a panel", 'class="agenda"' in q.agenda_html(HERE, [], (None, 1), today))
print("ALL PASS" if not fails else f"{fails} FAILED"); sys.exit(1 if fails else 0)
