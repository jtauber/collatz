"""Compare two tables written by mhash.py. usage: mdiff.py OLD.tsv NEW.tsv [FRESH_OUT]
A theorem of NEW is reusable only if OLD has a theorem of the same name with the same M."""
import sys, collections
def load(p):
    t = {}
    for line in open(p, encoding="utf-8"):
        kind, m, name = line.rstrip("\n").split("\t")
        assert name not in t; t[name] = (kind, m)
    return t
old, new = load(sys.argv[1]), load(sys.argv[2])
fresh = [n for n, (k, m) in new.items() if k == "thm" and old.get(n) != ("thm", m)]
absent = sum(1 for n in fresh if n not in old)
changed_nonthm = [(n, old[n][0], k) for n, (k, m) in new.items() if k != "thm" and n in old and old[n] != (k, m)]
new_nonthm = collections.Counter(k for n, (k, m) in new.items() if k != "thm" and n not in old)
gone = collections.Counter(k for n, (k, m) in old.items() if n not in new)
print(f"OLD {len(old):,} declarations, NEW {len(new):,}")
print(f"theorems of NEW: {sum(1 for k, _ in new.values() if k == 'thm'):,}; reusable {sum(1 for k, _ in new.values() if k == 'thm') - len(fresh):,}; fresh {len(fresh):,} "
      f"({absent:,} not in OLD, {len(fresh) - absent:,} in OLD with a different hash or kind)")
print(f"non-theorems in both with a different hash or kind: {len(changed_nonthm)}" + (f", e.g. {changed_nonthm[:5]}" if changed_nonthm else ""))
print(f"non-theorems only in NEW: {dict(new_nonthm)}; declarations only in OLD: {dict(gone)}")
if len(sys.argv) > 3:
    with open(sys.argv[3], "w", encoding="utf-8") as g:
        for n in fresh: g.write(n + "\n")
mods = collections.Counter(tuple(__import__("json").loads(n)[:2]) for n in fresh)
print("fresh theorems by leading name components:", mods.most_common(12))
