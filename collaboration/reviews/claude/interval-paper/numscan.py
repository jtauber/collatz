"""List every change that touches a number or a relation sign in the paragraphs of a paper draft that are
near copies (similarity >= 0.9) of a paragraph in the notes it collects.

    python3 -I -B numscan.py MANUSCRIPT NOTE[,NOTE...]

Changes that only rename a reference ("Paper 2" to "[518]", a note's file name to a Part) are left out."""
import difflib, pathlib, re, sys


def paras(t):
    t = t[t.index("-->") + 3:] if "-->" in t[:6000] else t
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]


def words(p):
    return re.findall(r"\\?[A-Za-z]+|\d+(?:\.\d+)?|[^\sA-Za-z\d]", p)


man = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
src = [(n, p, words(p)) for n in sys.argv[2].split(",") for p in paras(pathlib.Path(n).read_text(encoding="utf-8"))]
sets = [set(w) for _, _, w in src]
tot = exact = hits = 0
for p in paras(man):
    w = words(p); ws = set(w)
    if len(w) < 12:
        continue
    cand = sorted(range(len(src)), key=lambda i: -len(ws & sets[i]) / (len(ws | sets[i]) or 1))[:4]
    best = max(cand, key=lambda i: difflib.SequenceMatcher(None, w, src[i][2], autojunk=False).ratio())
    sm = difflib.SequenceMatcher(None, src[best][2], w, autojunk=False)
    if sm.ratio() < 0.9:
        continue
    tot += 1
    if sm.ratio() == 1.0:
        exact += 1; continue
    ln = man[:man.find(p[:80])].count("\n") + 1
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        a, b = " ".join(src[best][2][i1:i2]), " ".join(w[j1:j2])
        if op == "equal" or not re.search(r"\d|[<>=]|\\le|\\ge", a + b):
            continue
        if re.fullmatch(r"(Paper \d+ ?'?|\[? ?[\w/ -]+ \. md ?\]?.*|)", a) and re.fullmatch(r"[\[\] \d’',v/.§–A-Za-z()-]*", b) and len(b) < 40:
            continue  # a renamed reference
        hits += 1
        print(f"L{ln} {src[best][0]}: -{a[:110]}  +{b[:110]}")
print(f"{tot} near copies, {exact} word for word; {hits} changes touching a number or relation, references aside")
