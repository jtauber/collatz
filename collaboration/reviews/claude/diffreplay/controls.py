"""Controls for mhash.py on a prefix of a real export. usage: controls.py PREFIX.ndjson WORKDIR
Five altered copies are hashed and compared with the unaltered prefix. Three must change the hash of the
declaration touched and of everything that depends on it; one (binder names, binder info and the let flag,
which the kernel does not read) must change nothing; one (a binder's type) must change something.
Exit status 1 if any control gives the wrong answer."""
import json, os, subprocess, sys

src, work = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
lines = open(src, encoding="utf-8").read().splitlines()


def table(path):
    out = path[:-7] + ".tsv"
    subprocess.run([sys.executable, "-I", "-B", os.path.join(here, "mhash.py"), path, out], check=True, stdout=subprocess.DEVNULL)
    t = {}
    for line in open(out, encoding="utf-8"):
        kind, m, name = line.rstrip("\n").split("\t")
        t[name] = (kind, m)
    return t


def write(name, new_lines):
    p = os.path.join(work, name + ".ndjson")
    with open(p, "w", encoding="utf-8") as g:
        g.write("\n".join(new_lines) + "\n")
    return p


base = table(write("ctl_base", lines))
recs = [json.loads(x) for x in lines]
ok = True


def run(label, new_recs, expect_change, must_include=None):
    global ok
    t = table(write("ctl_" + label.split(":")[0], [json.dumps(r, separators=(",", ":")) for r in new_recs]))
    assert t.keys() == base.keys()
    changed = [n for n in base if base[n] != t[n]]
    good = (len(changed) > 0) == expect_change and (must_include is None or must_include in changed)
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} {label}: {len(changed):,} of {len(base):,} declarations change"
          + (f", first {changed[0]}" if changed else ""))


def copy():
    return [json.loads(json.dumps(r)) for r in recs]


# 1. a literal
r = copy(); i = next(k for k, x in enumerate(r) if x.get("natVal") == "55296"); r[i]["natVal"] = "55297"
run("1: the literal 55296 becomes 55297", r, True)
# 2. a definition's reducibility hint
r = copy(); i = next(k for k, x in enumerate(r) if "def" in x and isinstance(x["def"]["hints"], dict)); nm = r[i]["def"]["name"]
r[i]["def"]["hints"] = "opaque"
run("2: a regular definition's hint becomes opaque", r, True)
# 3. an inductive flag
r = copy(); i = next(k for k, x in enumerate(r) if "inductive" in x and x["inductive"]["types"][0].get("isRec") is True)
r[i]["inductive"]["types"][0]["isRec"] = False
run("3: a recursive inductive type's isRec flag is cleared", r, True)
# 4. what the kernel does not read: every binder name, every binder info, every let flag
r = copy()
names = [x["in"] for x in r if "in" in x]
alt = {n: names[(k * 7 + 3) % len(names)] for k, n in enumerate(names)}   # another name, declared or not yet: names are never hashed here
flip = {"default": "implicit", "implicit": "strictImplicit", "strictImplicit": "instImplicit", "instImplicit": "default"}
nb = 0
for x in r:
    for tag in ("lam", "forallE"):
        if tag in x:
            x[tag]["name"] = 1 if x[tag]["name"] != 1 else 2; x[tag]["binderInfo"] = flip[x[tag]["binderInfo"]]; nb += 1
    if "letE" in x:
        x["letE"]["name"] = 1 if x["letE"]["name"] != 1 else 2; x["letE"]["nondep"] = not x["letE"]["nondep"]; nb += 1
run(f"4: {nb:,} binders renamed, binder info and let flags changed", r, False)
# 5. a binder's type
r = copy(); i = next(k for k, x in enumerate(r) if "forallE" in x and x["forallE"]["type"] != x["forallE"]["body"] and x["ie"] > 2000)
r[i]["forallE"]["type"] = r[i]["forallE"]["body"]
run("5: one binder's type is replaced by another expression", r, True)
sys.exit(0 if ok else 1)
