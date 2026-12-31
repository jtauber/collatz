#!/bin/bash
# Single isolated replay script for the Sharma paper version 2 supplement:
#   - Python supplement (5 files): check.py, sharma.py, sharma.txt, sharp.py, sharp.txt
#   - Lean proof (16 files): 14 Lean modules + check_sharma.sh + check_sharma.txt
#     (plus optional sharma-lean.sha256)
#
# Copies ONLY the supplement files into a private temporary directory, never modifying
# the frozen source files, replays sharma.py, sharp.py, and check_sharma.sh from that
# isolated copy, and checks the transcripts, allowing platform differences in the Lean version line.
set -euo pipefail

usage() {
    cat <<'EOF'
Usage: bash replay_sharma_v2.sh [options]

Options:
  --py-dir DIR      Directory containing check.py, sharma.py, sharma.txt, sharp.py, sharp.txt
                    (default: ./sharma-paper-replay if present, else script directory)
  --lean-dir DIR    Directory containing the 14 Lean files, check_sharma.sh, check_sharma.txt
                    (default: script directory)
  --terras DIR      Path to the terras/ directory with lean-toolchain and compiled Mathlib
                    (default: $TERRAS_DIR or <lean-dir>/../../../terras)
  --python-only     Run only the isolated Python replays (sharma.py, sharp.py)
  --lean-only       Run only the isolated Lean replay (check_sharma.sh)
  --compile-only    Pass --compile-only to check_sharma.sh (skip leanexport/leanchecker)
  -h, --help        Show this help message
EOF
}

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PY_DIR=""
LEAN_DIR="$SCRIPT_DIR"
TERRAS="${TERRAS_DIR:-}"
RUN_PY=1
RUN_LEAN=1
COMPILE_ONLY=0

while [[ $# -gt 0 ]]; do
    case "$1" in
        --py-dir)       PY_DIR="$2"; shift 2 ;;
        --lean-dir)     LEAN_DIR="$2"; shift 2 ;;
        --terras)       TERRAS="$2"; shift 2 ;;
        --python-only)  RUN_PY=1; RUN_LEAN=0; shift ;;
        --lean-only)    RUN_PY=0; RUN_LEAN=1; shift ;;
        --compile-only) COMPILE_ONLY=1; shift ;;
        -h|--help)      usage; exit 0 ;;
        *)              echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    esac
done

LEAN_DIR="$(cd "$LEAN_DIR" && pwd)"
if [[ -z "$PY_DIR" ]]; then
    if [[ -d "$LEAN_DIR/sharma-paper-replay" ]]; then
        PY_DIR="$LEAN_DIR/sharma-paper-replay"
    else
        PY_DIR="$LEAN_DIR"
    fi
fi
PY_DIR="$(cd "$PY_DIR" && pwd)"

if [[ -z "$TERRAS" ]]; then
    if [[ -d "$LEAN_DIR/../../../terras" ]]; then
        TERRAS="$(cd "$LEAN_DIR/../../../terras" && pwd)"
    fi
else
    TERRAS="$(cd "$TERRAS" && pwd)"
fi

PY_FILES=(check.py sharma.py sharma.txt sharp.py sharp.txt)
LEAN_MODS=(
    WalkCone WalkTransfer WalkGeometric WalkSurvivor WalkReduction
    WalkOrder WalkWindow WalkRecord WalkPin WalkSharma
    WalkOvershoot WalkExit SharmaRL SharmaPrefix
)
LEAN_EXTRA=(check_sharma.sh check_sharma.txt)

STAGE="$(mktemp -d "${TMPDIR:-/tmp}/sharma-v2-replay.XXXXXXXX")"
trap 'rm -rf -- "$STAGE"' EXIT

echo "=== Sharma paper v2 isolated supplement replay ==="
echo "Python source: $PY_DIR"
echo "Lean source:   $LEAN_DIR"
echo "Stage dir:     $STAGE"

if [[ "$RUN_PY" -eq 1 ]]; then
    echo
    echo "--- [1/2] Python supplement (isolated copy) ---"
    mkdir -p "$STAGE/py"
    for f in "${PY_FILES[@]}"; do
        if [[ ! -f "$PY_DIR/$f" ]]; then
            echo "ERROR: Missing Python supplement file: $PY_DIR/$f" >&2
            exit 1
        fi
        cp -p "$PY_DIR/$f" "$STAGE/py/$f"
    done

    (
        cd "$STAGE/py"
        shasum -a 256 "${PY_FILES[@]}"
        # Use -E -s -B (not -I, which implies -P and removes the script dir so `from check import need` fails).
        echo "Running python3 -E -s -B sharma.py ..."
        python3 -E -s -B sharma.py > "$STAGE/sharma.out"
        diff -u sharma.txt "$STAGE/sharma.out"
        echo "  sharma.py == sharma.txt (byte-exact OK)"

        echo "Running python3 -E -s -B sharp.py ..."
        python3 -E -s -B sharp.py > "$STAGE/sharp.out"
        diff -u sharp.txt "$STAGE/sharp.out"
        echo "  sharp.py  == sharp.txt  (byte-exact OK)"
    )
fi

if [[ "$RUN_LEAN" -eq 1 ]]; then
    echo
    echo "--- [2/2] Lean 14-module proof + kernel export check (isolated copy) ---"
    if [[ -z "$TERRAS" || ! -d "$TERRAS" ]]; then
        echo "ERROR: terras directory not found (pass --terras DIR or set TERRAS_DIR)." >&2
        exit 1
    fi

    # check_sharma.sh resolves terras via `../../../terras` from its own directory;
    # nest 3 levels deep inside $STAGE/lean and symlink terras at the root so the
    # unmodified check_sharma.sh runs verbatim inside a completely isolated copy.
    LEAN_STAGE="$STAGE/lean/a/b/c"
    mkdir -p "$LEAN_STAGE"
    ln -s "$TERRAS" "$STAGE/lean/terras"

    for mod in "${LEAN_MODS[@]}"; do
        f="$mod.lean"
        if [[ ! -f "$LEAN_DIR/$f" ]]; then
            echo "ERROR: Missing Lean module: $LEAN_DIR/$f" >&2
            exit 1
        fi
        cp -p "$LEAN_DIR/$f" "$LEAN_STAGE/$f"
    done
    for f in "${LEAN_EXTRA[@]}"; do
        if [[ ! -f "$LEAN_DIR/$f" ]]; then
            echo "ERROR: Missing Lean replay file: $LEAN_DIR/$f" >&2
            exit 1
        fi
        cp -p "$LEAN_DIR/$f" "$LEAN_STAGE/$f"
    done
    if [[ -f "$LEAN_DIR/sharma-lean.sha256" ]]; then
        cp -p "$LEAN_DIR/sharma-lean.sha256" "$LEAN_STAGE/sharma-lean.sha256"
    fi

    (
        cd "$LEAN_STAGE"
        if [[ -f sharma-lean.sha256 ]]; then
            echo "Verifying sharma-lean.sha256 ..."
            shasum -a 256 -c sharma-lean.sha256
        else
            shasum -a 256 "${LEAN_MODS[@]/%/.lean}" "${LEAN_EXTRA[@]}"
        fi

        echo "Scanning 14 Lean files for escape hatches / options / macros ..."
        python3 -I -B - <<'PY'
import re, sys
from pathlib import Path

mods = [
    "WalkCone", "WalkTransfer", "WalkGeometric", "WalkSurvivor", "WalkReduction",
    "WalkOrder", "WalkWindow", "WalkRecord", "WalkPin", "WalkSharma",
    "WalkOvershoot", "WalkExit", "SharmaRL", "SharmaPrefix",
]
pats = [
    r"\bsorry\b", r"\badmit\b", r"\baxiom\b", r"\bnative_decide\b",
    r"\bunsafe\b", r"\bextern\b", r"\bimplemented_by\b", r"\bopaque\b",
    r"\bmacro\b", r"\belab\b", r"\bsyntax\b", r"\bset_option\b", r"\binstance\b",
    r"(?m)^\s*(?:local\s+|scoped\s+)?(?:notation|infixl?|infixr?|prefix|postfix)\b",
    r"\brun_cmd\b", r"\brun_elab\b", r"\bofReduceBool\b", r"\baddDecl\b",
    r"\bskipKernelTC\b", r"\bset_option\s+debug\.",
]
hits = []
for m in mods:
    txt = Path(f"{m}.lean").read_text()
    for p in pats:
        for mo in re.finditer(p, txt):
            hits.append((m, p, txt[max(0, mo.start() - 15):mo.end() + 15].replace("\n", " ")))
if hits:
    print("ERROR: forbidden token(s) found:", hits, file=sys.stderr)
    sys.exit(1)
print(f"  Static scan clean: 0 hits across {len(mods)} Lean files.")
PY

        if [[ "$COMPILE_ONLY" -eq 1 ]]; then
            echo "Running bash check_sharma.sh --compile-only ..."
            bash check_sharma.sh --compile-only | tee "$STAGE/lean.out"
            grep -Fqx "PASS" "$STAGE/lean.out"
            echo "  check_sharma.sh --compile-only PASS"
        else
            echo "Running bash check_sharma.sh (14 modules + leanexport + leanchecker) ..."
            bash check_sharma.sh > "$STAGE/lean.out"
            python3 -I -B - check_sharma.txt "$STAGE/lean.out" <<'PY'
from pathlib import Path
import sys

def body(path):
    stamp, sep, data = Path(path).read_bytes().partition(b"\n")
    if not sep or not stamp.startswith(b"Lean (version 4.38.0-rc2,"):
        raise SystemExit("Unexpected Lean version in " + path + ": " + repr(stamp))
    return data

if body(sys.argv[1]) != body(sys.argv[2]):
    raise SystemExit("Lean output differs from check_sharma.txt after the version line")
PY
            echo "  Lean 4.38.0-rc2 version and transcript body OK, leanchecker PASS"
        fi
    )
fi

echo
echo "ALL PASS"
