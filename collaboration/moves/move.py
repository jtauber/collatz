"""Sort the loose files at the top of collaboration/ into folders, fixing links where that is safe.

    python3 -I -B moves/move.py            dry run: what would move, what would be rewritten, what stays stale
    python3 -I -B moves/move.py --apply    do it (git mv, then the rewrites)

moves.tsv lists old and new paths (relative to collaboration/). A line in exclude.txt keeps a file where it is.
Rewritten: links in the moved files, in notes without a status header, the header lines of notes with one,
queue.json and Claude's review programs. Never touched: the body of a note with a status header (reviews cite
its hash), a moved file whose hash is cited somewhere, the logs and checks files, Lean files, papers, the site,
and other agents' programs. References left stale in those are counted in STALE.tsv.
"""
import collections, hashlib, json, os, posixpath, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.dirname(HERE); R = os.path.dirname(C) + "/"
APPLY = "--apply" in sys.argv
skip = {l.strip() for l in open(HERE + "/exclude.txt")} if os.path.exists(HERE + "/exclude.txt") else set()
M = {}
for line in open(HERE + "/moves.tsv"):
    old, new = line.rstrip("\n").split("\t")
    if old not in skip:
        M["collaboration/" + old] = "collaboration/" + new
tracked = [p for p in subprocess.run(["git", "-C", R, "ls-files"], capture_output=True, text=True).stdout.split("\n") if p]
TXT = ("md", "py", "sh", "json", "toml", "lean", "html", "js", "txt", "c", "cpp", "cff", "tex", "tsv", "csv")
text = {}
for p in tracked:
    if p.rsplit(".", 1)[-1] in TXT and os.path.getsize(R + p) < 6_000_000:
        try:
            text[p] = open(R + p, encoding="utf-8").read()
        except (UnicodeDecodeError, FileNotFoundError):
            pass
blob = "\n".join(text.values())
pinned = {p for p in M if hashlib.sha256(open(R + p, "rb").read()).hexdigest()[:12] in blob}
HEAD = re.compile(r"\A<!-- status.*?-->\n*", re.S)
FROZEN = re.compile(r"collaboration/(LOG[^/]*|[A-Z]+_CHECKS|MACHINE|QUEUE)\.md$")
names = {posixpath.basename(p): p for p in M}
NAME = re.compile(r"(?<![A-Za-z0-9_./-])(collaboration/)?(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")(?![A-Za-z0-9_-])")
LINK = re.compile(r"(\]\()([^)\s#]+)((?:#[^)\s]*)?\))")
PATHTOK = re.compile(r"(?<![A-Za-z0-9_-])((?:\.\./)+|\./)?((?:[A-Za-z0-9_-]+/)*)(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")(?![A-Za-z0-9_-])")
loc = lambda p: M.get(p, p)  # where a file is after the move


def relink(p: str, body: str, stats: collections.Counter) -> str:
    """Markdown links of the file at p, so that each still points at the same file after the move."""
    def fix(m):
        t = m.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:", t):
            return m.group(0)
        old = posixpath.normpath(posixpath.join(posixpath.dirname(p), t))
        if not (old in M or os.path.exists(R + old)):
            stats["already broken"] += 1
            return m.group(0)
        new = posixpath.relpath(loc(old), posixpath.dirname(loc(p))) + ("/" if t.endswith("/") else "")
        if posixpath.normpath(t) == posixpath.normpath(new):
            return m.group(0)
        stats["links"] += 1
        return m.group(1) + new + m.group(3)
    body = LINK.sub(fix, body)
    return re.sub(r"(?<![A-Za-z0-9_./-])collaboration/(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")(?![A-Za-z0-9_-])",
                  lambda m: (stats.update(paths=1), M[names[m.group(1)]])[1], body)


def rehead(head: str, stats: collections.Counter) -> str:
    """Header lines name files relative to collaboration/."""
    return NAME.sub(lambda m: (stats.update(header=1), (m.group(1) or "") + M[names[m.group(2)]].removeprefix("collaboration/"))[1], head)


def reprog(p: str, s: str, stats: collections.Counter) -> str:
    """Path strings in a program that resolve, from the program's own folder, to a moved file."""
    def fix(m):
        tok = (m.group(1) or "") + m.group(2) + m.group(3)
        old = posixpath.normpath(posixpath.join(posixpath.dirname(p), tok))
        if old not in M or not (m.group(1) or m.group(2)):
            return m.group(0)
        stats["program paths"] += 1
        return posixpath.relpath(M[old], posixpath.dirname(loc(p)))
    return PATHTOK.sub(fix, s)


def rejson(x, stats):
    if isinstance(x, dict):
        return {k: rejson(v, stats) for k, v in x.items()}
    if isinstance(x, list):
        return [rejson(v, stats) for v in x]
    if isinstance(x, str) and "collaboration/" + x in M:
        stats["queue.json"] += 1
        return M["collaboration/" + x].removeprefix("collaboration/")
    return x


out, stats, stale = {}, collections.Counter(), collections.Counter()
for p, s in text.items():
    new = s
    if p in pinned or FROZEN.search(p) or p.endswith(".lean") or not p.startswith("collaboration/") or p.startswith("collaboration/moves/"):
        pass
    elif p == "collaboration/queue.json":
        new = json.dumps(rejson(json.loads(s), stats), indent=1, ensure_ascii=False) + "\n"
    elif p.endswith(".md"):
        h = HEAD.match(s)
        new = rehead(h.group(0), stats) + s[h.end():] if h else relink(p, s, stats)
    elif p.startswith("collaboration/reviews/claude/") and p.endswith(".py"):
        new = reprog(p, s, stats)
    if new != s:
        out[p] = new
    # what is left pointing at an old place
    left = 0
    for m in LINK.finditer(new):
        if not re.match(r"[a-z][a-z0-9+.-]*:", m.group(2)):
            tgt = posixpath.normpath(posixpath.join(posixpath.dirname(loc(p)), m.group(2)))
            was = posixpath.normpath(posixpath.join(posixpath.dirname(p), m.group(2)))
            if was in M and tgt != M[was]:
                left += 1
    left += len(re.findall(r"collaboration/(?:" + "|".join(map(re.escape, names)) + r")(?![A-Za-z0-9_/-])", new)) if p != "collaboration/queue.json" else 0
    if left:
        stale[p] = left
# checks
bad = []
for p, new in out.items():
    s = text[p]
    if HEAD.match(s) and HEAD.sub("", s, count=1) != HEAD.sub("", new, count=1):
        bad.append("body of a reviewed note changed: " + p)
    if p.endswith(".md") and not HEAD.match(s):
        for m in LINK.finditer(new):
            if re.match(r"[a-z][a-z0-9+.-]*:", m.group(2)):
                continue
            tgt = posixpath.normpath(posixpath.join(posixpath.dirname(loc(p)), m.group(2)))
            if tgt in M:
                bad.append(f"link to an old place left in {p}: {m.group(2)}")
clash = [n for n in M.values() if os.path.exists(R + n)]
kinds = collections.Counter(posixpath.dirname(n).removeprefix("collaboration/") for n in M.values())
print(f"{len(M)} files to move: {dict(kinds)}; {len(pinned)} of them keep their bytes (hash cited)")
print(f"{len(out)} files rewritten: {dict(stats)}")
print(f"{sum(stale.values())} references left stale in {len(stale)} untouched files")
print(f"problems: {len(bad) + len(clash)}", *bad[:8], *clash[:5], sep="\n  ")
with open(HERE + "/STALE.tsv", "w") as f:
    f.writelines(f"{p}\t{n}\n" for p, n in sorted(stale.items(), key=lambda kv: -kv[1]))
if APPLY and not bad and not clash:
    for old, new in M.items():
        os.makedirs(posixpath.dirname(R + new), exist_ok=True)
        subprocess.run(["git", "-C", R, "mv", old, new], check=True)
    for p, new in out.items():
        open(R + loc(p), "w", encoding="utf-8").write(new)
    print("applied")
