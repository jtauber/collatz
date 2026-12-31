#!/bin/bash
# Pass 11 escape-hatch scan (pass-10 escape_scan.sh adapted): whole closure of
# FurtherBounds+Five74(+LateBounds) = 364 files, then the 37 new/changed files separately.
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass11
cd $S/src
FILES=$(awk '$1!="EXTERNAL" && $1!="COUNT"{print $1}' $S/logs/closure_all.txt | tr . / | sed 's/$/.lean/')
NEW=$(awk '$2=="REBUILD"{print $1}' $S/logs/classify.txt | tr . / | sed 's/$/.lean/')
echo "== files scanned: $(echo $FILES | wc -w) (whole closure of FurtherBounds+Five74+LateBounds) =="
echo "== forbidden tokens (word match, comments included) =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|axiom|unsafe|opaque|partial|macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|instance|deriving|attribute|run_cmd|run_elab|run_meta|IO|debug|trust|csimp|noncomputable|export|Decidable|decidable' $FILES
echo "== substrings: #eval #exit #reduce run_cmd debug. trust skipKernelTC Lean.Elab/Meta/Environment/Kernel @[ local/scoped 'import Lean' 'open Lean' addDecl Environment =="
grep -nE '#eval|#exit|#reduce|run_cmd|debug\.|trust|skipKernelTC|Lean\.(Elab|Meta|Environment|Kernel)|@\[|^ *local |^ *scoped |import Lean|open Lean|addDecl|Environment|ofReduce|reduceBool|Kernel\.' $FILES
echo "== set_option kinds (count) =="
grep -h 'set_option' $FILES | sed -E 's/ [0-9]+( in)?$/ N\1/' | sed -E 's/^ +//' | sort | uniq -c
echo "== set_option lines other than maxHeartbeats/maxRecDepth/exponentiation.threshold N, Elab.async false =="
grep -n 'set_option' $FILES | grep -vE 'set_option (maxHeartbeats|maxRecDepth|exponentiation.threshold) [0-9]+( in)?$|set_option Elab.async false$'
echo "== set_option values (kind value count) =="
grep -h 'set_option' $FILES | sed -E 's/^ +//; s/ in$//' | sort | uniq -c | sort -k2,3
echo "== decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' $FILES | sort | uniq -c
echo "== redefinitions of protected names =="
grep -nE '^\s*(private |protected )?(noncomputable )?(def|abbrev|theorem|lemma|structure|class|inductive|opaque|axiom|instance)\s+(\S+\.)?(T|runs|start|klen|Unreachable|Cap|count|rise|valley|Common|reach_38|Five74|FiveCut|Five123|highFive|Plan|tableOK|row|ok|Height|arcBound|fast|power|inv|mask|sound|stage12|twelve|limit|lastLimit|exitHeight|lastHeight|Fine|Envelope|TwoTests|ProfileTest|oneMore|afterThree|combined|five38Last|five71Last|complete|at38Last|at71Last|upper|upper77|tight79|cap2_74|cap3_74|checkTail|FiveGroupCleared|FiveM1Cleared|groupFiveHeader|groupFiveM1Header|groupFiveSliceM2|groupFiveSlice|donePair35A|donePair35B|donePair36|five74|reaches_one)\b' $FILES
echo "== import lines naming anything outside the closure/terras (non-local imports) =="
grep -hE '^\s*import' $FILES | awk '{print $2}' | sort -u | while read m; do f=$(echo $m | tr . /).lean; [ -f "$f" ] || echo "external import: $m"; done
echo "== 'variable' / 'section' / 'local' / 'omit' / 'include' commands anywhere (hypotheses via variable?) =="
grep -nE '^\s*(variable|include|omit)\b' $FILES
echo
echo "########## NEW / CHANGED FILES ONLY ($(echo $NEW | wc -w)) ##########"
echo "$NEW" | tr '\n' ' '; echo
echo "== forbidden tokens, word match =="
grep -nwE 'sorry|admit|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|axiom|unsafe|opaque|partial|macro|macro_rules|syntax|elab|elab_rules|notation|infix|infixl|infixr|prefix|postfix|instance|deriving|attribute|run_cmd|run_elab|run_meta|IO|debug|trust|csimp|noncomputable|export|variable|include|omit' $NEW
echo "== substrings =="
grep -nE '#eval|#exit|#reduce|run_cmd|debug\.|trust|skipKernelTC|Lean\.(Elab|Meta|Environment|Kernel)|@\[|^ *local |^ *scoped |import Lean|open Lean|addDecl|Environment|ofReduce|reduceBool|Kernel\.' $NEW
echo "== set_option lines (value count) =="
grep -h 'set_option' $NEW | sed -E 's/^ +//' | sort | uniq -c
echo "== decide variants =="
grep -ohE 'decide *(\+[a-zA-Z.]+|:= *[a-z]+|\(config[^)]*\))' $NEW | sort | uniq -c
echo "== '#' commands in new files =="
grep -hoE '^\s*#[a-z_]+' $NEW | sort | uniq -c
echo "== theorem/def count in new files =="
for f in $NEW; do printf '%s thm=%s def=%s dk=%s\n' $f $(grep -cE '^\s*(private )?(theorem|lemma)' $f) $(grep -cE '^\s*(private )?(def|abbrev)' $f) $(grep -c 'decide +kernel' $f); done
