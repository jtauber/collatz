"""Independent structural hash of every declaration in a lean4export NDJSON export (format 3.2.0).
Claude, 1 January 2027, for the audit of collaboration/DiffReplay (pass 17). Written from the export
format alone, without reading Gemini's export_diff.py.

M(c) commits to the whole declaration of c, apart from binder names, binder info and the nondep flag
of a let (see node_digest), and, at every place where it mentions another constant
(a `const` node or the structure name of a `proj`), to that constant's M. So M(c) equal in two
exports means c and everything it depends on, transitively, are the same declarations in both, up
to SHA-256 collisions. Numbering of names, levels and expressions does not enter.

Inside an inductive block the members refer to each other before the block is declared. Those
nodes are hashed twice: once with the member marked SELF, for the block's own hash, and once after
the block with the member's M, for every later use of the same shared expression.

Fails closed: an unknown record, key or value, a reference to a constant that is not yet declared
outside its own inductive block, or a second declaration of a name stops the run with an error.

usage: mhash.py EXPORT OUT.tsv      (OUT: kind <tab> M hex <tab> JSON list of name components)"""
import sys, json, hashlib, time

sha = hashlib.sha256
def H(*fields: bytes) -> bytes:
    h = sha()
    for f in fields:
        h.update(len(f).to_bytes(4, "big")); h.update(f)
    return h.digest()

BINDERS = {"default", "implicit", "instImplicit", "strictImplicit"}
def main(path: str, out: str) -> None:
    ND = [sha(b"anonymous").digest()]          # name digests, by `in` index
    NP, NC = [0], [None]                       # parent index and component, to print names
    LD = [sha(b"level zero").digest()]         # level digests, by `il` index
    D = bytearray(32)                          # expression digests, 32 bytes per `ie` index
    known = 1                                  # expressions 0..known-1 are defined (ie 0 is defined by its record)
    have = bytearray(1)                        # have[ie] = 1 once defined
    M: dict[bytes, bytes] = {}                 # name digest -> M, for declared constants
    decls: list[tuple[str, bytes, int]] = []   # (kind, M, name index) in file order
    pending: dict[int, tuple] = {}             # ie -> parsed node, while it depends on an undeclared name
    t0 = time.time(); nlines = 0

    def grow(i: int) -> None:
        need = i + 1 - len(have)
        if need > 0:
            have.extend(bytes(need)); D.extend(bytes(32 * need))
    def dig(i: int) -> bytes:
        if i >= len(have) or not have[i]:
            raise SystemExit(f"line {nlines}: expression {i} used before it is defined")
        return bytes(D[32 * i: 32 * i + 32])
    def name(i) -> bytes:
        if type(i) is not int or not 0 <= i < len(ND):
            raise SystemExit(f"line {nlines}: bad name index {i!r}")
        return ND[i]
    def level(i) -> bytes:
        if type(i) is not int or not 0 <= i < len(LD):
            raise SystemExit(f"line {nlines}: bad level index {i!r}")
        return LD[i]
    def names(xs) -> bytes:
        if type(xs) is not list: raise SystemExit(f"line {nlines}: expected a list of names")
        return H(*[name(x) for x in xs])
    def flag(v) -> bytes:
        if type(v) is not bool: raise SystemExit(f"line {nlines}: expected a boolean, got {v!r}")
        return b"1" if v else b"0"
    def num(v) -> bytes:
        if type(v) is not int or v < 0: raise SystemExit(f"line {nlines}: expected a natural number, got {v!r}")
        return str(v).encode()
    def keys(d, want, what) -> None:
        if type(d) is not dict or set(d) != set(want):
            raise SystemExit(f"line {nlines}: {what} has keys {sorted(d) if type(d) is dict else d!r}, expected {sorted(want)}")

    # A node is (tag, payload...). `ref` says how a mention of a constant enters the hash.
    def node_digest(nd: tuple, child, ref) -> bytes:
        tag = nd[0]
        if tag == "app": return H(b"app", child(nd[1]), child(nd[2]))
        if tag == "const": return H(b"const", ND[nd[1]], ref(nd[1]), *[LD[u] for u in nd[2]])
        # Binder names, binder info and the nondep flag of a let are left out. The kernel does not read
        # them, and lean4export does not write them canonically: it shares expressions that differ only
        # in these, so which variant is written depends on the order of its traversal.
        if tag in ("lam", "forallE"): return H(tag.encode(), child(nd[3]), child(nd[4]))
        if tag == "letE": return H(b"letE", child(nd[3]), child(nd[4]), child(nd[5]))
        if tag == "proj": return H(b"proj", ND[nd[1]], ref(nd[1]), nd[2], child(nd[3]))
        raise AssertionError(tag)
    def parse_expr(k: str, v) -> tuple:
        if k == "app":
            keys(v, ("fn", "arg"), "app"); return ("app", v["fn"], v["arg"])
        if k == "const":
            keys(v, ("name", "us"), "const"); name(v["name"])
            if type(v["us"]) is not list: raise SystemExit(f"line {nlines}: const.us is not a list")
            for u in v["us"]: level(u)
            return ("const", v["name"], tuple(v["us"]))
        if k in ("lam", "forallE"):
            keys(v, ("binderInfo", "body", "name", "type"), k)
            if v["binderInfo"] not in BINDERS: raise SystemExit(f"line {nlines}: binderInfo {v['binderInfo']!r}")
            name(v["name"]); return (k, v["binderInfo"].encode(), v["name"], v["type"], v["body"])
        if k == "letE":
            keys(v, ("body", "name", "nondep", "type", "value"), "letE")
            name(v["name"]); return ("letE", v["name"], flag(v["nondep"]), v["type"], v["value"], v["body"])
        if k == "proj":
            keys(v, ("idx", "struct", "typeName"), "proj")
            name(v["typeName"]); return ("proj", v["typeName"], num(v["idx"]), v["struct"])
        raise SystemExit(f"line {nlines}: unknown expression kind {k!r}")
    def children(nd: tuple) -> tuple:
        t = nd[0]
        return (nd[1], nd[2]) if t == "app" else () if t == "const" else (nd[3], nd[4]) if t in ("lam", "forallE") \
            else (nd[3], nd[4], nd[5]) if t == "letE" else (nd[3],)
    def mention(nd: tuple):
        return nd[1] if nd[0] in ("const", "proj") else None
    def real_ref(ni: int) -> bytes:
        return M[ND[ni]]

    def declare(kind: str, ni: int, m: bytes) -> None:
        if ND[ni] in M: raise SystemExit(f"line {nlines}: {kind} declares a name twice")
        M[ND[ni]] = m; decls.append((kind, m, ni))

    with open(path, "rb") as f:
        for raw in f:
            nlines += 1
            rec = json.loads(raw)
            if type(rec) is not dict: raise SystemExit(f"line {nlines}: not an object")
            if "ie" in rec:
                if len(rec) != 2: raise SystemExit(f"line {nlines}: expression record with {len(rec)} keys")
                i = rec["ie"]
                if type(i) is not int or i < 0: raise SystemExit(f"line {nlines}: bad ie")
                grow(i)
                if have[i]: raise SystemExit(f"line {nlines}: expression {i} defined twice")
                (k, v), = [(a, b) for a, b in rec.items() if a != "ie"]
                if k == "bvar": d = H(b"bvar", num(v))
                elif k == "sort": d = H(b"sort", level(v))
                elif k == "natVal":
                    if type(v) is not str or not v.isdigit(): raise SystemExit(f"line {nlines}: natVal {v!r}")
                    d = H(b"natVal", v.encode())
                elif k == "strVal":
                    if type(v) is not str: raise SystemExit(f"line {nlines}: strVal")
                    d = H(b"strVal", v.encode("utf-8", "surrogatepass"))
                else:
                    nd = parse_expr(k, v)
                    for c in children(nd):
                        if type(c) is not int or c < 0 or c >= len(have) or not have[c]:
                            raise SystemExit(f"line {nlines}: expression {i} uses {c!r} before it is defined")
                    mn = mention(nd)
                    if (mn is not None and ND[mn] not in M) or (pending and any(c in pending for c in children(nd))):
                        pending[i] = nd; d = bytes(32)          # placeholder until its inductive block is declared
                    else:
                        d = node_digest(nd, dig, real_ref)
                D[32 * i: 32 * i + 32] = d; have[i] = 1
            elif "in" in rec:
                if len(rec) != 2 or rec["in"] != len(ND): raise SystemExit(f"line {nlines}: name index out of sequence")
                if "str" in rec:
                    v = rec["str"]; keys(v, ("pre", "str"), "name")
                    if type(v["str"]) is not str: raise SystemExit(f"line {nlines}: name component")
                    ND.append(H(b"str", name(v["pre"]), v["str"].encode("utf-8", "surrogatepass"))); NP.append(v["pre"]); NC.append(v["str"])
                elif "num" in rec:
                    v = rec["num"]; keys(v, ("pre", "i"), "name")
                    ND.append(H(b"num", name(v["pre"]), num(v["i"]))); NP.append(v["pre"]); NC.append(v["i"])
                else: raise SystemExit(f"line {nlines}: unknown name record")
            elif "il" in rec:
                if len(rec) != 2 or rec["il"] != len(LD): raise SystemExit(f"line {nlines}: level index out of sequence")
                (k, v), = [(a, b) for a, b in rec.items() if a != "il"]
                if k == "succ": LD.append(H(b"succ", level(v)))
                elif k in ("max", "imax"):
                    if type(v) is not list or len(v) != 2: raise SystemExit(f"line {nlines}: {k}")
                    LD.append(H(k.encode(), level(v[0]), level(v[1])))
                elif k == "param": LD.append(H(b"param", name(v)))
                else: raise SystemExit(f"line {nlines}: unknown level kind {k!r}")
            elif "meta" in rec:
                if nlines != 1: raise SystemExit(f"line {nlines}: meta record not first")
                meta = json.dumps(rec, sort_keys=True)
            else:
                if len(rec) != 1: raise SystemExit(f"line {nlines}: declaration record with {len(rec)} keys")
                (kind, v), = rec.items()
                if kind == "inductive":
                    keys(v, ("types", "ctors", "recs"), "inductive")
                    members = []
                    for t in v["types"]:
                        keys(t, ("all", "ctors", "hasEta", "hasLargeElim", "hasProjections", "isImpredicative", "isK", "isRec", "isUnsafe",
                                 "levelParams", "name", "numIndices", "numNested", "numParams", "type"), "inductive type")
                        members.append(t["name"])
                    for c in v["ctors"]:
                        keys(c, ("cidx", "induct", "isUnsafe", "levelParams", "name", "numFields", "numParams", "type"), "constructor")
                        members.append(c["name"])
                    for r in v["recs"]:
                        keys(r, ("all", "isUnsafe", "k", "levelParams", "name", "numIndices", "numMinors", "numMotives", "numParams", "rules", "type"), "recursor")
                        members.append(r["name"])
                        for ru in r["rules"]: keys(ru, ("ctor", "nfields", "rhs"), "recursor rule")
                    for m in members: name(m)
                    mset = {ND[m] for m in members}
                    if len(mset) != len(members): raise SystemExit(f"line {nlines}: inductive block repeats a member")
                    view: dict[int, bytes] = {}
                    def vchild(c): return view[c] if c in view else dig(c)
                    def vref(ni):
                        nd_ = ND[ni]
                        if nd_ in mset: return H(b"SELF")
                        if nd_ not in M: raise SystemExit(f"line {nlines}: inductive block refers to an undeclared constant outside itself")
                        return M[nd_]
                    for i, nd in pending.items(): view[i] = node_digest(nd, vchild, vref)
                    def E(i):
                        if type(i) is not int or i < 0 or i >= len(have) or not have[i]: raise SystemExit(f"line {nlines}: bad expression {i!r}")
                        return view[i] if i in view else dig(i)
                    parts = [b"inductive"]
                    for t in v["types"]:
                        parts.append(H(b"type", name(t["name"]), names(t["levelParams"]), E(t["type"]), names(t["all"]), names(t["ctors"]),
                                       flag(t["hasEta"]), flag(t["hasLargeElim"]), flag(t["hasProjections"]), flag(t["isImpredicative"]),
                                       flag(t["isK"]), flag(t["isRec"]), flag(t["isUnsafe"]), num(t["numIndices"]), num(t["numNested"]), num(t["numParams"])))
                    for c in v["ctors"]:
                        parts.append(H(b"ctor", name(c["name"]), names(c["levelParams"]), E(c["type"]), name(c["induct"]), num(c["cidx"]),
                                       num(c["numFields"]), num(c["numParams"]), flag(c["isUnsafe"])))
                    for r in v["recs"]:
                        rules = H(*[H(name(ru["ctor"]), num(ru["nfields"]), E(ru["rhs"])) for ru in r["rules"]])
                        parts.append(H(b"rec", name(r["name"]), names(r["levelParams"]), E(r["type"]), names(r["all"]), flag(r["k"]), flag(r["isUnsafe"]),
                                       num(r["numIndices"]), num(r["numMinors"]), num(r["numMotives"]), num(r["numParams"]), rules))
                    block = H(*parts)
                    if any(t["isUnsafe"] for t in v["types"]) or any(c["isUnsafe"] for c in v["ctors"]) or any(r["isUnsafe"] for r in v["recs"]):
                        raise SystemExit(f"line {nlines}: unsafe inductive")
                    for t in v["types"]: declare("inductive", t["name"], H(b"member", block, name(t["name"])))
                    for c in v["ctors"]: declare("ctor", c["name"], H(b"member", block, name(c["name"])))
                    for r in v["recs"]: declare("rec", r["name"], H(b"member", block, name(r["name"])))
                    for i, nd in pending.items():                      # in definition order: children first
                        D[32 * i: 32 * i + 32] = node_digest(nd, dig, real_ref)
                    pending.clear()
                else:
                    if pending:
                        raise SystemExit(f"line {nlines}: a {kind} follows expressions that mention a constant not yet declared (not in dependency order)")
                    if kind == "thm":
                        keys(v, ("all", "levelParams", "name", "type", "value"), kind)
                        m = H(b"thm", name(v["name"]), names(v["levelParams"]), dig(v["type"]), dig(v["value"]), names(v["all"]))
                    elif kind == "def":
                        keys(v, ("all", "hints", "levelParams", "name", "safety", "type", "value"), kind)
                        if v["safety"] != "safe": raise SystemExit(f"line {nlines}: def with safety {v['safety']!r}")
                        hints = v["hints"]
                        if not (hints in ("abbrev", "opaque") or (type(hints) is dict and set(hints) == {"regular"} and type(hints["regular"]) is int)):
                            raise SystemExit(f"line {nlines}: def hints {hints!r}")
                        m = H(b"def", name(v["name"]), names(v["levelParams"]), dig(v["type"]), dig(v["value"]), names(v["all"]),
                              json.dumps(hints, sort_keys=True).encode())
                    elif kind == "opaque":
                        keys(v, ("all", "isUnsafe", "levelParams", "name", "type", "value"), kind)
                        if v["isUnsafe"] is not False: raise SystemExit(f"line {nlines}: unsafe opaque")
                        m = H(b"opaque", name(v["name"]), names(v["levelParams"]), dig(v["type"]), dig(v["value"]), names(v["all"]))
                    elif kind == "axiom":
                        keys(v, ("isUnsafe", "levelParams", "name", "type"), kind)
                        if v["isUnsafe"] is not False: raise SystemExit(f"line {nlines}: unsafe axiom")
                        m = H(b"axiom", name(v["name"]), names(v["levelParams"]), dig(v["type"]))
                    elif kind == "quot":
                        keys(v, ("kind", "levelParams", "name", "type"), kind)
                        if v["kind"] not in ("type", "ctor", "lift", "ind"): raise SystemExit(f"line {nlines}: quot kind {v['kind']!r}")
                        m = H(b"quot", v["kind"].encode(), name(v["name"]), names(v["levelParams"]), dig(v["type"]))
                    else:
                        raise SystemExit(f"line {nlines}: unknown record kind {kind!r}")
                    declare(kind, v["name"], m)
            if nlines % 5_000_000 == 0:
                print(f"  {nlines:,} lines, {len(decls):,} declarations, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    if pending: raise SystemExit("the export ends with expressions that mention undeclared constants")

    def comps(i: int) -> list:
        out = []
        while i: out.append(NC[i]); i = NP[i]
        return out[::-1]
    whole = sha()
    with open(out, "w", encoding="utf-8") as g:
        for kind, m, ni in decls:
            line = f"{kind}\t{m.hex()}\t{json.dumps(comps(ni), ensure_ascii=False, separators=(',', ':'))}\n"
            g.write(line); whole.update(line.encode("utf-8", "surrogatepass"))
    from collections import Counter
    cnt = Counter(k for k, _, _ in decls)
    print(f"{path}\n  {meta}\n  {nlines:,} lines, {len(ND) - 1:,} names, {len(have):,} expressions, {len(decls):,} declarations: "
          + ", ".join(f"{k} {c:,}" for k, c in sorted(cnt.items())) + f"\n  table SHA-256 {whole.hexdigest()[:16]}, {time.time() - t0:.0f} s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
