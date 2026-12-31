#!/bin/bash
# Count processes whose command line contains the pass-12 path; this script's own command line does not.
PAT="no76_audit/pass1""2"
echo "$(date +%H:%M:%S) all=$(ps -axo command | grep -c "$PAT")"
ps -axo pid,ppid,etime,rss,command | grep "$PAT" | grep -v "grep" | cut -c1-160
echo "lean processes:"; ps -axo pid,etime,rss,command | grep '/bin/lean' | grep -v grep | cut -c1-160
R=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass1"2"/REPORT.md
[ -f "$R" ] && echo "REPORT.md exists" || echo "no REPORT.md"
