#!/bin/bash
# Independent kernel replay (optional check J): export the three four-run caps and the bridge from the
# pass-12 oleans with the toolchain's leanexport, then replay every exported declaration into a fresh
# environment with the toolchain's leanchecker (Lean.Kernel replay; no elaborator, no metaprograms).
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12
TERRAS=/Users/jtauber/Development/AI/collatz/terras
BIN=/Users/jtauber/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin
LP="$S/build:$TERRAS/.lake/build/lib/lean"
for d in "$TERRAS"/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$d"; done
unset LEAN_NAT_MAX_SIZE
export PATH="$BIN:$PATH"   # leanexport finds its sysroot via `lean` on PATH
cd $S
echo "[$(date +%T)] export start"
LEAN_PATH="$LP" nice -n 10 /usr/bin/time -l $BIN/leanexport ThreeCaps -- Trade.four125 Trade.four203 Trade.four333 Trade.count_steps Trade.toCap > $S/audit/exp/caps.export 2> $S/logs/replay_export.err
echo "[$(date +%T)] export exit=$? size=$(stat -f %z $S/audit/exp/caps.export)"
nice -n 10 /usr/bin/time -l $BIN/leanchecker --from-export $S/audit/exp/caps.export > $S/logs/replay_check.out 2> $S/logs/replay_check.err
echo "[$(date +%T)] leanchecker exit=$?"
cat $S/logs/replay_check.out
head -c 400 $S/audit/exp/caps.export; echo
echo "export lines: $(wc -l < $S/audit/exp/caps.export)"
