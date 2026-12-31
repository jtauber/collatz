#!/bin/bash
# Clean-clone timed build of the artifact at the tag papers-v1 (Claude, 31 Dec 2026; approved by James).
# Follows artifact/README.md at the tag, with three differences, none of which changes what is checked:
#   * Mathlib's prebuilt files are copied from the local terras/.lake/packages instead of
#     `lake exe cache get` (no download);
#   * step 2 (`lake build`) runs under Gemini's replay_harness (audited 31 Dec) for progress lines;
#   * everything runs at nice 10, with at most 8 Lean threads / 8 modules at once (MACHINE.md).
#   bash cleanbuild_v1.sh prepare   fresh clone at the tag, local Mathlib copy, manifest check
#   bash cleanbuild_v1.sh run       prepare, then step 2 (terras) and step 3 (artifact/build.py)
set -u
SRC=/Users/jtauber/Development/AI/collatz
D=/private/tmp/claude-501/s/794034561327/scratchpad/cleanbuild_v1
R=$D/collatz
LOG=$D/logs
H=$SRC/collaboration/replay_harness/harness.py
H_SHA=3b4934202945e0a39b0dfe7d3c43f7b97dc5e2259728b23fe00011ade3605ec6
export PATH="$HOME/.elan/bin:$PATH"
unset LEAN_PATH LEAN_NAT_MAX_SIZE LEAN_NUM_THREADS
step() { echo "[$(date '+%F %T')] $*" | tee -a "$LOG/steps.log"; }
die() { step "STOPPED: $*"; exit 1; }

prepare() {
    rm -rf "$D"
    mkdir -p "$LOG"
    git clone -q --no-hardlinks "$SRC" "$R" || die "clone failed"
    git -C "$R" -c advice.detachedHead=false checkout -q papers-v1 || die "checkout failed"
    want=$(git -C "$SRC" rev-parse 'papers-v1^{commit}')
    have=$(git -C "$R" rev-parse HEAD)
    [ "$have" = "$want" ] || die "HEAD $have is not papers-v1 ($want)"
    [ -z "$(git -C "$R" status --porcelain)" ] || die "clone is not clean"
    step "cloned at papers-v1 = $have"
    [ ! -e "$R/terras/.lake" ] || die "unexpected terras/.lake in the clone"
    [ ! -e "$R/artifact/.build" ] || die "unexpected artifact/.build in the clone"
    mkdir -p "$R/terras/.lake"
    cp -Rp "$SRC/terras/.lake/packages" "$R/terras/.lake/packages" || die "package copy failed"
    step "copied terras/.lake/packages ($(du -sh "$R/terras/.lake/packages" | cut -f1)) in place of lake exe cache get"
    cd "$R" || die "no clone"
    python3 artifact/build.py --check-manifest > "$LOG/manifest.out" 2>&1
    step "manifest: $(tail -1 "$LOG/manifest.out")"
    grep -qx 'manifest matches' "$LOG/manifest.out" || die "manifest check failed"
    got=$(shasum -a 256 "$H" | cut -d' ' -f1)
    [ "$got" = "$H_SHA" ] || die "harness.py changed since the audit ($got)"
}

kit_status() {   # a status line every 10 minutes while step 3 runs
    while sleep 600; do
        n=$(grep -c '^ok ' "$LOG/kit.out" 2>/dev/null)
        step "STATUS kit: ${n:-0} modules ok; last: $(grep '^ok \|^FAIL' "$LOG/kit.out" | tail -1)"
    done
}

step2() {   # $1 = "" for the first run, "2" for the resumed run (separate logs)
    step "step 2${1:+ (resumed)}: lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38 (under the harness)"
    python3 -I -B "$H" build --cwd "$R/terras" --terras-dir "$R/terras" --costs /dev/null \
        --nice 10 --lean-threads 8 --status-interval 600 --out-dir "$LOG/terras$1" \
        Cycles.Quads Cycles.Reach28 Cycles.Reach38 > "$LOG/terras.harness$1.out" 2>&1
    rc=$?
    step "step 2${1:+ (resumed)} done: exit=$rc; $(grep 'OVERALL BUILD' "$LOG/terras.harness$1.out" | tail -1 | cut -c23-)"
    [ "$rc" = 0 ] || die "step 2 failed"
}

# Resume in place (James, 31 Dec): the first run was killed at [18827/19766] when the Claude session
# ended (03:43). Lake rebuilds only what is missing; the clone, manifest and harness are re-checked first.
resume() {
    [ -d "$R" ] && [ -d "$LOG" ] || { echo "no clone to resume" >&2; exit 1; }
    step "RESUME: first run killed at [18827/19766] after 2h30m37s (session teardown, 03:43)"
    want=$(git -C "$SRC" rev-parse 'papers-v1^{commit}')
    have=$(git -C "$R" rev-parse HEAD)
    [ "$have" = "$want" ] || die "HEAD $have is not papers-v1 ($want)"
    [ -z "$(git -C "$R" status --porcelain)" ] || die "clone is not clean"
    step "clone still at papers-v1 = $have, clean"
    cd "$R" || die "no clone"
    python3 artifact/build.py --check-manifest > "$LOG/manifest2.out" 2>&1
    step "manifest: $(tail -1 "$LOG/manifest2.out")"
    grep -qx 'manifest matches' "$LOG/manifest2.out" || die "manifest check failed"
    # harness.py has since been changed by Gemini (gap fixes, not yet re-audited), so the resumed
    # step 2 runs the same command the audited harness ran, without it: toolchain bin first on PATH,
    # LEAN_PATH and LEAN_NAT_MAX_SIZE unset, LEAN_NUM_THREADS=8, nice 10, /usr/bin/time -l.
    TC="$HOME/.elan/toolchains/leanprover--lean4---$(sed 's/.*://' "$R/terras/lean-toolchain")/bin"
    [ -x "$TC/lake" ] || die "no lake at $TC"
    step "step 2 (resumed, direct): $TC/lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38"
    cd "$R/terras" || die "no terras"
    PATH="$TC:$PATH" LEAN_NUM_THREADS=8 nice -n 10 /usr/bin/time -l "$TC/lake" build \
        Cycles.Quads Cycles.Reach28 Cycles.Reach38 > "$LOG/lake_build2.out" 2> "$LOG/lake_time2.err"
    rc=$?
    step "step 2 (resumed) done: exit=$rc; $(grep -E ' real ' "$LOG/lake_time2.err" | tail -1); $(tail -1 "$LOG/lake_build2.out")"
    [ "$rc" = 0 ] || die "step 2 failed"
    step3
}

run() {
    prepare
    step2 ""
    step3
}

step3() {
    cd "$R" || die "no clone"
    step "step 3: python3 artifact/build.py --jobs 8 --mem-gb 96"
    kit_status &
    st=$!
    nice -n 10 /usr/bin/time -l python3 artifact/build.py --jobs 8 --mem-gb 96 > "$LOG/kit.out" 2> "$LOG/kit.time"
    rc=$?
    kill "$st" 2>/dev/null
    step "step 3 done: exit=$rc; $(grep -E ' real ' "$LOG/kit.time" | tail -1)"
    tail -8 "$LOG/kit.out" | tee -a "$LOG/steps.log"
    if [ "$rc" = 0 ] && grep -q 'RESULT: every theorem is proved, with only the standard axioms' "$LOG/kit.out"; then
        step "CLEAN BUILD OK"
    else
        die "step 3 failed"
    fi
}

case "${1:-}" in
    prepare) prepare ;;
    run) run ;;
    resume) resume ;;
    *) echo "usage: bash cleanbuild_v1.sh prepare|run|resume" >&2; exit 2 ;;
esac
