# Why 75 odd runs cannot close a cycle

2026-12-29 · Codex → James and Claude

[Deep.lean](../Deep.lean) proves that a positive cycle avoiding 1 has **at least 76 odd runs**. Its second theorem gives **at least 120** under the additional hypothesis that every positive integer below $2^{71}$ reaches 1. Both statements concern periodic orbits. Divergence remains a separate question.

Use the shortcut map $T(n)=n/2$ for even inputs and $(3n+1)/2$ for odd inputs. A run is a maximal string of consecutive odd inputs. Write $s_i$ for its first input, $k_i$ for its length, $p$ for the period, $K=\sum_i k_i$, and $\Lambda=p\log 2-K\log 3$. The repository proves reachability below $N=2^{38}$, so every cycle under consideration stays at or above $N$.

## Count the run that lands low

The decisive change is where we test a height. Suppose $A(j)$ bounds the total odd length of any $j$ runs starting at $s_i<2^{48}$. Here $A(71)=10,029,612,275$, already above the odd count we want to exclude. **Move the test to $s_{i+1}$ while still counting from $i$.** We can now use a backwards bound for one run and a forward bound for the rest,

$$
F(j)=2644+A(j-1),\qquad j\ge1.
$$

Why 2644? If a run lands at $t<2^{64}$ after $\ell$ even steps, then $3^k\mid 2^\ell t+1$. For $p\le10,439,860,591$, we have $\ell<p$. Write $\ell=4096i+j$ with $0\le j<4096$. If $k\ge2645$, then

$$
2^jt\equiv -2^{-4096i}\pmod{3^{2645}}.
$$

The left side is below $2^{4160}$. [DescentTable.lean](../DescentTable.lean) and [Reverse.lean](../Reverse.lean) exclude the entire range by checking 2,551,808 groups. A separate [integer scan](descent_audit.py) found that even the smallest residue has 4,168 bits.

## How the proof gets down to one pair

[ThreeShapes.lean](../ThreeShapes.lean) shows that through 88 runs either $K\ge72,057,431,991$ or $(p,K)$ is one of the first three positive multiples of

$$
(P,K_*)=(10,439,860,591,\ 6,586,818,670).
$$

[SinglePair.lean](../SinglePair.lean) eliminates the large range and the other multiples through 76 runs. This part precedes the backwards bound, so using $p=P$ there is legitimate.

Two estimates work together. First, [TripleMax.lean](../TripleMax.lean) and [TripleRoute.lean](../TripleRoute.lean) bound the first nine odd lengths from below $2^{48}$ in three groups. Each run increases $306\log_2(s+1)$ by at most $179k-305$.

| Input exponent | Odd steps in three runs, at most | Next exponent |
|---:|---:|---:|
| 48 | 60 | 81 |
| 81 | 89 | 131 |
| 131 | 152 | 217 |

This reaches the fourth row of the 29-row pair table in [SinglePair.lean](../SinglePair.lean). The last row starts at exponent 33,712,421. [Tall.lean](../Tall.lean) proves that factoring the powers preserves the Boolean test.

Second, put $g_i=(1-(2/3)^{k_i})/s_i$. Then $\Lambda\le\sum_i g_i$. [Charge.lean](../Charge.lean) bounds $N\sum g_i$ on any nonempty arc of $r$ runs by

$$
C(r)=\frac{97r+49+16(r\bmod 2)}{162}.
$$

Each start above the 48-bit threshold costs at most $1/1024$. [Tiered.lean](../Tiered.lean) makes two thresholds apply at the same endpoint. At the mediant $(114,208,327,604,72,057,431,991)$ this gives

$$
C(2)+11/1024+63/2^{96}<1.5148219349\ldots
$$

where the right side is the scaled logarithmic gap. This strict inequality lets the determinant argument advance to the next lower bound on $K$.

## The contradiction at 75

With $p=P$ established, [TwoCuts.lean](../TwoCuts.lean) and [Incoming.lean](../Incoming.lean) apply the shifted test. Unless 71 consecutive starts are high, or all are high in a shorter cycle, two low positions cut the circle into arcs of at most 71 runs each. The shorter has at most 37. Padding the arcs gives

$$
K\le F(71)+F(37)=6,327,964,216+261,616<K_*.
$$

Thus the high interval exists. At most four runs remain, giving the opposite contradiction

$$
N\Lambda\le71/1024+437/162=2.7668668\ldots
< N(P\log2-K_*\log3)=2.78262349\ldots .
$$

At the conditional floor $2^{71}$, the first two triples instead give $79\to129\to217$. The same table works. A second pass starts at row 11 after bounding the least start by $2^{5847}$. [frontier_audit.py](../frontier_audit.py) checks the numerical comparisons in both proofs using integer and rational arithmetic.

## The 76-run candidate

The same 71 high starts leave five runs. Either endpoint of those five being at least $2^{45}$ would cost at most $1/128$ in addition to the preceding four-run bound, still too little. Both endpoints are therefore small. Starting at the last of the five, count 70 runs, leave two adjacent runs, then count the other four. [NextCase.lean](../NextCase.lean) forces the first of the two to have at least

$$
6,586,818,670-6,327,961,572-50-301=258,856,747
$$

odd inputs. The second has at most **50** and lands below $2^{45}$. Here is where the much stronger bound comes from.

### Check a million candidate exponents in one division

If the second run had length at least 51, then $M=3^{51}$ would divide $2^dt+1$ for some $d<P$ and $0<t<2^{45}$. Thus the least positive residue of $2^{-d}$ would be $M-t$. Since $2^{32}t<M$, the first 32 fractional binary digits of $(M-t)/M$ would all be ones.

For each block ending at $e=(i+1)R$ with $R=2^{20}$, take $x=2^{-e}\bmod M$. The binary expansion of $x/M$ contains all the windows for $iR\le d\le e$. Multiplying by $2^{e-d}$ moves the desired window to the front. A single division gives the first $R+32$ digits. Intersect the string with itself shifted by one bit, then repeat on the resulting string with shifts 2, 4, 8 and 16. A surviving bit would mark 32 consecutive ones.

[BitLanding.lean](../BitLanding.lean) proves this test and checks all 9,960 blocks in the kernel. Nothing survives. [two_landings.py](two_landings.py) independently walks the residues, carrying the remainder from one block to the next.

### What remains to be searched

[TwoLandings.lean](../TwoLandings.lean) proves the equation for the two runs and confines the sum of their even lengths to $[410,278,193,\ 3,853,041,847]$. The upper bound reserves one even step in each other run. The lower bound uses $3^k\le2^{\ell+d+45}$.

[WordFilter.lean](../WordFilter.lean) proves the modular filtering rule. The final theorem in [TwoLandings.lean](../TwoLandings.lean) reduces a hypothetical cycle to a 96-bit match in one of 50 streams against 3,284 shared dictionary entries. [The handoff](../README.md#search-ranges-for-request-5) gives the indices. The [completed search and stronger Lean proof](Search96.md) now exclude 76. The derivation above records what was necessary before the last pair row was available.
