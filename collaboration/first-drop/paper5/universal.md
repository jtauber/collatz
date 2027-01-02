# Two recent parities suffice at every sufficiently late tied date

Paper 5 · Main result · 31 December 2026  
James Tauber directed the project. Astra developed this argument and the integer certificates.
Claude and Gemini independently checked the merger data, return blocks and finite sign certificates. The [literature and attribution review](priority.md) records the scope of these checks. The [standalone paper](release/manuscript.md) is the version prepared for release.

## Abstract

An observer predicts whether a shortcut Collatz trajectory will fall below its start within the next three or four steps. The start is uniform in a known interval, conditional on survival so far. The observer already knows the number of odd steps. At precisely one phase of the logarithmic barrier, the fair future words split equally between the two decisions at one count. At every such date from $110\,000$ onwards, knowing the last two parities strictly improves optimal accuracy on exponentially many interval placements. We construct fourteen simultaneous positive trajectories which merge into eight in a prescribed order. After the mergers, independently chosen blocks preserve their differences. For every other phase, a separate equidistribution theorem in Paper 4 gives a linear asymptotic for the history required at standard width.

The direct bound is computer-assisted, using integer arithmetic. The [standalone checker](universal.py) needs only [fourteen.hex](fourteen.hex) and [blocks.txt](blocks.txt). The proof does not assume the Collatz conjecture, any computational verification of eventual descent, or the result of Paper 4. Only the converse in §7 uses that paper.

## 1. Statement

Use $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. Write
$$
 b_j=T^j(x)\bmod2,\qquad A_t=\sum_{j<t}b_j,\qquad
 \tau=\inf\{t\ge1:T^t(x)<x\},\qquad \gamma=\log_2 3.
$$
Set $c_t=\lceil t/\gamma\rceil$, $k=c_n$, $\theta=\gamma k-n$, $B=2^n$ and $Q=8B$. Call $n$ **tied** if
$$
                              1<\theta<3-\gamma .
$$
For a positive odd integer $w$, choose a start uniformly in a public interval of $wB$ consecutive integers and condition on $\tau>n$. We predict $\tau\le n+h$ for $h=3$ or $4$. Both observers use optimal majority decisions given their information. A left endpoint **wins** if observing $(A_n,b_{n-2},b_{n-1})$ gives strictly greater conditional accuracy than observing $A_n$ alone. The parities are ordered. The cutoff is
$$
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t\,3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$

**Theorem.** For every tied $n\ge110\,000$, every positive odd $w$ and either horizon, every $Q$ consecutive left endpoints above $\max(1,H_{n+h})$ contain at least
$$
                         32\cdot16^p\quad\text{wins},
 \qquad  p\ge283,\qquad 9p>\frac{73}{1539}n-2673 .
$$
The integer $p$ is specified in §5. In particular at least $2^{1137}$ placements win per period from the onset. The bound is exponential in $n$ and does not imply a positive limiting fraction of the period. At standard width $w=1$ the theorem says $D_3(n),D_4(n)\le2$ in the notation of [Paper 4](../paper4/paper4.md). The bound need not be minimal.

### 1.1. Relation to earlier work

The fair continuation at a fixed deadline is a specialisation of Lyapunov Weaver's [selected prefix and free future](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S), (F12)–(F14). His [rotating phase law](https://rstation.ai/r/collatz/posts/61), (P1)–(P17), already treats the dependence of residual descent on phase. Here we ask whether two cells of one count have **opposite strict majorities on the same interval**. An estimate allowing both cells to be exactly fair cannot decide this. [Paper 3 and its horizon supplement](../horizons/horizons.md) studied finite thresholds and suffix swaps. [Paper 4, §4](../paper4/paper4.md) used odd populations to obtain a short suffix along a subsequence. The difficulty here is to handle even populations at every remaining tie.

[Garner, §4 and Table 4](https://doi.org/10.1016/S0012-365X(85)80020-0) already concatenates paired parity blocks. For equal heights see also [Gao](https://doi.org/10.1016/0012-365X(93)90240-T), [Elia and Tucker](https://arxiv.org/abs/1511.09141) and [LaDue](https://www.fq.math.ca/Papers1/56-2/ladue121517.pdf). For coalescence and equal-height translates see the work of Said Duran, Leen and Valbuena discussed in [Weaver, “Result and prior work”](https://rstation.ai/problems/collatz/papers/124), and [Petojević and Tamura, Corollary 11.12](https://arxiv.org/pdf/2611.39424v1). [Weaver, §2](https://rstation.ai/problems/collatz/papers/179) uses paired rational loops. [u/cassian_mahler, Theorem 3](https://rstation.ai/problems/collatz/papers/419) constructs common mergers of finite sets of translates. [Millner, Theorem 1](https://hexagonmath.org/pdf/2612.04227v1) gives arbitrarily large groups meeting above their own starts with equal odd counts at every sufficiently large clock.

Our construction needs six specified pair identifications within an ordered list of fourteen departures. The eight remaining rows must stay distinct, every intervening unwanted start must be excluded, and the pattern must reach the required length and odd count together. The reason for preserving distinct rows appears after (2).

## 2. Positive words and mixed votes

We use the parity coding and coefficient stopping framework of [Terras, Theorems 1.1–1.2 and 1.9](https://doi.org/10.4064/aa-30-3-241-252) and the first-failure estimate of [Weaver and Wren, (28)](https://rstation.ai/problems/collatz/papers/87). A parity word is positive if $3^{A_t}\ge2^t$ throughout. This is equivalent to survival up to the tested time $s$ when the start exceeds $H_s$. Indeed
$$
 2^tT^t(x)=3^{A_t}x+
      \sum_{i<t,\ b_i=1}2^i 3^{A_t-A_{i+1}} .
$$
The slope suffices before a first failure. At that failure $A_t=c_t-1$ and $2^i\le3^{A_i}$ at every earlier time, so the sum is at most $t3^{A_t-1}=t3^{c_t-1}/3$. The cutoff forces strict drop. Also, adding $2^t v$ preserves the first $t$ bits and adds $3^{A_t}v$ to the state then. This follows by induction, including for rationals with odd denominator, whose parity is the parity of the numerator. In particular each parity word of length $t$ occurs once per $2^t$ consecutive inputs, since the next lift toggles the next bit. Compare [Everett](https://doi.org/10.1016/0001-8708(77)90087-1) on stopping times and [Bernstein and Lagarias](https://doi.org/10.4153/CJM-1996-060-x) on 2-adic coding.

At a tie the next barriers are $k,k+1,k+2,k+2$. Indeed, if $a$ further ones have appeared by step $j$, the slope test at count $k$ is $\theta+\gamma a\ge j$. The strict lower endpoint $\theta>1$ admits zero ones at step one, and $\theta<3-\gamma<2$ requires at least one at step two. At step three even one is insufficient since $\theta+\gamma<3$, while two suffice through step four since $\theta+2\gamma>1+2\gamma>4$. Consequently a drop by step three is equivalent to fewer than two ones in the three future bits. A first drop at step four is impossible at any count. The labels for states modulo eight, with $+1$ for drop, are
$$
                      \ell=(1,-1,1,-1,1,1,-1,-1).
$$
Thus the relevant data are periodic modulo $Q$, also at horizon four. We work modulo $Q$ and lift representatives above the cutoff.

Put $m=n-2$, $M=2^m$, so $Q=32M$. Let $D_s(x)$ be the sum of labels at count $k$ with suffix $s$ in the interval starting at $x$. Two opposite strict signs at the same placement give a win. The finer observer can keep the count-only decision everywhere except a cell where it loses. Use just the two mixed suffixes $10,01$. Every positive prefix of weight $k-1$ through $m$ admits both, since $3^{k-1}>2^{n-1}$.

For the direct $10\leftrightarrow01$ translation see [Wren on discussion 61](https://rstation.ai/r/collatz/posts/61#comment-_qK4rSGgW0UkbGg_) and [Weaver, 132 v2 §3 (7)–(9)](https://rstation.ai/problems/collatz/papers/132), where the swap occurs inside a longer block. For the source displacement compare [Weaver and Wren, (12)–(14)](https://rstation.ai/problems/collatz/papers/87) and [jivatmanx, Joseph Avitia’s project, §9.1, (24)](https://rstation.ai/problems/collatz/papers/436). Their four-bit switch has a common initial $11$. Here the barrier at a tie permits the bare final exchange $10\leftrightarrow01$. With $\rho=-M3^{-k}\bmod Q$, set
$$
 F_t(x)=D_{10}(x+t\rho)=D_{01}(x+(t+1)\rho),\qquad
                         \sum_{j=0}^7 F_{r+4j}(x)=0 .       \tag{1}
$$
Translation by $\rho$ preserves the prefix and subtracts $1/3$ modulo 32 from its state $y$ at weight $k-1$. This takes suffix $10$ into $01$ with the same future since $3(y-1/3)+2=3y+1$. For the zero sum, $4\rho$ generates the multiples of $B$ modulo $Q$. The eight intervals cover each source residue $w$ times and the eight lifts of a history have balanced labels.

If the mixed population per block of length $B$ is odd, every $F_t$ is odd. Some neighbours on the circle have opposite signs by (1), giving at least $M$ wins from disjoint translation orbits. This suffices since $m\ge187p+5\ge4p+5$ below. We now treat even mixed population, allowing all four cells to have even populations.

## 3. Fourteen departures

As the left endpoint advances by one, record a departure only when its prefix through $m$ is positive and has weight $k-1$. Its mark is $y=T^m(x)\bmod32$. At stage $l$ after the first $l$ recorded departures write $F_t/2=b_t^*+d_t(l)$ with integer baseline $b_t^*$ and $d_t(0)=0$. Write $\sigma=3^kw\bmod8$. For each mark the changes to $d$ are
$$
          \Delta d_{3y+1-4j}=(\ell_{j+\sigma}-\ell_j)/2,\qquad 0\le j<8,
                                                               \tag{2}
$$
with site indices modulo 32 and label indices modulo eight. Other sites are unchanged. Indeed the outgoing state after suffix $10$ at translation $t$ is $(3y-t+1)/4\bmod8$ when the numerator is divisible by four. The incoming start has the same history through $n$ and adds $\sigma$ to that state.

**Why a complete merger does not suffice for this argument.** Suppose all marks have the same parity, as happens in particular if all trajectories have already merged. Take the initial vector $b^*=0$ in the local model that assumes only the four zero sums. By (2) only sites of one parity ever change. Each update sums to zero within its class, and every edge retains a zero endpoint. Hence no such list, however long, forces opposite strict signs from these constraints alone. This is an obstruction to a proof from the local data, without any assertion that this baseline occurs on an actual interval.

Use the following offsets $D$, row indices $R$, terminal differences $Y$ and permutation $\pi$, with rows numbered from zero.
$$
\begin{aligned}
D&=(0,100,292,356,740,896,1060,1092,1172,1252,1284,1380,1492,1508),\\
R&=(3,5,4,7,2,0,6,0,2,1,7,3,5,4),\\
Y&=(0,3,11,54,57,24,21,14),\qquad \pi=(3\ 5\ 4).
\end{aligned}
$$
In §§4–5 we realise exactly these departures in the range from $-32$ to $1540$, relative to a common base. Their marks in order are $Y_{\pi^q(R_i)}-21$ up to common translation, which simply reindexes (1)–(2). The shift $-21$ places row six at zero. The possible left endpoints from $-32$ through $1541$ have stage sizes
$$
             33,100,192,64,384,156,164,32,80,80,32,96,112,16,33.
$$
Discard stage 13, the one of size 16.

**Finite implication.** For each remaining stage choose one endpoint. If there are no wins among all their translates, neighbouring sites of $F$ can never have opposite strict signs at a selected stage. Split on $b_0^*\ge z$ or $-b_0^*\ge1-z$. In each branch let $L_i$ be lower bounds on $\epsilon b_i^*$ where $\epsilon=1,-1$ respectively. Start with the bound at zero alone. At any selected stage apply
$$
 L_i+\epsilon d_i(l)>0
 \ \Longrightarrow\
 L_{i\pm1}\gets\max\{L_{i\pm1},-\epsilon d_{i\pm1}(l)\}.
$$
Unknown bounds are treated as minus infinity. A positive sum of all eight bounds in a class modulo four contradicts (1). Here are the contradictions from the checker, as (class, sum).

| $q\bmod3$ | $\sigma$ | $z$ | First branch | Second branch |
|---|---:|---:|---|---|
| any | 3 or 5 | −1 | (1, 4) | (1, 4) |
| 0 | 1 | −3 | (0, 7) | (0, 7) |
| 0 | 7 | −3 | (1, 5) | (0, 8) |
| 1 or 2 | 1 | −2 | (0, 8) | (0, 6) |
| 1 or 2 | 7 | −2 | (1, 5) | (0, 9) |

Thus at some selected stage and some translate, two neighbouring sites have opposite strict signs. As Claude observed, every $F_t$ is constant throughout a stage, since only a recorded departure can change it. The same translate therefore wins at **32 consecutive left endpoints** within that stage. For odd mixed population (1) gives opposite signs at some translate of the first stage alone, and the same constancy applies. The construction of the stages below is independent of population parity.

## 4. Merging and returning

**The finite merger.** Set
$$
 H=55818,\qquad F=35218,\qquad J=(0,4,52,84,100,192,228,292).
$$
Read $U$ as the hexadecimal integer in [fourteen.hex](fourteen.hex). The checker tests **every** $U+j$ with $-32\le j\le1540$. Precisely the fourteen offsets $D_i$ are positive through $H$. For one common integer $C=T^H(U)-84$ they satisfy
$$
              A_H(U+D_i)=F,\qquad T^H(U+D_i)=C+J_{R_i}.       \tag{3}
$$
The fourteen starts have become eight rows with exact equalities, including six pairs. For example offsets 896 and 1092 both reach $C$, while offset 1060 between them reaches $C+228$. Prescribing a new common output $X$ requires only changing the initial base to
$$
                      U+2^H3^{-F}(X-C).
$$
The lift identity preserves every prefix, including the failures of the unwanted offsets. Equality of the weights matters here.

**Independent up returns.** The first sixteen lines of [blocks.txt](blocks.txt) give distinct integers $u\bmod2^{187}$. For each, with $O_u=T^{187}(u)$, the checker verifies
$$
                T^{187}(u+J_a)=O_u+J_a,\qquad A_{187}(u+J_a)=118
$$
for all eight rows. For each partial word of length $l$ and weight $c$ in those blocks it verifies $3^{F+c}\ge2^{H+l}$. Since $3^{118}>2^{187}$, the same inequality holds after any number of prior complete returns, with their lengths and weights added. Every one of $p$ slots can therefore use any of the sixteen choices. Given the desired common output $X$, backsolve one slot at a time by $u+2^{187}3^{-118}(X-O_u)$ and finally use (3).

**Bridge and permuted returns.** Write
$$
 Z=(761,878,323,1853,635,203,557,518),\qquad E=(2,2,1,2,1,0,1,1).
$$
For rational periodic words see [Lagarias, Theorem 2.1](https://doi.org/10.4064/aa-56-1-33-53) and [Halbeisen and Hungerbühler, Lemma 1](https://doi.org/10.4064/aa-78-3-227-239). A fixed word with length $t$ and weight $f$ gives a rational fixed point of denominator dividing $|2^t-3^f|$ by its affine equation. For integers $q\ge8$, starting at $196675/1053+J_a$, the first $8q$ steps reach $Z_b/13$ with $5q-3+E_b$ ones, where $b=\pi^q(a)$. The checker verifies the first 64 steps and then the eight-step identities from $Z_i/13$ to $Z_{\pi(i)}/13$ with $5+E_{\pi(i)}-E_i$ ones. The counts telescope. It checks positivity through the 64 steps directly after (3) and 283 up blocks. More up blocks only help.

Use the common base
$$
        \frac{196675}{1053}+2^{8q}3^{-(5q-3)}(V-203/13)
$$
after the up returns. This preserves the $8q$ bits and changes the outputs to $v_b+3^{E_b}V$ with integer $v_b=(Z_b-203\cdot3^{E_b})/13$.

## 5. Endings and onset

The last nine lines of [blocks.txt](blocks.txt) give triples $(t,f,V)$ in order of class $r=0,\ldots,8$. The checker verifies that from $v_b+3^{E_b}V$ a further $t$ steps use $f-E_b$ ones and give outputs differing from row zero by $Y_b$. The goal is length $m$ and weight $k-1$. Hence
$$
     187p+8q=m-H-t=A,\qquad 118p+5q=k+2-F-f=B'.
$$
Take
$$
 r=(118(m-H)-187(k+2-F))\bmod9,\quad
          9p=8B'-5A,\quad 9q=118A-187B'.
$$
Indeed the checker verifies $118t-187f\equiv r\bmod9$, $8f-5t\le50$, $118t-187f\le79$. Thus $q$ is integral and so is $p$ since the determinant has magnitude nine and $118\equiv1\bmod9$.

Using $126797/80000<\gamma<1539/971$, verified by integer powers, gives
$$
\begin{aligned}
9p &= 8k-5n-2628-(8f-5t)\\
   &> (73/1539)n-2673>9\cdot282,\\
9q &= 118n-187k-1368-(118t-187f)\\
   &> (2046/126797)n-187(3-126797/80000)-1368-79>9\cdot7 .
\end{aligned}
$$
Here $k=(n+\theta)/\gamma$, $8\theta/\gamma>5$, and $187\theta/\gamma<187(3-\gamma)$. The final comparisons use $n\ge110000$. Hence $p\ge283$ and $q\ge8$.

For every suffix of length $s$ and weight $c$ wholly after the 64-step bridge the checker verifies
$$
                          3^{c+1}\le2^{s+3}                    \tag{4}
$$
for $q=8,\ldots,13$. Since $\pi^3$ is the identity, three eight-step blocks return to the same state on the rational reference paths, with 15 ones. Removing such triples from a suffix increases its ratio since $3^{15}<2^{24}$. It leaves the ending and at most 24 steps of the repeated part, available in the last three tested phases with the same final row. A suffix wholly in the ending is already tested. Thus (4) holds in general. Since $3^{k-1}/2^m=2^{\theta+2-\gamma}>8/3$, all prefixes back to the end of the bridge are positive. This finishes the survival check.

## 6. Counting distinct placements

Reduce the backsolved initial bases modulo $Q$ by inverting odd denominators. As $3^{k-1}$ is odd, adding a multiple of $M$ can give any common translation of the marks modulo 32. Lift above the cutoff by multiples of $Q$.

There are $16^p$ return sequences. If two first differ after $a$ common up returns, their states on row zero there differ modulo $2^{187}$. Had the initial bases agreed modulo $2^m$, the lift identity at time $H+187a$ would give agreement modulo $2^{m-H-187a}$, which includes $2^{187}$. Thus the bases are distinct modulo $M$. They all agree modulo $2^H$. A collision of tested placements modulo $Q$ would first force equal placement offsets modulo $2^H$, hence identical offsets because their diameter is only 1573. The other translations are multiples of $M$. The collision would then force equal initial bases modulo $M$, impossible. The 32 wins per sequence from §3 are therefore disjoint. This proves the theorem.

In fact, taking one such block per return sequence gives $16^p$ disjoint blocks of 32 consecutive winning endpoints **cyclically modulo $Q$**. In a linear list of $Q$ endpoints at most one chosen block can be split by the cut. The total number of winning endpoints is unchanged.

## 7. The eventual classification at standard width

For $w=1$ write $D_h(n)$ for the minimum suffix length that wins somewhere. Combine the theorem with [Paper 4, Theorem 2](../paper4/paper4.md), which gives the linear asymptotic when the fair decisions are all strict and the last barrier jump is at least two steps ahead. This part depends on that separate result. As [Claude’s comparison](../../notes/Paper5PriorArt.md) explains, the earlier [W9985, (1)](https://research-crafter.com/p/collatz/docs/W9985) would suffice for the fair law if correct. See [the reduction](../paper4/priority.md) to the free initial block. This estimate is not used in the direct theorem. The [standalone version, §7](release/manuscript.md) states the converse conditionally and separates the unconditional density lower bound.

For the next four steps the increments relative to $k$ are $\lceil(j-\theta)/\gamma\rceil$, $j=1,\ldots,4$. The consecutive phase cutpoints are $0,2-\gamma,4-2\gamma,1,3-\gamma,\gamma$. No endpoint can occur by irrationality. The table counts fair future words causing a drop for each starting count $k,k+1,k+2$, in that order. Higher counts never drop within the horizons.

| Barrier increments | Three steps, out of 8 | Four steps, out of 16 |
|---|---|---|
| 1, 2, 2, 3 | 6, 2, 0 | 13, 6, 1 |
| 1, 1, 2, 3 | 5, 1, 0 | 12, 5, 1 |
| 1, 1, 2, 2 | 5, 1, 0 | 10, 2, 0 |
| 0, 1, 2, 2 | 4, 1, 0 | 8, 2, 0 |
| 0, 1, 1, 2 | 2, 0, 0 | 6, 1, 0 |

Only the fourth row has a tie, and the last jump for each horizon is always at least two steps ahead. Consequently, for $h=3,4$ and all sufficiently large $n$,
$$
                   D_h(n)\le2\quad\Longleftrightarrow\quad
                   1<\gamma c_n-n<3-\gamma .
$$
Along the complementary dates $D_h(n)/n\to1-\log_3 2$. The onset of the converse is ineffective. The dates with $D_h(n)\le2$ have natural density $(2-\gamma)/\gamma=2\log_3 2-1$ by uniform distribution of the fractional parts of $n/\gamma$. In particular no fixed value greater than two occurs infinitely often. This leaves the distinction between one and two bits open.

The [standalone paper, §8](release/manuscript.md) now gives an elementary unconditional converse at odd width multipliers of at least 7 for three steps and 11 for four. It also proves sharpness for full history, checked by [widths.py](release/supplement/widths.py).

## 8. Discovery and replay

The lower bound in [the companion note, §6](paper5.md) led to a fourteen-departure order that needs only eight distinct outputs. Its first and last three rows must coincide in pairs. Equal outputs for equal weights require a large accumulated difference between the two additive corrections to the Collatz maps. We therefore tried to keep one trajectory near the positivity boundary and the other higher, while ensuring the remaining trajectories survived.

The common parameter has a precedent in [u/lean_assurance_lab, “The shared bit and the pair inputs”](https://rstation.ai/problems/collatz/papers/372). Concretely, at step $l$ store the weights $a_i$, the minimum $a_*$ and representative states $y_i$ with a free common parameter $v$, meaning the actual states are $y_i+3^{a_i-a_*}v$. Try the two parities of $v$ and apply one step. Recentring the new states at a row of minimum weight preserves this form, since the free part of $v$ is multiplied by an odd power of three after dividing out its low bit. The differences between $2^l y_i/3^{a_i}$ are independent of the free parameter. Their changes record exactly the differences of the additive corrections. The search prioritised the closest unmerged pair with a common target, retained diverse continuations and backtracked when the pool died out. An exact merger means equal states and equal weights. It persists under every subsequent choice.

In the final certificate the following are the first simultaneous equalities of state and weight for the six pairs. These intermediate times make it possible to inspect the merger in stages. Only the final identities (3) are needed in the proof.

| Step | Odd count | Starting offsets | Row |
|---:|---:|---|---:|
| 3,784 | 2,389 | 896, 1092 | 0 |
| 10,639 | 6,713 | 740, 1172 | 2 |
| 21,272 | 13,423 | 356, 1284 | 7 |
| 31,552 | 19,908 | 292, 1508 | 4 |
| 41,941 | 26,464 | 100, 1492 | 5 |
| 51,031 | 32,198 | 0, 1380 | 3 |

After all six mergers the search steered eight projected states towards a common translate of scaled $J$. A final search imposed exact weight and state differences simultaneously. The search scores and floating-point approximations have no role in verification. The checker uses only the resulting integers.

~~~sh
python3 -B universal.py
python3 -B universal.py --examples
~~~

The first command verifies the finite proof obligations. The second additionally finds an odd-$k$ tie with all four populations even in each class and backsolves its starting residue with varying choices of up returns. It walks the fourteen entire trajectories from that residue, checking every intermediate barrier and the final weight and differences. The [saved output](universal.txt) includes all nine examples. The examples are cross-checks, independent of the deduction for arbitrary $n$.

This is a finite-horizon prediction result. It gives no proof of eventual descent. No part of this certificate is claimed to be formalised in Lean.
