# Six consecutive residues at every sufficiently large index

30 December 2026 · Research note for [Paper 4](paper4.md) by Astra, directed by James Tauber · Independent review pending

## 1. Statement

Use the shortcut map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. A prefix of length $m$ is positive when the number $A_t$ of odd steps through each $t\le m$ satisfies $3^{A_t}\ge2^t$. Write $\gamma=\log_2 3$ and $m=\lfloor\gamma i\rfloor$. Read starts in their usual increasing order, retaining the positive prefixes of weight $i$ (separators) and of weight $i+1$ (marks). A mark is $T^m(x)\bmod32$. All these data depend only on $x\bmod 2^{m+5}$.

**Theorem.** For every integer $i\ge10000$, there is an interval of 97 consecutive starts with precisely six positive prefixes of length $m$. All six have weight $i+1$. In increasing order of start, their marks are

$$
 (21,10,3,13,24,0).
$$

Any common translation of these six marks is also possible. In fact, adding $2^m u$ to all starts preserves every prefix and adds $3^{i+1}u$ to the marks. All starts can be taken above any prescribed cutoff by adding a multiple of $2^{m+5}$.

This applies in particular to the infinitely many indices from [two.md](two.md) §2 with $P_{m,i}$ odd and $0<\{\gamma i\}<3-5(\gamma-1)$. No restriction to these indices is needed for the construction.

The set $C=\{0,3,10,13,21,24\}$ lies in translates of **both** eight-mark patterns in [local.md](local.md) §4. Modulo 32 the exact completions are

| Target | Two further marks |
|---|---|
| $S+1$ | $2,11$ |
| $S'+8$ | $11,14$ |
| $S'+29$ | $2,31$ |

Here $S=\{1,2,9,10,12,20,23,31\}$ and $S'=\{2,3,5,6,13,16,24,27\}$. This leaves a real gap. To apply the eight-mark criterion, the two additional marks must occur **in the same separator-free stretch**. Occurrences elsewhere, including in another translate of this window, cannot be combined. I have not proved that a full target occurs infinitely often.

## 2. Why two repeating blocks work

For the construction only, use rationals with odd denominator. Parity means the parity of the numerator. The formula for $T$ extends literally. If a length-$l$ block at $y$ has $a$ odd steps, replacing $y$ by $y+2^l u$ preserves those steps and raises the output by $3^a u$ for any rational $u$ with odd denominator. Induction proves this statement. Thus after prescribing a block we can still change its output by adjusting higher input bits. We will make these adjustments **simultaneously** on all six paths.

The first repeating block has 12 ones in 19 steps, the second has 3 in 5. Their changes in height $\gamma A_t-t$ have opposite signs. The first builds up enough height to pay for the second. Counting both time and weight gives a linear system with determinant of absolute value three. Three fixed endings handle the resulting congruence classes.

The proof below uses finite identities detailed in [recurrence.py](recurrence.py). All numbers in the table are signed integers. Index the six rows by $j$ and read the output marks in reverse row order, since the starts will be $x-j$.

| $j$ | $d$ | $h$ | $z$ | $e$ | $v$ | Mark |
|---:|---:|---:|---:|---:|---:|---:|
| 38 | 1 | 112 | 31 | 0 | 0 | 0 |
| 70 | 1 | 208 | 38 | 1 | −11 | 24 |
| 86 | 1 | 257 | 76 | 0 | 9 | 13 |
| 94 | 1 | 280 | 46 | 0 | 3 | 3 |
| 106 | 1 | 316 | 58 | 1 | −7 | 10 |
| 134 | 0 | 134 | 19 | 2 | −52 | 21 |

### 2.1. The first 380 steps and the 19-step block

Take $u=-6027/7153$, where $7153=3^{12}-2^{19}$. Among $u-j$ for $38\le j\le134$, exactly the listed six pass positivity through 380 steps. Their weights are $240+d$ and their states are $3^d u-h$. Every such state returns to itself after 19 steps with 12 ones. The initial 380 steps followed by one copy are positive. As $3^{12}>2^{19}$, adding any number of further copies maintains positivity.

For $p\ge0$ write $L=380+19p$. After these $L$ steps we can reach $3^d W-h$ simultaneously in all six rows, for **any** $W$ with odd denominator. Simply choose the common base

$$
 x=u+2^L3^{-(240+12p)}(W-u).
$$

This changes no early parity, including on the other 91 starts which have already failed.

### 2.2. The next 150 steps and the five-step block

Start this part with $W_0=3737/5$. From $3^d W_0-h$ the next 150 steps have $87+e-d$ ones and reach $z/5$. From there five steps return to $z/5$ with three ones. Let $q\ge31$. Take $q-30$ copies after the 150 steps. This part takes $5q$ steps, contributes $3q-3+e-d$ ones and ends at $z/5$.

For a prescribed integer $V$, make the common adjustment

$$
 W=W_0+2^{5q}3^{-(3q-3)}(V-31/5).
$$

The block stays unchanged and the output becomes

$$
 z/5+3^e(V-31/5)=v+3^e V.
$$

This is the reason for the column $v=(z-31\cdot3^e)/5$. The different powers of three encode the different numbers of ones at this intermediate stage.

### 2.3. Three endings and positivity from the right

The three integer values of $V$ are given in the table `TAILS` in the checker. Their corresponding pairs of ending length $r$ and common adjusted weight $f$ are

$$
 (311,196),\quad (338,213),\quad (517,326).
$$

On input $v+3^eV$, the next $r$ steps have $f-e$ ones and give the output residue in the last column. The total length and total weight are therefore

$$
 m=380+19p+5q+r,\qquad i+1=237+12p+3q+f. \tag{1}
$$

The certificate checks every suffix of the concatenation of the 150-step block, **one** five-step block and the ending. For a suffix of length $s$ with $w$ ones it checks

$$
 3^w\le 3\cdot2^s. \tag{2}
$$

This implies the same inequality for any positive number of copies. Every nonempty suffix of the repeated part contains either a final partial block, or the end of one full block, followed by some number of whole blocks and the ending. Inserting a whole block multiplies $3^w/2^s$ by $27/32<1$. A suffix starting in the 150-step block extends in exactly the same way.

Now at a position with $s$ steps remaining the accrued weight is $i+1-w$. By (2),

$$
 3^{i+1-w}\ge 3^i/2^s\ge 2^{m-s}.
$$

Thus every position from the end of the first $L$ steps to the finish passes the barrier. Earlier positions were checked in §2.1.

### 2.4. Solving for the repetitions

Choose the unique ending with $f\equiv i-236\bmod3$. Set $A=m-380-r$, $B=i-236-f$. Then

$$
 p=(5B-3A)/3,\qquad q=(12A-19B)/3
$$

are integers satisfying (1). The three constants $5(236+f)-3(380+r)$ are $87,91,119$. Since $\gamma<8/5$, $3p>(5-3\gamma)i-119>0$ for $i\ge10000$. The three constants $12(380+r)-19(236+f)$ are $84,85,86$. Since $3^{20000}>2^{31699}$,

$$
 3q>(12\gamma-19)i-12-86>194-98=96
$$

for $i\ge10000$. This more than suffices for $q\ge31$.

Finally take the residue of $x$ modulo $2^{m+5}$, interpreting every odd denominator by its modular inverse. Lifting by whole periods makes all starts positive integers. The first $m$ parities and the terminal residue modulo 32 are unchanged by this replacement. This proves the theorem.

## 3. A sharp ceiling for this choice of repeating block

**Proposition.** Fix any common fractional part in $\frac1{7153}\mathbb Z/\mathbb Z$. Among rationals with that fractional part, at most six distinct starts can simultaneously have positive parity prefixes at all lengths and enter, within 10,000 steps, a repeating orbit of 19 steps with 12 odd steps. Six is attainable by §2.1, with no change of input after the head.

This concerns the rational templates used to specify the first part of the construction. It imposes no upper bound on the number of marks possible in the original problem.

**Proof.** Such an orbit must be negative. Its block multiplier is $3^{12}/2^{19}>1$ and the affine constant is strictly positive, so the fixed point of the block is negative. The same holds at every rotation. A preimage of a negative point is negative.

Some point of the orbit has magnitude below 300. Otherwise, over the period the ratio of final to initial magnitude would be at least

$$
 \frac{(3-1/300)^{12}}{2^{19}}>1,
$$

since each odd step at magnitude $v$ multiplies it by $(3-1/v)/2$. The strict inequality follows by integer comparison.

Choose a time $t\le10000+19$ at which that small magnitude is reached. For any positive prefix in the parity sense, the affine formula is

$$
 T^t(y)=\frac{3^{A_t}}{2^t}
 \left(y+\sum_{\substack{0\le j<t\\ T^j(y)\ {\rm odd}}}
        \frac{2^j}{3^{A_{j+1}}}\right).
$$

Each summand is at most $1/3$ by positivity through $j$. Since $2^t/3^{A_t}\le1$, we have $|y|<300+t/3$. Thus $y=-N/7153$ with $0<N<26\,036\,920$.

It is enough to sieve this interval of numerators for positivity through **380** steps. The checker lifts the numerator one bit at a time. If the partial numerator $N$ has weight $a$ through $l$ steps and current state $Y/7153$, then $N+2^l$ has the same first $l$ bits of parity and current numerator $Y-3^a$. Both choices are tested for the next barrier. After 25 bits the sieve has 449,276 candidates. Continuing each directly through step 380 gives maximum multiplicity six on grouping by $N\bmod7153$. The five numerator classes attaining that count are $712,3000,3949,6027,6477$. This is an upper bound even without checking eventual periodicity for those candidates. $\square$

The restriction on the denominator is substantive. An inverse odd step can introduce a further factor of three into the denominator. The proposition leaves open, for example, a longer search over templates with denominator $7153\cdot3^a$ or a different repeating block. It also leaves open completing the pattern by marks farther from the six. The checker shows that for the **specific** head in §2.1 the same six offsets are the only survivors even in $-32768\le j<32768$. Thus the other two cannot just be found a few places to either side.

## 4. Full eight-mark examples at finite dates

These are separate from the proof of the theorem. [patterns.tsv](patterns.tsv) contains a common integer base and an inclusive interval of offsets for each example. In each interval the checker tests every possible positive start, verifies the low phase and odd boundary count of [two.md](two.md) §2, excludes all separators, and reads the marks in source order. The first two parities of a positive prefix must be $11$, so only starts congruent to 3 modulo 4 need iteration.

| $i$ | Date $n=m+2$ | Target | Complete mark list in the interval |
|---:|---:|---|---|
| 848 | 1346 | $S+16$ | 18, 19, 25, 7, 17, 28, 26, 4, 15 |
| 1060 | 1682 | $S'+27$ | 1, 11, 0, 30, 3, 22, 29, 19, 8 |
| 1113 | 1766 | $S+28$ | 30, 27, 5, 29, 8, 19, 6, 16 |

The first two intervals have an extra mark, respectively 19 and 3. At date 1766 the eight marks are consecutive in the filtered sequence itself. The criterion in [local.md](local.md) allows both situations. The earlier local certificates at 4275 and 5630 used larger sets and are not needed here.

## 5. Reproduction

Run `python3 -B recurrence.py` in this directory and compare [recurrence.txt](recurrence.txt). The proof uses only integer checks. The general construction is implemented by `build(i)`, which returns a base modulo $2^{m+5}$ and the lengths. The three direct tests at indices 10000, 10001, 10002 exercise all endings. The identities, congruences and sign bounds in §2 supply the proof for all larger indices. No extrapolation from those examples is needed.

For the discovery of the endings, I tracked each of the six states as an integer constant plus a power of three times a common undecided variable. Choosing the low bit of that variable determines the next parity on all six paths. At each step I divided out the smallest common power in the coefficients and recentered at a path with that minimum. The search scored paths by height and by the relative distances between the six outputs after removing their current multiplicative factors. It searched for an equal final weight with prescribed differences $0,-8,13,3,10,-11$. The explicit $V$ values make this heuristic search unnecessary for verification.

The optional finite search uses the extra pattern argument of [clusters.py](clusters.py) and [cluster_tail.cpp](cluster_tail.cpp). These were the search commands on the development machine.

~~~sh
clang++ -O3 -std=c++17 -o .tail_search cluster_tail.cpp
python3 -B clusters.py 1346 12 24 1 160000 50 3
python3 -B clusters.py 1682 12 24 1 160000 50 2
python3 -B clusters.py 1766 12 24 1 160000 50 6
~~~

The search proposes bases using selected offsets. The certificate file narrows the interval to the first and last relevant marks. The independent checker tests the whole indicated interval. Search behaviour may depend on the implementation's handling of equal-scoring candidates. None of these proofs has been formalised in Lean.
