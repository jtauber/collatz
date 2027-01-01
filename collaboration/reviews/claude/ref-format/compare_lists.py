"""Compare a manuscript before and after inline links were replaced by numbered citations and a reference list."""
import re, sys, difflib, hashlib
old, new = (re.sub(r"\A<!-- status.*?-->\n*", "", open(f, encoding="utf-8").read(), count=1, flags=re.S) for f in sys.argv[1:3])
show = len(sys.argv) > 3
h = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]
i = [m.start() for m in re.finditer(r"^## References\b", new, flags=re.M)][-1]
nb, refs = new[:i], new[i:]
ob = old
entries = {int(k): rest for k, rest in re.findall(r"^\[(\d+)\] (.*)$", refs, flags=re.M)}
url = lambda s: re.findall(r"https?://[^\s)>\]]+", s)
eurl = {k: url(v) for k, v in entries.items()}
print(f"old body {h(old)}  new body {h(new)}  entries {len(entries)} numbered {sorted(entries)[0]}..{sorted(entries)[-1]}")
print("text under the heading that is not an entry:", [l[:90] for l in refs.splitlines()[1:] if l.strip() and not re.match(r"\[\d+\] ", l)])
A, B = ob.split(" "), nb.split(" ")
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
ok = bad = 0
seen = []
for tag, a1, a2, b1, b2 in sm.get_opcodes():
    if tag == "equal":
        continue
    o, n = " ".join(A[a1:a2]), " ".join(B[b1:b2])
    ou = url(o)
    cited = [int(x) for x in re.findall(r"\[(\d+)(?:,[^\]\[]*)?\]", n)]
    seen += [c for c in cited if c not in seen]
    good = bool(ou) and bool(cited) and all(any(u in eurl.get(c, []) for c in cited) for u in ou)
    labels = [(int(x), rest) for x, rest in re.findall(r"\[(\d+)((?:,[^\]\[]*)?)\](?!\()", o)]
    ncites = [(int(x), rest) for x, rest in re.findall(r"\[(\d+)((?:,[^\]\[]*)?)\](?!\()", n)]
    strip = lambda s: re.sub(r"\[\d+((?:,[^\]\[]*)?)\](?!\()", r"[#\1]", s)
    if not good and labels and len(labels) == len(ncites) and strip(o) == strip(n):
        good = all(f"/papers/{a}/" in " ".join(eurl.get(b, [])) and ra == rb for (a, ra), (b, rb) in zip(labels, ncites))
    # text left after removing links/citations must agree, up to the link's own label
    if good:
        ok += 1
        if show: print(f"  ok   [-{o[:150]}-] {{+{n[:110]}+}}")
    else:
        bad += 1
        print(f"  LOOK [-{o[:330]}-] {{+{n[:330]}+}}")
print(f"changed fragments: {ok} link -> citation of an entry with that link; {bad} to read")
print("order of first citation:", seen[:40], "| in order:", seen == sorted(seen) and seen == list(range(1, len(seen) + 1)))
olds, news = set(url(ob)), set(url(new))
print("links in the old text missing from the new:", sorted(olds - news)[:8])
print("links new in the new text:", sorted(news - olds)[:8])
