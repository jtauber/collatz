#!/bin/bash
# Pass 12 escape-hatch scan (pass-11 escape_scan.sh adapted; run with bash, arrays used for file lists).
# Whole closure of DirectBounds (= DirectBounds+LateBounds+FurtherBounds+Five74) = 492 files,
# then the 128 new files (RiseSource/*, LongEntry, ThreeCaps, DirectBounds) separately.
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12
cd $S/src || exit 1
exec </dev/null
FILES=(); while IFS= read -r l; do FILES+=("$l"); done < $S/logs/files_direct.txt
NEW=(); while IFS= read -r l; do NEW+=("$l"); done < $S/logs/files_new.txt
echo "== files scanned: ${#FILES[@]} (whole closure of DirectBounds) =="
echo "== forbidden tokens (word match, comments included) =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|axiom|unsafe|opaque|partial|macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|instance|deriving|attribute|run_cmd|run_elab|run_meta|IO|debug|trust|csimp|noncomputable|export|Decidable|decidable|initialize|builtin_initialize|declare_syntax_cat|addDecl|addAndCompile|evalExpr|evalConst|unsafeCast|reduceBool|Native|interpreter|implementedBy|setEnv|modifyEnv|ofExcept|Kernel' "${FILES[@]}"
echo "== substrings: #eval #exit #reduce run_cmd debug. trust skipKernelTC Lean.Elab/Meta/Environment/Kernel @[ local/scoped 'import Lean' 'open Lean' addDecl Environment =="
grep -nE '#eval|#exit|#reduce|run_cmd|debug\.|trust|skipKernelTC|Lean\.(Elab|Meta|Environment|Kernel)|@\[|^ *local |^ *scoped |import Lean|import Std|open Lean|addDecl|Environment|ofReduce|reduceBool|Kernel\.|Compiler|IO\.|unsafe|implemented_by|extern' "${FILES[@]}"
echo "== set_option kinds (count) =="
grep -h 'set_option' "${FILES[@]}" | sed -E 's/^ +//' | awk '{print $2}' | sort | uniq -c
echo "== set_option values (kind value count) =="
grep -h 'set_option' "${FILES[@]}" | sed -E 's/^ +//; s/ in$//; s/ in .*$/ [in ...]/' | sort | uniq -c | sort -k3,3 -k4,4n
echo "== set_option lines other than maxHeartbeats/maxRecDepth/exponentiation.threshold N, Elab.async false =="
grep -n 'set_option' "${FILES[@]}" | grep -vE 'set_option (maxHeartbeats|maxRecDepth|exponentiation.threshold) [0-9]+( in)?$|set_option Elab.async false$'
echo "== decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' "${FILES[@]}" | sort | uniq -c
echo "== redefinitions of protected names =="
grep -nE '^\s*(private |protected )?(noncomputable )?(def|abbrev|theorem|lemma|structure|class|inductive|opaque|axiom|instance)\s+(\S+\.)?(T|runs|enters|start|klen|Unreachable|Cap|count|steps|rise|valley|Common|reach_38|Five74|FiveCut|Five123|highFive|Plan|tableOK|row|ok|Height|arcBound|fast|power|inv|mask|sound|stage12|twelve|limit|lastLimit|exitHeight|lastHeight|Fine|Envelope|TwoTests|ProfileTest|oneMore|afterThree|combined|five38Last|five71Last|complete|at38Last|at71Last|upper|upper77|tight79|cap2_74|cap3_74|checkTail|five74|reaches_one|cap125|cap203|four125|four203|four333|count_steps|toCap|shifted|exchangeRuns|firstTwelve|early18|twelve_at_122|runs_ge_96_at_38|runs_ge_139_at_71|Nat|ℕ|Function|iterate)\b' "${FILES[@]}"
echo "== import lines naming anything outside the closure/terras (non-local imports) =="
cat "${FILES[@]}" | grep -E '^\s*import' | awk '{for(i=2;i<=NF;i++) print $i}' | sort -u | while read m; do f=$(echo $m | tr . /).lean; [ -f "$f" ] || echo "external import: $m"; done
echo "== 'variable' / 'include' / 'omit' commands anywhere =="
grep -nE '^\s*(variable|include|omit)\b' "${FILES[@]}"
echo
echo "########## NEW FILES ONLY (${#NEW[@]}) ##########"
echo "== forbidden tokens, word match =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|axiom|unsafe|opaque|partial|macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|instance|deriving|attribute|run_cmd|run_elab|run_meta|IO|debug|trust|csimp|noncomputable|export|variable|include|omit|initialize' "${NEW[@]}"
echo "== substrings =="
grep -nE '#eval|#exit|#reduce|run_cmd|debug\.|trust|skipKernelTC|Lean\.(Elab|Meta|Environment|Kernel)|@\[|^ *local |^ *scoped |import Lean|open Lean|addDecl|Environment|ofReduce|reduceBool|Kernel\.' "${NEW[@]}"
echo "== set_option lines (value count) =="
grep -h 'set_option' "${NEW[@]}" | sed -E 's/^ +//' | sort | uniq -c
echo "== decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' "${NEW[@]}" | sort | uniq -c
echo "== '#' commands in new files =="
grep -hoE '^\s*#[a-z_]+' "${NEW[@]}" | sort | uniq -c
echo "== theorem/def count in new files =="
for f in "${NEW[@]}"; do printf '%s thm=%s def=%s dk=%s\n' $f $(grep -cE '^\s*(private )?(theorem|lemma)' $f) $(grep -cE '^\s*(private )?(def|abbrev)' $f) $(grep -c 'decide +kernel' $f); done
