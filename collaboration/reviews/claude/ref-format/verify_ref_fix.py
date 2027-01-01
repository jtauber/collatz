"""Independent check that a reference-list rewrite changed nothing but citation numbers and the list's form.

Usage: python3 -I -B verify_ref_fix.py OLD.md NEW.md
OLD has bulleted entries '* [k](url) Author. *Title*. …' (or '* [k] …'); NEW has '[n] Author. *[Title](url)*. …'.
It pairs the entries by their text, derives the map old number -> new number from that pairing alone, and then
walks the two bodies token by token: text outside bracketed numbers must be identical, and each bracketed
number must be the image of the old one under the map.
"""
import re
import sys

old, new = (open(f, encoding="utf-8").read() for f in sys.argv[1:3])
strip = lambda t: re.sub(r"\A<!-- status.*?-->\n*", "", t, count=1, flags=re.S)
old, new = strip(old), strip(new)


def split(t):
    i = [m.start() for m in re.finditer(r"^## References\b", t, flags=re.M)][-1]
    return t[:i], t[i:]


(ob, orefs), (nb, nrefs) = split(old), split(new)
blank = lambda s: re.sub(r"\[\d+(?: v\d+)?((?:,[^\]\[]*)?)\]", r"[#\1]", s)
oe = {}
for k, url, rest in re.findall(r"^\* \[(\d+)\](?:\((\S+?)\))? (.*)$", orefs, flags=re.M):
    if url:
        rest, n = re.subn(r"\*([^*\[\]]+)\*", lambda m: f"*[{m.group(1)}]({url})*", rest, count=1)
        assert n == 1, k
    oe[blank(rest)] = int(k)
ne = {blank(rest): int(k) for k, rest in re.findall(r"^\[(\d+)\] (.*)$", nrefs, flags=re.M)}
assert len(oe) == len(ne) and set(oe) == set(ne), "the entries do not pair up"
new_of = {oe[r]: ne[r] for r in oe}
assert sorted(new_of.values()) == list(range(1, len(ne) + 1)), "new numbers are not 1..N"
nonentry = lambda refs, pat: [l for l in refs.splitlines()[1:] if l.strip() and not re.match(pat, l)]
print(f"{len(ne)} entries pair up one to one; new numbers are 1..{len(ne)}")
print("text under the heading that is not an entry: old", nonentry(orefs, r"\* \[\d+\]"), "| new", nonentry(nrefs, r"\[\d+\] "))

TOK = re.compile(r"\[\d+[^\]\[]*\]")
ot, nt = TOK.findall(ob), TOK.findall(nb)
assert TOK.split(ob) == TOK.split(nb), "the text outside bracketed numbers differs"
assert len(ot) == len(nt)
changed = same_key = 0
for a, b in zip(ot, nt):
    if a == b:
        k = int(re.match(r"\[(\d+)", a).group(1))
        same_key += k in new_of and new_of[k] != k and not re.fullmatch(r"\[\d+(, *\d+)*\]", a) is None
        continue
    ma, mb = re.match(r"\[(\d+)(?: v\d+)?(.*)\]$", a, flags=re.S), re.match(r"\[(\d+)(.*)\]$", b, flags=re.S)
    items_a, items_b = re.findall(r"\d+", a), re.findall(r"\d+", b)
    if re.fullmatch(r"\[\d+(, *\d+)+\]", a):
        assert sorted(new_of[int(x)] for x in items_a) == [int(x) for x in items_b], (a, b)
    else:
        assert new_of[int(ma.group(1))] == int(mb.group(1)) and ma.group(2) == mb.group(2), (a, b)
    changed += 1
print(f"body: text outside bracketed numbers identical; {len(ot)} bracketed numbers, {changed} renumbered consistently with the entries")
print(f"unchanged bare citations of a renumbered entry (should be 0 outside mathematics): {same_key}")
print("map old -> new:", ", ".join(f"{a}->{b}" for a, b in sorted(new_of.items(), key=lambda x: x[1])))
print("PASS")
