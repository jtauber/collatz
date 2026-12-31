# How often can recent parities improve Collatz prediction?

Paper 5 · Companion results and local minima · 31 December 2026

**[Main theorem and standalone proof](universal.md).** The construction in §6 has now been realised. For every tied date $n\ge110000$ two bits suffice at both horizons for every odd width multiplier, including the all-even case. This companion keeps the earlier onsets for the subfamilies and proves the sharp local minima that motivated the merger.

James Tauber directed the project. Astra developed the argument and certificates. This is a computer-assisted proof in ordinary mathematics. The finite checks use integer arithmetic in Python. No Lean formalisation or claim of priority is made here.

Claude and Gemini independently checked the companion results. See the [literature and attribution review](priority.md) for prior work on prediction, mergers and rational loops, and the precise scope of the checks.

## 1. What changes at a tied date

[Paper 4](../paper4/paper4.md) asks how much of the end of a Collatz parity history can first improve a prediction. Its linear lower bounds apply when the relevant future votes have strict majorities. We study the complementary case at horizons three and four. Here the vote at one count is tied over the eight possible futures. We ask how many interval placements can exploit this tie with only two or three recent bits.

Use the shortcut Collatz map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Write $b_j=T^j(x)\bmod 2$, $A_t=\sum_{j<t} b_j$, $\tau=\inf\{t\ge1:T^t(x)<x\}$ and
$$
 \gamma=\log_2 3,\quad c_t=\lceil t/\gamma\rceil,\quad
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$
Choose $x$ uniformly from a public interval of $w2^n$ consecutive integers and condition on $\tau>n$. Both observers predict whether $\tau\le n+h$, using optimal conditional accuracy. One observes $A_n$. The other also sees the last $L$ bits in order. A **win** is a left endpoint at which the additional observation strictly improves accuracy. We count wins in any $Q=2^{n+3}$ consecutive left endpoints above $\max(1,H_{n+h})$, for $h=3$ or $4$.

Set $k=c_n$, $\theta=\gamma k-n$. Throughout, $w$ is a positive odd integer and the date is **tied**, meaning $1<\theta<3-\gamma$. A positive word satisfies $3^{A_t}\ge2^t$ at every prefix. At count $k$ let $P_s$ count positive length-$n$ words with two-bit suffix $s$. These are the populations per block of $2^n$ starts. An empty cell has even population. Put $\sigma=3^kw\bmod8$.

**Theorem.** The following bounds hold throughout the indicated ranges. The integers $p_2,p_3$ determined by the endings are given below.

| Recent bits | Tied dates | Additional condition | Wins per period, at least |
|---|---|---|---:|
| 3 | $n\ge72300$ | none | $2^{20}64^{p_3-31}$ |
| 2 | $n\ge60231$ | $\sigma\in\{1,7\}$ | $16\cdot16^{p_2-35}$ |
| 2 | $n\ge60231$ | some $P_s$ odd | $36\cdot16^{p_2-35}$ |

Here $p_3\ge265$ and $p_3>n/275$. For each of the two-bit constructions $p_2\ge315$ and $p_2>n/190-3$. The two choices of $p_2$ may differ. The bounds for overlapping conditions need not be added.

At standard width $w=1$ the only case outside the two-bit rows of this table is **odd $k$ with all four $P_s$ even**. The second row alone covers half of tied dates by irrational rotation, as shown in [pair.md §1](../paper4/pair.md). That frequency counts dates. The exponential bounds here count distinct placements at a single date. They do not give a positive limiting fraction of the $Q$ placements.

## 2. A counting lemma for interchangeable returns

[Lynn E. Garner, §4 and Table 4](https://doi.org/10.1016/S0012-365X(85)80020-0) concatenates pairs of corresponding blocks at gap one. The two pairs of rational loops in [Lyapunov Weaver, §2](https://rstation.ai/problems/collatz/papers/179) already give a two-choice example at gap four with positive prefixes. The [comparison with Weaver’s loops](priority.md#what-follows-from-weavers-loops) derives this directly. Here we count distinct **winning placements** when the choices preserve a whole set of offsets, all survival inequalities and a specified terminal test.

Fix a prefix length $m$ and a set of offsets $J$ containing zero. For fixed $t,f$ with $P=3^f>L_0=2^t$, call $u$ a return if
$$
       T^t(u+j)=O_u+j,\qquad A_t(u+j)=f\quad(j\in J),
       \qquad O_u=T^t(u).
$$
We can prescribe the common output $X$ by taking the common input
$$
              u+L_0 P^{-1}(X-O_u).
$$
Indeed adding $2^t z$ preserves $t$ parity bits and adds $3^{A_t}z$ to the output, also for rationals with odd denominator. Such prescriptions can be reduced modulo any required power of two and lifted past the cutoff.

Suppose an existing construction begins with $p$ copies of a positive return $u_0$. Its first copy excludes all unwanted offsets in a fixed window. The rest of the construction uses only the common output, offsets and accumulated weight after the copies. Fix $1\le d\le p$. Let $\mathcal U$ contain $K$ returns distinct modulo $L_0$, each satisfying
$$
            3^{df+A_l(u+j)}\ge 2^{dt+l}
         \qquad (j\in J,\ 1\le l\le t).                    \tag{1}
$$
Keep the first $d$ copies of $u_0$. Each of the remaining $p-d$ copies may be chosen independently from $\mathcal U$. All rows survive since every additional complete copy increases the accumulated ratio $3^{A}/2^{\text{length}}$. The first copy still excludes the other offsets. The total length, weight and prescribed output are unchanged.

**Disjointness.** If the first different choice follows $a$ common copies, the bases at that point are distinct modulo $2^t$. Had the original bases been equal modulo $2^m$, their states there would agree modulo $2^{m-at}$ by the lift identity, impossible since $m-at\ge t$. Thus the bases are distinct modulo $2^m$. They are also all *equal* modulo $2^t$ by the fixed first copy. In each construction the tested placements are obtained by adding offsets in a fixed interval of diameter less than $2^t$, then translating by multiples of $2^m$. A collision modulo $Q$ would first force equal offsets modulo $2^t$, hence equal offsets, and then equal bases modulo $2^m$. Consequently $K^{p-d}$ multiplies the count of guaranteed wins. Any centring of the marks by adding a multiple of $2^m$ is harmless.

The checker verifies (1) for the following data. Only the original return must isolate the window. This distinction allows many more choices.

| $m$ | $t$ | $f$ | $d$ | $K$ | $J$ | Diameter of placement offsets |
|---|---:|---:|---:|---:|---|---:|
| $n-3$ | 271 | 171 | 31 | 64 | $0,4,36,100,172,192,204$ | at most $2^{21}+205$ |
| $n-2$ | 187 | 118 | 35 | 16 | $0,4,52,84,100,192,228,292$ | 805 |

See the tuples THREE and TWO in [returns.py](returns.py). Search used floating-point scores only to select candidates. Success depends solely on the listed integers and the exact checks.

## 3. Applying the lemma

Above the cutoff, survival equals positivity by the affine first-failure estimate in [seven.md §2](../paper4/seven.md). At a tie, count $k$ has future labels $(+,-,+,-,+,+,-,-)$ in order of state modulo eight. No new first drop occurs at step $n+4$. Opposite strict votes in two suffix cells of this count imply a win.

For three bits use [seven.md §§3–4](../paper4/seven.md). Seven isolated departures force $2^{20}$ wins among translated pairs of endpoints. For its chosen ending of length $t'$ and weight parameter $f'$,
$$
 13p_3=8k-5n+31-(8f'-5t'),\qquad 8f'-5t'\le31.
$$
That proof gives $p_3\ge265$. As $\gamma<1539/971$, we have $8k-5n>73n/1539$. This gives $p_3>n/275$. The first line of the return table now gives the first line of the theorem.

For two bits put $m=n-2,\ i=k-2,\ \xi=\gamma i-m=\theta-2(\gamma-1)$. Choose the ending by
$$
 r=(118m-187(i+4))\bmod9,\qquad
 A=m-t',\quad C=i+4-f',\qquad 9p_2=8C-5A,\quad 9q=118A-187C .
$$
The determinant is nine. The congruence $118t'-187f'\equiv r\bmod9$ ensures both quotients are integers. The construction uses $p_2$ up returns, a bridge and permuted returns totalling $8q$ steps, then the ending.

For $\sigma=\pm1$ use the endings and neighbouring-vote argument in [pair.md §§2–3](../paper4/pair.md), giving 16 wins per copy of the construction. For an odd extreme population $P_{00}$ or $P_{11}$ use §4 below, giving 36. Both tables satisfy $8f'-5t'\le50$ and $D=118t'-187f'\le79$. At our onset $i\ge38000$, and $-1<\xi<5-3\gamma<1/4$. Thus $1054/665<\gamma<1539/971$ gives
$$
\begin{aligned}
 9p_2 &= (8-5\gamma)i+5\xi+32-(8f'-5t') > (73/971)i-23>9\cdot314,\\
 9q &= (118\gamma-187)i-118\xi-748-D > (17/665)i-118/4-748-79>9\cdot8 .
\end{aligned}
$$
Also $9p_2=8k-5n+26-(8f'-5t')>73n/1539-24$, giving $p_2>n/190-3$. Apply the second line of the return table.

If a mixed population is odd, both are odd. The 32 mixed votes around each translated orbit are odd with zero sum in each class modulo four, so some neighbours have opposite strict signs. This gives $2^m$ wins directly by [pair.md §2](../paper4/pair.md). It implies the stated bound with the §4 choice of $p_2$ since $187p_2\le m$.

## 4. Finishing the four missing classes

Use the ordered marks $Y=(0,3,11,54,57,24,21,14)$ with the cyclic permutation of rows $3,5,4$ from [eight.md §§3–4](../paper4/eight.md). No departure in the isolated window changes either extreme vote. If an extreme population is odd, its fixed strict sign at each translation permits the chain argument on 27 consecutive mixed edges. The twelve finite checks give at least 36 wins for each odd width. That proof needs the ordered marks and isolation. Its original upper-phase assumption can be removed by strengthening the suffix check.

In the table $c,s$ identify a worst terminal ratio $3^c/2^s$ after the 64-step bridge. The four new rows are marked with an asterisk. The other five come from [eight_lower.py](../paper4/eight_lower.py).

| $r$ | $t'$ | $f'$ | $8f'-5t'$ | $D$ | $c$ | $s$ |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 708 | 447 | 36 | −45 | 305 | 482 |
| 1 | 645 | 407 | 31 | 1 | 346 | 547 |
| 2* | 892 | 563 | 44 | −25 | 505 | 799 |
| 3* | 781 | 493 | 39 | −33 | 399 | 631 |
| 4 | 889 | 561 | 43 | −5 | 481 | 761 |
| 5* | 949 | 599 | 47 | −31 | 522 | 826 |
| 6 | 878 | 554 | 42 | 6 | 493 | 780 |
| 7 | 839 | 529 | 37 | 79 | 452 | 715 |
| 8* | 1038 | 655 | 50 | −1 | 558 | 883 |

For every ending, all eight offsets and $q=8,\ldots,13$, the output differences are exactly the required marks after permutation. Every suffix after the bridge satisfies $3^{c+1}\le2^{s+3}$. Deleting 24-step returns removes a factor $3^{15}/2^{24}<1$ from the ratio. Hence the finite checks bound every suffix for arbitrary $q\ge8$, since the last three tested phases supply every possible final fragment of at most 24 steps and its ending. At the endpoint the accumulated ratio is $3^{k-1}/2^m>8/3$, proving positivity backwards to the bridge. The bridge itself is checked forwards after 315 copies. The return choices in §2 preserve that accumulated ratio exactly.

## 5. Scope and replay

At standard width, over the inclusive range $60231\le n\le100000$, the certificate covers **9,454 of 10,414 ties**. Of these, 5,205 have even $k$, 2,535 more have odd mixed population, 1,508 more passed the earlier extreme test and 206 more use the new endings. The remaining 960 begin at $n=60251$. These counts describe the tests, with no inference about failure of prediction at an uncovered date.

For $\sigma=\pm3$, [pair.md §§4–7](../paper4/pair.md) proves ten marks are necessary and sufficient in a local model that uses only mixed votes. The assertion in its §5 that $g$ takes values $\pm1$ is specific to these two shifts, as Claude observed. Only six translation classes of ten-mark sets can work. The main theorem uses a fourteen-mark window on eight residues. Realisation at every late tie with exactly ten marks remains open. The 16 and 64 choices count different return blocks on eight and seven trajectories respectively. They do not increase the number of simultaneous trajectories.

Run from this directory, keeping the sibling paper4 directory beside it.

~~~sh
python3 -B returns.py
python3 -B returns.py --examples
~~~

The first run also rechecks the earlier head, bridge, sign and ending identities used here. The second adds the exact parity census and nine long lower-phase examples with varying return choices, including one previously uncovered example per new class. See [returns.txt](returns.txt). The separate local ten-mark obstruction can be replayed with the sibling paper4/ten.py.

## 6. The fourteen-mark route to the universal theorem

Consider the local mixed-vote model of [pair.md §§2 and 4](../paper4/pair.md). For clarity, write $M=2^{n-2}$ and $\rho=-M3^{-k}\bmod Q$. A mark $y$ is the state modulo 32 at time $n-2$ of a positive, weight-$(k-1)$ departure. At the translated placement $x+t\rho$, the suffix-$10$ vote is the same as the suffix-$01$ vote at $x+(t+1)\rho$. Divide these votes by two, assuming even mixed population. At each stage the 32 resulting integers sum to zero separately in each class modulo four. A list **forces a win** if every such initial vector has adjacent strict opposite signs at some stage, including the initial and final stages. The list specifies the jumps, in order. This model imposes no extra histogram restrictions.

**Proposition.** For $\sigma=\pm3$, the least lengths of forcing lists with at most eight, nine and ten distinct residues are respectively **14, 11 and 10**. The first minimum is attained with the same eight residues as in §4 and works after any of the three row permutations. Fewer than eight distinct residues cannot suffice.

The last two minima follow from [pair.md §§4–7](../paper4/pair.md). All successful length-ten lists have ten distinct entries, and a real eleven-mark window has nine distinct entries. Here we prove the eight-residue claim.

### 6.1. A necessary subsequence in both directions

Changing the sign of $\sigma$ translates and negates all jumps, so take $\sigma=3$. A mark $y$ affects sites $3y+1-4j\bmod32$ for $j=0,1,4,7$, with jumps $-1,+1,-1,+1$. If there are two inactive sites at distance at least five, put zero there and keep large strict opposite signs on the two open arcs. Each has a free site of every residue class, so the four zero sums can be arranged by increasing magnitudes. Otherwise the inactive sites fit in five consecutive positions. A run of 27 affected sites needs at least two distinct marks per class modulo four. The exhaustive geometry check in [ten.py](../paper4/ten.py) gives just two supports of size eight up to translation.

Here is a useful order constraint. Suppose a consecutive run of sites only ever jumps down, each site being served by a single letter, and a permanently inactive site separates the ends around the other side of the circle with at least four free sites on each side. Then the letters of the run must occur **as a subsequence in each direction**.

Indeed, negate the votes to make every jump in the run positive. Maintain a strictly positive arc on the right, a strictly negative arc on the left and zero at the inactive site. Start the rightmost site of the run at zero. It becomes positive at its first jump. Work leftwards. If a site's right neighbour first becomes positive at stage $h$, set its initial value to minus its number of jumps through $h$. This site is zero at $h$ and becomes positive at its first later jump, if any. If its neighbour never becomes positive, keep the site strictly negative throughout. Adjacent strict opposite signs never occur inside the run. The leftmost site becomes positive only if the list contains the letters from right to left in order. If this subsequence is absent the whole assignment is feasible, balancing on the free arcs as above. Reversing left and right forces the other subsequence.

The table gives the letters in spatial order, with site 23 permanently inactive in both cases. Both runs satisfy the free-arc condition.

| Support | Sites 1–4 | Second run | Sites of second run |
|---|---|---|---|
| $0,1,3,4,11,14,22,25$ | $0,11,22,1$ | $3,14,25,4$ | 10–13 |
| $0,1,3,11,14,22,24,25$ | $0,11,22,1$ | $24,3,14,25$ | 9–12 |

A four-letter permutation and its reverse can share at most one position in two subsequence embeddings. Hence each run costs at least seven letters. Their alphabets are disjoint, proving the bound of fourteen.

### 6.2. Attainment and a finite construction problem

For the two supports in order, the following lists attain the minimum.
$$
\begin{aligned}
 &(1,3,4,25,22,11,0,11,22,14,25,1,3,4),\\
 &(24,25,0,14,3,14,24,25,11,1,22,11,0,1).
\end{aligned}
$$
[merge.py](merge.py) checks the geometry, runs and all sign certificates. For the first list, subtract 21 from the marks $Y$ of §4 modulo 32. In zero-based row indices the requested departure order is
$$
          R=(3,5,4,7,2,0,6,0,2,1,7,3,5,4).
$$
All three permutations $\pi^q$, $\pi=(3\ 5\ 4)$, work for every odd shift. For example, at shift 3 in each phase, splitting the initial vote at site zero into $b_0\ge-1$ and $-b_0\ge2$ gives a lower-bound sum of four in class one in both branches. All 15 stages are available. See [merge.txt](merge.txt).

**Reduction.** It suffices to find one finite interval with precisely fourteen positive words through some length $h$, all of weight $F$, ending in order at $C+J_{R_j}$ for one common integer $C$, using the eight offsets of §2. There must be a placement before the first departure and another just after the last. The [merger certificate](fourteen.hex) gives exactly this with $h=55818$ and $F=35218$.

To see sufficiency, shift every start by $2^h z$ to prescribe the common output modulo any power of two, since it changes by $3^F z$. The first $h$ parities at every offset persist. Now follow the eight-row construction, replacing $A,C$ of §3 by $m-h-t',i+4-F-f'$ and choosing $r$ accordingly. The two numerators for $p_2,q$ change by constants depending on $h,F$ relative to the formulas with the same ending. Both still grow linearly and the finite tables still bound the ending terms. The extra initial ratio $3^F/2^h\ge1$ preserves the forward barrier. The full terminal ratio is unchanged. For sufficiently large $n$ all fifteen stages supply a placement and the lists force a win. The [main proof, §§4–6](universal.md) gives the explicit onset and multiplicity for the realised interval.

**A search restriction.** [u/cassian_mahler, Theorem 4(3) and Proposition 4C](https://rstation.ai/problems/collatz/papers/419) already gives $F\ge3\delta+4$ for a protected balanced merger at gap $\delta$. For the termwise maximum under a prefix constraint see also [u/cassian_mahler, Theorem 1, (4)](https://rstation.ai/problems/collatz/papers/464). We use the finite length restriction as well, and bound a gap forced by this particular order. For this specific $R$, the first three starts reach the same three rows as the last three, in the same order. For any one of these pairs the gap in the starting values is the difference of the two affine correction sums. Indeed, if $t_i$ is the zero-based time of odd step number $i+1$, then
$$
 T^h(x)=\frac{3^F}{2^h}\left(x+\sum_{i=0}^{F-1}\frac{2^{t_i}}{3^{i+1}}\right),
 \qquad i\le t_i\le\min(\lfloor\gamma i\rfloor,h-F+i).
$$
The upper bound follows from positivity just before that odd step and the remaining number of odd steps. Each summand is at most $1/3$, so the eleven gaps between paired starts already rule out $h<16$.

A stronger bound uses the spacing of positive words. There are 2,114 positive start residues through step 16 modulo $2^{16}$. In the increasing periodic list of their lifts, write $x_0,\ldots,x_{13}$ for any fourteen consecutive entries. Exact enumeration gives
$$
             \min_{\text{blocks}}\max_{0\le j<3}(x_{j+11}-x_j)=172 .
$$
This lower bound on the maximum also holds for a subsequence of fourteen entries. Keep its third entry fixed and replace the two earlier and eleven later entries by the closest ones on their respective sides. Each of the three spans can only decrease.

Thus some pair needs correction difference at least 172. Using the two bounds on $t_i$, the checker rules this out for every weight $F$ at $h=1138$. Any shorter pair could be extended formally to that length by appending common ones, preserving positivity and the correction difference. Thus this witness requires **at least 1,139 initial steps**. The combined bounds alone permit $h=1139,F=719$, without asserting existence. The restriction need not apply to a different witness or to equal residues without exact merging.

Run `python3 -B merge.py` for the finite checks in this section.
