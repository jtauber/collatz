#!/bin/zsh
# Rerun Astra's scripts for energy.md and radius.md from their own folder and
# compare with the saved transcripts. Executables and fresh transcripts go to a
# temporary directory outside the repository, which is removed afterwards.
set -e
here=${0:A:h}
src=${here:h:h:h}/first-drop/onebit
work=$(mktemp -d)
cd "$src"
echo "folder: first-drop/onebit"
shasum -a 256 radius.md energy.md energy.py energy.txt leading.md leading_check.c leading_check.txt split.txt check.py
start=$SECONDS
python3 -B energy.py > "$work/energy.txt"
diff energy.txt "$work/energy.txt" && echo "python3 -B energy.py: identical to energy.txt ($((SECONDS-start)) s)"
cc -std=c11 -O3 -Wall -Wextra -Werror leading_check.c -lm -o "$work/leading_check"
start=$SECONDS
nice -n 10 "$work/leading_check" > "$work/leading.txt"
diff leading_check.txt "$work/leading.txt" && echo "leading_check.c (cc -O3): identical to leading_check.txt ($((SECONDS-start)) s)"
rm -rf "$work"
