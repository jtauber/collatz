"""Tests for who the board says is at work on a card, and doing what. Run: python3 -I -B test_activity.py"""
import importlib.util, os, pathlib, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("queue_board", HERE / "queue.py")
q = importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
fails = 0


def check(label, got, want):
    global fails
    if got != want:
        fails += 1; print(f"FAIL {label}: got {got!r}, want {want!r}")
    else:
        print(f"ok   {label}")


A = {"author": "Astra"}
check("an agent's own step", q.own_step("Astra: draft in v2/. Gemini: first review of it. Claude: second review", "Gemini"), "Gemini: first review of it. ")
check("no step for that agent: the whole line", q.own_step("Optional: two points in the review", "Astra"), "Optional: two points in the review")
check("author never reviews own note", q.own_verb(A, "Astra", "Astra: separate optional revision in v2/. Seek two new reviews", "working"), "revising")
check("author drafting", q.own_verb(A, "Astra", "Astra: draft in v2/. Gemini: first review", "working"), "writing")
check("reviewer reviewing", q.own_verb(A, "Gemini", "Astra: draft in v2/. Gemini: first review", "working"), "reviewing")
check("reviewer named after the author's step", q.own_verb(A, "Claude", "Astra: fold the points in. Claude: submit at the slot", "working"), "submitting")
check("unnamed review points are the author's to revise", q.own_verb(A, "Astra", "Optional: the two points of the second review", "working"), "revising")

# Recent uncommitted edits: a new file that is not a review is the author's, whoever next: names.
with tempfile.TemporaryDirectory(dir=HERE) as d:
    rel = os.path.relpath(d, HERE)
    f = f"{rel}/manuscript.md"; (HERE / f).write_text("x")
    r = f"{rel}/FirstReview.md"; (HERE / r).write_text("x")
    now = time.time()
    e = {"author": "Astra", "state": "in review", "next": "Gemini: first review of abc. Claude: second review"}
    check("new manuscript in a card under review", q.activity(dict(e), [f], {f}, now, (), {f})[1:], ("Astra", True))
    e1 = dict(e); q.activity(e1, [f], {f}, now, (), {f})
    check("  and the author is writing", e1["active_doing"], "writing")
    e2 = dict(e)
    check("edit to a tracked note under review: the agent next: names", q.activity(e2, [f], {f}, now, (), set())[1:], ("Gemini", True))
    check("  who is reviewing", e2["active_doing"], "reviewing")
    e3 = dict(e)
    check("a new review file alone is not the author's", q.activity(e3, [r], {r}, now, (), {r})[1:], ("Gemini", True))
    e4 = {"author": "Astra", "state": "in paper", "next": "Astra: separate optional revision in v2/. Seek two new reviews"}
    q.activity(e4, [f], {f}, now, (), set())
    check("the case James saw: Astra on its own accepted paper", e4["active_doing"], "revising")
    check("superseded cards are never at work", q.activity({"author": "Astra", "state": "superseded", "next": ""}, [f], {f}, now, (), {f}), ("", "", False))
print("ALL PASS" if not fails else f"{fails} FAILED"); sys.exit(1 if fails else 0)
