#!/usr/bin/env python3
"""
Canonical index-independent Merkle-DAG structural hasher & diff for Lean 4 exports.

Pure Python stdlib; leaves `collaboration/ShardedReplay/` untouched.

Given two `leanexport` NDJSON files (format 3.2.0), computes for every safe
declaration supernode (singleton `thm`/`def`/`opaque`/`axiom`/`quot` or atomic
`inductive` block) a canonical SHA-256 Merkle-DAG hash that is:
  1. 100% independent of `in` / `il` / `ie` integer index numbering;
  2. 100% independent of file declaration ordering (even across non-topological
     permutations, via exact Kahn topological evaluation when forward edges occur);
  3. Cryptographically committed to EVERY kernel-relevant syntactic field of
     the declaration (`levelParams`, `type`, `value`, `hints`, `safety`, `all`,
     `quot.kind`, inductive `types`/`ctors`/`recs`/`rules`/flags, `mdata`,
     literals) AND to the Merkle hashes of EVERY transitive dependency, while
     ignoring kernel-invisible binder metadata (`lam`/`forallE` binder name and
     `binderInfo`, `letE` binder name and `nondep`) whose representation in
     `lean4export` varies with expression-sharing traversal order!

Memory footprint: uses flat `bytearray` 32-byte digest tables (`~32 B` per `in`,
`il`, `ie` — `< 1 GB` RAM even on a 3 GB / 20M-expression export in strict file
order).

Usage:
  python3 -B collaboration/DiffReplay/export_diff.py OLD.export NEW.export \\
      --out-list fresh.list --stats
"""

from __future__ import annotations

import argparse
from array import array
from collections import deque
import hashlib
import json
import os
import struct
import sys
import time
from typing import Any

# ===========================================================================
# Canonical Lean Name helpers & pinned standard axiom AST shapes
# (Self-contained so DiffReplay has zero write/runtime coupling to ShardedReplay.)
# ===========================================================================

def canonical_name_key(components: list[Any]) -> str:
    return json.dumps(components, separators=(",", ":"), ensure_ascii=False)


def human_name(components: list[Any]) -> str:
    return ".".join(str(c) for c in components)


def format_lean_name(components: list[Any]) -> str:
    parts: list[str] = []
    for c in components:
        if isinstance(c, int):
            parts.append(str(c))
        else:
            s = str(c)
            if not s or "." in s or "«" in s or "»" in s or any(ch.isspace() for ch in s):
                parts.append(f"«{s}»")
            else:
                parts.append(s)
    return ".".join(parts)


def parse_decl_key(spec: str) -> str:
    s = spec.strip()
    if s.startswith("["):
        try:
            comps = json.loads(s)
        except json.JSONDecodeError as e:
            raise ValueError(f"invalid JSON declaration name {spec!r}: {e}") from e
        if not isinstance(comps, list) or not comps:
            raise ValueError(f"invalid JSON declaration name {spec!r}: expected non-empty array")
        for c in comps:
            if isinstance(c, bool) or not (isinstance(c, str) or (isinstance(c, int) and c >= 0)):
                raise ValueError(f"invalid Name component {c!r} in {spec!r}")
        return canonical_name_key(comps)
    parts = s.split(".")
    if not parts or any(p == "" for p in parts):
        raise ValueError(f"invalid declaration name {spec!r}")
    return canonical_name_key(parts)


_KEY_PROPEXT = canonical_name_key(["propext"])
_KEY_CHOICE = canonical_name_key(["Classical", "choice"])
_KEY_QUOT_SOUND = canonical_name_key(["Quot", "sound"])

_KEY_IFF = canonical_name_key(["Iff"])
_KEY_EQ = canonical_name_key(["Eq"])
_KEY_NONEMPTY = canonical_name_key(["Nonempty"])
_KEY_QUOT = canonical_name_key(["Quot"])
_KEY_QUOT_MK = canonical_name_key(["Quot", "mk"])
_KEY_QUOT_LIFT = canonical_name_key(["Quot", "lift"])
_KEY_QUOT_IND = canonical_name_key(["Quot", "ind"])

ALLOWED_AXIOM_KEYS = frozenset({_KEY_PROPEXT, _KEY_CHOICE, _KEY_QUOT_SOUND})
QUOT_NAME_KEYS = frozenset({_KEY_QUOT, _KEY_QUOT_MK, _KEY_QUOT_LIFT, _KEY_QUOT_IND})
MAX_AXIOM_AST_NODES = 64

_L_ZERO = ("zero",)
_L_ONE = ("succ", _L_ZERO)
_L_P0 = ("lparam", 0)
_L_MAX_1_P0 = ("max", (_L_ONE, _L_P0))


def _bvar(i: int) -> tuple[Any, ...]:
    return ("bvar", i)


def _sort(lv: tuple[Any, ...]) -> tuple[Any, ...]:
    return ("sort", lv)


def _const(key: str, us: tuple[tuple[Any, ...], ...]) -> tuple[Any, ...]:
    return ("const", key, us)


def _app(fn: tuple[Any, ...], arg: tuple[Any, ...]) -> tuple[Any, ...]:
    return ("app", fn, arg)


def _app2(f: tuple[Any, ...], a: tuple[Any, ...], b: tuple[Any, ...]) -> tuple[Any, ...]:
    return _app(_app(f, a), b)


def _app3(
    f: tuple[Any, ...], a: tuple[Any, ...], b: tuple[Any, ...], c: tuple[Any, ...]
) -> tuple[Any, ...]:
    return _app(_app2(f, a, b), c)


def _forall(ty: tuple[Any, ...], body: tuple[Any, ...]) -> tuple[Any, ...]:
    return ("forallE", ty, body)


_PROPEXT_TYPE = _forall(
    _sort(_L_ZERO),
    _forall(
        _sort(_L_ZERO),
        _forall(
            _app2(_const(_KEY_IFF, ()), _bvar(1), _bvar(0)),
            _app3(_const(_KEY_EQ, (_L_ONE,)), _sort(_L_ZERO), _bvar(2), _bvar(1)),
        ),
    ),
)

_CHOICE_TYPE = _forall(
    _sort(_L_P0),
    _forall(
        _app(_const(_KEY_NONEMPTY, (_L_P0,)), _bvar(0)),
        _bvar(1),
    ),
)

_QUOT_SOUND_TYPE = _forall(
    _sort(_L_P0),
    _forall(
        _forall(_bvar(0), _forall(_bvar(1), _sort(_L_ZERO))),
        _forall(
            _bvar(1),
            _forall(
                _bvar(2),
                _forall(
                    _app2(_bvar(2), _bvar(1), _bvar(0)),
                    _app3(
                        _const(_KEY_EQ, (_L_MAX_1_P0,)),
                        _app2(_const(_KEY_QUOT, (_L_P0,)), _bvar(4), _bvar(3)),
                        _app3(_const(_KEY_QUOT_MK, (_L_P0,)), _bvar(4), _bvar(3), _bvar(2)),
                        _app3(_const(_KEY_QUOT_MK, (_L_P0,)), _bvar(4), _bvar(3), _bvar(1)),
                    ),
                ),
            ),
        ),
    ),
)

EXPECTED_AXIOM_SHAPES: dict[str, tuple[int, tuple[Any, ...]]] = {
    _KEY_PROPEXT: (0, _PROPEXT_TYPE),
    _KEY_CHOICE: (1, _CHOICE_TYPE),
    _KEY_QUOT_SOUND: (1, _QUOT_SOUND_TYPE),
}


def _sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def _pack_u64(n: int) -> bytes:
    return struct.pack("<Q", n)


def _pack_str(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack("<I", len(b)) + b


def _pack_bool(v: bool) -> bytes:
    return b"\x01" if v else b"\x00"


_H_NAME_ANON = _sha256(b"N:anon")
_H_LVL_ZERO = _sha256(b"L:zero")


class NameTable:
    """Compact 0-indexed Lean Name table + flat 32-byte canonical SHA-256 table."""

    def __init__(self) -> None:
        self.pre = array("i", [-1])
        self.tok: list[str | int | None] = [None]
        self.hashes = bytearray(_H_NAME_ANON)

    def __len__(self) -> int:
        return len(self.tok)

    def get_hash(self, nid: int) -> bytes:
        off = nid * 32
        return bytes(self.hashes[off : off + 32])

    def add_str(self, idx: int, pre: int, s: str) -> None:
        if idx != len(self.tok):
            raise ValueError(f"non-dense name id {idx}, expected {len(self.tok)}")
        if not (0 <= pre < idx):
            raise ValueError(f"invalid name parent {pre} for id {idx}")
        if not isinstance(s, str):
            raise ValueError(f"invalid string name component {s!r} for id {idx}")
        self.pre.append(pre)
        self.tok.append(s)
        off = pre * 32
        h = hashlib.sha256()
        h.update(b"N:str\x00")
        h.update(self.hashes[off : off + 32])
        h.update(_pack_str(s))
        self.hashes.extend(h.digest())

    def add_num(self, idx: int, pre: int, n: int) -> None:
        if idx != len(self.tok):
            raise ValueError(f"non-dense name id {idx}, expected {len(self.tok)}")
        if not (0 <= pre < idx):
            raise ValueError(f"invalid name parent {pre} for id {idx}")
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError(f"invalid numeric name component {n!r} for id {idx}")
        self.pre.append(pre)
        self.tok.append(n)
        off = pre * 32
        h = hashlib.sha256()
        h.update(b"N:num\x00")
        h.update(self.hashes[off : off + 32])
        h.update(_pack_str(str(n)))
        self.hashes.extend(h.digest())

    def components(self, nid: int) -> list[str | int]:
        if not (0 < nid < len(self.tok)):
            raise ValueError(f"invalid constant name id {nid}")
        out: list[str | int] = []
        cur = nid
        while cur > 0:
            t = self.tok[cur]
            assert t is not None
            out.append(t)
            cur = self.pre[cur]
        out.reverse()
        return out

    def key_and_display(self, nid: int) -> tuple[str, str, str]:
        comps = self.components(nid)
        return canonical_name_key(comps), human_name(comps), format_lean_name(comps)


def _check_expr_id(eid: Any, num_exprs: int, ctx: str) -> int:
    if isinstance(eid, bool) or not isinstance(eid, int) or not (0 <= eid < num_exprs):
        raise ValueError(f"{ctx}: invalid expr id {eid!r} (num_exprs={num_exprs})")
    return eid


def _check_name_id(nid: Any, num_names: int, ctx: str, allow_anon: bool = False) -> int:
    lo = 0 if allow_anon else 1
    if isinstance(nid, bool) or not isinstance(nid, int) or not (lo <= nid < num_names):
        raise ValueError(f"{ctx}: invalid name id {nid!r} (num_names={num_names})")
    return nid


def _check_level_id(lid: Any, num_levels: int, ctx: str) -> int:
    if isinstance(lid, bool) or not isinstance(lid, int) or not (0 <= lid < num_levels):
        raise ValueError(f"{ctx}: invalid level id {lid!r} (num_levels={num_levels})")
    return lid


def _hash_mdata_payload(data: Any, names: NameTable, ctx: str) -> bytes:
    """Index-independent canonical hash of `mdata.data` (resolving Lean Name IDs)."""
    h = hashlib.sha256()
    h.update(b"MDATA\x00")
    if isinstance(data, list):
        h.update(b"L")
        h.update(_pack_u64(len(data)))
        for item in data:
            h.update(_hash_mdata_item(item, names, ctx))
    elif isinstance(data, dict):
        h.update(b"D")
        items = sorted(data.items())
        h.update(_pack_u64(len(items)))
        for k, v in items:
            h.update(_pack_str(str(k)))
            h.update(_hash_mdata_item(v, names, ctx))
    else:
        h.update(b"J")
        h.update(json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8"))
    return h.digest()


def _hash_mdata_item(val: Any, names: NameTable, ctx: str) -> bytes:
    if isinstance(val, dict):
        h = hashlib.sha256()
        h.update(b"MD_OBJ\x00")
        for k in sorted(val.keys()):
            v = val[k]
            h.update(_pack_str(str(k)))
            if k in ("k", "name", "ofName") and isinstance(v, int) and not isinstance(v, bool) and 0 <= v < len(names):
                h.update(b"N")
                h.update(names.get_hash(v))
            else:
                h.update(_hash_mdata_item(v, names, ctx))
        return h.digest()
    if isinstance(val, list):
        h = hashlib.sha256()
        h.update(b"MD_ARR\x00")
        h.update(_pack_u64(len(val)))
        for el in val:
            h.update(_hash_mdata_item(el, names, ctx))
        return h.digest()
    return _sha256(b"MD_LIT\x00" + json.dumps(val, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def _hash_hints(hints: Any) -> bytes:
    """Canonical hash of Lean ReducibilityHints (`opaque` | `abbrev` | `{"regular": n}`)."""
    if hints is None:
        return _sha256(b"HINTS:none")
    return _sha256(b"HINTS:" + json.dumps(hints, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def _resolve_level(
    lid: int,
    levels: list[tuple[Any, ...]],
    lparam_key_map: dict[str, int],
    names: NameTable,
    depth: int = 0,
) -> tuple[Any, ...] | None:
    if depth > 32:
        return None
    rec = levels[lid]
    tag = rec[0]
    if tag == "zero":
        return _L_ZERO
    if tag == "succ":
        sub = _resolve_level(rec[1], levels, lparam_key_map, names, depth + 1)
        return ("succ", sub) if sub is not None else None
    if tag == "max":
        subs = tuple(_resolve_level(x, levels, lparam_key_map, names, depth + 1) for x in rec[1])
        if any(s is None for s in subs):
            return None
        return ("max", subs)
    if tag == "imax":
        subs = tuple(_resolve_level(x, levels, lparam_key_map, names, depth + 1) for x in rec[1])
        if any(s is None for s in subs):
            return None
        return ("imax", subs)
    if tag == "param":
        lp_key = canonical_name_key(names.components(rec[1]))
        idx = lparam_key_map.get(lp_key)
        if idx is None:
            return None
        return ("lparam", idx)
    return None


def _resolve_expr_levels(
    ast: tuple[Any, ...],
    levels: list[tuple[Any, ...]],
    lparam_key_map: dict[str, int],
    names: NameTable,
) -> tuple[Any, ...] | None:
    tag = ast[0]
    if tag == "bvar":
        return ast
    if tag == "sort":
        lv = _resolve_level(ast[1], levels, lparam_key_map, names)
        return ("sort", lv) if lv is not None else None
    if tag == "const":
        us = tuple(_resolve_level(u, levels, lparam_key_map, names) for u in ast[2])
        if any(u is None for u in us):
            return None
        return ("const", ast[1], us)
    if tag == "app":
        fn = _resolve_expr_levels(ast[1], levels, lparam_key_map, names)
        arg = _resolve_expr_levels(ast[2], levels, lparam_key_map, names)
        return ("app", fn, arg) if (fn is not None and arg is not None) else None
    if tag == "forallE":
        ty = _resolve_expr_levels(ast[1], levels, lparam_key_map, names)
        bd = _resolve_expr_levels(ast[2], levels, lparam_key_map, names)
        return ("forallE", ty, bd) if (ty is not None and bd is not None) else None
    return None


def _parse_expr_record(
    obj: dict[str, Any], num_exprs: int, num_names: int, num_levels: int, lineno: int, names: NameTable
) -> tuple[tuple[Any, ...], list[int], list[int]]:
    """
    Validate an `ie` record and return (compact_ast_tuple, direct_const_nids, child_eids).
    Every field affecting Lean's kernel AST is captured in `compact_ast_tuple`.
    """
    ctx = f"line {lineno}"
    if "bvar" in obj:
        bv = obj["bvar"]
        if isinstance(bv, bool) or not isinstance(bv, int) or bv < 0:
            raise ValueError(f"{ctx}: invalid bvar {bv!r}")
        return ("bvar", bv), [], []
    if "sort" in obj:
        lv = _check_level_id(obj["sort"], num_levels, ctx)
        return ("sort", lv), [], []
    if "const" in obj:
        c = obj["const"]
        nid = _check_name_id(c["name"], num_names, ctx)
        us = tuple(_check_level_id(lv, num_levels, ctx) for lv in c.get("us", ()))
        return ("const", nid, us), [nid], []
    if "app" in obj:
        a = obj["app"]
        fn = _check_expr_id(a["fn"], num_exprs, ctx)
        arg = _check_expr_id(a["arg"], num_exprs, ctx)
        return ("app", fn, arg), [], [fn, arg]
    if "lam" in obj:
        l = obj["lam"]
        bn = _check_name_id(l["name"], num_names, ctx, allow_anon=True)
        bi = str(l.get("binderInfo", "default"))
        ty = _check_expr_id(l["type"], num_exprs, ctx)
        bd = _check_expr_id(l["body"], num_exprs, ctx)
        return ("lam", bn, bi, ty, bd), [], [ty, bd]
    if "forallE" in obj:
        f = obj["forallE"]
        bn = _check_name_id(f["name"], num_names, ctx, allow_anon=True)
        bi = str(f.get("binderInfo", "default"))
        ty = _check_expr_id(f["type"], num_exprs, ctx)
        bd = _check_expr_id(f["body"], num_exprs, ctx)
        return ("forallE", bn, bi, ty, bd), [], [ty, bd]
    if "letE" in obj:
        l = obj["letE"]
        bn = _check_name_id(l["name"], num_names, ctx, allow_anon=True)
        nd = bool(l.get("nondep", l.get("nonDep", False)))
        ty = _check_expr_id(l["type"], num_exprs, ctx)
        val = _check_expr_id(l["value"], num_exprs, ctx)
        bd = _check_expr_id(l["body"], num_exprs, ctx)
        return ("letE", bn, nd, ty, val, bd), [], [ty, val, bd]
    if "proj" in obj:
        p = obj["proj"]
        tn = _check_name_id(p["typeName"], num_names, ctx)
        pidx = p["idx"]
        if isinstance(pidx, bool) or not isinstance(pidx, int) or pidx < 0:
            raise ValueError(f"{ctx}: invalid proj idx {pidx!r}")
        st = _check_expr_id(p["struct"], num_exprs, ctx)
        return ("proj", tn, pidx, st), [tn], [st]
    if "natVal" in obj:
        nv = str(obj["natVal"])
        return ("natVal", nv), [], []
    if "strVal" in obj:
        sv = str(obj["strVal"])
        return ("strVal", sv), [], []
    if "byteArrayVal" in obj:
        bv_json = json.dumps(obj["byteArrayVal"], sort_keys=True, separators=(",", ":"))
        return ("byteArrayVal", bv_json), [], []
    if "mdata" in obj:
        m = obj["mdata"]
        sub = _check_expr_id(m["expr"], num_exprs, ctx)
        mh = _hash_mdata_payload(m.get("data"), names, ctx)
        return ("mdata", mh, sub), [], [sub]
    raise ValueError(f"{ctx}: unrecognized expr record keys {sorted(obj.keys())}")


def _hash_expr_ast(
    ast: tuple[Any, ...],
    name_hashes: bytearray,
    lvl_hashes: bytearray,
    expr_hashes: bytearray,
    merkle_of_name: dict[int, bytes],
    self_nids: frozenset[int] | None = None,
    override_expr_hashes: dict[int, bytes] | None = None,
) -> bytes:
    """
    Compute the canonical 32-byte Merkle SHA-256 of one `ie` expression AST.
    Every external constant `nid` commits to `name_h[nid] || merkle_of_name[nid]`;
    a self-reference `nid in self_nids` (atomic inductive block) commits to `SELF || name_h[nid]`.
    """
    tag = ast[0]
    h = hashlib.sha256()

    def _eh(eid: int) -> bytes:
        if override_expr_hashes is not None and eid in override_expr_hashes:
            return override_expr_hashes[eid]
        off = eid * 32
        return bytes(expr_hashes[off : off + 32])

    def _nh(nid: int) -> bytes:
        off = nid * 32
        return bytes(name_hashes[off : off + 32])

    def _lh(lid: int) -> bytes:
        off = lid * 32
        return bytes(lvl_hashes[off : off + 32])

    if tag == "bvar":
        h.update(b"E:bvar\x00")
        h.update(_pack_u64(ast[1]))
    elif tag == "sort":
        h.update(b"E:sort\x00")
        h.update(_lh(ast[1]))
    elif tag == "const":
        _, nid, us = ast
        h.update(b"E:const\x00")
        h.update(_nh(nid))
        if self_nids is not None and nid in self_nids:
            h.update(b"S")
        else:
            mh = merkle_of_name.get(nid)
            if mh is None:
                raise KeyError(f"unresolved const nid {nid}")
            h.update(b"X")
            h.update(mh)
        h.update(_pack_u64(len(us)))
        for u in us:
            h.update(_lh(u))
    elif tag == "app":
        h.update(b"E:app\x00")
        h.update(_eh(ast[1]))
        h.update(_eh(ast[2]))
    elif tag == "lam":
        # Kernel ignores binder name and binderInfo (lean4export shares exprs
        # differing only in binder metadata, so traversal order changes them).
        _, _bn, _bi, ty, bd = ast
        h.update(b"E:lam\x00")
        h.update(_eh(ty))
        h.update(_eh(bd))
    elif tag == "forallE":
        _, _bn, _bi, ty, bd = ast
        h.update(b"E:forallE\x00")
        h.update(_eh(ty))
        h.update(_eh(bd))
    elif tag == "letE":
        # Kernel ignores let binder name and nondep flag.
        _, _bn, _nd, ty, val, bd = ast
        h.update(b"E:letE\x00")
        h.update(_eh(ty))
        h.update(_eh(val))
        h.update(_eh(bd))
    elif tag == "proj":
        _, tn, pidx, st = ast
        h.update(b"E:proj\x00")
        h.update(_nh(tn))
        if self_nids is not None and tn in self_nids:
            h.update(b"S")
        else:
            mh = merkle_of_name.get(tn)
            if mh is None:
                raise KeyError(f"unresolved proj typeName nid {tn}")
            h.update(b"X")
            h.update(mh)
        h.update(_pack_u64(pidx))
        h.update(_eh(st))
    elif tag == "natVal":
        h.update(b"E:natVal\x00")
        h.update(_pack_str(ast[1]))
    elif tag == "strVal":
        h.update(b"E:strVal\x00")
        h.update(_pack_str(ast[1]))
    elif tag == "byteArrayVal":
        h.update(b"E:byteArrayVal\x00")
        h.update(_pack_str(ast[1]))
    elif tag == "mdata":
        h.update(b"E:mdata\x00")
        h.update(ast[1])
        h.update(_eh(ast[2]))
    else:
        raise ValueError(f"unknown expr AST tag {tag!r}")
    return h.digest()


def _hash_decl_record(
    kind: str,
    obj: dict[str, Any],
    names: NameTable,
    num_exprs: int,
    expr_hashes: bytearray,
    override_expr_hashes: dict[int, bytes] | None,
    lineno: int,
) -> bytes:
    """
    Compute the canonical 32-byte Merkle SHA-256 of a replayable declaration
    given already-computed canonical expression hashes.
    """
    ctx = f"line {lineno}"
    num_names = len(names)
    h = hashlib.sha256()

    def _eh(eid: int) -> bytes:
        _check_expr_id(eid, num_exprs, ctx)
        if override_expr_hashes is not None and eid in override_expr_hashes:
            return override_expr_hashes[eid]
        off = eid * 32
        return bytes(expr_hashes[off : off + 32])

    def _nh(nid: int) -> bytes:
        _check_name_id(nid, num_names, ctx)
        return names.get_hash(nid)

    def _hash_name_list(nids: list[int]) -> None:
        h.update(_pack_u64(len(nids)))
        for nid in nids:
            h.update(_nh(nid))

    if kind == "axiom":
        a = obj["axiom"]
        h.update(b"D:axiom\x00")
        h.update(_nh(a["name"]))
        _hash_name_list(a.get("levelParams", []))
        h.update(_eh(a["type"]))
        h.update(_pack_bool(bool(a.get("isUnsafe", False))))
        return h.digest()

    if kind == "def":
        d = obj["def"]
        h.update(b"D:def\x00")
        h.update(_nh(d["name"]))
        _hash_name_list(d.get("levelParams", []))
        h.update(_eh(d["type"]))
        h.update(_eh(d["value"]))
        h.update(_pack_str(str(d.get("safety", "safe"))))
        h.update(_hash_hints(d.get("hints")))
        _hash_name_list(d.get("all", [d["name"]]))
        return h.digest()

    if kind == "thm":
        t = obj["thm"]
        h.update(b"D:thm\x00")
        h.update(_nh(t["name"]))
        _hash_name_list(t.get("levelParams", []))
        h.update(_eh(t["type"]))
        h.update(_eh(t["value"]))
        _hash_name_list(t.get("all", [t["name"]]))
        return h.digest()

    if kind == "opaque":
        o = obj["opaque"]
        h.update(b"D:opaque\x00")
        h.update(_nh(o["name"]))
        _hash_name_list(o.get("levelParams", []))
        h.update(_eh(o["type"]))
        h.update(_eh(o["value"]))
        h.update(_pack_bool(bool(o.get("isUnsafe", False))))
        _hash_name_list(o.get("all", [o["name"]]))
        return h.digest()

    if kind == "quot":
        q = obj["quot"]
        h.update(b"D:quot\x00")
        h.update(_nh(q["name"]))
        _hash_name_list(q.get("levelParams", []))
        h.update(_eh(q["type"]))
        h.update(_pack_str(str(q.get("kind", ""))))
        return h.digest()

    if kind == "inductive":
        ind = obj["inductive"]
        h.update(b"D:inductive\x00")
        types = ind.get("types", [])
        ctors = ind.get("ctors", [])
        recs = ind.get("recs", [])

        h.update(_pack_u64(len(types)))
        for t in types:
            h.update(_nh(t["name"]))
            _hash_name_list(t.get("levelParams", []))
            h.update(_eh(t["type"]))
            h.update(_pack_u64(int(t.get("numParams", 0))))
            h.update(_pack_u64(int(t.get("numIndices", 0))))
            _hash_name_list(t.get("all", []))
            _hash_name_list(t.get("ctors", []))
            h.update(_pack_u64(int(t.get("numNested", 0))))
            h.update(_pack_bool(bool(t.get("isRec", False))))
            h.update(_pack_bool(bool(t.get("isUnsafe", False))))
            h.update(_pack_bool(bool(t.get("isReflexive", False))))

        h.update(_pack_u64(len(ctors)))
        for c in ctors:
            h.update(_nh(c["name"]))
            _hash_name_list(c.get("levelParams", []))
            h.update(_eh(c["type"]))
            h.update(_nh(c["induct"]))
            h.update(_pack_u64(int(c.get("cidx", 0))))
            h.update(_pack_u64(int(c.get("numParams", 0))))
            h.update(_pack_u64(int(c.get("numFields", 0))))
            h.update(_pack_bool(bool(c.get("isUnsafe", False))))

        h.update(_pack_u64(len(recs)))
        for r in recs:
            h.update(_nh(r["name"]))
            _hash_name_list(r.get("levelParams", []))
            h.update(_eh(r["type"]))
            _hash_name_list(r.get("all", []))
            h.update(_pack_u64(int(r.get("numParams", 0))))
            h.update(_pack_u64(int(r.get("numIndices", 0))))
            h.update(_pack_u64(int(r.get("numMotives", 0))))
            h.update(_pack_u64(int(r.get("numMinors", 0))))
            rules = r.get("rules", [])
            h.update(_pack_u64(len(rules)))
            for rule in rules:
                h.update(_nh(rule["ctor"]))
                h.update(_pack_u64(int(rule.get("nfields", 0))))
                h.update(_eh(rule["rhs"]))
            h.update(_pack_bool(bool(r.get("k", False))))
            h.update(_pack_bool(bool(r.get("isUnsafe", False))))
        return h.digest()

    raise ValueError(f"{ctx}: unknown declaration kind {kind!r}")


def _parse_decl_header(
    obj: dict[str, Any],
    names: NameTable,
    num_exprs: int,
    lineno: int,
    levels: list[tuple[Any, ...]] | None = None,
    small_expr_ast: dict[int, tuple[int, tuple[Any, ...]]] | None = None,
    check_axioms: bool = True,
) -> tuple[str, list[int], list[int], bool, str | None]:
    ctx = f"line {lineno}"
    num_names = len(names)

    if "axiom" in obj:
        a = obj["axiom"]
        nid = _check_name_id(a["name"], num_names, ctx)
        e_type = _check_expr_id(a["type"], num_exprs, ctx)
        is_unsafe = bool(a.get("isUnsafe", False))
        key, _, fname = names.key_and_display(nid)
        if is_unsafe:
            return "axiom", [nid], [e_type], False, f"unsafe axiom '{fname}' (key={key}) at {ctx}"
        if check_axioms:
            if key not in ALLOWED_AXIOM_KEYS:
                return "axiom", [nid], [e_type], True, f"disallowed axiom '{fname}' (key={key}) at {ctx}"
            lp_raw = a.get("levelParams", [])
            if not isinstance(lp_raw, list):
                raise ValueError(f"{ctx}: invalid axiom levelParams")
            lparam_key_map: dict[str, int] = {}
            for lp_i, lp_nid in enumerate(lp_raw):
                _check_name_id(lp_nid, num_names, ctx)
                lp_key = canonical_name_key(names.components(lp_nid))
                if lp_key in lparam_key_map:
                    return "axiom", [nid], [e_type], True, f"axiom '{fname}' duplicate levelParam at {ctx}"
                lparam_key_map[lp_key] = lp_i
            exp_num_lp, exp_ast = EXPECTED_AXIOM_SHAPES[key]
            if len(lp_raw) != exp_num_lp:
                return (
                    "axiom",
                    [nid],
                    [e_type],
                    True,
                    f"axiom '{fname}' (key={key}) has {len(lp_raw)} levelParam(s), expected {exp_num_lp} at {ctx}",
                )
            raw_entry = small_expr_ast.get(e_type) if small_expr_ast is not None else None
            resolved_ast = (
                _resolve_expr_levels(raw_entry[1], levels, lparam_key_map, names)
                if (raw_entry is not None and levels is not None)
                else None
            )
            if resolved_ast != exp_ast:
                return (
                    "axiom",
                    [nid],
                    [e_type],
                    True,
                    f"axiom '{fname}' (key={key}) type does not match pinned standard shape at {ctx}",
                )
        return "axiom", [nid], [e_type], True, None

    if "def" in obj:
        d = obj["def"]
        nid = _check_name_id(d["name"], num_names, ctx)
        e_type = _check_expr_id(d["type"], num_exprs, ctx)
        e_val = _check_expr_id(d["value"], num_exprs, ctx)
        safety = d.get("safety", "safe")
        if safety not in ("safe", "unsafe", "partial"):
            raise ValueError(f"{ctx}: invalid def safety {safety!r}")
        return "def", [nid], [e_type, e_val], (safety == "safe"), None

    if "thm" in obj:
        t = obj["thm"]
        nid = _check_name_id(t["name"], num_names, ctx)
        e_type = _check_expr_id(t["type"], num_exprs, ctx)
        e_val = _check_expr_id(t["value"], num_exprs, ctx)
        return "thm", [nid], [e_type, e_val], True, None

    if "opaque" in obj:
        o = obj["opaque"]
        nid = _check_name_id(o["name"], num_names, ctx)
        e_type = _check_expr_id(o["type"], num_exprs, ctx)
        e_val = _check_expr_id(o["value"], num_exprs, ctx)
        is_unsafe = bool(o.get("isUnsafe", False))
        return "opaque", [nid], [e_type, e_val], (not is_unsafe), None

    if "quot" in obj:
        q = obj["quot"]
        nid = _check_name_id(q["name"], num_names, ctx)
        e_type = _check_expr_id(q["type"], num_exprs, ctx)
        key, _, fname = names.key_and_display(nid)
        if key not in QUOT_NAME_KEYS:
            return "quot", [nid], [e_type], True, f"non-standard quot constant '{fname}' (key={key}) at {ctx}"
        return "quot", [nid], [e_type], True, None

    if "inductive" in obj:
        ind = obj["inductive"]
        types = ind.get("types", [])
        ctors = ind.get("ctors", [])
        recs = ind.get("recs", [])
        if not types:
            raise ValueError(f"{ctx}: inductive block with empty types")
        members: list[int] = []
        expr_ids: list[int] = []
        type_unsafes: list[bool] = []
        for t in types:
            members.append(_check_name_id(t["name"], num_names, ctx))
            expr_ids.append(_check_expr_id(t["type"], num_exprs, ctx))
            type_unsafes.append(bool(t.get("isUnsafe", False)))
        any_safe = any(not u for u in type_unsafes)
        any_unsafe = any(type_unsafes)
        if any_safe and any_unsafe:
            return "inductive", members, expr_ids, False, f"mixed safe/unsafe inductive block at {ctx}"
        for c in ctors:
            members.append(_check_name_id(c["name"], num_names, ctx))
            expr_ids.append(_check_expr_id(c["type"], num_exprs, ctx))
            if any_safe and bool(c.get("isUnsafe", False)):
                return "inductive", members, expr_ids, False, f"safe inductive with unsafe ctor at {ctx}"
        for r in recs:
            members.append(_check_name_id(r["name"], num_names, ctx))
            expr_ids.append(_check_expr_id(r["type"], num_exprs, ctx))
            for rule in r.get("rules", ()):
                _check_name_id(rule["ctor"], num_names, ctx)
                expr_ids.append(_check_expr_id(rule["rhs"], num_exprs, ctx))
            if any_safe and bool(r.get("isUnsafe", False)):
                return "inductive", members, expr_ids, False, f"safe inductive with unsafe rec at {ctx}"
        return "inductive", members, expr_ids, any_safe, None

    raise ValueError(f"{ctx}: unrecognized top-level record keys {sorted(obj.keys())}")


def _kahn_and_merkle_pass(
    export_path: str,
    node_of_name: dict[int, int],
    node_labels: list[str],
    node_is_atomic_block: list[bool],
    num_nodes: int,
    need_rehash: bool,
) -> tuple[bool, str, dict[str, bytes], dict[str, bytes]]:
    """
    Exact Pass 2 used when either `--always-kahn` is requested OR non-self forward
    references exist (e.g. a non-topologically permuted export).
    Verifies absence of dangling references and cycles via Kahn's topological sort;
    if `need_rehash` is True, also evaluates the EXACT SAME canonical Merkle-DAG
    hashes in topological order so hashes are 100% order-independent!
    """
    names = NameTable()
    lvl_hashes = bytearray(_H_LVL_ZERO)
    num_levels = 1
    expr_asts: list[tuple[Any, ...]] = []
    expr_deps: list[frozenset[int]] = []

    adj: list[set[int]] = [set() for _ in range(num_nodes)]
    indeg = [0] * num_nodes
    deps_of: list[set[int]] = [set() for _ in range(num_nodes)]
    node_records: list[tuple[str, dict[str, Any], list[int], list[int], int] | None] = [None] * num_nodes

    with open(export_path, "rb") as f:
        for lineno, raw in enumerate(f, 1):
            obj = json.loads(raw)
            if lineno == 1:
                continue
            if "in" in obj:
                if "str" in obj:
                    names.add_str(obj["in"], obj["str"]["pre"], obj["str"]["str"])
                else:
                    names.add_num(obj["in"], obj["num"]["pre"], obj["num"]["i"])
                continue
            if "il" in obj:
                h = hashlib.sha256()
                if "succ" in obj:
                    u = _check_level_id(obj["succ"], num_levels, f"line {lineno}")
                    h.update(b"L:succ\x00")
                    h.update(lvl_hashes[u * 32 : (u + 1) * 32])
                elif "max" in obj:
                    a, b = obj["max"]
                    h.update(b"L:max\x00")
                    h.update(lvl_hashes[a * 32 : (a + 1) * 32])
                    h.update(lvl_hashes[b * 32 : (b + 1) * 32])
                elif "imax" in obj:
                    a, b = obj["imax"]
                    h.update(b"L:imax\x00")
                    h.update(lvl_hashes[a * 32 : (a + 1) * 32])
                    h.update(lvl_hashes[b * 32 : (b + 1) * 32])
                elif "param" in obj:
                    pnid = obj["param"]
                    h.update(b"L:param\x00")
                    h.update(names.get_hash(pnid))
                lvl_hashes.extend(h.digest())
                num_levels += 1
                continue
            if "ie" in obj:
                ast, direct_nids, child_eids = _parse_expr_record(
                    obj, len(expr_deps), len(names), num_levels, lineno, names
                )
                if need_rehash:
                    expr_asts.append(ast)
                s: set[int] = set()
                for nid in direct_nids:
                    u = node_of_name.get(nid)
                    s.add(-(nid + 1) if u is None else u)
                for ce in child_eids:
                    if expr_deps[ce]:
                        s.update(expr_deps[ce])
                expr_deps.append(frozenset(s))
                continue

            kind, members, eids, is_replayable, _ = _parse_decl_header(
                obj, names, len(expr_deps), lineno, check_axioms=False
            )
            if not is_replayable:
                continue
            u = node_of_name[members[0]]
            if need_rehash:
                node_records[u] = (kind, obj, members, eids, lineno)
            is_atomic = node_is_atomic_block[u]
            for eid in eids:
                for dep in expr_deps[eid]:
                    if dep < 0:
                        missing_nid = -dep - 1
                        _, _, fmissing = names.key_and_display(missing_nid)
                        return (
                            False,
                            f"dangling reference: '{node_labels[u]}' references undeclared/unsafe constant '{fmissing}'",
                            {},
                            {},
                        )
                    if dep == u:
                        if not is_atomic:
                            return (
                                False,
                                f"dependency cycle (self-loop): {node_labels[u]} -> {node_labels[u]}",
                                {},
                                {},
                            )
                        continue
                    if u not in adj[dep]:
                        adj[dep].add(u)
                        deps_of[u].add(dep)
                        indeg[u] += 1

    # Free expr_deps before optional topological re-hashing
    expr_deps.clear()

    q: deque[int] = deque(i for i in range(num_nodes) if indeg[i] == 0)
    topo_order: list[int] = []
    while q:
        v = q.popleft()
        topo_order.append(v)
        for nxt in adj[v]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)

    if len(topo_order) != num_nodes:
        remaining = {i for i in range(num_nodes) if indeg[i] > 0}
        cur = min(remaining)
        seen_pos: dict[int, int] = {}
        path: list[int] = []
        while cur not in seen_pos:
            seen_pos[cur] = len(path)
            path.append(cur)
            nxt_candidates = [d for d in deps_of[cur] if d in remaining]
            assert nxt_candidates
            cur = min(nxt_candidates)
        cycle_nodes = path[seen_pos[cur] :] + [cur]
        cycle_str = " -> ".join(node_labels[i] for i in cycle_nodes)
        return (
            False,
            f"dependency cycle detected ({num_nodes - len(topo_order)} nodes in/after cycles): {cycle_str}",
            {},
            {},
        )

    if not need_rehash:
        return True, "kahn-toposort", {}, {}

    # Evaluate canonical Merkle-DAG hashes in exact topological order!
    merkle_of_name: dict[int, bytes] = {}
    merkle_by_key: dict[str, bytes] = {}
    thm_merkle_by_key: dict[str, bytes] = {}
    # Cache external (non-self) expr hashes lazily as their referenced constants become resolved
    ext_expr_cache: dict[int, bytes] = {}
    empty_ba = bytearray()

    def eval_expr(eid: int, self_nids: frozenset[int] | None, local_cache: dict[int, bytes]) -> bytes:
        if eid in local_cache:
            return local_cache[eid]
        if self_nids is None and eid in ext_expr_cache:
            return ext_expr_cache[eid]
        # Iterative post-order evaluation (handles arbitrarily deep proof terms without recursion limit)
        stack: list[tuple[int, bool]] = [(eid, False)]
        while stack:
            cur_id, expanded = stack.pop()
            if cur_id in local_cache or (self_nids is None and cur_id in ext_expr_cache):
                continue
            ast = expr_asts[cur_id]
            tag = ast[0]
            if not expanded:
                children: list[int] = []
                if tag == "app":
                    children = [ast[1], ast[2]]
                elif tag in ("lam", "forallE"):
                    children = [ast[3], ast[4]]
                elif tag == "letE":
                    children = [ast[3], ast[4], ast[5]]
                elif tag == "proj":
                    children = [ast[3]]
                elif tag == "mdata":
                    children = [ast[2]]
                if children:
                    stack.append((cur_id, True))
                    for ch in children:
                        if ch not in local_cache and not (self_nids is None and ch in ext_expr_cache):
                            stack.append((ch, False))
                    continue
            # All children are now in local_cache or ext_expr_cache
            digest = _hash_expr_ast(
                ast,
                names.hashes,
                lvl_hashes,
                empty_ba,
                merkle_of_name,
                self_nids=self_nids,
                override_expr_hashes=local_cache if self_nids is not None else ext_expr_cache,
            )
            if self_nids is not None:
                local_cache[cur_id] = digest
            else:
                ext_expr_cache[cur_id] = digest
        return local_cache[eid] if self_nids is not None else ext_expr_cache[eid]

    for u in topo_order:
        rec = node_records[u]
        assert rec is not None
        kind, obj, members, eids, lineno = rec
        self_nids = frozenset(members) if kind == "inductive" else None
        local_cache: dict[int, bytes] = {}
        # If self_nids is not None, we still want local_cache to fall back to ext_expr_cache for pure-external subexprs,
        # so evaluate via local_cache (seeded lazily) to guarantee self_nids isolation.
        for eid in eids:
            eval_expr(eid, self_nids, local_cache)
        override = local_cache if self_nids is not None else ext_expr_cache
        decl_merkle = _hash_decl_record(
            kind, obj, names, len(expr_asts), empty_ba, override, lineno
        )
        if kind == "inductive":
            for m in members:
                mh = _sha256(b"IM\x00" + decl_merkle + names.get_hash(m))
                merkle_of_name[m] = mh
                mkey, _, _ = names.key_and_display(m)
                merkle_by_key[mkey] = mh
        else:
            m = members[0]
            merkle_of_name[m] = decl_merkle
            mkey, _, _ = names.key_and_display(m)
            merkle_by_key[mkey] = decl_merkle
            if kind == "thm":
                thm_merkle_by_key[mkey] = decl_merkle

    return True, "kahn-toposort", merkle_by_key, thm_merkle_by_key


def analyze_export_merkle(export_path: str, always_kahn: bool = False) -> dict[str, Any]:
    """
    Single-pass streaming audit + index-independent Merkle-DAG hashing of a
    `leanexport` NDJSON file.

    Raises ValueError on any structural, axiom, dangling-ref, or cycle error.
    """
    if not os.path.isfile(export_path):
        raise ValueError(f"export file not found: {export_path}")
    file_size = os.path.getsize(export_path)
    if file_size == 0:
        raise ValueError(f"export file is empty (0 bytes): {export_path}")

    hasher = hashlib.sha256()
    names = NameTable()
    levels: list[tuple[Any, ...]] = [_L_ZERO]
    lvl_hashes = bytearray(_H_LVL_ZERO)
    num_levels = 1

    # Flat 32-byte per-expr hash table (`bytearray` -> 32 B/expr, zero PyObject overhead!)
    expr_hashes = bytearray()
    num_exprs = 0

    # O(1) extra-RAM structures for pinning standard axiom type AST shapes
    quot_nids: set[int] = set()
    axiom_const_nid_to_key: dict[int, str] = {}
    small_expr_ast: dict[int, tuple[int, tuple[Any, ...]]] = {}

    # Fast Pass-1 acyclicity + pending-resolution structures:
    # Only expressions referencing not-yet-declared constants (almost exclusively the
    # handful of ctor/rec type exprs right before an `inductive` block) enter `pending_*`.
    expr_max_rank = array("i")
    expr_fwd: dict[int, set[int]] = {}
    pending_ast: dict[int, tuple[Any, ...]] = {}
    pending_by_nid: dict[int, list[int]] = {}

    # Declaration & Merkle tracking
    seen_all_decl_nids: set[int] = set()
    seen_all_decl_keys: set[str] = set()
    node_of_name: dict[int, int] = {}
    node_labels: list[str] = []
    node_is_atomic_block: list[bool] = []

    merkle_of_name: dict[int, bytes] = {}
    merkle_by_key: dict[str, bytes] = {}
    thm_merkle_by_key: dict[str, bytes] = {}
    # Also track own-syntax hash (without transitive dep merkles) on theorems for diagnostic reporting
    thms: dict[str, str] = {}  # canonical_key -> display_name
    thm_human: dict[str, str] = {}  # canonical_key -> human_name (for shard list output)
    thm_raw_span: dict[str, float] = {}  # fallback weight span for balanced sharding
    safe_decls: set[str] = set()
    non_thm_keys: set[str] = set()
    axioms_found: set[str] = set()
    errors: list[str] = []
    counts = {
        "thm": 0,
        "def": 0,
        "opaque": 0,
        "axiom": 0,
        "inductive": 0,
        "quot": 0,
        "skipped_unsafe_or_partial": 0,
    }
    has_non_self_forward_edges = False
    line_count = 0
    span_exprs = 0
    span_bytes = 0

    def resolve_fwd_in_place(eid: int) -> set[int] | None:
        fwd = expr_fwd.get(eid)
        if not fwd:
            return None
        still: set[int] | None = None
        mr = expr_max_rank[eid]
        for nid in fwd:
            r = node_of_name.get(nid)
            if r is not None:
                if r > mr:
                    mr = r
            else:
                if still is None:
                    still = {nid}
                else:
                    still.add(nid)
        expr_max_rank[eid] = mr
        if still is None:
            del expr_fwd[eid]
            return None
        if len(still) != len(fwd):
            expr_fwd[eid] = still
        return still

    def resolve_pending_for_nids(resolved_nids: list[int]) -> None:
        """Upgrade pending exprs whose referenced constants are now in merkle_of_name."""
        candidate_eids: set[int] = set()
        for rnid in resolved_nids:
            eids_list = pending_by_nid.pop(rnid, None)
            if eids_list:
                candidate_eids.update(eids_list)
        if not candidate_eids:
            return
        # Process in ascending expr id order so children are always upgraded before parents!
        for peid in sorted(candidate_eids):
            if peid not in pending_ast:
                continue
            still = resolve_fwd_in_place(peid)
            if still is None:
                ast = pending_ast.pop(peid)
                digest = _hash_expr_ast(
                    ast, names.hashes, lvl_hashes, expr_hashes, merkle_of_name
                )
                off = peid * 32
                expr_hashes[off : off + 32] = digest

    def eval_self_overrides(
        root_eids: list[int], self_nids: frozenset[int]
    ) -> dict[int, bytes]:
        """Compute self-referential hashes for pending exprs inside an atomic inductive block."""
        overrides: dict[int, bytes] = {}
        # Collect all pending ancestors needed by root_eids
        needed: list[int] = []
        visited: set[int] = set()
        stack = [e for e in root_eids if e in pending_ast]
        while stack:
            cur = stack.pop()
            if cur in visited or cur not in pending_ast:
                continue
            visited.add(cur)
            needed.append(cur)
            ast = pending_ast[cur]
            tag = ast[0]
            if tag == "app":
                stack.extend((ast[1], ast[2]))
            elif tag in ("lam", "forallE"):
                stack.extend((ast[3], ast[4]))
            elif tag == "letE":
                stack.extend((ast[3], ast[4], ast[5]))
            elif tag == "proj":
                stack.append(ast[3])
            elif tag == "mdata":
                stack.append(ast[2])
        needed.sort()
        for eid in needed:
            overrides[eid] = _hash_expr_ast(
                pending_ast[eid],
                names.hashes,
                lvl_hashes,
                expr_hashes,
                merkle_of_name,
                self_nids=self_nids,
                override_expr_hashes=overrides,
            )
        return overrides

    with open(export_path, "rb") as f:
        for lineno, raw in enumerate(f, 1):
            line_count = lineno
            hasher.update(raw)
            span_bytes += len(raw)
            try:
                obj = json.loads(raw)
            except (json.JSONDecodeError, UnicodeDecodeError) as e:
                raise ValueError(f"line {lineno}: truncated or invalid JSON: {e}") from e
            if not isinstance(obj, dict):
                raise ValueError(f"line {lineno}: expected JSON object")

            if lineno == 1:
                if "meta" not in obj:
                    raise ValueError("line 1: missing required 'meta' header")
                span_bytes = 0
                continue

            if "in" in obj:
                idx = obj["in"]
                if "str" in obj:
                    pre = obj["str"]["pre"]
                    s = obj["str"]["str"]
                    names.add_str(idx, pre, s)
                    if pre == 0:
                        if s == "Iff":
                            axiom_const_nid_to_key[idx] = _KEY_IFF
                        elif s == "Eq":
                            axiom_const_nid_to_key[idx] = _KEY_EQ
                        elif s == "Nonempty":
                            axiom_const_nid_to_key[idx] = _KEY_NONEMPTY
                        elif s == "Quot":
                            quot_nids.add(idx)
                            axiom_const_nid_to_key[idx] = _KEY_QUOT
                    elif pre in quot_nids and s == "mk":
                        axiom_const_nid_to_key[idx] = _KEY_QUOT_MK
                elif "num" in obj:
                    names.add_num(idx, obj["num"]["pre"], obj["num"]["i"])
                else:
                    raise ValueError(f"line {lineno}: malformed name record")
                continue

            if "il" in obj:
                idx = obj["il"]
                if idx != num_levels:
                    raise ValueError(f"line {lineno}: non-dense level id {idx}, expected {num_levels}")
                lh = hashlib.sha256()
                if "succ" in obj:
                    u = _check_level_id(obj["succ"], num_levels, f"line {lineno}")
                    levels.append(("succ", u))
                    lh.update(b"L:succ\x00")
                    lh.update(lvl_hashes[u * 32 : (u + 1) * 32])
                elif "max" in obj:
                    lvs = tuple(_check_level_id(lv, num_levels, f"line {lineno}") for lv in obj["max"])
                    if len(lvs) != 2:
                        raise ValueError(f"line {lineno}: max level expected 2 operands, got {len(lvs)}")
                    levels.append(("max", lvs))
                    lh.update(b"L:max\x00")
                    lh.update(lvl_hashes[lvs[0] * 32 : (lvs[0] + 1) * 32])
                    lh.update(lvl_hashes[lvs[1] * 32 : (lvs[1] + 1) * 32])
                elif "imax" in obj:
                    lvs = tuple(_check_level_id(lv, num_levels, f"line {lineno}") for lv in obj["imax"])
                    if len(lvs) != 2:
                        raise ValueError(f"line {lineno}: imax level expected 2 operands, got {len(lvs)}")
                    levels.append(("imax", lvs))
                    lh.update(b"L:imax\x00")
                    lh.update(lvl_hashes[lvs[0] * 32 : (lvs[0] + 1) * 32])
                    lh.update(lvl_hashes[lvs[1] * 32 : (lvs[1] + 1) * 32])
                elif "param" in obj:
                    pnid = _check_name_id(obj["param"], len(names), f"line {lineno}")
                    levels.append(("param", pnid))
                    lh.update(b"L:param\x00")
                    lh.update(names.get_hash(pnid))
                else:
                    raise ValueError(f"line {lineno}: malformed level record")
                lvl_hashes.extend(lh.digest())
                num_levels += 1
                continue

            if "ie" in obj:
                idx = obj["ie"]
                if idx != num_exprs:
                    raise ValueError(f"line {lineno}: non-dense expr id {idx}, expected {num_exprs}")
                span_exprs += 1
                ast, direct_nids, child_eids = _parse_expr_record(
                    obj, num_exprs, len(names), num_levels, lineno, names
                )
                # Standard axiom small-AST cache
                tag = ast[0]
                if tag == "bvar":
                    if 0 <= ast[1] <= 8:
                        small_expr_ast[idx] = (1, ("bvar", ast[1]))
                elif tag == "sort":
                    small_expr_ast[idx] = (1, ("sort", ast[1]))
                elif tag == "const":
                    ckey = axiom_const_nid_to_key.get(ast[1])
                    if ckey is not None:
                        small_expr_ast[idx] = (1, ("const", ckey, ast[2]))
                elif tag == "app":
                    fn_e = small_expr_ast.get(ast[1])
                    arg_e = small_expr_ast.get(ast[2])
                    if fn_e is not None and arg_e is not None:
                        sz = 1 + fn_e[0] + arg_e[0]
                        if sz <= MAX_AXIOM_AST_NODES:
                            small_expr_ast[idx] = (sz, ("app", fn_e[1], arg_e[1]))
                elif tag == "forallE":
                    ty_e = small_expr_ast.get(ast[3])
                    bd_e = small_expr_ast.get(ast[4])
                    if ty_e is not None and bd_e is not None:
                        sz = 1 + ty_e[0] + bd_e[0]
                        if sz <= MAX_AXIOM_AST_NODES:
                            small_expr_ast[idx] = (sz, ("forallE", ty_e[1], bd_e[1]))
                elif tag == "mdata":
                    sub_e = small_expr_ast.get(ast[2])
                    if sub_e is not None:
                        small_expr_ast[idx] = sub_e

                mr = -1
                fwd_set: set[int] | None = None
                for nid in direct_nids:
                    r = node_of_name.get(nid)
                    if r is not None:
                        if r > mr:
                            mr = r
                    else:
                        if fwd_set is None:
                            fwd_set = {nid}
                        else:
                            fwd_set.add(nid)
                for ce in child_eids:
                    cfwd = resolve_fwd_in_place(ce)
                    cmr = expr_max_rank[ce]
                    if cmr > mr:
                        mr = cmr
                    if cfwd:
                        if fwd_set is None:
                            fwd_set = set(cfwd)
                        else:
                            fwd_set.update(cfwd)
                expr_max_rank.append(mr)
                if fwd_set is not None:
                    expr_fwd[idx] = fwd_set
                    pending_ast[idx] = ast
                    for fnid in fwd_set:
                        pending_by_nid.setdefault(fnid, []).append(idx)
                    expr_hashes.extend(b"\x00" * 32)
                else:
                    if not has_non_self_forward_edges and not errors:
                        digest = _hash_expr_ast(
                            ast, names.hashes, lvl_hashes, expr_hashes, merkle_of_name
                        )
                        expr_hashes.extend(digest)
                    else:
                        expr_hashes.extend(b"\x00" * 32)
                num_exprs += 1
                continue

            # Declaration record
            kind, members, eids, is_replayable, err = _parse_decl_header(
                obj, names, num_exprs, lineno,
                levels=levels, small_expr_ast=small_expr_ast, check_axioms=True,
            )
            if err is not None:
                errors.append(err)

            member_info: list[tuple[int, str, str, str]] = []
            for m in members:
                key, hname, fname = names.key_and_display(m)
                if m in seen_all_decl_nids or key in seen_all_decl_keys:
                    errors.append(f"duplicate declaration '{fname}' (key={key}) at line {lineno}")
                seen_all_decl_nids.add(m)
                seen_all_decl_keys.add(key)
                member_info.append((m, key, hname, fname))

            if not is_replayable:
                counts["skipped_unsafe_or_partial"] += len(members)
                span_exprs = 0
                span_bytes = 0
                continue

            u = len(node_labels)
            node_labels.append(member_info[0][3])
            node_is_atomic_block.append(kind == "inductive")
            member_set = frozenset(members)
            is_atomic = node_is_atomic_block[u]

            decl_has_ext_fwd = False
            for eid in eids:
                cfwd = resolve_fwd_in_place(eid)
                if expr_max_rank[eid] >= u:
                    decl_has_ext_fwd = True
                if cfwd:
                    for nid in cfwd:
                        if nid in member_set:
                            if not is_atomic:
                                _, _, fself = names.key_and_display(nid)
                                errors.append(
                                    f"dependency cycle (self-loop): {fself} -> {fself} at line {lineno}"
                                )
                        else:
                            decl_has_ext_fwd = True

            if decl_has_ext_fwd:
                has_non_self_forward_edges = True

            if not has_non_self_forward_edges and not errors:
                overrides: dict[int, bytes] | None = None
                if is_atomic and any(e in pending_ast for e in eids):
                    overrides = eval_self_overrides(eids, member_set)
                decl_merkle = _hash_decl_record(
                    kind, obj, names, num_exprs, expr_hashes, overrides, lineno
                )
                if is_atomic:
                    for m, key, hname, fname in member_info:
                        mh = _sha256(b"IM\x00" + decl_merkle + names.get_hash(m))
                        merkle_of_name[m] = mh
                        merkle_by_key[key] = mh
                else:
                    m, key, hname, fname = member_info[0]
                    merkle_of_name[m] = decl_merkle
                    merkle_by_key[key] = decl_merkle
                    if kind == "thm":
                        thm_merkle_by_key[key] = decl_merkle

            for m, key, hname, fname in member_info:
                node_of_name[m] = u
                safe_decls.add(key)
                if kind == "thm":
                    thms[key] = fname
                    thm_human[key] = hname
                    thm_raw_span[key] = max(span_bytes / 1024.0 + span_exprs * 0.25, 1.0)
                else:
                    non_thm_keys.add(key)
                    if kind == "axiom":
                        axioms_found.add(fname)

            if not has_non_self_forward_edges and not errors:
                resolve_pending_for_nids(members)

            counts[kind] += 1
            span_exprs = 0
            span_bytes = 0

    if line_count <= 1 or len(node_of_name) == 0:
        raise ValueError("export contains 0 replayable declarations")
    if errors:
        raise ValueError("; ".join(errors[:10]))

    # Free Pass-1 large bytearrays before optional Pass-2 Kahn/rehash!
    expr_hashes.clear()
    lvl_hashes.clear()
    pending_ast.clear()
    pending_by_nid.clear()
    expr_fwd.clear()

    if has_non_self_forward_edges or always_kahn:
        ok, acyc_info, kahn_merkle_by_key, kahn_thm_merkle = _kahn_and_merkle_pass(
            export_path,
            node_of_name,
            node_labels,
            node_is_atomic_block,
            len(node_labels),
            need_rehash=has_non_self_forward_edges,
        )
        if not ok:
            raise ValueError(acyc_info)
        acyclicity_method = acyc_info
        if has_non_self_forward_edges:
            merkle_by_key = kahn_merkle_by_key
            thm_merkle_by_key = kahn_thm_merkle
    else:
        acyclicity_method = "strict-file-order"

    return {
        "export_sha256": hasher.hexdigest(),
        "export_bytes": file_size,
        "lines": line_count,
        "names": len(names),
        "levels": num_levels,
        "exprs": num_exprs,
        "total_consts": len(seen_all_decl_keys),
        "safe_consts": len(node_of_name),
        "supernodes": len(node_labels),
        "counts": counts,
        "thms": thms,
        "thm_human": thm_human,
        "thm_raw_span": thm_raw_span,
        "safe_decls": safe_decls,
        "non_thm_keys": non_thm_keys,
        "merkle_by_key": merkle_by_key,
        "thm_merkle_by_key": thm_merkle_by_key,
        "axioms": sorted(axioms_found),
        "acyclicity_method": acyclicity_method,
    }


def diff_exports(
    old_info: dict[str, Any], new_info: dict[str, Any]
) -> dict[str, Any]:
    """
    Compare Merkle-DAG hashes of `old_info` and `new_info`.
    A theorem `k` of NEW is reusable from OLD iff `k` is a theorem in OLD
    with the EXACT SAME canonical Merkle-DAG hash (guaranteeing identical
    declaration AND identical entire transitive dependency closure).
    """
    old_thm_m: dict[str, bytes] = old_info["thm_merkle_by_key"]
    new_thm_m: dict[str, bytes] = new_info["thm_merkle_by_key"]
    old_all_m: dict[str, bytes] = old_info["merkle_by_key"]
    new_all_m: dict[str, bytes] = new_info["merkle_by_key"]

    reused_thms: list[str] = []
    fresh_new_thms: list[str] = []      # absent from OLD thms
    fresh_changed_thms: list[str] = []  # present in OLD thms, different Merkle hash

    for key, nm in new_thm_m.items():
        om = old_thm_m.get(key)
        if om is None:
            fresh_new_thms.append(key)
        elif om == nm:
            reused_thms.append(key)
        else:
            fresh_changed_thms.append(key)

    fresh_thms = sorted(
        fresh_new_thms + fresh_changed_thms,
        key=lambda k: new_info["thm_human"][k],
    )
    reused_thms.sort(key=lambda k: new_info["thm_human"][k])

    fresh_non_thms: list[str] = []
    reused_non_thms: list[str] = []
    for key in new_info["non_thm_keys"]:
        om = old_all_m.get(key)
        if om is not None and om == new_all_m[key]:
            reused_non_thms.append(key)
        else:
            fresh_non_thms.append(key)

    return {
        "reused_thms": reused_thms,
        "fresh_thms": fresh_thms,
        "fresh_new_thms": sorted(fresh_new_thms, key=lambda k: new_info["thm_human"][k]),
        "fresh_changed_thms": sorted(fresh_changed_thms, key=lambda k: new_info["thm_human"][k]),
        "reused_non_thms_count": len(reused_non_thms),
        "fresh_non_thms": sorted(fresh_non_thms),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Compute index-independent Merkle-DAG diff of two leanexport NDJSON files."
    )
    ap.add_argument("old_export", help="Path to previously verified OLD leanexport NDJSON file")
    ap.add_argument("new_export", help="Path to NEW leanexport NDJSON file")
    ap.add_argument(
        "--out-list",
        help="Write fresh/changed NEW theorems (`human\\t[\"Foo\",\"bar\"]`) to FILE (default: stdout unless --quiet)",
    )
    ap.add_argument("--out-json", help="Write detailed diff summary JSON to FILE")
    ap.add_argument("--always-kahn", action="store_true", help="Always run Pass-2 Kahn acyclicity check")
    ap.add_argument("--stats", action="store_true", help="Print summary statistics to stderr")
    ap.add_argument("--quiet", action="store_true", help="Suppress writing theorem list to stdout")
    args = ap.parse_args(argv)

    t0 = time.monotonic()
    try:
        old_info = analyze_export_merkle(args.old_export, always_kahn=args.always_kahn)
        t1 = time.monotonic()
        new_info = analyze_export_merkle(args.new_export, always_kahn=args.always_kahn)
        t2 = time.monotonic()
    except ValueError as e:
        print(f"EXPORT DIFF FAIL: {e}", file=sys.stderr)
        return 1

    diff = diff_exports(old_info, new_info)
    fresh = diff["fresh_thms"]

    if args.out_list:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_list)), exist_ok=True)
        with open(args.out_list, "w", encoding="utf-8") as f:
            for k in fresh:
                f.write(f"{new_info['thm_human'][k]}\t{k}\n")
    elif not args.quiet:
        for k in fresh:
            sys.stdout.write(f"{new_info['thm_human'][k]}\t{k}\n")

    summary = {
        "old_export": os.path.abspath(args.old_export),
        "old_sha256": old_info["export_sha256"],
        "old_bytes": old_info["export_bytes"],
        "old_thms": len(old_info["thms"]),
        "old_acyclic": old_info["acyclicity_method"],
        "old_scan_s": round(t1 - t0, 2),
        "new_export": os.path.abspath(args.new_export),
        "new_sha256": new_info["export_sha256"],
        "new_bytes": new_info["export_bytes"],
        "new_thms": len(new_info["thms"]),
        "new_acyclic": new_info["acyclicity_method"],
        "new_scan_s": round(t2 - t1, 2),
        "reused_thms": len(diff["reused_thms"]),
        "fresh_thms": len(fresh),
        "fresh_new_thms": len(diff["fresh_new_thms"]),
        "fresh_changed_thms": len(diff["fresh_changed_thms"]),
        "reused_non_thms": diff["reused_non_thms_count"],
        "fresh_non_thms": len(diff["fresh_non_thms"]),
    }

    if args.out_json:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
            f.write("\n")

    if args.stats or args.out_list:
        print(
            f"EXPORT DIFF OK: old={summary['old_thms']} thms ({summary['old_scan_s']}s, {summary['old_acyclic']}) "
            f"new={summary['new_thms']} thms ({summary['new_scan_s']}s, {summary['new_acyclic']}) | "
            f"reused={summary['reused_thms']} fresh={summary['fresh_thms']} "
            f"(new={summary['fresh_new_thms']}, changed={summary['fresh_changed_thms']}) | "
            f"non_thms reused={summary['reused_non_thms']} fresh={summary['fresh_non_thms']}",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
