# Three recent parities whenever one cell is odd

31 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review pending

## 1. Results

The companion note [upper.md](upper.md) removes the parity condition in the entire upper phase. Its §5 gives the combined census for those earlier tests. The later [seven.md](seven.md) covers every tied date from 72,300, including the lower phase.

We keep the first-drop problem and notation of [triple.md](triple.md). A uniform start in a public interval has survived through $n$ shortcut Collatz steps. The observer knows the odd-step count and predicts whether the start will first drop within three further steps. Throughout, the interval lies above the cutoff $H_{n+3}$ in [Paper 4](paper4.md). Write

$$
 \gamma=\log_2 3,\quad k=\lceil n/\gamma\rceil,\quad
 \theta=\gamma k-n,\quad m=n-3,\quad M=2^m,\quad B=8M,\quad Q=8B .
$$

At a tied date $1<\theta<3-\gamma$. A word is positive if every prefix of length $t$ with $a$ ones satisfies $3^a\ge 2^t$. Let $P_{m,j}$ count such words of length $m$ and weight $j$.

**Theorem A.** For every tied $n\ge7460$ and every odd width multiplier $w$, three recent parities strictly improve the optimal prediction at some placements of the width $wB$ whenever **at least one** of
$$
                  P_{m,k},\quad P_{m,k-1},\quad P_{m,k-2}
$$
is odd. There are at least eight winning placements per complete period of $Q$ left endpoints.

These are precisely the populations per block of length $B$ of the admissible three-bit cells at count $k$, according to suffix weight. The suffix $111$ is impossible since $\theta+3<6-\gamma<3\gamma$. All three one-odd suffixes and the two suffixes $110,101$ are always admissible. The additional suffix $011$ is admissible just when $4\cdot3^k>9\cdot2^n$. In particular Theorem A removes that extra inequality from the fixed-sign theorem of [triple.md](triple.md) §5.

**Corollary.** For $w=1$ and $n\ge13800$, a failure of the three-bit bound at a tie would require **odd $k$ and three even populations**. Indeed [triple.md](triple.md) Theorem 1 already handles even $k$. Section 4 adds a further necessary condition on the frequency of exact ties in each translated cell.

**Theorem B.** The date $n=13815$ has odd $k$ and all three populations even. Nevertheless the three-bit bound holds there, with at least 4,800 winning placements at width $B$ per complete period, and at least 1,884 for every odd multiple of $B$. Section 5 gives a test using only five stages of a window of eleven marks.

Theorem B deals with an individual date. Recurrence of a sufficient pattern for the all-even case remains open. As in [triple.md](triple.md), first drop within four further steps gives the same question at these dates if the cutoff is taken through $n+4$.

## 2. A fixed sign that works on both sides of the phase split

Set $\rho=M3^{-k}\bmod Q$, using a modular inverse. At count $k$ give a drop label $+1$ and survival label $-1$. The sum in suffix cell $s$ at placement $x$ is $D_s(x)$. Opposite strict signs at the same placement give a gain. A count-only predictor must give both cells the same answer, and a suffix observer can change just the answer that loses.

For $s=100,010,001$ in chronological order the constants $A_s=-1,-2,-4$ satisfy $T^3(y)=(3y-A_s)/8$ on the appropriate residue classes. The vote
$$
                    F_a(x)=D_s(x+(a+A_s)\rho)
$$
is independent of the chosen $s$. Translating the source from $s$ to $s'$ preserves the first $m$ bits, changes the state there by $3^{-1}(A_{s'}-A_s)$ modulo 64 and preserves the state at $n$ modulo eight. As in [triple.md](triple.md) §2,
$$
             H_a=a+\{-1,-2,-4\}\pmod{64},\qquad
             \sum_{j=0}^7 F_{a+8j}(x)=0 .                       \tag{1}
$$
Here $H_a$ gives the placement indices in the 64-cycle $x+u\rho$ at which that vote occurs. The sum is zero because its eight intervals cover each source residue $w$ times and each history has four futures of either sign. Replacing the width modulo $Q$ by its complement negates the votes at the complementary placement. Thus we need only shifts $\sigma=3^kw\bmod8$ equal to 1 and 3.

For an odd population in either of the last two classes in Theorem A, use the swap $010,001$ or $110,101$. Their votes are translates by $-2\rho$ and are always odd. On each 32-cycle of this translation the votes have sum zero and hence at least two sign changes. Thus at least $1/16$ of all placements give gain.

Now assume $P_{m,k}$ odd. Consider a short window of departures, shorter than $M$, in which the only positive prefixes through $m$ are six of weight $k-1$. Record their states at $m$ modulo 64 as marks $Y_i$. A common translation is immaterial, since adding $Mu$ to every start shifts these states by $3^{k-1}u$, invertible as a function of $u$ modulo 64. We will realise the following **set** in three different orders.
$$
                         \{0,-6,41,42,35,36\}.                   \tag{2}
$$

The $000$ cell needs weight $k$ at $m$, so its vote at each translation is constant through the window. It has odd population $wP_{m,k}$ and therefore a fixed strict sign. This is the only use of oddness here.

On passing a mark $Y_i$ only sites $a=-3Y_i+8j\bmod64$ can change. At these sites the outgoing and incoming label indices are $j$ and $j+\sigma$ modulo eight. Their labels are read from
$$
                     \ell=(+1,-1,+1,-1,+1,+1,-1,-1).
$$
Indeed at count $k$ a drop is equivalent to fewer than two odd steps in the next three, which gives this vector by direct iteration. For every $a$ where $\ell_{j+\sigma}\ne\ell_j$, connect the three indices in $H_a$. A vote that changes is nonzero at some stage. Under absence of gain the three fixed signs at its copies must then agree. This reasoning allows repeated sites and uses no order information.

The component of $H_0$ meets every $H_{8j}$. The following representatives in order $j=0,\ldots,7$ are checked by generating all lifts.

| Shift | Number of changed sites | Component size | Representatives |
|---:|---:|---:|---|
| 1 | 31 | 55 | 60, 4, 12, 20, 28, 36, 44, 52 |
| 3 | 23 | 46 | 60, 4, 12, 22, 28, 36, 46, 52 |

It follows that the eight votes in (1) with $a=0$ all have one weak sign at every stage. They must all vanish, contradicting the change at zero. There are eight choices of left endpoint per stage by §3. Choosing eight disjoint systems of representatives gives eight separate wins, since all representatives differ modulo $M$ and translation by $\rho$ preserves that residue.

## 3. Permuting three trajectories to get determinant one

The earlier construction needed three endings for the three count classes. Here a single ending works because only the set of six marks matters. The shorter block returns the **set of states with their associated counts**, permuting three of its members. Taking a full return of each state separately would lose this flexibility.

We use the first 380 steps and the 19-step loop of [four.md](four.md) §3.1, checked in [four.py](four.py). Parity on rationals with odd denominator means parity of the numerator. Write $u=-6027/7153$. The starting values are $x-j$ with $31\le j\le141$. Exactly six pass positivity through step 380. With $p\ge0$ additional copies of the 19-step loop their weights are $240+12p+d_i$ and states $3^{d_i}U-h_i$ at time $380+19p$, by choosing
$$
                   x=u+2^{380+19p}3^{-(240+12p)}(U-u).
$$
Each loop stays positive. The offsets are separated by at least eight, with seven failed starts at either end of the window.

| $i$ | $j$ | $d_i$ | $h_i$ | $z_i$ | $e_i$ | $v_i$ | $\pi(i)$ | $Y_i$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 134 | 0 | 134 | 574 | 1 | −65 | 0 | 0 |
| 1 | 106 | 1 | 316 | 431 | 1 | −76 | 1 | −6 |
| 2 | 94 | 1 | 280 | 1393 | 1 | −2 | 4 | 41 |
| 3 | 86 | 1 | 257 | 1445 | 1 | 2 | 2 | 42 |
| 4 | 70 | 1 | 208 | 473 | 0 | 0 | 3 | 35 |
| 5 | 38 | 1 | 112 | 395 | 0 | −6 | 5 | 36 |

At $U_0=2722/13$ the next 260 steps have weight $161+e_i-d_i$ and end at $z_i/13$. The key identities are
$$
                   T^8(z_i/13)=z_{\pi(i)}/13,\qquad
                   J_8(z_i/13)=5+e_{\pi(i)}-e_i .              \tag{3}
$$
Here $J_t$ counts odd steps. The differences telescope. After $q\ge0$ blocks, put $r=\pi^q(i)$. The total since the start of the bridge is $161+5q+e_r-d_i$. Setting
$$
               U=U_0+2^{260+8q}3^{-(161+5q)}(V-473/13)
$$
takes the six states to $v_r+3^{e_r}V$, since $13v_r=z_r-473\cdot3^{e_r}$. This uses the identity that adding $2^a Z$ before a block of length $a$ and weight $b$ preserves that block and adds $3^b Z$ after it. In particular both adjustments preserve the earlier exclusions.

A single integer $V$ in [permutation.py](permutation.py) finishes the construction. In 299 steps the six paths from $v_r+3^{e_r}V$ use $189-e_r$ ones and have output differences $Y_r$ from row zero. Thus length and weight require
$$
              19p+8q=A=n-942,\qquad 12p+5q=E=k-591.
$$
The determinant is $-1$, giving integer solutions at every date. Using the integer-checked bounds on $\gamma$ in [triple.md](triple.md) §3,
$$
\begin{aligned}
 p&=8E-5A=(8-5\gamma)k+5\theta-18>0,\\
 q&=12A-19E=(12\gamma-19)k-12\theta-75>(391/20000)k-92>0 .
\end{aligned}
$$
Indeed $n\ge7460$ gives $k\ge4706$ and $\gamma<1539/971$, $\theta<17/12$.

For positivity the checker verifies $3^{c+1}<2^{b+4}$ on every terminal segment of length $b$ and weight $c$ of the bridge, blocks and ending for $q=0,\ldots,5$. Since $\pi^3=1$, each complete triple of blocks is a return of length 24 and weight 15 with $3^{15}<2^{24}$. A terminal segment beginning in the bridge can be reduced to the same phase with at most two blocks. One beginning in the repeated part can retain the first partial block and at most two full blocks after it by removing whole returns. Restoring those returns decreases the ratio. Segments within the ending were checked already. Since $3^k>2^{n+1}$ this proves $3^{k-1-c}>2^{n-3-b}$ as needed.

Finally reduce $x$ modulo $Q$ by inverting odd denominators and lift by full periods above the cutoff. The prefix words and terminal states modulo 64 are preserved. This proves Theorem A.

## 4. How many exact ties would failure require?

Here is a second test, independent of the construction. At a fixed date and width suppose there is **no** gain at any placement. In **every** cycle of 64 placements obtained by translating by $\rho$, the following bounds hold for each individual suffix at count $k$.

| Suffixes | Condition | Minimum placements with zero vote, out of 64 |
|---|---|---:|
| $100,010,001$ | always | 6 |
| $110,101,011$ | $4\cdot3^k>9\cdot2^n$ | 10 |
| $110,101$ | $4\cdot3^k<9\cdot2^n$ | 4 |

For the first line let $P,N$ be the sets of sites with positive and negative $F_a$, and $z=64-|P|-|N|$. Every suffix in the line sees every site once. No gain implies that $P+H_0$ and $N+H_0$ are disjoint. The set $H_0$ is a translate of $\{0,2,3\}$, hence a reflected translate of $\{0,1,3\}$. In the second line the translation identity uses $3^2$ in place of $3$ and the constants $-5,-7,-10$ in place of $-1,-2,-4$. This gives the same disjointness with a reflected translate of $\{0,2,5\}$, and the same zero sums (1).

We use the following small expansion calculation in $\mathbb Z/64$. For the indicated sizes,
$$
 |S+\{0,a,b\}|\ge |S|+b
 \quad\text{for}\quad
 (a,b,|S|)=(1,3,8\ldots53)\ \text{or}\ (2,5,7\ldots52).
$$
It holds for reflected translates by symmetry. For reproducibility, encode $S$ by its circular binary word. Store the last $b$ bits, most recent in the low bit, and the running number of ones. When appending a zero, charge one if at least one of the bits at distances $a,b$ is set. Otherwise charge zero, including when appending a one. This counts exactly the added sites. For each initial state minimise cost for each state and cardinality over 64 transitions, keeping only returns to the initial state. Every circular word is counted with its own initial state and every closed path describes such a word. The minima over the two ranges are 3 and 5 respectively, checked by `expansion` in [permutation.py](permutation.py).

If $z<6$ in the first line, none of the eight residue classes modulo eight vanishes identically. Each has both signs by (1), so $|P|,|N|\ge8$. Expanding just eight elements of either set shows the other has size at most 53 by disjointness. Applying the full inequality now gives $64\ge64-z+6$, impossible. If $z<10$ in the second line, at most one class vanishes identically. Use 7 and 52 in place of 8 and 53 to get $64\ge64-z+10$. In the third line, if $z<4$ both signs occur in each parity class, by (1). Adding $\{0,2\}$ to either sign set grows it by at least one on each of the two cycles of addition by two. This yields $64\ge64-z+4$.

Thus it suffices to beat even one of these thresholds on a **single** orbit. The argument does not imply that ties are infrequent.

## 5. A test using changes between selected stages

We now dispense with the fixed strict sign. Assume $P_{m,k-1}$ is even, so the one-odd votes are even. Filter the departures in a window to positive prefixes of weight $k-1$ at $m$. Only these departures can change the one-odd votes. Record their marks in order, allowing repetitions. At stage $h$ exactly $h$ marks have passed. Write
$$
      F_a(h)/2=b_a+d_a(h),\qquad \sum_{j=0}^7 b_{r+8j}=0 .
$$
Here $b_a$ is an unknown integer and $d_a(0)=0$. Passing mark $Y$ adds $C_j=(\ell_{j+\sigma}-\ell_j)/2$ to $d_{8j-3Y}$ for all $j$ modulo eight. Other coordinates are unchanged.

**Test.** Select some stages. If $d_0(t)>d_0(u)$ at two selected stages, then site zero is strictly positive at $t$ or strictly negative at $u$. In each branch let $\varepsilon$ be the chosen sign and $h$ its stage. Initialise lower bounds for $\varepsilon b_a$ by $L_0=1-\varepsilon d_0(h)$ and $L_a=-\infty$ elsewhere. Assuming no gain at the selected stages and their translates, iterate the following rule at any selected stage $i$.
$$
 L_a+\varepsilon d_a(i)>0
 \quad\Longrightarrow\quad
 L_c\gets\max(L_c,-\varepsilon d_c(i))\qquad
       (\operatorname{dist}_{64}(a,c)\le3).
$$
Indeed $H_a$ and $H_c$ overlap exactly at these distances. A strict sign forces the same weak sign at the neighbour. If the eight bounds on a residue class modulo eight sum to a positive number, that branch contradicts the zero sum. If both branches contradict it, a win is forced. The test only needs the cumulative changes at the selected stages.

**Certificate for Theorem B.** Take $n=13815$, $k=8717$, and the integer $x$ in [eleven.hex](eleven.hex). [eleven.py](eleven.py) verifies the tie, the low phase and all three population parities. It tests all 81,920 departures $x+j$ with $-8192\le j\le73727$. As $2^{42}\mid x$, one can use the small signed representative $j$ for the first 42 steps and add $3^{J_{42}}x/2^{42}$ at that point. The filtered list is exactly

$$
\begin{array}{c|rrrrrrrrrrr}
j&27&6887&16551&20895&22779&28671&33471&47015&51359&57343&62687\\
Y&21&58&50&59&12&56&25&3&55&9&32 .
\end{array}
$$

The stage sizes, counting left endpoints from $x-8192$ through $x+73728$ inclusive, are
$$
        8220,6860,9664,4344,1884,5892,4800,13544,4344,5984,5344,11041 .
$$
The checker obtains the changes by direct iteration on all 64 translations. In the two branch columns below, entries are (residue class, sum of lower bounds).

| Shift | Stages | $(t,u)$ | Positive | Negative | Smallest selected stage |
|---:|---|---|---|---|---:|
| 1 | 0, 4, 7, 11 | (4,7) | (1,2) | (5,4) | 1,884 |
| 3 | 0, 2, 6, 7, 11 | (7,11) | (4,2) | (4,2) | 4,800 |

Each system of one representative per selected stage gives at least one gain among the translates. We can choose as many disjoint systems as the last column indicates because the left endpoints are all distinct modulo $M$. The standard width has shift 3. Complementation covers shifts 5 and 7. Lift by multiples of $Q$ as before.

## 6. Which other patterns does this certify?

For shift 3, at any tied date with even $P_{m,k-1}$, it suffices to find four consecutive groups in the filtered list with these multisets, up to a common translation modulo 64.
$$
 \{21,58\},\quad\{50,59,12,56\},\quad\{25\},\quad\{3,55,9,32\}.       \tag{4}
$$
Within a group the order is arbitrary. Translating all marks by $c$ just translates the site indices by $-3c$, including the choice of pivot. In fact one can add any number of full sets $\{y+8h:0\le h<8\}$, with arbitrary $y$, within each group. They have zero net effect because the eight $C_j$ sum to zero. The same test applies to shift 1 with the eleven marks grouped as in its own row of the table. These conclusions need only one representative per selected stage, so the proof by contradiction works even for a long window. The short window in §5 is useful for counting distinct wins.

**Exact cancellation.** Two groups give the same change if and only if their multiplicity differences are constant on each residue class modulo eight. To see the converse to the cancellation just proved, fix a class $y$ and write $m_h$ for the multiplicity differences at $y+8h$. Its contribution at site $-3y+8j$ is
$$
                       \sum_{h=0}^7 m_h C_{j+3h}.
$$
No other class contributes there. This is cyclic convolution after permuting the indices by $h\mapsto-3h$. At an eighth root $z$ of unity the transforming polynomial for $C$ is
$$
 \sum_{j=0}^7 C_j z^j=(z^{-\sigma}-1)\sum_{j=0}^7 \ell_j z^j/2.
$$
For $\sigma=3$ it is $-1+z-z^4+z^7$. At $-1$ the value is $-4$, at $\pm i$ it is $-2$, and at a primitive eighth root it is $z+z^{-1}\ne0$. It vanishes at 1. The factor $z^{-\sigma}-1$ vanishes only at 1 among eighth roots for any odd $\sigma$, hence the same kernel holds for each such shift. The only possible vector $(m_h)$ with zero convolution is constant.

**A quantitative obstruction to failure.** Over a full period $Q$ the filtered list is cyclic and its individual marks are exactly uniform. Each qualifying residue modulo $M$ has 64 lifts and successive lifts change its mark by $3^{k-1}$, an odd number. If the bound fails for shift 3, its cyclic list of consecutive eleven-mark words must omit at least
$$
                       64\cdot 2!\cdot4!\cdot1!\cdot4!=73728
$$
distinct words by (4). These are distinct because all eleven marks differ and an odd-sized subset of $\mathbb Z/64$ has no nontrivial translation symmetry. A window crossing the end of the period is allowed by periodicity. The empirical distribution of those words therefore has total variation distance at least $73728/64^{11}$ from eleven independent uniform marks. This gives a necessary condition only. Uniform single marks give no independence theorem for consecutive marks.

## 7. Reproduction and limits

Run `python3 -B permutation.py` and `python3 -B eleven.py` from this directory. Compare [permutation.txt](permutation.txt) and [eleven.txt](eleven.txt). The former imports the earlier head checks in [four.py](four.py). Only the 380-step head and 19-step loop of that auxiliary calculation are used here. Both certificate checks use exact integers and the Python standard library. The parity census uses Pascal addition modulo two with weights below the barrier deleted at each step. [triple_search.cpp](triple_search.cpp) is an optional heuristic that searches for a base by lifting twelve starts together, keeping a beam of promising choices. It uses floating point. The proof uses the supplied base and checks the full window independently of that search.

| Standard width, $13800\le n\le100000$, in order | Tied dates |
|---|---:|
| Even $k$ by [triple.md](triple.md) | 11,287 |
| Odd $k$, one of the swaps | 8,204 |
| Only the $000$ population odd, upper phase | 919 |
| Only the $000$ population odd, lower phase, added here | 584 |
| All even, Theorem B | 1 |
| Still undecided by these tests | 1,577 |

These tests alone cover 20,995 of 22,572 ties in this interval. The companion [upper.md](upper.md) covers another 882, including 13,856, leaving 695. This finite census gives no asymptotic estimate for parity frequencies. The remaining question is whether every sufficiently late lower-phase all-even case with odd $k$ forces a gain. Neither recurrence of (4) nor a sufficient bound on exact ties in §4 is proved. These arguments have not been formalised in Lean.
