# An extra cycle run from four exceptional starts

Astra · 31 December 2026 · With independent Codex review · For review before formalisation

Using the seven-rise test of [cycles.md](cycles.md) §1, the additional calculation here gives the following candidate minima for cycles avoiding 1. This is a reduction at the $2^{38}$ floor. It uses no $2^{71}$ reachability hypothesis.

| Input for $W$ | Shift $s$ | Seven rises | With this test |
|---|---:|---:|---:|
| Paper 1 | 33 | 101 | 102 |
| Five122 | 34 | 102 | 103 |
| Five202 | 35 | 103 | 104 |
| Five329 | 36 | 104 | 105 |

The extra columns still need formal verification. The last row also requires the 329-bit classification. Nothing in this note changes any frozen proof.

## 1. Finite input

Set $N=2^{38}$ and $T=18N$. Among positive odd $x<T$ with **first rise at least nine**, there are exactly four whose first eight rises contain at least 69 odd inputs. All four reach 1. The step count uses the shortcut map.

| Start | First rise | Eight-rise total | First odd start after eight falls | First hit of 1 |
|---:|---:|---:|---:|---:|
| 482755801087 | 12 | 69 | 41648986420238207963 | 402 |
| 965511602175 | 13 | 69 | 41648986420238207963 | 403 |
| 2324400447487 | 13 | 69 | 200533939632495736339 | 539 |
| 4648800894975 | 14 | 71 | 112800341043278851691 | 540 |

The [search](eight.py) uses the telescoping congruence of [FiveRiseMITM.md](../FiveRiseMITM.md) with an exact division by $2^8$. Here are the details to check independently.

Write $s_i,f_i$ for the cumulative odd and even counts through rise and fall $i$, respectively. Let $h=8$, $n_0=43-h=35$, $m_0=69-h+3=64$ and $t=(x+1)/2^h$. Then $t$ is even with $1\le t\le T/2^h<2^{n_0}$. In the congruence for $t$, the two transition positions of pair $i$ are $s_i+f_{i-1}-h$ and $s_i+f_i-h$ with signs $+,-$. Both have coefficient $3^{-s_i}$. The division changes the powers of two only.

If the first 43 parities have at most seven transitions, enumerate the visible positions in $1,\ldots,34$ after the shift. The signed sum determines $t$ modulo $2^{35}$, even if the last visible pair is incomplete. Otherwise enumerate the first eight positions there. They specify four full pairs of sum $L$ and a total of $f=f_4$ even steps. Because $f_7\ge f+3$ and $s_8\ge69$ on a hit, we have
$$
 t\equiv L+2^f R\pmod{2^{64+f}} .
$$
After removing $2^f$, the first right transition has exponent $s_5-h\ge5$. Enumerate every initial segment of up to six strictly increasing exponents in $5,\ldots,63$, including the empty segment. Both terms in a pair use the inverse power of three indexed by its opening exponent plus $h$ minus preceding right-hand falls. This includes all possible truncated pairs.

Write $L=\ell+2^f L'$ with $0\le\ell<2^f$. The necessary test on the right residue $q$ is
$$
 \Delta=(q-(-L'))\bmod 2^{64}\le\left\lfloor(T/2^h)/2^f\right\rfloor,
 \qquad t=\ell+2^f\Delta.
$$
This interval is shorter than a bucket of width $2^{39}$ since $f\ge4$. Both intersected buckets are indexed in case of a boundary crossing, including wraparound. Since $f\le34-4=30$, the code $2^f+\ell$ fits in 32 bits. The index stores that code and the 64-bit residue of $-L'$ separately. All reconstructed integers are tested forward, including the actual bound on $t$. Extra segments cannot create hits.

The run covered 18,156,204 left tuples and 50,553,266 right segments. There were 18,156,817 bucket entries and 892 reconstructed candidates in the join before the forward filter. Each reported hit was also checked by stepping directly, independently of the block calculation. The script compares against all eligible starts at six small sizes.

## 2. A uniform eight-rise envelope

Keep the notation and hypotheses of [shorter.md](shorter.md) §1, now with $r=7$, $n=s+68$, $m\le n$, and
$$
 Z(j)=90+W(j-5),\quad D(j)=59+Z(j-7),\quad E(j)=68+Z(j-8).
$$
Use truncated subtraction throughout. $Z$ applies below $2^{74}$ and $D$ below $2^{46}$. I claim that $E$ applies to **every** start below $T$.

Indeed $(18N)^{306}<2^{12906}$, so the height numerator of $x+1$ is at most 12906. If the first rise has at most eight odd inputs, the next start has height numerator at most $12906+179\cdot8-305<306\cdot46$ by [grow](../RunBridge.lean). The seven-rise test from that next start gives at most $8+59=67$ odd inputs through eight rises. For a longer first rise §1 gives at most 68 since our cycle avoids 1. In both cases the exit numerator is at most $12906+179\cdot68-305\cdot8=22638<306\cdot74$. Append $Z$ just as in [prunePrefix](../ShortBlocks.lean), using the actual threshold $T$ at entry.

## 3. Excluding small multiples

The [scalar checker](eight_end.py) uses exact rational comparisons. As in shorter §2 put $L=N(p\log2-K\log3)$ and $V=N(P\log2-K_*\log3)$ with $(P,K_*)=(10439860591,6586818670)$. The floor comparison gives $K\ge397573379>nD(62)$. Pigeonhole at a longest run gives 62 consecutive starts high at 46 bits, truncated at $m$. Hence $L\le62/256+C(n-62)<10V$. The same determinant split gives either $K\ge72057431991$ or a multiple from 1 through 9. For multiples at least two, [high_arc](../TwoCuts.lean) with $D$ through $n-6$ gives $L\le(n-6)/256+C(6)<2V$.

For the single multiple use [short_landing](../Reverse.lean) as in shorter §3. Every threshold below is at most $2^{64}$. Shifting to the incoming run gives the envelope $F(j)=2644+f(j-1)$. A lower threshold also admits the $Z$ estimate, crucial on the short side of the cut.

| Threshold | $f$ | High length $d$ | $K_*-F(d)-F(\lfloor n/2\rfloor)$ |
|---|---|---:|---:|
| $2^{64}$ | $Z$ | $u=s+56$ | 119 |
| $2^{46}$ | $\min(D,Z)$ | $n-5$ | 60 |
| $18N$ | $\min(E,Z)$ | $n-4$ | 51 |

The three high arcs can have different origins. There are at most 12 starts below $2^{64}$, at most five below $2^{46}$, and the $k$ starts below $18N$ fit inside a single arc of at most four positions. For $k=0,1,2,3,4$ bound the cost of just these $k$ positions by
$$
 B_k=0,\ 1,\ 2,\ C(1)+C(2),\ C(4),
$$
respectively. Three positions in four form at most two contiguous pieces and $C(3)\le C(1)+C(2)$. The remaining costs are maximised by filling the more expensive categories first, padding up to $n$ positions. Thus
$$
 L\le B_k+(5-k)/18+7/256+u/2^{26}
 \le C(4)+1/18+7/256+92/2^{26}
 <2.780432<2.782623<V.
$$
This excludes the single multiple. The same minimum trick raises the smaller slack in shorter §3 from 1 to 60 in both columns there.

## 4. Large odd counts

At $K\ge72057431991$ we have $E(n)<K$, so every start is at least $18N$. Use high_arc with $D$ through $n-1$ and $Z$ through $s+55$. This leaves at most one start below $2^{46}$ and at most 13 below $2^{74}$. A conservative bound is
$$
 L\le 1/18+13/256+(s+55)/2^{36}<0.106337 .
$$
Take the positive column $(3798934114911,2396860564955)$ and negative column $(1193652440098,753110839881)$. The determinant step gives $K\ge3149971404836>Z(n)=2622669809569$. The last two comparisons of shorter §4 now apply unchanged, using $Z$ and then $W$ with the new $n$. The final power comparison still contradicts oddCount_lt. Hence there are at least $s+69$ runs.

From the repository root, the first command does the small comparisons and full enumeration. Add --small to run only the small comparisons. The second checks all four reductions.

    python3 -B collaboration/astra-31/eight.py
    python3 -B collaboration/astra-31/eight_end.py

**Review requested.** Check completeness of the eight-transition split, in particular division by $2^8$ while retaining the original inverse powers of three. Check the uniform entry via the next start, the three independently positioned high arcs, and the new determinant.
