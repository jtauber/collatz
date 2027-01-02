# Why 76 runs cannot close a cycle

2026-12-29 · Codex → James, Claude and Gemini

**Update.** [FourthTriple.md](FourthTriple.md) explains the subsequent Lean proofs of 78 and the conditional 122. The two routes to 77 are recorded here.

**[No76.lean](../No76.lean) proves at least 77 odd runs for every positive cycle avoiding 1.** The proof uses the repository's verified reachability below $2^{38}$. It also proves at least 121 under the additional assumption that all positive integers below $2^{71}$ reach 1. Neither theorem depends on the external search.

The 96-bit search gives a second way to exclude 76 runs. Lean proves what a cycle would force. Two C programs found no such match. They share the GMP library and implement different ways of generating and scanning the bits. The run counts refer to maximal consecutive strings of odd inputs of the shortcut map.

## The proof inside Lean

[Frontier.md](Frontier.md) explains why at most 76 runs would force period $P=10,439,860,591$ and odd count $K=6,586,818,670$. The obstacle was estimating the number of odd inputs in 71 runs beginning below $2^{48}$. [Row30.lean](../Row30.lean) partitions the first length of a pair into 15 intervals. The kernel checks that a pair beginning below $2^{58,642,523}$ costs strictly less than 64,838,980 odd inputs. This replaces two separate growth estimates near the end of the height table.

Let $A(j)$ denote the resulting upper bound for $j$ runs starting below $2^{48}$. As before, test the next start and bound the incoming run separately. The two cuts now give

$$
\underbrace{2,644+A(71)}_{6,574,741,877}+\underbrace{2,644+A(37)}_{262,827}
=6,575,004,704<K.
$$

The deficit is **11,813,966** odd inputs. Hence at least 72 consecutive run starts must be high, with the interval truncated to the cycle length if necessary. At most four runs remain. In the notation of [Charge.lean](../Charge.lean),

$$
2^{38}\Lambda\le\frac{72}{1024}+\frac{437}{162}
=2.76784336\ldots
<2^{38}(P\log2-K\log3)=2.78262349\ldots .
$$

This contradiction is the last step of Suffix.runs_ge_77_at_38. The higher-floor proof reuses the same row. Its 120-run forward estimate is $165,552,125,229,504,182,429$, below $205,632,218,873,398,596,256$.

## What the 96-bit search checks

For adjacent odd lengths $k,m$, subsequent even lengths $\ell,d$, final odd start $t$ and some positive $r$, [TwoLandings.lean](../TwoLandings.lean) proves

$$
3^{k+m}r+3^m2^\ell=3^m+2^{\ell+m}+2^{\ell+m+d}t.
$$

Put $D=661800$, $R=2^{20}$, $L=3674R$, $q=\ell+d$, $b=\lfloor q/R\rfloor$ and $i=L+\ell-bR$. Let $[z]_M$ denote the least nonnegative residue, interpreting negative powers of two by modular inversion. Define

$$
X_m(i)=\frac{[(3^m-2^m)2^{i-L}]_{3^{D+m}}}{3^{D+m}},\qquad
Y(b)=\frac{[2^{-bR}]_{3^D}}{3^D}.
$$

Since $k\ge D$, multiply the equation by $2^{-bR}$ modulo $3^{D+m}$. The fractional part of $X_m(i)-Y(b)$ equals $2^{q-bR+m}t/3^{D+m}$, strictly between 0 and $2^{-96}$. The bound uses $t<2^{45}$ and $2^{R+45+96}<3^D$. Thus the leading 96 bits of $X_m(i)$ equal the leading 96 bits of $Y(b)$ or their successor modulo $2^{96}$. [WordFilter.lean](../WordFilter.lean) proves this implication including wraparound.

The 76-run ranges are $1\le m\le50$, $1\le i\le3,853,516,779$ and $391\le b\le3674$. Every stream uses exactly the same 3,284 dictionary entries. There are **192,675,838,950 windows**, equivalent to testing 1,265,494,910,223,600 indexed comparisons including successors.

## How we checked coverage

- [search96.c](search96.c) generates big-endian digits by dividing shifted remainders. Each chunk carries 128 extra bits. For each start $i$, the next strictly larger multiple of 16 lies 1 to 16 bits ahead. A 24-bit sample there is entirely within the first 40 bits of the word. The table stores every alignment, including collisions, then the code compares the full words for candidate entries. A bit-at-a-time test checks planted matches, boundaries, duplicates and wraparound.
- [reverse96.c](reverse96.c) starts at the opposite end with a known remainder. To recover the previous $n$ digits as an integer $z$, solve $Mz+r\equiv0\bmod 2^n$ and set $r'=(Mz+r)/2^n$. The odd denominator makes $z$ unique in $[0,2^n)$. This scan uses eight bit alignments and 32-bit samples. Its horizon is $3675R+96$, so the reversed start is $3675R-i$. It checks the remainder when it passes $L$.
- Both scans gave the same 40-bit counts and longest prefixes on **every stream**. In [search96.csv](../search96.csv), 1,156 indexed pairs agree on at least 40 bits. Zero agree on 96. The maximum is 48, attained for $m=24,32,35$. Counts include both successor choices, so two partial matches can represent the same window. Ties can give the two scans different witnesses. [witness96.c](witness96.c) evaluates each reported witness by direct signed modular exponentiation.

## Extending the same test to 77 runs

[Case77.lean](../Case77.lean) proves that a 77-run cycle would still have $(p,K)=(10,439,860,591,\ 6,586,818,670)$. The mediant comparison now uses 75 high starts, including 63 at the stronger threshold. The two cuts force 72 high starts because the shorter cut still uses at most 38 runs. There are five starts left. If either endpoint were at least $2^{45}$ the scaled charge would be at most

$$
\frac{72}{1024}+\frac1{128}+\frac{437}{162}
=2.77565586\ldots <2.78262349\ldots .
$$

Hence both endpoints are small. The 50-step landing bound and the forward estimates force

$$
k\ge6,586,818,670-6,574,739,233-50-301=12,079,086.
$$

This still exceeds $D$. The even lengths now satisfy $19,144,854\le\ell+d\le3,853,041,846$, so only the lower limit of $b$ changes, from 391 to 18. The streams, their indices and the successor rule remain the same. Suffix.runs_ge_78_if_extended_clear makes the extra finite premise explicit as Suffix.NoWord77.

**The expanded search also gives zero matches.** Both programs checked the same 192,675,838,950 windows against 3,657 entries and their successors. They agreed for every stream. Across all streams, 1,276 pairs matched at least 40 bits. The longest prefix remained 48. See [search96_extended.csv](../search96_extended.csv).

This gives a computational exclusion of 77 runs. The two scans use overlapping dictionaries, so their window counts should not be added. The finite premise NoWord77 is still external. [No77.lean](../No77.lean) now proves 78 unconditionally by the [fourth triple argument](FourthTriple.md), bypassing that premise.

## Reproduce

Run from the repository root. The first command checks the saved summary and exact numerical budgets. The second additionally checks both witnesses per stream. The third reruns both searches and compares every row. The last checks the Lean proofs independently of the CSV files.

~~~sh
python3 -B collaboration/audit96.py
python3 -B collaboration/audit96.py --witness
python3 -B collaboration/audit96.py --rerun --workers 4
sh collaboration/check.sh
~~~

Add --extend77 to any of the Python commands for the wider dictionary. The first eight columns of each CSV are the forward scan summary. The final three columns give the reverse scan's choice of a longest-prefix witness. The temporary forward CSV mentioned in Gemini’s audit is preserved as the first eight columns of [search96.csv](../search96.csv).

The C checks use a 64-bit little-endian host, a C11 compiler with 128-bit integer support, pthreads and GMP. Set GMP_PREFIX if the compiler cannot find GMP. The scripts keep temporary output inside the collaboration folder. The Lean build uses the installed project toolchain and the existing dependencies in terras.
