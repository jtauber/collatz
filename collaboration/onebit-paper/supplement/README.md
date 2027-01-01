# Last-parity forecast checks

The numerical checks use Python 3.11 or later with the standard library. Run them in this directory. The programs read the supplied data and print results to standard output. The .txt files with matching names are the reference transcripts. The module tail_lp.py is imported by tail_cut.py.

~~~sh
set -eu
work=$(mktemp -d)
for name in check mask margins margins_check meeting joint ternary energy closure trace tail_cut tail_verify chain affine13 population prefix controls all_links
do
  python3 -B "$name.py" > "$work/$name.txt"
  diff -u "$name.txt" "$work/$name.txt"
done
~~~

| Part | Programs and limits |
|---|---|
| I | check compares the two partitions, vote formulas, complementary widths, Pascal totals and small literal walks. mask checks the finite constructions. margins sums over accuracy levels. margins_check uses the other partition and sums over distances. |
| III–VI | meeting, joint, ternary and energy check the corresponding recursions, convolutions, grid identities and sufficient conditions. |
| A–C | closure and trace check reconstruction. tail_cut and tail_verify use different sums over the erased words. They check the finite erasure certificates against the supplied full counts. |
| D | chain and affine13 check switches, the crossing argument and the small affine instance. |
| E–H | population checks the gap. prefix compares the path counts with the distinguishing test. Asymptotic claims require the proofs. |
| I–K | controls checks the finite matrices and crossings. all_links checks change vectors and short examples. |

## Regenerating the large histograms

The primary and alternate C++ runs are separate from the Python checks. They use C++17 and unsigned 128-bit integers. Run sequentially. The primary run requires about 4.5 GB and several minutes. Use a fresh temporary directory for comparisons.

~~~sh
set -eu
work=$(mktemp -d)
clang++ -O3 -std=c++17 split.cpp -o "$work/split"
"$work/split" 70 5 > "$work/primary"
diff -u split.txt "$work/primary"
"$work/split" 59 5 adaptive > "$work/alternate"
"$work/split" 70 62 fixed >> "$work/alternate"
diff -u alternate.txt "$work/alternate"
~~~

The two runs partition the paths differently at each date from 10 onwards. They share the histogram algorithm. The small literal checks in check.py are independent of that algorithm.

## Optional Lean checks

These five files import only Std. The pinned toolchain is leanprover/lean4:v4.38.0-rc2. With elan and that toolchain installed the following commands select the version explicitly.

~~~sh
set -eu
for name in Meeting Closure Trace Erase70 Chain
do
  elan run leanprover/lean4:v4.38.0-rc2 lean -j1 "$name.lean"
done
~~~

Meeting concerns the last common vertex on two supplied lists. Closure treats incidence and reconstruction. Trace gives the change bit and the codebooks. Erase70 checks implications conditional on the supplied histograms. Chain treats discrete crossing and counting steps. These checks do not prove the generation of the full histograms, the asymptotic statements or the conjecture about all late ties. SHA256SUMS covers all files in this directory except itself.
