# Two recent parities suffice infinitely often

31 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber

**Status.** Computer-assisted proof with a [standalone integer checker](eight.py) and [full-length examples](eight.txt). Independent internal checks of the construction and vote calculation have passed. Review by Claude and Gemini requested. No Lean formalisation or literature priority claim.

## 1. Results

Use the shortcut Collatz map $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Write $b_j=T^j(x)\bmod 2$, $A_t=\sum_{j<t} b_j$, $\tau=\inf\{t\ge1:T^t(x)<x\}$ and
$$
 \gamma=\log_2 3,\qquad \beta=\gamma-1,\qquad c_t=\lceil t/\gamma\rceil,\qquad
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$

Choose a start uniformly from a public interval of $w2^n$ consecutive integers and condition on $\tau>n$. Predict whether $\tau\le n+3$. Both observers know the interval and $A_n$. The second also sees $(b_{n-2},b_{n-1})$ in order. A **winning** placement of the left endpoint gives this observer strictly higher optimal conditional accuracy. A date is **tied** if $1<\gamma c_n-n<3-\gamma$.

**Theorem 1.** There are infinitely many tied dates $n$ such that, for **every** positive odd integer $w$, every $2^{n+3}$ consecutive left endpoints above $\max(1,H_{n+3})$ contain at least **36** winning placements. The same dates work for horizon four above its own cutoff. In the notation of Paper 4,
$$
                       D_3(n)\le2,\qquad D_4(n)\le2
$$
along this sequence.

This proves sufficiency. It leaves open whether the last bit alone suffices infinitely often. The placement count gives no uniform positive fraction. Section 5 gives an effective bound on the next qualifying index. Section 7 covers additional dates where only the opposite extreme suffix, $00$, has odd population.

The construction answers a separate recurrence question from [local.md §4](local.md) and [recurrence.md](recurrence.md). Call a word **positive** through $m$ when $3^{A_t}\ge2^t$ for $1\le t\le m$. Write $f_i=\lfloor\gamma i\rfloor$ and $x_i=\gamma i-f_i$.

**Theorem 2.** For **every** $i\ge38000$, put $m=f_i$. There is an interval of 805 consecutive starts, arbitrarily high, with precisely eight positive prefixes through $m$. Every one has weight $i+1$. Their terminal residues modulo 32 are, up to translation,
$$
                S'=\{2,3,5,6,13,16,24,27\}.
$$
Every common translation occurs. In particular these eight marks occur together with no intervening positive prefix of weight $i$.

The two quantifiers serve different purposes. Theorem 2 supplies a window at every large index. For Theorem 1 a parity argument selects infinitely many indices where another observable cell has a strict majority throughout that window. The actual signs of those majorities need never be evaluated.

## 2. Infinitely many usable indices

Let $P_{m,i}$ count positive words of length $m$ with $i$ ones. We need infinitely many indices with
$$
        P_{f_i,i}\ \text{odd},\qquad 0<x_i<\delta=2-3\beta .          \tag{1}
$$
The narrower interval in [two.md §2](two.md) already suffices. Here is a short proof of (1) without a finite covering computation.

In $\mathbb F_2[[X,Y]]$ put
$$
 G=\sum_{a,b\ge0}P_{a+b,a}X^aY^b,\quad
 E=1+\sum_{a\ge0}P_{f_a,a}X^aY^{\lfloor\beta a\rfloor+1},\quad D=1+X+Y .
$$
Each positive word other than the empty word has one positive predecessor. Appending a bit to such a predecessor, allowing also the empty predecessor, fails only by appending zero after the last admissible length $f_a$ for weight $a$. Hence $DG=E$. Give a monomial $X^aY^b$ height $\beta a-b$. Apart from constants, $G$ is supported at positive heights and $E$ at negative heights, since $\beta$ is irrational. With $\partial=X\partial/\partial X$,
$$
             \frac{X}{1+X+Y}=\frac{\partial G}{G}+\frac{\partial E}{E}.
$$
Expanding the inverses geometrically shows that the first summand accounts for all positive heights. The coefficient on the left at $(a,b)$ with $a>0$ is one precisely when $a-1$ and $b$ have disjoint binary ones, by the product $\prod_{s\ge0}(1+X^{2^s}+Y^{2^s})$ for $1/D$.

Infinitely many binary tails of $\beta$ start with $011$ or $100$. Otherwise after some point any change of digit forces the next digit to change back. The sequence would be eventually constant or alternating, impossible since $2$ and $3$ are multiplicatively independent. Thus $z=\{2^s\beta\}\in(3/8,5/8)$ infinitely often. If $z>1-\beta$, then $z<3-4\beta$. If $z<1-\beta$, replace $s$ by $s+2$, giving $4z-1\in(1/2,3-4\beta)$. Equality at the split is impossible. These bounds use $1/2<\beta<19/32$, for instance from $2^3<3^2$ and $3^{32}<2^{51}$.

We now have unbounded $s$ with $1-\beta<\{2^s\beta\}<3-4\beta$. Take $a=2^s+1$ and $b=\lfloor\beta a\rfloor$. Then $b<2^s$ for large $s$, and $\beta a-b\in(0,\delta)$. Hence $\partial G/G$ has infinitely many terms in that strip. If $G$ had only finitely many there, each contributing product in the geometric expansion could use only those terms. Their positive minimum height would bound the number of factors, giving only finitely many products. Thus $G$ itself has infinitely many such terms. As $\delta<1$, their exponents give exactly (1). The resulting indices $i$ need not be the auxiliary $2^s+1$.

For such an index put
$$
                     m=f_i,\qquad n=m+2,\qquad k=i+2 .
$$
Then $\theta=\gamma k-n=2\beta+x_i\in(1,3-\gamma)$, so $k=c_n$ and the date is tied. Among positive histories of weight $k$ at date $n$, suffix $11$ has odd population per block of length $2^n$. Indeed every positive prefix of length $m$ and weight $i$ can append $11$, and each length-$n$ word occurs once in such a block.

## 3. From isolated marks to 36 winning placements

This is the argument of [local.md](local.md) with the actual spacings retained. It applies at a tied date $n$ whenever we have the specified eight marks of prefix weight $k-1$ and either extreme suffix has odd population, where $k=c_n$.

### Votes at a tie

For starts above $H_s$, survival through $s$ is equivalent to positivity. Indeed
$$
 2^tT^t(x)=3^{A_t}x+\sum_{0\le j<t,\ b_j=1}2^j3^{A_t-A_{j+1}} .
$$
Before a first failure the slope ensures survival. At the failure $A_t=c_t-1$ and each summand is at most $3^{A_t-1}$ since $2^j\le3^{A_j}$. The cutoff gives strict drop. Also, adding $2^t z$ preserves the first $t$ bits and adds $3^{A_t}z$ to the state after them, by induction. This works over rationals with odd denominator, taking parity from the numerator. In particular every parity word of length $t$ identifies one residue modulo $2^t$, since each further lift toggles the next bit.

At a tie the next barriers are $k,k+1,k+2,k+2$. A positive history at count $k$ therefore drops within three more steps exactly when the next three bits have fewer than two ones. The fourth step gives no further first drop at **any** count. Thus the same proof applies to horizon four. The labels for states modulo eight, $+1$ for drop and $-1$ for survival, are
$$
                            (+,-,+,-,+,+,-,-).
$$

Set $m=n-2,\ M=2^m,\ B=4M,\ Q=32M,\ W=wB$. Work with residues modulo $Q$, lifting above the cutoff. For a suffix $s$ let $D_s(x)$ be the sum of labels among survivors at count $k$ with that suffix in $[x,x+W)$. Opposite strict signs at the same placement give a gain. The finer rule can retain the count-only decision on all cells except one on which it strictly loses.

Both mixed suffixes are admissible from every positive weight-$(k-1)$ prefix through $m$, since $3^{k-1}>2^{n-1}$. With $\rho=-M3^{-k}\bmod Q$ define
$$
 F_t(x)=D_{10}(x+t\rho)=D_{01}(x+(t+1)\rho),\qquad
                   \sum_{j=0}^7 F_{r+4j}(x)=0 .                  \tag{2}
$$
In the first equality, moving a start by $\rho$ subtracts $1/3$ modulo 32 from its state $y$ at $m$. This converts $10$ into $01$ and preserves the future since $3(y-1/3)+2=3y+1$. The sum vanishes since $4\rho$ generates the multiples of $B$ modulo $Q$. The eight intervals cover each source residue $w$ times and the eight lifts of a history have balanced labels.

### A chain of changes

The window of departures is $[a,a+804]$. Its only positive prefixes through $m$ have weight $k-1$. Vary $x$ over $I=[a,a+805]$, including both endpoints. For each fixed $t$, an odd extreme-cell sum at $x+t\rho$ has a constant strict sign $s_t$ throughout $I$. Indeed the departing and entering starts have the same low $m$ bits as the unshifted departure. Neither has the required prefix weight $k-2$ or $k$. The sum stays odd because $w$ is odd.

View $F_t$ as an edge between the placements $t$ and $t+1$ in (2). Let $d_t$ be the size of $I$ minus the largest multiplicity of any value of $F_t(x)-F_t(a)$ on $I$. Then $F_t$ is nonzero at least $d_t$ times regardless of its initial value.

Suppose 27 consecutive edges have $d_t\ge36$. Renumber to start at zero. If any of these edges joins opposite signs, every nonzero value gives a gain at some endpoint. Otherwise vertices $0,\ldots,27$ have one common sign. In the absence of a gain anywhere among the 32 translates at a given $x$, all edges from $-1$ through $27$ must be zero or have that sign. They include $-1,3,7,11,15,19,23,27$, a zero sum by (2). Thus every $x$ with $F_3(x)\ne0$ gives a gain somewhere. Distinct $x\in I$ give disjoint placement sets since $|I|\le M$ and $\rho$ is a multiple of $M$. This proves the claimed count.

### The twelve finite checks

In increasing order of departure offset the data will be
$$
\begin{aligned}
 J&=(0,4,52,84,100,192,228,292),\\
 Y&=(0,3,11,54,57,24,21,14),\\
 \pi&=(3\ 5\ 4)\quad\text{in cycle notation with rows numbered from zero}.
\end{aligned}
$$
The window runs from offset $-256$ to $548$. Row $j$ has mark $Y_{\pi^q(j)}$ up to common translation for some $q$. The set of residues of $Y$ is $S'+19$. Translating all marks merely reindexes the 32 edges.

Write $\sigma=3^k w\bmod8$. For each mark $y$ and edge $t$, evaluate suffix $10$ and the label after it on the two states
$$
             y-t/3,\qquad y-t/3+4\sigma/3\pmod{32}.
$$
Count a different suffix as zero and add the incoming value minus the outgoing one to the running change. Weight each unchanged stretch by its length, including the two outer stretches. The checker obtains these values of $\max_r\min_{0\le l<27}d_{r+l}$.

| $\sigma$ | $q=0\bmod3$ | $q=1\bmod3$ | $q=2\bmod3$ |
|---|---:|---:|---:|
| 1 or 7 | 48 | 36 | 48 |
| 3 or 5 | 128 | 36 | 144 |

For example at $\sigma=3$ with the displayed centring only edges $20,\ldots,24$ stay unchanged. Two jumps on a single edge may cancel. Counting the values between jumps is essential. Together with (1), this proves Theorem 1 once we construct the ordered marks.

## 4. Eight trajectories

The main construction uses the same idea of permuting the rows as [seven.md](seven.md). The new problem is to have eight surviving inputs, and to meet the much more restrictive two-bit target set. All checks in this section use exact arithmetic.

### 4.1. A simultaneous return with positive drift

Take the integer
$$
 U=33400063614823272405875034233238592009884806372054591899 .
$$
Write $O=T^{187}(U)$. Exactly the offsets $J$ in $[-256,548]$ pass the first 187 positivity tests starting from $U+j$. They each have 118 odd steps and
$$
                         T^{187}(U+j)=O+j\quad(j\in J).
$$
To prescribe any next common base $C$ of odd denominator, replace $U$ by
$$
                    U+2^{187}3^{-118}(C-O).
$$
This retains all 805 initial words and gives $C+j$ on the eight surviving rows. Recursing backwards permits any number $p\ge1$ of copies with arbitrary final common base. Since $3^{118}>2^{187}$, positivity persists and the excess grows with each copy.

### 4.2. A bridge and a permuted return with negative drift

Start with $C_0=196675/1053$. The following table is in source order. The last column also fixes which representative of each mark we require as an **integer difference** at the end.

| Row $a$ | $J_a$ | $Z_a$ | $e_a$ | $\pi(a)$ | $v_a$ | $Y_a$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 761 | 2 | 0 | −82 | 0 |
| 1 | 4 | 878 | 2 | 1 | −73 | 3 |
| 2 | 52 | 323 | 1 | 2 | −22 | 11 |
| 3 | 84 | 1853 | 2 | 5 | 2 | 54 |
| 4 | 100 | 635 | 1 | 3 | 2 | 57 |
| 5 | 192 | 203 | 0 | 4 | 0 | 24 |
| 6 | 228 | 557 | 1 | 6 | −4 | 21 |
| 7 | 292 | 518 | 1 | 7 | −7 | 14 |

The first 64 steps take $C_0+J_a$ to $Z_b/13$ with $37+e_b$ odd steps, where $b=\pi^8(a)$. Next, eight steps from $Z_a/13$ lead to $Z_{\pi(a)}/13$ with $5+e_{\pi(a)}-e_a$ odd steps. The corrections telescope. Thus for **any** $q\ge8$, the first $8q$ steps from $C_0+J_a$ end at $Z_b/13$ with $5q-3+e_b$ odd steps, where now $b=\pi^q(a)$. Three eight-step blocks return each row individually, with 15 odd steps.

Since $13v_b=Z_b-203\cdot3^{e_b}$, choose the actual base after the $p$ copies to be
$$
             C=C_0+2^{8q}3^{-(5q-3)}(V-203/13).
$$
The $8q$ steps keep the same parity words and now end at $v_b+3^{e_b}V$. This absorbs the unequal intermediate weights into one free integer $V$.

### 4.3. Nine endings

For each row of the next table the corresponding integer $V$ is stored in the tuple `ENDINGS` in [eight.py](eight.py). Starting from $v_b+3^{e_b}V$, a further $t$ steps use exactly $f-e_b$ ones. Their outputs are a common integer plus $Y_b$, **exactly**, for all eight rows. The last column is $d=118t-187f$ and $r=d\bmod9$.

| $r$ | $t$ | $f$ | $8f-5t$ | $d$ |
|---:|---:|---:|---:|---:|
| 0 | 708 | 447 | 36 | −45 |
| 1 | 418 | 264 | 22 | −44 |
| 2 | 737 | 465 | 35 | 11 |
| 3 | 725 | 458 | 39 | −96 |
| 4 | 435 | 275 | 25 | −95 |
| 5 | 567 | 358 | 29 | −40 |
| 6 | 790 | 499 | 42 | −93 |
| 7 | 556 | 351 | 28 | −29 |
| 8 | 958 | 605 | 50 | −91 |

The required length $m=f_i$ and weight $i+1$ now give just two equations,
$$
 187p+8q=m-t=A,\qquad 118p+5q=i+4-f=B'.
$$
Choose $r=(118m-187(i+4))\bmod9$. The solution
$$
              9p=8B'-5A,\qquad 9q=118A-187B'
$$
is integral. The second numerator vanishes modulo nine by choice of $r$, and the first follows from $118\cdot8-187\cdot5=9$ and $\gcd(118,9)=1$.

The exact inequalities $3^{665}>2^{1054}$ and $3^{971}<2^{1539}$ give $1054/665<\gamma<1539/971$. Accordingly, for $i\ge38000$,
$$
\begin{aligned}
 9p&=(8-5\gamma)i+5x_i+32-(8f-5t)>(73/971)i-18>9\cdot315,\\
 9q&=(118\gamma-187)i-118x_i-748-d>(17/665)i-877>9\cdot8 .
\end{aligned}
$$

### 4.4. Survival in the middle

The up blocks are positive throughout. The first 64 steps of the bridge pass the forward barrier even with only 315 up blocks preceding them. From there to the end use a reverse check. Every suffix with $s$ steps and $c$ ones wholly after the bridge satisfies
$$
                              3^c\le3\cdot2^s.                 \tag{3}
$$
The checker verifies this for $q=8,\ldots,13$ for every ending and every input row. To see why this is enough, a suffix starting in the ending needs no repeated block. Otherwise retain between one and 24 steps of the repeating part, deleting complete 24-step returns from the suffix. Each deleted return had factor $3^{15}/2^{24}<1$ in the ratio being bounded. The retained fragment occurs with the same final row for one of the tested $q$, since the three final phases have 24, 32 or 40 repeated steps available at $q=11,12,13$.

At the beginning of that suffix the actual accumulated ratio is
$$
      \frac{3^{i+1-c}}{2^{m-s}}\ge \frac{3^i}{2^m}>1 .
$$
This joins the forward and reverse checks. All other offsets have already failed in the first block.

The construction uses rationals only to prescribe parity words. Reduce the initial common base modulo $2^{m+5}$ and lift by a multiple of that modulus. This produces arbitrarily large integer starts with the same words and terminal marks. Adding $2^m u$ translates the marks by $3^{i+1}u$ modulo 32, so every common shift is possible. This proves Theorem 2 and completes the proof of Theorem 1.

## 5. An effective bound for the next qualifying index

The short binary-tail argument in §2 allows long waits between auxiliary witnesses. A single finite check removes that source of uncertainty. Set
$$
          \lambda=161/665<\delta,\qquad
          R_N=\max_{1\le a\le N}\frac{a}{x_a}.
$$

**Proposition.** For every integer $N\ge38000$, an index satisfying (1) occurs in
$$
                      N<i\le 2\lambda R_N+512 .
$$
Thus the next guaranteed date of Theorem 1 is bounded using just the best approximation to $\gamma$ from below with denominator at most $N$, since $1/R_N=\gamma-\max_{a\le N} f_a/a$. In particular, for infinitely many $N$ we can take $N<i<N^2/2$.

**Proof.** Put $M=512$. The $3^9$ points
$$
  665r-389(c+1)\pmod{665M},\qquad
     0\le c,r<M,\qquad c\mathbin{\&}r=0
$$
have maximum circular gap **160**, by sorting integers in the checker. Here $\&$ denotes bitwise AND. For any power $L=2^s\ge1024$, take the point immediately preceding $665\beta L$ on this circle. It cannot coincide with that irrational target. For the corresponding $c$ and some $b\equiv r\bmod M$,
$$
          0<665\beta L+389(c+1)-665b\le160 .
$$
Since $0<665\beta-389<1/971$ by the bounds in §4.3, the exponents $a=L+c+1,b$ satisfy $0<\beta a-b<\lambda$. In particular $0\le b<L$ since $\beta(L+512)<L$. The high bit of $a-1=L+c$ is therefore disjoint from $b$, and the low bits are disjoint by construction. Thus the left side in the logarithmic derivative identity of §2 has a nonzero coefficient at $(a,b)$.

Choose $L$ to be the least power of two greater than $\lambda R_N$. It is at least 1024 since $R_N>N$. Some product of positive-height terms of $G$ contributes to that coefficient. If every factor had first exponent $u\le N$, its height would be at least $u/R_N$ and the total height at least $a/R_N>\lambda$, a contradiction. So one factor has first exponent $i>N$. Its height is below $\lambda$ and $i\le a\le 2\lambda R_N+512$, as required.

Finally let $q$ set a new minimum of $x_q$ among $x_1,\ldots,x_q$. There are infinitely many such records by irrationality. Indeed the pigeonhole principle gives positive multiples of $\gamma$ arbitrarily close to an integer, and a fractional part $1-\varepsilon$ can be multiplied by $\lfloor1/\varepsilon\rfloor$ to give one below $\varepsilon$. For $1\le a<q$ the number $q x_a-a x_q$ is a positive integer, so $x_a>1/q$. Hence $R_{q-1}<q(q-1)$ and the final assertion follows from $2\lambda<1/2$. This last quadratic bound is asserted only on that subsequence of starting indices.

## 6. Verification and discovery

From this directory run

~~~sh
python3 -B eight.py
python3 -B eight.py --examples
~~~

The first command checks the finite identities used by the proof. The second additionally finds an actual date for each of the nine classes using a bitset Pascal recurrence modulo two. It requires the population parities of $(11,10,01,00)$ to be $(1,0,0,0)$ so neither of the earlier tests in [two.md §1](two.md) certifies these examples. For each date it reconstructs the common input modulo $2^{m+5}$, checks the actual word for every up block, then runs the remaining steps forward and tests the ordered marks. For instance $i=38059$ gives $n=60324$, $p=316$, $q=34$. These examples test the joins independently of the proof by induction. They do not evaluate the absolute vote sums or locate a particular winning endpoint.

A useful search observation was to lift the marks **before** steering the trajectories. The eight residues have many integer representatives. An output after an odd step and any number of subsequent halvings cannot be divisible by three. More generally, nearby outputs have to admit compatible reverse paths modulo higher powers of three. I ranked possible lifts by counting short reverse paths under a common output translation and favouring similar odd counts and affine corrections across the eight rows. The wider lift through 54 and 57 in the table succeeded where narrower lifts had repeatedly failed.

For the forward search, choosing the next common input bit adds either zero or $3^{a_j}$ to each current state, where $a_j$ is its adjusted odd count. Normalise by the smallest count and remove a common shift at every stage. With $s$ steps and $c$ ones left in a row at state $y$, its possible terminal value lies between
$$
  3^c 2^{-s} y + (3^c-2^c)2^{-s}
       \quad\text{and}\quad
  3^c 2^{-s} y + (3/2)^c-1 .
$$
These are the corrections with the ones first or last. Subtract the desired differences $Y_j$ and discard candidates whose eight intervals have empty intersection. A beam search can then favour small variation in the projected common value. Once one ending works, its last few steps give useful row-by-row corrections for searching other classes. None of the search heuristics is a premise of the proof.

## 7. Additional dates in the lower phase

This supplement is independent of the infinitude argument. At a tie let $i=k-2\ge38000$, $m=n-2$, $r=(118m-187(i+4))\bmod9$. The upper phase $\theta>2\beta$ has $m=f_i$ and §3 applies whenever either extreme population is odd. The lower phase $\theta<2\beta$ has $m=f_i+1$, so $11$ is unavailable. Suppose $00$ has odd population. There are again at least 36 winning placements per period for every odd width multiplier in the following cases.

| $r$ | Condition in the lower phase |
|---|---|
| 0, 1, 4, 6, 7 | All such dates |
| 2, 3 | $3^{i+1}/2^m\ge 3^{401}/2^{634}$ |
| 5 | $3^{i+1}/2^m\ge 3^{295}/2^{466}$ |
| 8 | $3^{i+1}/2^m\ge 3^{560}/2^{886}$ |

To verify, run `python3 -B eight_lower.py`. The [supplementary checker](eight_lower.py) substitutes five new endings into the same construction. All nine choices have $8f-5t\le50$ and $d\le79$. Replace $x_i$ by $\gamma i-m\in(-1,0)$ in the formulas for $p,q$. Then $9p>(73/971)i-23>9\cdot314$ and $9q>(17/665)i-748-79>9\cdot8$. Integrality gives $p\ge315$ as required.

Now the terminal ratio is $3^{i+1}/2^m=2^{\theta+2-\gamma}>8/3$. In the first five classes every suffix ratio checked in §4.4 is at most $8/3$. In the other four the table gives the actual maximum over the finite checks. The same deletion of 24-step returns bounds every longer suffix. This suffices for positivity and preserves the vote table. Failure of a displayed condition gives no conclusion about that date. Dates with all four two-bit populations even remain outside the fixed-sign argument.

Run `python3 -B eight_lower.py --examples` for [nine full reconstructions](eight_lower.txt), each with only $00$ odd. They include $n=60256$ in class 7 and $n=73614$ in class 8.
