# Three recent parities outside an explicit sequence with gaps 16 and 19

31 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review pending

**Subsequent result.** [seven.md](seven.md) proves the three-bit bound at every tied date from 72,300, including the lower phase. The open cases and census below describe the earlier methods alone. Their smaller onsets remain useful.

## 1. Main statement

Use the shortcut Collatz map, first-drop cutoff and observation model of [Paper 4](paper4.md). Conditional on survival for $n$ steps, predict first drop within three more steps from the public interval and the odd-step count. We ask when the three most recent parities, read in order, can strictly improve optimal prediction. Put
$$
 \gamma=\log_2 3,\quad k=\lceil n/\gamma\rceil,\quad
 \theta=\gamma k-n,\quad m=n-3,\quad B=2^n,\quad Q=8B .
$$
A date is tied if $1<\theta<3-\gamma$. Call it **upper** for $4\cdot3^k>9\cdot2^n$, and **lower** for the opposite inequality. There is no equality at the dates in question.

**Theorem.** At every tied $n\ge13800$ and every odd width multiplier $w$, there are at least eight winning placements per complete period of $Q$ left endpoints above $H_{n+3}$ at width $wB$ provided **either**
$$
                 3^kw\equiv\pm1\pmod8\qquad\text{or}\qquad
                 4\cdot3^k>9\cdot2^n .
$$

The first alternative is [triple.md](triple.md) Theorem 1. The second, proved below for the remaining shifts, **needs no parity condition on any path count**. It uses all three suffixes with two ones. The longer distances between their copies allow a sign to reach the other side of a 64-cycle in six departures. Two pairs of the six marks agree modulo eight. Repeated changes at the same sites are useful here.

For standard width write $D_3(n)$ as in Paper 4. We obtain the following consequences.

- The dates guaranteed by the two alternatives alone have relative density $0.7952895801\ldots$ among ties. Their consecutive gaps are 3, 5 and 8. In particular every eight consecutive dates from 13800 onwards contain one where $D_3(n)\le3$.
- Any failure at a tie must have odd $k$ and lie in the lower phase. These candidate dates have gaps 16 and 19 **before** the additional parity tests. Each is flanked by guaranteed tied dates at $n-5$ and $n+3$ whenever those dates are in range.
- By [permutation.md](permutation.md) Theorem A, a failure would also require all three populations $P_{m,k}$, $P_{m,k-1}$, $P_{m,k-2}$ even, where $P_{m,j}$ counts words of weight $j$ satisfying $3^{A_t}\ge2^t$ through step $m$ and $A_t$ is the running weight. Section 5 gives the finite census.

All the positive results here transfer to prediction within four steps above $H_{n+4}$ since no new first drop is possible at $n+4$ on these dates. The results only bound the minimum length from above.

## 2. A sign certificate for the upper phase

Set $M=2^m$ and $\rho=M3^{-k}\bmod Q$. We need $3^kw\equiv\pm3\bmod8$. Complementing the residual width in a full period reverses all signs at the complementary placement, so take $\sigma=3^kw\bmod8=3$.

The upper condition gives $3^{k-2}>2^{n-2}$. Consequently each positive prefix of weight $k-2$ at $m$ admits all three suffixes $110,101,011$ through $n$. After the first suffix bit it passes even if this bit is zero, after two it has at least $k-1$ ones, and at the end it has $k$. On these suffixes,
$$
 T^3(y)=(9y-A_s)/8,\qquad
              (A_{110},A_{101},A_{011})=(-5,-7,-10).
$$
At count $k$ the future label is $+1$ for first drop within three steps and $-1$ otherwise. By the barriers at $n+1,n+2,n+3$ this is $+1$ exactly for fewer than two future ones. In order of the state at $n$ modulo eight the labels are
$$
                      \ell=(1,-1,1,-1,1,1,-1,-1).
$$

Write $D_s(x)$ for the label sum in cell $(k,s)$ at left endpoint $x$. As in [permutation.md](permutation.md) §2 put $F_a(x)=D_s(x+(a+A_s)\rho)$ for $a\bmod64$. Translating from one of the three suffixes to another preserves the prefix and adds $9^{-1}(A_{s'}-A_s)$ to the state at $m$ modulo 64. This switches suffixes and preserves the state at $n$ modulo eight. Thus $F_a$ is independent of $s$ and occurs at placement indices $H_a=a+\{-5,-7,-10\}$. In particular
$$
 \begin{aligned}
 H_a\cap H_b\ne\varnothing &\iff b-a\in\{0,\pm2,\pm3,\pm5\}\pmod{64},\\
 \sum_{j=0}^7 F_{r+8j}(x)&=0 .
 \end{aligned}
$$
Indeed, the eight placements in the sum cover the source period $w$ times, and each history has four future labels of either sign. Opposite strict signs at a shared placement force gain because the count-only answer must be the same in both cells.

Filter a short window of departures to positive prefixes of weight $k-2$ through $m$. Let their states at $m$ modulo 64, in source order, be
$$
                         Y=(0,3,27,6,1,22) .                     \tag{1}
$$
A common translation is allowed. Section 3 constructs such a window. With $h$ marks passed write $F_a(h)=b_a+d_a(h)$ in **full** label units, with $d_a(0)=0$. Passing mark $Y_i$ adds
$$
           \ell_{j+3}-\ell_j
       \quad\text{at}\quad a=8j-9Y_i\bmod64,\qquad j\bmod8 .
$$
This follows by substituting $Y_i+9^{-1}(a+A_s)$ for the outgoing state, then adding $wB$ to the start, which shifts the terminal state by three modulo eight. The changes are $-2,+2,-2,+2$ for $j=0,1,4,7$ and zero otherwise. Accumulate all changes, including at a site visited twice.

At site zero the vote falls by two at the first mark. It is positive before that mark or negative immediately afterwards. Assume no winning placement among the translates of one representative per stage. For each branch use $\varepsilon=1,-1$ respectively and record lower bounds $L_a$ on $\varepsilon b_a$. Start with $L_0=1$ for the positive branch and $L_0=-1$ for the negative branch. Indeed $b_0-2\le-1$ in the second branch. Whenever
$$
             L_a+\varepsilon d_a(h)>0,\qquad H_a\cap H_b\ne\varnothing,
$$
we may set $L_b=-\varepsilon d_b(h)$, because the strict sign at $a$ forces the same weak sign at $b$.

Here is the entire certificate. From each starting site, a pair $(h,b)$ applies this rule at stage $h$ and continues from site $b$. Use the rows in order within each branch.

| Branch | Start | Pairs |
|---|---:|---|
| Positive | 0 | (0,5) |
| Positive | 0 | (0,2), (4,63), (6,58), (5,55), (0,50), (6,45), (2,47), (5,42), (2,37), (1,32), (0,29), (6,26), (5,23), (0,18), (4,13) |
| Positive | 26 | (0,21) |
| Positive | 58 | (0,53) |
| Positive | 0 | (0,61) |
| Negative | 0 | (1,5), (2,8), (0,13), (4,18), (3,21), (0,26), (6,29), (0,32), (1,37), (2,42), (4,45) |
| Negative | 0 | (6,2), (5,63), (0,58), (6,53) |
| Negative | 0 | (1,61) |

In the order $5,13,21,29,37,45,53,61$ the resulting bounds are
$$
           (0,2,0,0,2,0,0,0)\qquad\text{and}\qquad(0,0,2,2,0,0,0,0).
$$
Both sum to four. But the corresponding initial votes sum to zero. This proves gain in either branch, regardless of ties elsewhere.

## 3. Six trajectories at every upper date

Take the 380-step head, 19-step loop and 120-step bridge in [four.md](four.md) §3.1. Put $u=-6027/7153$. The starts $x-j$ with $31\le j\le141$ are in the window, and only $j=134,106,94,86,70,38$ survive the head. For $p\ge0$, $q\ge24$ let
$$
\begin{aligned}
 x&=u+2^{380+19p}3^{-(240+12p)}(U-u),\\
 U&=3737/5+2^{5q}3^{-(3q-3)}(V-31/5).
\end{aligned}
$$
After $380+19p+5q$ steps the states in source order are $v_i+3^{e_i}V$, with weights $237+12p+3q+e_i$, where
$$
                v=(-52,-7,3,9,-11,0),\qquad e=(2,1,0,0,1,0).
$$
The $5q$ steps include the bridge and $q-24$ copies of the five-step return with three odd steps. As usual, adding $2^a Z$ before a block of length $a$ and weight $b$ preserves that block and adds $3^b Z$ after it, for rationals of odd denominator.

For the three integers $V$ in [upper.py](upper.py), the final $t$ steps have weight $f-e_i$ on row $i$ and give the exact output differences (1) from the first output. The parameters are as follows.

| $k\bmod3$ | $t$ | $f$ | $P=43+5f-3t$ | $R=72+12t-19f$ | Full check at $n$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 231 | 145 | 75 | 89 | 14040 |
| 1 | 228 | 143 | 74 | 91 | 13818 |
| 2 | 230 | 144 | 73 | 96 | 13872 |

For length $n-3$ and weight $k-2$ take
$$
 A=n-383-t,\qquad E=k-239-f,\qquad
 p=(5E-3A)/3,\qquad q=(12A-19E)/3.
$$
Since $k\equiv239+f\bmod3$ these are integers. They solve $19p+5q=A$ and $12p+3q=E$. Using $126797/80000<\gamma<1539/971$, $1<\theta<17/12$ and $k\ge8700$ gives
$$
 3p>(1/5)k-P>0,\qquad
 3q>(391/20000)k-R>69.
$$
In particular $q\ge24$.

The head and 19-step copies are positive by [four.py](four.py). For each terminal segment of length $b$ with $c$ ones from the bridge onwards, the checker verifies $3^c<2^{b+1}$ with zero or one extra five-step loop. Restoring any number of full loops multiplies the ratio by powers of $27/32<1$, including for segments beginning inside a loop, where one partial loop suffices. Together with $3^{k-2}>2^{n-2}$ this gives $3^{k-2-c}>2^{n-3-b}$, proving positivity through every step.

Reduce $x$ modulo $Q$ by inverting odd denominators. A common shift of the marks can be removed by adding a multiple of $M$ to the starts, since $3^{k-2}$ is odd. Lift by full periods above the cutoff. The six passing starts are separated by at least eight and have seven failed starts beyond each end. Thus every stage has at least eight possible left endpoints, distinct modulo $M$ across stages and choices. Translation by $\rho$ preserves that residue. Eight disjoint choices of stage representatives therefore yield at least eight wins per period, completing the proof.

## 4. An exact formula for the candidate exceptions

At standard width the first alternative covers even $k$. Write $a=2-\gamma$, $\delta=2\gamma-3$ and $x_k=\{\gamma k\}$. A tie has $n=\lfloor\gamma k\rfloor-1$ and $0<x_k<a$. The upper condition is $x_k>\delta$. The two alternatives thus leave precisely odd $k=2h+1$ with $0<x_k<\delta$, before the population tests.

Now $x_{2h+1}=\{\gamma+h\delta\}$. The length of the exceptional interval is **exactly one rotation step**. Its visits are precisely the crossings of integers $j$ by $\gamma+h\delta$. Hence the candidate dates, after discarding a finite initial segment, are
$$
 h_j=\left\lceil\frac{j-\gamma}{\delta}\right\rceil,\qquad
 n_j=3h_j+j-1 .
$$
Since $5<1/\delta<6$, successive $h_j$ differ by five or six, both infinitely often by irrationality. This gives date gaps 16 and 19.

For the spacing among the guaranteed dates, the next tied count after $k$ is $k+2$ if $x_k<a-\delta$, and $k+3$ otherwise. Indeed $k+1$ is outside the tie interval, the two-step rotation adds $\delta$, and the three-step rotation subtracts $a-\delta$ modulo one. The corresponding gaps in $n$ are three and five. At a candidate $0<x_k<\delta<a-\delta$, the next tie is at $n+3$. Its predecessor is $n-5$ since $x_{k-2}=1+x_k-\delta>a$ and $x_{k-3}=x_k+a-\delta\in(0,a)$. The two neighbours have even counts. Deleting a candidate thus merges a five and a three into an eight. Both three and five also persist infinitely often, by taking even $k$ with $0<x_k<a-\delta$ for a three (the next count is even), and odd $k$ with $a-\delta<x_k<a$ for a five (the current phase is upper and the next count is even). This proves the claimed spacing.

In the first eight dates of the range, $n=13804$ is a covered tie with $k=8710$. The density of all ties among dates is $a/\gamma$ by irrational rotation. The candidate density is $\delta/(2\gamma)$ by the crossing formula. Therefore the relative density guaranteed by the theorem among ties is
$$
                    1-\frac{2\gamma-3}{2(2-\gamma)}=0.7952895801\ldots .
$$
This is a density for the stated sufficient conditions. Further dates are known to work.

The same spacing and relative density hold for each fixed odd $w$. For $w\equiv\pm1\bmod8$ nothing changes. For $w\equiv\pm3\bmod8$ exchange even and odd counts in the argument. Then $k=2h$ in the candidate class and $x_{2h}=\{h\delta\}$, giving $h_j=\lceil j/\delta\rceil$ and the same expression $n_j=3h_j+j-1$. Here $n=13807$, $k=8712$ is an upper tie in the first eight dates.

## 5. Checks and limits

Run `python3 -B upper.py` and compare [upper.txt](upper.txt). The checker verifies the exact trajectories, obtains the increments from all 64 translations by iterating the map and checks each step in the two explicit chains. It also recomputes the contradiction by the general rule in [eleven.py](eleven.py). The three full-length tests supplement the parametric proof. No floating-point comparisons enter the checks.

**How the endings were found.** First search the sign constraints for a small target set of differences, retaining repeated residues modulo eight. Require the exact differences to occupy at most two classes modulo three since a terminal state that has seen an odd step cannot be divisible by three. Then steer all six trajectories together. At step $h$, if the current relative weights are $a_i$ and states are $y_i$, project to the common terminal weight by $r_i=3^{f-a_i}2^{h-t}y_i$. A free change in the common input translates all six projections equally. An even step preserves $r_i$ and an odd step adds $3^{f-a_i-1}2^{h-t}$. The search ranks partial solutions by the variance of $r_i-Y_i$, preferring smaller remaining heights for trajectories that need larger increments. This makes the search sensitive to the desired order as well as the final weight. The resulting three integers $V$ suffice for verification.

At standard width over $13800\le n\le100000$, [permutation.py](permutation.py) gives the [counts](permutation.txt) below. Each row counts only additional dates.

| Sufficient condition in order | Tied dates |
|---|---:|
| Even $k$ | 11,287 |
| Odd $k$, covered by one of the swaps | 8,204 |
| Odd $k$, only the $000$ cell has odd population, either phase | 1,503 |
| Odd $k$, all populations even, upper phase, proved here | 882 |
| Lower phase at $n=13815$ by [permutation.md](permutation.md) §5 | 1 |
| Still unresolved by these arguments | 695 |

The total covered is **21,877 out of 22,572**. The first unresolved date here is **13,964**. This 96.92% figure is a finite census. For an unconditional asymptotic guarantee use §4. The universal three-bit claim is still open. In the lower phase $011$ is unavailable, so the two-odd suffixes only supply distances $\pm2$. The chains in §2 use distances three and five as well. This proof has not been formalised in Lean.
