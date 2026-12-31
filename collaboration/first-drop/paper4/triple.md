# Three recent parities at half the tied dates

30 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review pending

## 1. What is proved

Use the shortcut Collatz map $T$, the survival model and the cutoff $H_{n+3}$ of Paper 4. We predict whether a surviving start will first drop within three further steps. The placement of its public interval and its odd-step count are known. The question is whether revealing the ordered suffix of length three improves optimal accuracy at some placement. Write $\gamma=\log_2 3$, $k=\lceil n/\gamma\rceil$, $B=2^n$. The tied dates are those with

$$
                    1<\theta=\gamma k-n<3-\gamma .
$$

**Theorem 1.** At every tied $n\ge13800$ with **even** $k$, we have $D_3(n)\le3$. More generally, for any odd width multiplier $w$, three recent parities give strict gain on at least eight placements per complete period of $8B$ left endpoints at width $wB$ whenever

$$
                         3^k w\equiv\pm1\pmod8 .                 \tag{1}
$$

The result holds above the cutoff and requires no parity hypothesis on any path population. For odd $k$ it gives the widths $3B,5B$ modulo $8B$. Together with [four.md](four.md), three bits suffice at one of the two width classes and four at both. At standard width the remaining class has $k$ odd. Theorem 3 in §5 covers another part of this class using a fixed strict sign. There is no claim that three parities ever fail or that they are minimal.

The same gains apply to predicting first drop within **four** steps above $H_{n+4}$. Indeed $\gamma(k+2)-n=\theta+2\gamma>4$ and the barrier at step $n+3$ is already $k+2$. No first drop at $n+4$ is possible in this model.

**Frequency.** The standard-width dates covered by Theorem 1 have natural density $\log_3 2-1/2=0.1309297535\ldots$ among all dates, exactly half the density of ties. Their successive gaps are 3, 13 and 16, each occurring infinitely often.

Indeed a tied date is $n=\lfloor\gamma k\rfloor-1$ with $0<\{\gamma k\}<2-\gamma$. This also ensures $k=\lceil n/\gamma\rceil$. For $k=2h$ the phases are the irrational rotation by $\delta=2\gamma-3$. Equidistribution and $h\sim n/(2\gamma)$ give the density $(2-\gamma)/(2\gamma)$. In the target interval of length $a=2-\gamma$ the return takes one step when $x<a-\delta$. Otherwise it takes the first wrap, four steps if $x>1-4\delta$ and five if $x<1-4\delta$, since
$1-5\delta<a-\delta<1-4\delta<a<1-3\delta$ and $\delta<a$. No endpoint equality occurs by irrationality. Each rotation step advances the date by three, with one extra at a wrap. This proves the gap assertion. The same calculation with shifted initial phase applies to odd $k$.

A limitation explains why we cannot just repeat this search for the other half.

**Theorem 2.** For $3^kw\equiv\pm3\bmod8$, at most six changes of the underlying prefix, and the weight-one suffix triple $100,010,001$, no single strict sign seeded on the favourable side of a jump can reach a zero-sum contradiction by the propagation rules of [four.md](four.md) §2.3. This holds for **all** ordered lists of six marks modulo 64, even allowing repeats and lists that no Collatz trajectory can produce. The exact scope of the propagation rules is given in §4.

Theorem 2 is a limitation of a proof method. It leaves open additional cells, simultaneous use of both signs, arithmetic constraints on the votes, and longer lists.

## 2. A single six-mark pattern

Put $m=n-3$, $M=2^m$, $Q=64M=8B$ and $\rho=M3^{-k}\bmod Q$. A positive prefix passes $3^{A_j}\ge2^j$ through each step $j$, with $A_j$ its running odd count. We can work with this test on residues by Paper 4 §1.1 and lift above the cutoff. At count $k$ the next three barriers are $(k,k+1,k+2)$ and a drop has label $+1$ precisely when the next three bits have fewer than two ones. The other label is $-1$.

All three suffixes with one odd step are admissible after every positive prefix of length $m$ and weight $k-1$. Indeed for every terminal segment with length $b$ and weight $c$ we have $3^c<2^{b+1}$. The tied lower bound $3^k>2^{n+1}$ now gives positivity at the intervening dates. For these suffixes $T^3(y)=(3y-A_s)/8$ with $A_{100}=-1$, $A_{010}=-2$, $A_{001}=-4$.

Let $D_s(x)$ be the sum of labels at count $k$ and suffix $s$ for the interval beginning at $x$. As in [four.md](four.md) §2, the votes

$$
           F_a(x)=D_s(x+(a+A_s)\rho),\qquad a\bmod64
$$

are independent of $s$. Translating between the three choices preserves the prefix and adds $3^{-1}(A_{s'}-A_s)$ to the state at $m$ modulo 64. The suffix changes to $s'$ and the state at $n$ stays fixed modulo eight. Moreover

$$
                        \sum_{j=0}^7 F_{a+8j}(x)=0.              \tag{2}
$$

The placements cover each source residue $w$ times and each history has four futures of either sign. Two votes can be compared at the same placement exactly when their sets of indices $a+\{-1,-2,-4\}$ meet, equivalently when their cyclic distance is at most three. Opposite strict signs force a gain since either count-only answer loses in one cell. Taking the complementary residual width negates all votes at the complementary placement, so it suffices to treat the shifts $\sigma=3^kw=1,3\bmod8$.

In a window of fewer than $M$ consecutive departures, mark each positive prefix of length $m$ with weight $k-1$. Its mark $Y_i$ is its state at that time modulo 64. A common shift of all marks is harmless. Passing mark $i$ changes only the coordinates

$$
       a=-3Y_i+8j\bmod64,\qquad
       \Delta F_a=2C_j=\ell_{j+\sigma}-\ell_j,\qquad
       \ell=(+1,-1,+1,-1,+1,+1,-1,-1).
$$

Indeed the outgoing state at $m$ is $Y_i+3^{-1}(a+A_s)$, giving state $j$ at $n$ for the specified coordinate. The incoming start has the same history and state $j+\sigma\bmod8$ at $n$. Three more steps give the displayed label vector. All other departures leave these cells unchanged.

For $\sigma=1$ the following list in increasing order of start works for **every** $k\bmod3$.

$$
                 Y=(0,2,11,6,15,17),\qquad
                 C=(-1,1,-1,1,0,-1,0,1).
$$

The marks are distinct modulo eight, so each coordinate changes at most once. There are seven stages according to how many marks have passed. At the first jump, $i=j=0$, the vote decreases by two. It must be strictly positive before or strictly negative after. For either chosen sign, call its strict and non-strict instances strong and weak.

Assume no gain. At every stage all neighbours of a strong vote are weak, including the vote itself. Weakness is shared between stages with unchanged value. A weak vote followed by a jump towards the chosen sign is strong after that jump. The same rule works backwards. Iterating these rules forces all eight votes at mark 5 before its jump to be weak, at least one strongly, contradicting (2). Both initial choices reach this contradiction with 29 strong before/after entries in the checker. The checker derives the overlaps by literal forward iteration on the 64 lifts and verifies the translation formula separately.

For each stage choose a single left endpoint. The argument forces a win among their 64 translates by multiples of $\rho$. The construction below supplies eight choices per stage, all distinct modulo $M$ across stages and choices. Thus eight disjoint systems give eight wins.

## 3. Realising the pattern

We use the exact six paths in [four.md](four.md) §3.1. Here are the data needed to check the construction. In source order, start at $x-j$ for
$j=(134,106,94,86,70,38)$. The shared head check in [four.py](four.py) excludes every other $j$ in $[31,141]$ in the first 380 steps. The first 380 steps and $p$ copies of the 19-step loop are positive for any $p\ge0$. Next take the 120-step bridge and $q-24$ copies of the five-step loop, $q\ge24$. These blocks together give length $380+19p+5q$, weights $237+12p+3q+e_i$ and states $v_i+3^{e_i}V$, where

$$
                v=(-52,-7,3,9,-11,0),\qquad e=(2,1,0,0,1,0).
$$

For completeness the common parameter is given by the following identities, evaluated with odd denominators modulo $2^{n+3}$.

$$
\begin{aligned}
 u&=-6027/7153,\\
 U&=3737/5+2^{5q}3^{-(3q-3)}(V-31/5),\\
 x&=u+2^{380+19p}3^{-(240+12p)}(U-u).
\end{aligned}
$$

The two adjustments preserve all lower input bits already specified. Indeed adding $2^b Z$ before a block of length $b$ with $c$ odd steps preserves that block and adds $3^c Z$ afterwards.

For each row below, the integer $V$ in **ENDINGS** of [triple.py](triple.py) gives an ending of length $t$ with $f-e_i$ ones. The six output differences from the first output are **exactly** $Y$, before modular reduction.

| $k\bmod3$ | $t$ | $f$ | $P=38+5f-3t$ | $Q_0=91+12t-19f$ | Full test $n$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 137 | 86 | 57 | 101 | 13807 |
| 1 | 266 | 168 | 80 | 91 | 13804 |
| 2 | 125 | 79 | 58 | 90 | 13810 |

For each terminal segment of length $b$ and weight $c$ of the bridge, zero or one copies of the five-step loop, and the ending combined, the checker verifies $3^{c+1}<2^{b+4}$. Inserting a complete five-step loop in such a segment multiplies the ratio by $27/32<1$. A segment beginning within the loop section is the end of one loop, further whole loops and the ending. Hence the bound holds with any number of copies. Since $3^k>2^{n+1}$ it implies $3^{k-1-c}>2^{n-3-b}$, proving positivity through every step of these blocks.

The target length $n-3$ and weight $k-1$ require

$$
           19p+5q=A=n-383-t,\qquad 12p+3q=E=k-238-f.
$$

Put $p=(5E-3A)/3$ and $q=(12A-19E)/3$. Both are integers by the row choice. Using the integer-checked bounds $126797/80000<\gamma<1539/971<8/5$ and $1<\theta<17/12$ gives

$$
\begin{aligned}
 3p&=(5-3\gamma)k+3\theta-41-5f+3t>k/5-P,\\
 3q&=(12\gamma-19)k-12\theta-74-12t+19f>
                      (391/20000)k-Q_0 .
\end{aligned}
$$

For $n\ge13800$ we have $k\ge8700$, hence $3p>0$ and $3q>69$. In particular $q\ge24$. This includes the case of zero extra copies, realised at $n=13807$. The spacing of the six starts is at least eight, with seven failed starts beyond each outer mark. Taking all stages from just before departure $x-141$ to just after departure $x-31$ provides the required eight choices per stage. This proves Theorem 1.

## 4. Why the same proof cannot cover the opposite shift

Here $\sigma=3$ and $C=(-1,1,0,0,-1,0,0,1)$. Write $x_i=-3Y_i\bmod64$. A mark changes only the four sites $x_i+\{0,8,32,56\}$. In units of two votes the jumps there are $-1,+1,-1,+1$.

We test the following rules. Choose one jump. Seed either strict positivity on its higher side or strict negativity on its lower side. For the chosen sign, a strong vote forces all votes within distance three at that stage to be weak. Weakness transfers to equal values of the same coordinate, and becomes strict at any more favourable value of that coordinate. A contradiction requires all eight entries of some coset modulo eight to be weak simultaneously with at least one strong. We even allow the weak sites in this last test to come from **different stages**, a relaxation that can only increase the chance of covering a coset. Inferring further strict signs from a partially covered zero-sum row or combining multiple independent seeds is outside this test.

### A spatial restriction

Any reached strong site is a jumping site. All reached strong sites belong to one connected component of the jumping sites with edges at cyclic distance at most three. Every weak site lies within distance three of this component. To contain all eight sites of a coset, even a circular arc needs span at least 56. Thus the component must span at least 50 before adding the radius-three neighbourhood. Equivalently a necessary test is that replacing each jumping site $a$ by the three bits $a,a+1,a+2$ produces a cyclic run of at least 53 ones. The test also accepts a component wrapping the whole circle.

It suffices to consider six distinct $x_i$ first. Translate the left end of a shortest gap to zero, calling the gap $g$. Then $1\le g\le10$, and the sorted positions are

$$
               0,\ g,\ 2g+a,\ 3g+b,\ 4g+c,\ 5g+d,\qquad
               0\le a\le b\le c\le d\le64-6g.
$$

This enumerates 1,421,827 representatives before removing possible duplicates from tied shortest gaps. Exactly **42 translation classes** pass the spatial test. Removing any one member of any of these 42 makes the test fail. Since adding sites can only lengthen a run, this also excludes every list with at most five distinct $x_i$, including repeated identical marks.

### Adding time order

For each remaining order use stages $h=0,\ldots,6$. Write the vote at site $a$ as $F_a(0)+2d_a(h)$ where the integer offsets are determined by the jumps. For every integer level $l$ from $\min d_a$ up to but excluding $\max d_a$, make one vertex with stage set

$$
                        S_{a,l}=\{h:d_a(h)>l\}.
$$

A positive vertex means all stages in its set are strictly positive. A negative vertex means all stages **outside** its set are strictly negative. At a jump between levels $l$ and $l+1$, one of these two claims must hold.

Draw an arrow from $(a,l)$ to $(b,r)$ when their cyclic distance in space is at most three and $S_{a,l}\setminus S_{b,r}$ is nonempty. At a stage in the difference, strict positivity at $a$ forces nonnegativity at $b$ at a level at most $r$. Hence all levels strictly above $r$ at $b$ are positive. Negative propagation uses the reverse arrow. This graph includes same-site implications. Conversely, every rule producing a new strict sign from a weak sign is represented by such an arrow, since the forcing stage lies on the weak side of the new threshold. Equal offsets have already been identified. No assumption of distinctness modulo eight is used here.

For each of the $42\cdot6!=30{,}240$ orders, take the transitive closure. At every vertex, expand the spatial coordinates of all reachable vertices, including itself, by radius three. Repeat with the reversed graph. None of the resulting sets contains a full coset modulo eight. This proves Theorem 2.

## 5. A different argument for part of the remaining class

Write $P_{m,j}$ for the number of positive prefixes of length $m$ and weight $j$ and keep $m=n-3$. For odd $w$, an odd value of either $P_{m,k-1}$ or $P_{m,k-2}$ already suffices. Swap $010$ with $001$, or $110$ with $101$, respectively. Both pairs are admissible and each swap translates by $-2\rho$. The votes of the first suffix are odd and sum to zero around a translation cycle. Hence at some step they have opposite strict signs, which gives opposite signs for the two suffixes at a common placement.

**Theorem 3.** Suppose $n\ge13800$ is tied and $3^kw\equiv\pm3\bmod8$. If
$$
      4\cdot3^k>9\cdot2^n \qquad\text{and}\qquad P_{m,k}\text{ is odd},
$$
three bits give strict gain on at least eight placements per period.

**Proof.** The extra inequality says $3^{k-2}>2^{n-2}$. The suffix $011$ is therefore admissible too. The weight-two triple $110,101,011$ now has all three translations, with offsets $-5,-7,-10$. The cell $000$ will supply a fixed strict sign. This argument uses two prefix weights, outside Theorem 2.

Use the same head and bridge, this time ending at weight $k-2$ with differences
$$
                         Y=(0,3,6,8,2,5).
$$
The three values of $V$ are in [triple_range.py](triple_range.py). For $k\bmod3=0,1,2$ respectively the pairs $(t,f)$ are $(145,91),(142,89),(120,75)$. Keep $A=n-383-t$, change $E$ to $k-239-f$ and use the same formulas for $p,q$. The corresponding $P=43+5f-3t$ is at most 63 and $Q_0=72+12t-19f$ at most 87. The lower bounds of §3 still apply. The terminal check here is $3^c<2^{b+1}$. Together with $3^{k-2}>2^{n-2}$ this gives positivity through the bridge and ending.

Work with $\sigma=3$. For an index $u$ modulo 64 the sign of the $000$ vote at $x+u\rho$ is independent of the stage. Indeed the only positive prefixes departing have weight $k-2$, whereas $000$ needs weight $k$. The vote is odd because each such history occurs $w$ times. Denote the fixed sign by $s_u$.

As in §2 let $F_a$ now refer to the **weight-two** triple. Its copies occur at
$$
                 H_a=a+\{-5,-7,-10\}\pmod{64}.
$$
At mark $i$ the changed coordinates are $a=-9Y_i+8j$ for $j=0,1,4,7$. Even when coordinates repeat, a change implies that at least one of the stages has a nonzero vote there. If there is no gain anywhere, this forces all three $s_u$ for $u\in H_a$ to coincide. Connect the three indices of every changed coordinate.

The component containing $H_0$ has 38 indices. It meets every $H_{8j}$, $0\le j<8$. For example one can take the witnesses $59,3,9,19,27,35,43,51$ in that order. Consequently at every stage all eight $F_{8j}$ have a common weak sign. They sum to zero and so must vanish, contradicting the change at coordinate zero. The same choice of eight disjoint systems of stage representatives as in §2 finishes the proof.

## 6. Reproduction and limits

Run `python3 -B triple.py` in this directory and compare [triple.txt](triple.txt). It imports the shared block data, arithmetic utilities and seven-stage sign check from [four.py](four.py). All finite proof tests use exact integers. The three full-length examples test integer histories before lifting the intervals above the first-drop cutoff. They are separate from the proof for all dates. No part of this strengthening has been formalised in Lean.

Run `python3 -B triple_range.py` for Theorem 3 and a separate finite diagnostic. The [range checker](triple_range.py) reconstructs the six full prefixes at $13875,13986,14040$ and prints [triple_range.txt](triple_range.txt). With $w=1$ the following partition counts each tie once, testing rows in order. The prefix populations are computed modulo two by appending a bit via Pascal addition and deleting all weights below the barrier.

| Test for $13800\le n\le100000$ | Ties |
|---|---:|
| Theorem 1, even $k$ | 11,287 |
| Odd $k$, one of the two swaps | 8,204 |
| Odd $k$, Theorem 3 adds | 919 |
| Undecided, only $000$ odd and $4\cdot3^k<9\cdot2^n$ | 584 |
| Undecided, all three-bit cells at count $k$ even | 1,578 |

Together these tests certify 20,410 of 22,572 ties in this interval. The first undecided date is 13,815. These are counts of dates at which the proofs apply. They do not measure placement frequency or establish an asymptotic proportion for the parity tests. A counterexample at standard width beyond the onset would need to lie in one of the last two classes. Whether such a counterexample exists is open here.
