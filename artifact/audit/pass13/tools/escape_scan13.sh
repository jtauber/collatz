#!/bin/bash
# Pass 13 escape-hatch scan (pass-12 escape_scan.sh adapted). All 1,073 files of the FullBounds closure,
# then the 581 new files separately.
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13
cd $S/snap || exit 1
exec </dev/null
FILES=(); while IFS= read -r l; do FILES+=("$l"); done < $S/logs/snap_files.txt
NEW=(); while IFS= read -r l; do NEW+=("$l"); done < $S/logs/new_files_mine.txt
echo "== files scanned: ${#FILES[@]} (all) / ${#NEW[@]} (new) =="
echo "== [ALL] hard-forbidden tokens (word match, comments included) =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|implementedBy|extern|axiom|unsafe|opaque|partial|run_cmd|run_elab|run_meta|csimp|initialize|builtin_initialize|addDecl|addAndCompile|evalExpr|evalConst|unsafeCast|reduceBool|setEnv|modifyEnv|skipKernelTC|trustCompiler|debug_assert|Kernel' "${FILES[@]}"
echo "== [ALL] substrings: #eval #exit #reduce run_ debug. trust skipKernelTC Environment ofReduce addDecl Compiler IO. =="
grep -nE '#eval|#exit|#reduce|run_cmd|run_elab|run_meta|debug\.|trust|skipKernelTC|Environment|ofReduce|reduceBool|addDecl|Kernel\.|Compiler|IO\.|unsafe|implemented_by|extern|@\[extern|@\[implemented' "${FILES[@]}"
echo "== [ALL] metaprogramming tokens (word): macro macro_rules syntax elab elab_rules notation infix* prefix postfix declare_syntax_cat =="
grep -nwE 'macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|declare_syntax_cat' "${FILES[@]}" | grep -vE '^[^:]+:[0-9]+:\s*(--|/-|\s*-)' 
echo "== [ALL] files importing Lean / Std / opening Lean =="
grep -lnE '^import (Lean|Std)\b|open .*\bLean\b' "${FILES[@]}"
echo "== [ALL] instance / attribute / deriving / export / local / scoped / @[ (counts by file) =="
grep -cwE 'instance|attribute|deriving|export' "${FILES[@]}" | grep -v ':0$'
grep -nE '@\[' "${FILES[@]}"
grep -nE '^\s*(local|scoped) ' "${FILES[@]}"
echo "== [ALL] set_option kinds (count) =="
grep -h 'set_option' "${FILES[@]}" | sed -E 's/^ +//' | awk '{print $2}' | sort | uniq -c
echo "== [ALL] set_option values other than maxHeartbeats/maxRecDepth/exponentiation.threshold N, Elab.async false =="
grep -n 'set_option' "${FILES[@]}" | grep -vE 'set_option (maxHeartbeats|maxRecDepth|exponentiation.threshold) [0-9]+( in)?\s*$|set_option Elab.async false\s*$'
echo "== [ALL] decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' "${FILES[@]}" | sort | uniq -c
echo "== [ALL] '#' commands =="
grep -hoE '^\s*#[a-z_]+' "${FILES[@]}" | sort | uniq -c
echo "== [ALL] redefinitions of protected / core names (any namespace) =="
grep -nE '^\s*(@\[[^]]*\]\s*)?(private |protected )?(noncomputable )?(def|abbrev|theorem|lemma|structure|class|inductive|opaque|axiom|instance|example)\s+(\S+\.)?(T|runs|enters|start|klen|Unreachable|Cap|count|steps|rise|valley|next|Common|reach_38|Five74|FiveCut|Five123|highFive|Plan|Height|Envelope|four125|four203|four333|four532|four852|relaxed532|pair858_steps|upper|check|complete|complete_of_pair|cap125|cap203|count_steps|toCap|shifted|firstTwelve|early18|early19|early20|twelve_at_122|one_more_of_532|two_more_of_trade|two_more_of_532_852|sharp20|reaches_one|five74|checkPair|cap2_of_checkPair|soundMin|Nat|Function|iterate|Iterate|padicValNat|Done|PureDone|Slice|Block|Front|LongPrefix)\b' "${FILES[@]}"
echo "== [ALL] 'variable' / 'include' / 'omit' commands =="
grep -nE '^\s*(variable|include|omit)\b' "${FILES[@]}"
echo "== [ALL] namespaces opened at top level whose name is a core namespace (Nat, Function, Terras, Cycles, Suffix, Trade, RunBridge) — definitions inside them =="
for f in "${FILES[@]}"; do awk -v F="$f" '/^namespace /{ns=$2} /^end /{ns=""} /^\s*(private |protected )?(noncomputable )?(def|abbrev|theorem|lemma|structure|inductive|instance) /{ if (ns ~ /^(Nat|Function|Terras|Cycles|Mathlib|Std|Lean)(\.|$)/) print F": "NR": ns="ns": "$0}' "$f"; done
echo
echo "########## NEW FILES ONLY (${#NEW[@]}) ##########"
echo "== forbidden tokens, word match =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|axiom|unsafe|opaque|partial|instance|deriving|attribute|run_cmd|run_elab|run_meta|IO|debug|trust|csimp|noncomputable|export|variable|include|omit|initialize' "${NEW[@]}"
echo "== metaprogramming (word) in new files =="
grep -nwE 'macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|elabCommand|liftTermElabM|liftCommandElabM|Lean|Meta|Elab' "${NEW[@]}" | grep -vE ':\s*--' 
echo "== set_option lines (value count) =="
grep -h 'set_option' "${NEW[@]}" | sed -E 's/^ +//' | sort | uniq -c
echo "== decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' "${NEW[@]}" | sort | uniq -c
echo "== command keywords at line start in new files (count) =="
grep -hoE '^[a-zA-Z_#@][a-zA-Z_%0-9]*' "${NEW[@]}" | sort | uniq -c | sort -rn
