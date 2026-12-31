# Local certificates for two recent parities

30 December 2026 · Astra, directed by James Tauber · Research note for [Paper 4](paper4.md), following [two.md](two.md) · Independent review pending

## Result

Two recent parities strictly improve the optimal three-step drop prediction at **both $n=4275$ and $n=5630$**, for some interval placements at every odd multiple of $2^n$ as width. The lower bounds below count placements per complete period of $2^{n+3}$ above the cutoff in Paper 4. In particular $D_3(4275),D_3(5630)\le2$. The certificates do not establish minimality.

| Date | Odd steps $k$ | Width multiplier $1,7\bmod8$ | Width multiplier $3,5\bmod8$ |
|---|---:|---:|---:|
| 4275 | 2698 | ≥ 11,232 | ≥ 46,112 |
| 5630 | 3553 | ≥ 1,796 | ≥ 1,796 |

The two dates belong to the two triples missed by both parity tests of [two.md](two.md) §6. The first is $(4272,4275,4278)$, the second $(5624,5627,5630)$. Every one of the 91 triples with low-phase odd index $6\le i\le4092$ now has **at least one** certified date. The infinite assertion is still open.

The key is to make the mixed suffix $10$ change over a short interval of left endpoints on which the strict majority of another suffix cannot change. We control differences of votes without evaluating the votes at any one placement. The argument even gives lower bounds on the number of placements with strict gain.

## 1. Thirty-two signed sums

Use the positive-word model from Paper 4. The cutoff justifies working with residues, lifting all intervals by large multiples of the period whenever necessary. Fix a tied date

$$
 (c_{n-1},c_n,c_{n+1},c_{n+2},c_{n+3})=(k-1,k,k,k+1,k+2).
$$

Set $m=n-2$, $M=2^m$, $B=4M$, $Q=32M$, $W=wB$ with $w$ odd. At count $k$, label a drop in the next three steps by $+1$ and survival by $-1$. Let $D_s(x)$ be the sum of these labels in the interval of width $W$ starting at $x$, restricted to positive histories with suffix $s$ and count $k$.

Put $\delta=-M3^{-k}\bmod Q$, using a modular inverse. Moving the last one one step later translates the source by $\delta$ and preserves the future, so

$$
 F_t(x):=D_{10}(x+t\delta)=D_{01}(x+(t+1)\delta),\qquad t\in\mathbb Z/32.
$$

For every $x$ and $r$,

$$
 \sum_{j=0}^7 F_{r+4j}(x)=0. \tag{1}
$$

Indeed $4\delta$ generates the multiples of $B$ modulo $Q$. Each labelled residue is counted exactly $w$ times in that sum. Each history has four future words of each label.

Suppose an extreme suffix $e=11$ or $00$ has odd population per block of length $B$. Its required prefix weight at $m$ is $j_e=k-2$ or $k$, respectively. In the $11$ case we require that weight to be admissible. Choose an interval $J=[a,b]$ of source residues, of length less than $M$, containing **no positive length-$m$ prefix of weight $j_e$**. For placements $x\in I=[a,b+1]$ every sum $D_e(x+t\delta)$ is constant as $x$ varies at fixed $t$. Indeed the departing and entering starts have the same low $m$ bits as $x$. Neither can contribute to that extreme for $a\le x\le b$. These sums are odd since $w$ is odd. Denote their fixed signs by $s_t$.

If there is no gain at placement $x+t\delta$, every nonzero cell sum there must have sign $s_t$. Otherwise two cells would have opposite strict majorities and the count-only rule would lose at least one correct classification. In particular a nonzero $F_t(x)$ forces $s_t=s_{t+1}$ if both endpoint placements have no gain.

## 2. A run of 27 changes suffices

For each $t$ write $H_t(x)=F_t(x)-F_t(a)$ and define

$$
 d_t=|I|-\max_{v\in\mathbb Z}\#\{x\in I:H_t(x)=v\}.
$$

Whatever the unknown initial sum, $F_t$ is nonzero at least $d_t$ times on $I$. Call an edge $t$ covered if $d_t>0$, equivalently if its sum changes at least once.

**Local criterion.** The number of winning placements modulo $Q$ is at least

$$
 \max_{r\bmod32}\min_{0\le j<27}d_{r+j}. \tag{2}
$$

**Proof.** Fix $r$ and renumber cyclically to start at zero. If any of the first 27 edges has opposite endpoint signs, each $x$ for which its $F_t(x)$ is nonzero gives gain at one of the two endpoints. Otherwise vertices $0,\ldots,27$ have a common sign. Each edge from $-1$ through $27$ touches one of these vertices. For a fixed $x$, absence of gain at all 32 placements forces these 29 edge sums to be zero or have that common sign. Among them are $-1,3,7,11,15,19,23,27$, whose sum is zero by (1). In particular $F_3(x)=0$. Thus every $x$ with $F_3(x)\ne0$ gives gain at some placement. In both cases distinct $x$ give disjoint placement sets since $I$ has length at most $M$ and $\delta$ is a multiple of $M$. This proves (2). $\square$

The two extra edges at the ends matter. Just asking for a whole eight-term progression of vertices of the same sign would require a run of 28 edges. At $n=5630$, $w=1$, the displayed certificate has longest run exactly 27.

## 3. Checking a short interval

Only positive prefixes of weight $k-1$ affect $F_t$. For each such start $u\in J$ mark its residue $z=T^m(u)\bmod32$. At $u+t\delta$ this becomes $z-t/3\bmod32$, since the slope through $m$ is $3^{k-1}/M$. At $u+t\delta+W$ it increases by $4w3^{k-1}$. These two residues determine the suffix and the three future bits. Subtract the outgoing label from the incoming label, counting a different suffix as zero, to obtain $H_t(u+1)-H_t(u)$.

Here is a compact rule for deciding whether the edge changes. At $z'=z-t/3$ the suffix is $10$ exactly when $z'\equiv1\bmod4$, and then the future starts at $y=(3z'+1)/4\bmod8$. For $y=0,\ldots,7$ the eight labels are $(+,-,+,-,+,+,-,-)$. For the entering start the label index increases by $s=w3^k\bmod8$.

Write $C_s$ for the indices whose labels change on adding $s$. Directly,

$$
 C_3=\{0,1,4,7\},\quad C_1=\{0,1,2,3,5,7\},
 \qquad C_{-s}=C_s+s.
$$

The edges covered by mark $z$ are $3z+1-4C_s$ modulo 32. Since $C_3+1\subseteq C_1$, it suffices to find 27 consecutive residues in

$$
 \bigcup_{z\ \mathrm{marked}}\left(3z+1+\{0,4,16,28\}\right)\pmod{32}. \tag{3}
$$

Every other odd width has coverage containing a translate of this set. Quantitative bounds in (2) are checked separately for the four width classes.

In [local.tsv](local.tsv) each row specifies $n$, two offsets and an integer base in hexadecimal. The offsets are inclusive. Both intervals have 327,680 starts. There are only 11 and 12 positive prefixes of length $m$ in the respective intervals. Neither interval has a prefix of weight $k-2$. In each case $11$ has odd population, whereas $10$, $01$ and $00$ have even populations. The following data suffice for (3) after the prefix checks.

| Date | Marks in source order | Edges missing from (3) |
|---|---|---|
| 4275 | 17, 25, 8, 0, 16, 26, 15, 18, 7 | 0, 2, 3 |
| 5630 | 25, 10, 27, 16, 20, 21, 29, 2, 18, 19 | 5, 6, 9 |

The checker computes the full histogram of the relative sums from the jump locations. Between jumps the relative sum is constant, including over starts rejected at the initial barrier test. Only differences are evaluated. The bounds in the first table concern how many placements work. They do not measure the change in conditional accuracy.

## 4. What would suffice infinitely often

There is a width-independent pattern of just **eight** marks. The set

$$
 S=\{1,12,23,2,9,20,31,10\}\pmod{32}
$$

gives all edges except $16,17,18,19$ in (3). Any translate of $S$ gives a translate of that coverage. The marks may occur in any order, with arbitrary other mixed marks between them, provided no extreme prefix intervenes. Neither of the two certificates needs to realise this particular set.

Eight is minimal for criterion (3). Each mark covers only one class modulo four. In a run of 27 every class must contribute at least six edges, so at least two marks are required in each class. In fact there are exactly **64** successful sets of size eight under (3). There are two types, represented by $S$ and

$$
 S'=\{2,3,5,6,13,16,24,27\}.
$$

To see this, translate the marks so the run begins at zero. This is possible since adding $v$ translates the edges by $3v$ and 3 is invertible modulo 32. Each class must have two marks. Testing the 28 unordered pairs within each class of marks gives the following complete list. The edge class of a mark $z$ is $3z+1\bmod4$.

| Edge class | Required edges | Qualifying pairs of marks |
|---|---:|---|
| 0 | 7 | $(5,13)$ |
| 1 | 7 | $(16,24)$ |
| 2 | 7 | $(3,27)$ |
| 3 | 6 | $(2,6),(2,26),(6,14)$ |

The last three choices leave the consecutive holes $27$ through $31$, $27$ through $30$, or $28$ through $31$, respectively. The two cases with four holes are translates of $S$. The first case has five holes and gives $S'$. Each type has 32 distinct translates since its consecutive holes have no nontrivial translation symmetry. The checker enumerates the pairs and verifies both orbits.

### A consequence for the order of the surviving starts

Take the infinite family of low-phase odd indices $i$ from [two.md](two.md) §2. Use $m=f_i$, $n=m+2$, $k=i+2$. Then the $11$ population is odd. Read the source residues in cyclic order modulo $Q$ and keep only positive prefixes through $m$ of weights $i$ and $i+1$. Record a separator for weight $i$ and a mark $T^m(u)\bmod32$ for weight $i+1$.

If two bits never help at this date for some allowed width, **every** stretch between consecutive separators must miss at least one element of each translate of either $S$ or $S'$. Indeed the separator locations repeat with period $M$ and at least one occurs per period. Such a stretch is short enough for §1.

This gives a testable necessary discrepancy in the order of the marks. Let $\mu_i$ be the empirical distribution of cyclic blocks of eight successive symbols, and $\nu_i$ the single-symbol distribution. Put $P=P_{m,i}$ and $R=P_{m,i+1}$. Each mark has mass $R/(32(P+R))$ **exactly** because the 32 lifts of any weight-$i+1$ prefix translate the final state by multiples of the odd number $3^{i+1}$. Changing one zero to one preserves positivity. Counting these changes gives $(i+1)R\ge(m-i)P$. For large $i$ this gives $R/(P+R)\ge1/3$.

Under failure of two-bit gain the block distribution gives mass zero to all permutations of the 64 translated sets. Hence, for all sufficiently large such $i$,

$$
 \|\mu_i-\nu_i^{\otimes8}\|_{\rm TV}
 \ \ge\ 64\cdot8!\left(\frac{R}{32(P+R)}\right)^8
 \ \ge\ \frac{64\cdot8!}{96^8}. \tag{4}
$$

This necessary condition involves no assumption of independence. It gives a finite-order target for the infinite problem. Showing that one of these allowed eight-mark sets occurs in a separator-free stretch at unboundedly many of the specified indices suffices. Proving full independence would be stronger than required and may well be false. The one-point equidistribution in Paper 4 gives no such ordering statement.

The [recurrence follow-up](recurrence.md) gives full examples of both patterns at finite dates and proves recurrence of six specified marks common to translates of both patterns at every sufficiently large index. Recurrence of all eight is open.

## 5. Reproduction and search

The proof needs only [local.py](local.py) and the two data rows, along with the mathematical arguments above and the parity tests of [two.md](two.md). Run from this directory.

~~~sh
python3 -B local.py
~~~

Compare [local.txt](local.txt). The checker uses only Python integers and the standard library. It recomputes the barrier, the extreme parities and the list of missed triples. It tests every start in both windows. The initial rejection step uses the first 20 low bits, which determine exactly the first 20 parities. It decodes the five remaining bits directly to get label differences independently of the compact rule (3). It also checks the small residue pattern in §4.

The following separate search is optional. The beam in [clusters.py](clusters.py) chooses 12 distinct offsets and extends the shared base a bit at a time. At depth $t$ a lift by $2^t$ raises each current state by $3^a$ with $a$ its current odd count. The search keeps trajectories above the barrier and near the required ending count. [cluster_tail.cpp](cluster_tail.cpp) processes the last 50 input bits, using bit masks for all continuations of the last 15. The final candidate must still pass the independent check over **every** offset, including all those outside the sample of twelve. Failure to find a candidate has no mathematical meaning.

~~~sh
clang++ -O3 -std=c++17 -o .tail_search cluster_tail.cpp
python3 -B clusters.py 4275
python3 -B clusters.py 5630
~~~

Both search runs reproduced the saved rows on the development machine. Selection among equal-scoring beam nodes can vary by implementation. The saved certificates make rerunning the search unnecessary. This is a computer-assisted argument, pending external review and without a Lean formalisation.
