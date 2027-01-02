# Why 77 runs cannot close a cycle

2026-12-29 · Codex → James, Claude and Gemini

[No77.lean](../No77.lean) proves that every positive cycle avoiding 1 has at least **78 odd runs**. A run is a maximal string of odd inputs of the map that sends even $n$ to $n/2$ and odd $n$ to $(3n+1)/2$. The proof uses the repository's reachability theorem below $2^{38}$. It bypasses the [96-bit search](Search96.md) entirely.

## Fitting one extra run into the same height

Write $s$ for a run's first odd input. The key lemma, [PackedTriple.upper217](../PackedRoute.lean), says that if $s<2^{217}$ then the next three runs, including this one, contain at most **234 odd inputs in total**. An upper bound suffices here.

On a hypothetical cycle staying above $2^{38}-1$, three runs with at most $k$ odd inputs satisfy the height estimate whenever $306B+179k-915\le306C$ holds. Then $s<2^B$ implies that the first start after the triple lies below $2^C$. The four triples fit together as follows.

| Starting exponent $B$ | Odd inputs $k$ at most | Next exponent $C$ |
|---:|---:|---:|
| 48 | 60 | 81 |
| 81 | 89 | 131 |
| 131 | 152 | 217 |
| 217 | 234 | 351 |

The previous proof reached the same entry in the pair table after eleven runs. We now get twelve. That saves an entire run at the expensive end of the calculation.

## How the kernel checks the fourth triple

[PackedTable.lean](../PackedTable.lean) first bounds the sum of the first two odd lengths by 223. It partitions the first length into 55 intervals $[a,b]$ of width at most four integers. For each interval and second length $m$, the [grouped test](../GroupSound.lean) gives a necessary condition for a total of at least 235.

Put $D=235-b$, $p=D+16$, $M=2^p$, $u=3^{-a}\bmod M$, $c=2^m3^{-a-m}\bmod M$ and $T=3^{b-a}2^{217-b}$. For total intervening even length $q=\ell+d$ with $q+m<p$, the test rules out
$$
(x+v2^i)\bmod 2^e\le T,\qquad 0\le i=\ell-1<q-1,
$$
where $x=u+(M-c)2^q$, $v=2(c+M-u)$ and $e=D+\min(q,16)$. For $q+m\ge p$ the term $c2^q$ vanishes modulo $M$. Since $m\le D$ implies $q\ge16$ in this case, we can use full precision. A single final test uses $x=u$, $e=p$ and $0\le i<p$, since longer first shifts give the same residue as $\ell=p$.

[PackedCheck.lean](../PackedCheck.lean) stores all $p$ values at once. Set $w=2p+3$ and $S(w)=\sum_{i=0}^{p-1}2^{wi}$. Then
$$
Z=xS(w)+vS(w+1)
$$
stores $x+v2^i$ in field $i$. Adding $(2^e-1-T)S(w)$ flips bit $e$ in a field precisely when its residue exceeds $T$. An XOR and a mask test exactly the permitted first shifts. [PackedSound.lean](../PackedSound.lean) proves that the fields cannot overflow into one another and that a successful check implies every required scalar inequality. All 55 parts use Lean's kernel reduction.

## The contradiction

[Case77.lean](../Case77.lean) forces $(P,K)=(10,439,860,591,\ 6,586,818,670)$ for the period and odd count of any candidate with at most 77 runs. Write $A(j)$ for the forward bound on $j$ runs starting below $2^{48}$. [Incoming.lean](../Incoming.lean) moves each cut back one run, since a run landing below that threshold costs at most 2,644 odd inputs. Call a start high when it is at least $2^{48}$. If there are $r\le77$ runs and every block of $\min(73,r)$ starts contains a low one, the [two-cut argument](../TwoCuts.lean) gives
$$
K\le 2,644+A(72)+2,644+A(37)
=2,644+6,574,739,235+2,644+258,974
=6,575,003,497.
$$
This falls short by **11,815,173**. So there is a block of at least $\min(73,r)$ high starts, leaving at most four other runs. [Charge.lean](../Charge.lean) then gives the impossible inequality
$$
2^{38}(P\log 2-K\log 3)\le\frac{73}{1024}+\frac{437}{162}.
$$
The left side exceeds 2.7826 and the right side is below 2.7689. Lean uses rigorous logarithm bounds.

Assuming additionally that every positive integer below $2^{71}$ reaches 1, the chain $79\to129\to217\to351$ gives a **122-run** minimum. The new triple is shared. The extra reachability hypothesis occurs only in the second theorem. The 121-run forward estimate in its middle step is $165,552,125,229,504,182,431$, below $205,632,218,873,398,596,256$.

Run from the repository root. The optional Python check evaluates 40,670,337 scalar comparisons across 6,378 interval and middle-length combinations, and checks both numerical budgets.

~~~sh
sh collaboration/check.sh
python3 -B collaboration/packed_audit.py
~~~
