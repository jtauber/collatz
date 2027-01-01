"""Compare a paper draft with the audited notes it collects, paragraph by paragraph.

    python3 -I -B paradiff.py MANUSCRIPT NOTE[,NOTE...] [--show mid|low|LINE,LINE...]

For each paragraph of the manuscript, the closest paragraph of any note (by word sequence). Prints how many
paragraphs are near copies (>= 0.9), edited (0.6 to 0.9) and new (< 0.6). --show mid prints the word-level
changes of the edited ones; --show low lists the new ones; line numbers print those paragraphs' changes.
A second reader then only has to read what the audited notes do not already contain."""
import difflib, pathlib, re, sys


def paras(t):
    t = t[t.index("-->") + 3:] if "-->" in t[:6000] else t
    out, pos = [], 0
    for p in re.split(r"\n\s*\n", t):
        if p.strip():
            out.append(p.strip())
    return out


def words(p):
    return re.findall(r"\\?[A-Za-z]+|\d+(?:\.\d+)?|[^\sA-Za-z\d]", p)


def main():
    man = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    notes = sys.argv[2].split(",")
    show = sys.argv[sys.argv.index("--show") + 1] if "--show" in sys.argv else ""
    src = [(n, p, words(p)) for n in notes for p in paras(pathlib.Path(n).read_text(encoding="utf-8"))]
    sets = [set(w) for _, _, w in src]
    rows = []
    for p in paras(man):
        ln = man[:man.find(p[:80])].count("\n") + 1
        w = words(p); ws = set(w)
        if len(w) < 12 or p.startswith(("#", "$$")) and len(w) < 40 and not re.search(r"\d", p):
            rows.append((ln, 1.0, None, p, w)); continue
        cand = sorted(range(len(src)), key=lambda i: -len(ws & sets[i]) / (len(ws | sets[i]) or 1))[:4]
        best = max(cand, key=lambda i: difflib.SequenceMatcher(None, w, src[i][2], autojunk=False).ratio())
        rows.append((ln, difflib.SequenceMatcher(None, w, src[best][2], autojunk=False).ratio(), best, p, w))
    near = [r for r in rows if r[1] >= 0.9]; mid = [r for r in rows if 0.6 <= r[1] < 0.9]; low = [r for r in rows if r[1] < 0.6]
    print(f"{len(rows)} paragraphs: {len(near)} near copies, {len(mid)} edited, {len(low)} new")
    want = {int(x) for x in show.split(",")} if re.fullmatch(r"[\d,]+", show) else set()
    for ln, r, best, p, w in rows:
        if show == "low" and r < 0.6:
            print(f"L{ln} {r:.2f} {len(w)}w: {p[:110]!r}")
        if (show == "mid" and 0.6 <= r < 0.9) or ln in want:
            if best is None:
                continue
            print(f"== L{ln} {r:.2f} vs {src[best][0]}")
            a = src[best][2]
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, w, autojunk=False).get_opcodes():
                if op != "equal":
                    print(f"  [{op}] -{' '.join(a[i1:i2])[:220]}  +{' '.join(w[j1:j2])[:220]}")


main()
