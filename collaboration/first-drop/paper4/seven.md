# Three recent parities suffice at every sufficiently late tied date

31 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber

**Status.** Computer-assisted proof. The two parts have had separate internal checks. Review by Claude and Gemini requested. The [standalone certificate](seven.py) uses only integer arithmetic. There is no Lean formalisation here.

## 1. Statement

Use the shortcut Collatz map
$$
 T(x)=\begin{cases}x/2&x\text{ even},\\(3x+1)/2&x\text{ odd}.\end{cases}
$$
Write $b_i=T^i(x)\bmod2$, $A_t=\sum_{i<t}b_i$, $\tau=\inf\{t\ge1:T^t(x)<x\}$ and
$$
 \gamma=\log_2 3,\qquad c_t=\lceil t/\gamma\rceil,\qquad
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$

Choose a start uniformly from a public interval of $w2^n$ consecutive integers and condition on $\tau>n$. Predict whether $\tau\le n+3$. The count-only observer sees $A_n$. The second observer also sees $(b_{n-3},b_{n-2},b_{n-1})$ in order. Both know the interval and use optimal majority decisions. Call its left endpoint **winning** if the second observer has strictly greater conditional accuracy.

Set
$$
 k=c_n,\qquad \theta=\gamma k-n,\qquad B=2^n,\qquad Q=8B .
$$
A date is **tied** if $1<\theta<3-\gamma$. This refers to the balanced split of the eight possible futures at count $k$. It imposes no tie on the votes at any particular placement.

**Theorem.** For every tied $n\ge72\,300$ and every positive odd integer $w$, every $Q$ consecutive left endpoints above $\max(1,H_{n+3})$ contain at least $2^{20}$ winning placements. In particular
$$
                         D_3(n)\le3
$$
at every such date, in the standard-width notation of [Paper 4](paper4.md). The same assertion holds with forecast horizon four and cutoff $H_{n+4}$.

The theorem includes the lower phase $4\cdot3^k<9\cdot2^n$ with odd $k$ and all cell populations even, which remained open in [upper.md](upper.md). No population calculation is needed. The bound concerns sufficiency. It leaves open whether two parities suffice infinitely often. The placement count is a lower bound per period, with no positive limiting fraction asserted.

The proof has two parts. First, the net change across seven particular departures forces a gain at one of two endpoints or a translate. The **order of the seven changes can be discarded**. Second, we construct them for every late tie. A block with 171 odd steps in 271 returns seven starting differences exactly. A shorter block with the opposite drift only has to return the collection, so it can permute three trajectories. Thirteen fixed endings handle the resulting integer equations.

## 2. Votes and translation

Call a parity word positive through time $s$ if $3^{A_t}\ge2^t$ for $1\le t\le s$. For $x>H_s$ this is equivalent to survival through $s$. Indeed,
$$
 2^tT^t(x)=3^{A_t}x+
      \sum_{0\le i<t,\ b_i=1}2^i 3^{A_t-A_{i+1}}.
$$
Before a first barrier failure the slope alone ensures survival. At the first failure $A_t=c_t-1$, and $2^i\le3^{A_i}$ makes the sum at most $t3^{A_t-1}$. The cutoff then gives $T^t(x)<x$. Thus we can work with residue classes and later lift above the cutoff. Adding $2^t z$ preserves the first $t$ bits and adds $3^{A_t}z$ to the state after them, by induction. This also holds for rationals with odd denominator, with parity given by the numerator. In particular adding a full period $Q$ preserves all relevant comparisons.

At a tie the next three barriers are $k,k+1,k+2$. At count $k$ the start drops within those three steps precisely when their word contains fewer than two ones. The future label, $+1$ for drop and $-1$ otherwise, in order of state modulo eight is
$$
                       \ell=(1,-1,1,-1,1,1,-1,-1).
$$
Since $\theta+2\gamma>4$ and $c_{n+3}=k+2$, we have $c_{n+4}=c_{n+3}$. Thus no new first drop occurs at $n+4$ above its cutoff, proving the horizon-four transfer.

Write $m=n-3$, $M=2^m$, so $B=8M$ and $Q=64M$. Use only the three suffixes with one odd step. Every positive prefix of length $m$ and weight $k-1$ admits all of them, since already $3^{k-1}>2^{n-1}$. In chronological order,
$$
 T^3(y)=(3y-\eta_s)/8,\qquad
 (\eta_{100},\eta_{010},\eta_{001})=(-1,-2,-4),
$$
where $\eta_s$ denotes the affine constant of a suffix $s$.

Let $D_s(x)$ be the sum of future labels over survivors at count $k$ and suffix $s$ for the interval beginning at $x$. Two opposite strict signs at the same placement give a gain. The count-only rule must use one answer for both cells, while the finer rule can retain that answer everywhere except a cell in which it loses.

Work modulo $Q$, writing $\rho=M3^{-k}$ using the inverse of $3^k$. For $a\bmod64$ put
$$
           F_a(x)=D_s(x+(a+\eta_s)\rho),\qquad
           L_a=a+\{-1,-2,-4\}\pmod{64}.
$$
The value $F_a(x)$ is independent of the choice of $s$. Translating from the placement for $s$ to that for $s'$ preserves the first $m$ bits and adds $3^{-1}(\eta_{s'}-\eta_s)$ modulo 64 to the state at $m$ for weight $k-1$. This changes the suffix to $s'$ and preserves the state at $n$ modulo eight. Translation gives a bijection of the two labelled cells. Thus $L_a$ lists the placement indices in $x+u\rho$ where $F_a$ is seen. We will use two facts.
$$
\begin{aligned}
 L_a\cap L_b\ne\varnothing &\iff \operatorname{dist}_{64}(a,b)\le3,\\
 \sum_{j=0}^7 F_{8j}(x)&=0. \tag{1}
\end{aligned}
$$
The first follows by taking differences of the three constants. For the second, fix $s$. The eight left endpoints differ by multiples of $B$ and their intervals cover each source residue modulo $Q$ exactly $w$ times. For each history through $n$, its eight lifts give all eight terminal residues since $3^k$ is odd. The labels balance.

Only $\sigma=3^kw\bmod8$ affects the changes below. We may restrict attention to $\sigma=1,3$. Complete periods contribute zero to these cell sums. Replacing the residual interval by its complement negates the votes at the complementary placement and reverses the shift. The placement correspondence is a translation modulo $Q$, preserving the number of wins certified by opposite signs.

## 3. Seven marks and two endpoints

Consider moving the left endpoint from $x_-$ to $x_+>x_-$. Examine departures $x_-\le y<x_+$, retaining only positive prefixes through $m$ of weight $k-1$. Call $T^m(y)\bmod64$ their marks. Assume that their multiset is, up to a common translation,
$$
                         \{0,9,23,27,41,50,57\}.                 \tag{2}
$$
Adding $Mu$ to both endpoints shifts every mark by $3^{k-1}u$, so we may centre the set exactly as displayed when studying all translates.

Write $F_a^-=F_a(x_-)$, $F_a^+=F_a(x_+)$ and $\Delta_a=F_a^+-F_a^-$. For each mark $Y$, add
$$
                 \ell_{j+\sigma}-\ell_j
   \quad\text{to}\quad \Delta_{8j-3Y\bmod64},\qquad 0\le j<8.    \tag{3}
$$
Indeed at the placement index $a+\eta_s$ the outgoing state at $m$ is $Y+3^{-1}(a+\eta_s)$ modulo 64. For $a=8j-3Y$ this gives suffix $s$ and terminal residue $j$. The incoming start is $wB$ larger and has the same history through $n$, with terminal residue $j+\sigma$. No other departures affect these votes. Equation (3) adds net changes, including repeated contributions to the same site.

**Alternating path lemma.** Suppose some path of sites at successive cyclic distances at most three has changes alternating strictly negative, positive, negative, and so on. Let $S$ consist of its negative-change sites. If $S$ contains a multiple of eight and is within distance three of every multiple of eight, at least one of the two endpoints has a winning placement among its 64 translates.

To prove this, assume none wins. At a decreasing site the earlier value is strictly positive or the later value is strictly negative. Choose one of these alternatives at the first site. In the first branch, a strict positive before the change gives a weak positive before at the neighbouring increasing site by overlap. That site is then strictly positive after. This gives a weak positive after at the next decreasing site, hence a strict positive before. In the other branch a strict negative after gives a weak negative after at the increasing site, hence a strict negative before. This gives a weak negative before at the next decreasing site, hence a strict negative after. Induction therefore gives the **same strict sign at the same endpoint** on all of $S$. At that endpoint all eight multiples of eight have this weak sign, and at least one has it strictly. This contradicts (1).

Here are both paths, each read left to right. The checker verifies the signs from the map on every translation as well as by (3).

| Shift | Path |
|---:|---|
| 1 | 21, 19, 16, 13, 11, 8, 5, 2, 63, 61, 58, 55, 53, 50, 47, 45, 42, 39, 37, 34, 35 |
| 3 | 15, 13, 10, 8, 5, 3, 0, 61, 59, 56, 53, 50, 47, 45, 42, 39, 37, 34, 32, 29, 27 |

For $0,8,\ldots,56$ the respective witnesses in $S$ can be taken to be $(63,5,16,21,35,37,47,53)$ and $(0,5,15,27,32,37,47,53)$. The proof uses only endpoint differences. This is what permits the permutation in the construction.

## 4. Constructing the seven departures

A block of length $l$ and weight $a$ prescribed at input $u$ with output $v$ can be made to end at any $v'$ of odd denominator by taking
$$
                   u'=u+2^l3^{-a}(v'-v).                         \tag{4}
$$
This preserves all $l$ bits. We use simultaneous versions of (4), first with equal weights and then with controlled weight differences. All computations in this section are finite identities except for the indicated inductions.

### 4.1. Seven offsets returning together

Set
$$
 J=(0,4,36,100,172,192,204),\qquad W=2^{20},
$$
and take
$$
 U=1961823769412332138133475582606949633956262991722968432071219598445657372945924763 .
$$
Let $O=T^{271}(U)$. At all seven offsets,
$$
       T^{271}(U+J_i)=O+J_i,\qquad A_{271}(U+J_i)=171.          \tag{5}
$$
These seven words are positive. Among $U+j$ with $-W\le j\le204+W$, **no other word is positive through 271**. To verify the exclusion, the checker grows the positive offset residues one bit at a time through 20 steps. There are 27,328 residues left. For each $0\le r<W$ that survives, test $r-W,r$ and also $r+W$ if $r\le204$ through step 271. These exhaust the range. This checks only the exclusion at the start of the construction.

For any $p\ge1$ we may concatenate $p$ copies, ending at any common base $C$ plus the same offsets $J_i$. Explicitly set $X_p=C$ and use
$$
               X_{h-1}=U+2^{271}3^{-171}(X_h-O)
                  \quad(h=p,p-1,\ldots,1).
$$
The desired starts are $X_0+J_i$. Equation (5) makes the same adjustment work for each $i$. Since $X_0\equiv U\pmod{2^{271}}$, the first 271 parity bits are preserved at **every** offset, so the exclusions persist. Every complete copy increases the height $\gamma A_l-l$ by $171\gamma-271>0$.

### 4.2. A bridge and a return up to permutation

Here are the rest of the trajectory data. Indices start at zero. Put $v_i=(z_i-179\cdot3^{e_i})/13$.

| $i$ | $J_i$ | $z_i$ | $e_i$ | $v_i$ | $\pi(i)$ | $Y_i$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 844 | 2 | −59 | 0 | 9 |
| 1 | 4 | 493 | 2 | −86 | 1 | 0 |
| 2 | 36 | 524 | 1 | −1 | 5 | 41 |
| 3 | 100 | 1637 | 2 | 2 | 2 | 57 |
| 4 | 172 | 485 | 1 | −4 | 4 | 27 |
| 5 | 192 | 179 | 0 | 0 | 3 | 50 |
| 6 | 204 | 1364 | 2 | −19 | 6 | 23 |

At $C_0=2649/13$ the next 104 steps give
$$
 T^{104}(C_0+J_i)=z_{\pi(i)}/13,\qquad
 A_{104}(C_0+J_i)=62+e_{\pi(i)}.
$$
The eight-step identity is
$$
 T^8(z_i/13)=z_{\pi(i)}/13,\qquad A_8(z_i/13)=5+e_{\pi(i)}-e_i .
$$
Since $\pi^3=1$, the 104-step bridge followed by $q-13$ of these blocks, for $q\ge13$, takes $8q$ steps and reaches $z_a/13$ with weight $5q-3+e_a$, where $a=\pi^q(i)$. This follows by telescoping the differences and using $13\equiv1\bmod3$. Each three-block return has length 24 and weight 15, with $3^{15}<2^{24}$.

Given an integer $V$, take the common base at the end of §4.1 to be
$$
                  C=C_0+2^{8q}3^{-(5q-3)}(V-179/13).
$$
This preserves all the previous words and takes row $i$ to $v_a+3^{e_a}V$. In particular the adjustment is common even though the seven weights differ.

### 4.3. Thirteen endings

For each row below, $V$ is the corresponding integer in the tuple **ENDINGS** of [seven.py](seven.py). Direct iteration from $v_i+3^{e_i}V$ for $t$ steps gives weight $f-e_i$ and output difference $Y_i$ relative to row 1 in the preceding table. These are exact integer differences. Applying the same ending after the permutation merely reorders the marks in (2). The needed length and weight therefore satisfy
$$
                271p+8q+t=n-3,\qquad
                171p+5q-3+f=k-1.                                \tag{6}
$$

| $r$ | $t$ | $f$ | $8f-5t$ | $171t-271f$ |
|---:|---:|---:|---:|---:|
| 0 | 406 | 257 | 26 | −221 |
| 1 | 458 | 290 | 30 | −272 |
| 2 | 319 | 202 | 21 | −193 |
| 3 | 395 | 250 | 25 | −205 |
| 4 | 471 | 298 | 29 | −217 |
| 5 | 300 | 190 | 20 | −190 |
| 6 | 344 | 218 | 24 | −254 |
| 7 | 404 | 256 | 28 | −292 |
| 8 | 273 | 173 | 19 | −200 |
| 9 | 285 | 181 | 23 | −316 |
| 10 | 361 | 229 | 27 | −328 |
| 11 | 461 | 292 | 31 | −301 |
| 12 | 346 | 219 | 22 | −183 |

The determinant has absolute value 13. Choose the row
$$
                 r=171(n-3)-271(k+2)\pmod{13}.
$$
Writing $A=n-3-t$ and $E=k+2-f$, we have
$$
                  13p=8E-5A,\qquad 13q=171A-271E .
$$
The last column is congruent to $r$, so $q$ is integral. Since $171$ is invertible modulo 13 and $8\cdot171-5\cdot271=13$, $p$ is integral too.

The inequalities $3^{80000}>2^{126797}$ and $3^{971}<2^{1539}$ give
$$
         \frac{126797}{80000}<\gamma<\frac{1539}{971},
         \qquad 1<\theta<\frac{17}{12},\qquad k\ge45600
$$
at the stated onset. Thus
$$
\begin{aligned}
13p&=(8-5\gamma)k+5\theta+31-(8f-5t)
      >\frac{73}{971}\,45600+5>13\cdot264,\\
13q&=(171\gamma-271)k-171\theta-1055-(171t-271f)\\
   &>\frac{2287}{80000}\,45600-171\frac{17}{12}-1055+183>13\cdot12 .
\end{aligned}
$$
Consequently $p\ge265$ and $q\ge13$.

### 4.4. Checking survival on both sides of the bridge

Positivity through the $p$ copies is immediate from §4.1. Check the 104-step bridge **forwards** after 265 copies. If a bridge prefix has length $h$ and weight $a$, the checker verifies
$$
                    3^{171\cdot265+a}>2^{271\cdot265+h}.
$$
Every extra copy improves this inequality.

From the end of the bridge onwards, check **backwards**. For every terminal segment of length $b$ with $c$ ones we require
$$
                             3^{c+1}<2^{b+4}.                    \tag{7}
$$
Indeed $3^k>2^{n+1}$ then implies $3^{k-1-c}>2^{n-3-b}$, the required prefix test by (6).

For each ending and each trajectory the checker tests (7) for $13\le q\le18$ on the part after the 104 bridge steps. To see why this suffices, consider a terminal segment starting inside the eight-step blocks. Retain the first partial block (possibly one full block) and at most two complete successors by deleting triples of subsequent full blocks. Each deleted triple is a return and restoring it multiplies the ratio in (7) by $3^{15}/2^{24}<1$. The retained block can begin at any of three phases, realised after zero, one or two blocks following the bridge. Thus at most $2+1+2=5$ blocks after the bridge are needed in the tests. Segments confined to the ending are already tested in all phases. This proves positivity for arbitrary $p,q$ allowed by (6).

### 4.5. Returning to integer intervals

Reduce $X_0$ modulo $Q=64M$ by inverting odd denominators. This preserves the first $m$ bits and the terminal states modulo 64. Use a further common multiple of $M$ to centre the marks, and lift by full periods above the cutoff. Denote the resulting base by $x$. All translates used in the proof may be treated as residue classes and lifted individually.

For $0\le j<W$ choose the two left endpoints
$$
                     x_-=x-j,\qquad x_+=x+205+j.
$$
Every departure window contains exactly the same seven qualifying starts by §4.1 and §4.4. By §3 each pair supplies a winning placement among its translates. The $2W$ endpoint residues are all distinct modulo $M$, since the entire range is shorter than $M$. Translation by $\rho$ preserves that residue. Hence distinct pairs give distinct wins modulo $Q$. This proves the claimed $2^{20}$ wins per period. $\square$

## 5. Consequence for the asymptotic classification

The theorem above is independent of the equidistribution argument in [Paper 4](paper4.md). Combining it with Theorem 2 of that draft gives the following stronger statement at standard width. For all sufficiently large $n$,
$$
             D_3(n)\le3
             \quad\Longleftrightarrow\quad
             c_{n+3}-c_{n+1}=2 .
$$
Indeed the condition on the right is exactly the tie condition by [density.md](density.md) §2. On the other dates all the fair decisions are strict and the last barrier jump is at least two steps out, so the draft's theorem gives $D_3(n)/n\to1-\log_3 2$ along them. The onset of this converse is ineffective. The explicit onset $72\,300$ applies to the sufficient direction.

Consequently, subject to that separate asymptotic result, the set of dates with $D_3(n)\le3$ has natural density $2\log_3 2-1$ and successive gaps eventually three or five, each infinitely often. In particular **no fixed value greater than three occurs infinitely often**. The previously proved placement fraction of $1/16$ along a subsequence in the draft remains stronger on that subsequence.

## 6. Reproduction and discovery

The proof needs only [seven.py](seven.py), with Python 3.9 or later and no dependencies. From this directory run

```sh
python3 -B seven.py
python3 -B seven.py --examples
```

The first command verifies the finite identities used in the proof. The second additionally constructs actual integer starts for one lower-phase, odd-$k$ date per residue class. See [seven.txt](seven.txt). For instance, $n=72316$ has $k=45627$, $r=12$, $p=265$ and $q=19$. The large examples serve as cross-checks. The proof for all dates is the affine construction and the two inductions, together with the finite identities.

The search had three useful features.

1. For the signs, search **sets** of marks and compare only the initial and final votes. A path alternating between increases and decreases can transmit a strict sign in either direction of time. This removes the need to prescribe the order of the trajectories.
2. For the first return, search directly for a word that restores the **integer differences** of seven starts. This avoids the six-start ceiling of the particular 19-step construction in [recurrence.md](recurrence.md). At depth $h$, if row $i$ has state $y_i$ and weight $a_i$, project it to a target length $t$ and weight $f$ using $3^{f-a_i}2^{h-t}y_i$. A free common change of higher input bits translates all projections equally. Searching for small variance of the projected errors favours the desired differences. Require positivity in the first block.
3. For the opposite drift, search for a bridge into rational trajectories of denominator 13, allowing a return of the collection after eight steps. For the endings, the remaining affine correction supplies a useful pruning test. With $b$ steps and $c$ ones left, its minimum and maximum are $(3^c-2^c)/2^b$ and $(3^c-2^c)/2^c$, attained by placing the ones first or last. After subtracting the target differences, the resulting intervals must have a common point.

The heuristic searches are unnecessary for replay. Only the displayed identities and the integers in the certificate enter the proof. The result is a statement about finite-horizon first-drop prediction. It does not settle the Collatz conjecture.

## 7. A separate example below the onset

The first gap in the previous census was $n=13964$, $k=8811$. It is a lower-phase tie with odd count and all three populations even. The alternating path test also resolves this individual date. Run `python3 -B nine.py` with [nine.py](nine.py), [nine.hex](nine.hex) and [seven.py](seven.py) in the same directory.

At the supplied base $x$, take the departure offsets from $-8192$ through $73727$. After filtering for positive prefixes of weight $k-1$ the nine marks are $(14,46,16,55,37,5,18,32,41)$. Adding one to every mark translates site indices by $-3$. The path in the checker then covers the multiples of eight for shift 3. There are 8,220 left endpoints through the first departure and 16,385 strictly after the last, counting the endpoint just after the window. Thus the same two-endpoint proof gives at least **8,220 wins per period at standard width**. The general theorem does not depend on this example.
