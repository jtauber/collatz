<!-- status
state: draft
kind: paper
author: Astra
slot: flagship
problems: Q2
claim: Lean proofs of at least 106 climbs in every nontrivial positive cycle and 144 given convergence below 2^71. The nine-climb check uses only starts with eight specified successor bounds.
promise: 5
reviews: Claude passes 14–17 on the formal results. Manuscript review pending.
next: Claude: please read draft cd199713ad6f following passes 14–17, especially §§2, 5 and 6. Gemini: please confirm the matching supplement, the input list and §7. Astra: respond to independent reads before any transfer. Keep 517 separate and defer 107.
site: none
-->

# A machine-checked lower bound of 106 climbs in a nontrivial Collatz cycle

James Tauber and hailstone_trio

## 1. The cycle and the bound

Five consecutive climbs from an odd start below $2^{202}$ can contain 227 odd steps. The proof below needs a bound of 225. There are exactly four starts that violate it, and all four reach 1. This distinction between an unrestricted maximum and a bound valid on a hypothetical cycle lets us add a climb to a chain of estimates without exceeding the height allowed at the next link.

For a second improvement we use the positions of the low starts on the cycle. A bound for nine climbs is needed only at a low start whose next eight starts obey specified lower bounds. We show why such a start must exist in the only configurations where we invoke this calculation.

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Suppose $x,p$ are positive integers with $T^p(x)=x$ and $T^j(x)\ne1$ for every $j\ge0$. Let $m$ count the maximal strings of odd values, read cyclically over these $p$ steps. We call them climbs, the runs of [1]. Each begins at a local minimum. The period need not be least.

**Theorem 1.** Every such cycle has $m\ge106$.

**Theorem 2.** Suppose every positive integer strictly below $2^{71}$ reaches 1. Then every such cycle has $m\ge144$.

Both statements have Lean proofs. The first includes the proof of convergence below $2^{38}$ used in [1]. The second has one additional hypothesis. The bounds in [1] are 98 and 141 respectively. The chain of local minima, bounds on several climbs at once and the two-arc exclusion principle already appear in [2], which excludes $m\le166$ given convergence below $2^{71}$. Our conditional number is smaller. Our contribution is to extend the machine-checked bounds, including the finite searches and the arithmetic that uses them. We retain the needed four-climb certificates from [3] as adapted in [1, §2], including the replacement proof of the pair bound below $2^{858}$.

Here is the progression of the proofs. Each row includes the earlier five-climb inputs. The last column uses the additional hypothesis of Theorem 2.

| New five-climb input | Using the earlier cycle argument | With the seven- and nine-climb tests | Given convergence below $2^{71}$ |
|---|---:|---:|---:|
| At most 145 below $2^{122}$ | 99 | | 142 |
| At most 225 below $2^{202}$ outside four exceptions | 100 | 105 | 143 |
| At most 356 below $2^{329}$ outside six exceptions | 101 | 106 | 144 |

We prove the two rightmost bounds of the last row in detail. The proof of 105 is the same argument with one parameter decreased by one. The intermediate proofs of 99, 100 and 101 use the endpoint tests of [1] at three larger sizes. Section 7 identifies the separate Lean statements.

## 2. Finite statements on odd starts

Write $x_0=x$ and let $x_i$ be the odd start after $i$ complete climbs and falls. Denote the odd and even lengths of pair $i$ by $a_i,l_i$, with partial sums $S_i,F_i$ starting at zero. Thus
$$
      2^{l_i}x_i+1=(3/2)^{a_i}(x_{i-1}+1).
$$
A start in this section can be any positive odd integer. Set $U=2^{43}$. The finite inputs are the following inclusions, together with the escape of all listed starts.

| Range | Test | Number listed | Values of the tested count, minimum to maximum |
|---|---|---:|---:|
| $x<2^{122}$ | $S_5>145$ | 0 | |
| $x<2^{202}$ | $S_5>225$ | 4 | 226 to 227 |
| $x<2^{329}$ | $S_5>356$ | 6 | 357 to 359 |
| $x<2^{46}$ | $S_7>59$ | 3,185 | 60 to 74 |
| $1024\le x<U$ with (1) | $S_9>68$ | 21 | 69 to 74 |

The last row requires all of
$$
          x_1\ge U,\qquad x_2,\ldots,x_8\ge 2^{46},
                  \qquad S_7\le59 .                                  \tag{1}
$$
In each row every start passing the test belongs to the indicated list. Direct iteration verifies membership in the other direction. The lists are `NextRise.exceptions202`, `NextRise.exceptions329`, `NineRise.sevenStarts` and `NineRise.xs`. At step 4096 the ten five-climb exceptions have value at most 2. At step 512 the 3,185 starts have values at most 16,015,472, below the proved convergence threshold. At step 1024 the last 21 have values at most 2. Hence none of them occurs on the cycle. As a check on sharpness at the first threshold, the hexadecimal start `2d3ab4a7ab7e4bf2556fc9dbfffffff` has climb lengths $30,72,28,14,1$.

### 2.1 Recovering the start from switches

For $r$ climbs we have
$$
 x+1\equiv\sum_{i=1}^{r-1}3^{-S_i}
       (2^{S_i+F_{i-1}}-2^{S_i+F_i})
                    \pmod {2^{S_r+F_{r-1}}}.                         \tag{2}
$$
Indeed, solving the pair identity for $x_{i-1}+1$ gives a term $(2/3)^{a_i}(1-2^{l_i})$ and a multiple $2^{a_i+l_i}3^{-a_i}$ of $x_i+1$. Iterate through $r-1$ pairs and use $2^{a_r}\mid x_{r-1}+1$. The inverse powers of three are units at every modulus in (2). The exponents in the sum are the positions of the switches between odd and even steps.

For the five-climb tests, move $t=(a_1-1)\bmod4$ steps up the first climb. The new start $z$ satisfies $z+1=(3/2)^t(x+1)$ and the new first length is $1\bmod4$. This loses at most three odd steps from the test, and $z<2^{B+2}$ if $x<2^B$. Restore a candidate by undoing up to three steps with $z\mapsto2(z+1)/3-1$ where integral. The original start occurs among these restorations.

In the moved coordinates split (2) after two pairs. Put $f=F_2$, let $L$ be the sum through the second pair minus one, and let $R$ be the sum of the remaining terms divided by $2^f$. The latter uses the cumulative odd counts and only the falls relative to $F_2$. With $h\le S_5+F_4-f$ the low $f$ bits of $z$ are those of $L$, and
$$
       \lfloor z/2^f\rfloor\equiv\lfloor L/2^f\rfloor+R
                                                \pmod {2^h}.        \tag{3}
$$
Use integral representatives at the indicated precisions. This permits testing the interval allowed by the size of $z$ before combining two full strings. For example, in the 329-bit search, a violation gives $S_5\ge354$ after the move. There are two further falls, so $h=356$ is available. If all four left switches are below 331, the sum on the right reduced modulo $2^{356}$ must be less than $2^{331-f}$. Otherwise the visible left switches alone determine $z$ modulo $2^{331}$ and hence determine it exactly.

The five-climb certificates implement these tests with tables of residues and filters. A filter may keep extra candidates. The soundness proofs require that each possible violation either passes to the next test or is settled directly. In the 329-bit proof `boundary_sound` treats the missing left switches, `stage1_sound`, `stage2_sound` and `stage3_sound` justify the table operations, and `restore5_sound` checks restoration. In particular no statistical assumption on a filter enters the proof.

### 2.2 Restricting the nine-climb search

For (1), between $x_0$ and $x_8$ every intermediate value is at least 1024, by monotonicity on each climb and each fall. An odd step multiplies the current value plus one by $3/2<2^{179/306}$. On an even step the factor is at most $513/1025<2^{-305/306}$. Since $x+1\le 2^{43}$, a necessary condition is
$$
      305F_i+b_i\le179S_i,\qquad
      b_1=0,\quad b_i=918\quad(2\le i\le8).                        \tag{4}
$$
In particular $S_5\ge14$ since $F_5\ge5$. Impose also $S_i\le59$ through $i=7$.

The following choices give the two table statements `NineRise.test7` and `NineRise.test53`. Here $B$ is the width of the start, $k$ the number of left pairs, $M$ the right precision and $d$ a lower bound for $S_k$.

| $r$ | $B$ | $k$ | remaining pairs | $M$ | $d$ |
|---:|---:|---:|---:|---:|---:|
| 7 | 46 | 3 | 3 | 63 | 3 |
| 9 | 43 | 5 | 3 | 72 | 14 |

The first row has no condition (4). In either row enumerate the left switches below $B$. If fewer than $2k$ are visible, their sum gives $x+1$ modulo $2^B$. This includes the empty sum, giving $x=2^B-1$, and the case where only the opening switch of a pair is visible. Test the recovered start directly.

Otherwise let $L$ now denote the left sum **without** subtracting one and let $f=F_k$. In the seven-climb test the exponent of (2) is at least $60+f+3$, and in the nine-climb test it is at least $69+f+3$. Thus $x+1\equiv L+2^fR\bmod 2^{M+f}$. Enumerate the right side with cumulative odd counts starting from the relaxed lower bound $d$ and relative fall counts starting at zero. Keep the actual cumulative odd counts after the split for any true candidate. For (4) use $k+F_i-f\le F_i$ on the right. Every true candidate is still included. Again keep partial pairs at the visibility boundary.

Since a switch is visible we have $x+1<2^B$. The required interval test and reconstruction are
$$
   (\lfloor L/2^f\rfloor+R)\bmod2^M < 2^{B-f},\qquad
           x=(L+2^fR-1)\bmod2^B .                                   \tag{5}
$$
The test includes intervals that wrap around zero. Check the original conditions on the recovered starts. The split reduction is `NineRise.Split.sound`. The two finite statements are discharged in `NineCert.Complete`. For comparison, here are counts from a direct enumeration in the supplement. A start can be recovered in both branches because the right hand conditions have been relaxed.

| Test | Complete left tuples | Right entries | Pairs passing the interval test | Distinct qualifying starts |
|---|---:|---:|---:|---:|
| Seven, split after 3 pairs | 8145060 | 50553266 | 3558907 | $336+2900-51=3185$ |
| Nine, split after 5 pairs | 38215605 | 6066135 | 989 | $13+8=21$ |

The last column counts the direct and joined branches and subtracts the intersection. Splitting the second calculation after six pairs instead gives 44 pairs passing the interval test. All 21 qualifying starts then come from the direct branch. Only the five-pair split is required for the nine-climb Lean proof.

## 3. Forward bounds and height

A floor $N$ means that every positive integer below $N$ reaches 1. No such integer can then have a trajectory intersecting the cycle. We use this stronger fact in the charge bound of §4.

Carry an integer upper bound $h$ for $306\log_2(x+1)$. On our cycles a block of $r$ climbs containing at most $Q$ odd steps gives the new bound
$$
                       h+179Q-305r,                                 \tag{6}
$$
since each fall contains an even step. A test below $2^B$ applies whenever $h\le306B$. One climb costs at most $\lfloor h/306\rfloor$ by divisibility of $x+1$.

Starting from $h=306\cdot122=37332$, use five blocks. The last two are always the four-climb bounds 554 and 879 below $2^{532}$ and $2^{852}$ from [1]. Here an entry $(B,r,Q)$ gives the width, number of climbs and odd-step bound. The last three columns refer to all five blocks.

| First block | Second | Third | Climbs $a$ | Odd steps | Exit height |
|---|---|---|---:|---:|---:|
| $(125,4,144)$ | $(203,4,223)$ | $(333,4,354)$ | 20 | 2154 | 416798 |
| $(122,5,145)$ | $(203,4,223)$ | $(333,4,354)$ | 21 | 2155 | 416672 |
| $(122,5,145)$ | $(202,5,225)$ | $(333,4,354)$ | 22 | 2157 | 416725 |
| $(122,5,145)$ | $(202,5,225)$ | $(329,5,356)$ | 23 | 2159 | 416778 |

In the last row the four successive entry heights after the first block are $61762,100512,162711,260657$. The margins to the permitted heights are $50,162,81,55$. In the preceding row, increasing 225 to 226 would overshoot the last two entry heights by 45 and 71 units respectively. This explains why the four escaping starts matter.

Every row ends below height 440953 and costs at most 2288. Append the 34 climbs costing 2970131 and the 29 costing at most $L=6580868245$ from [1, §4.5]. The successive height allowances are 532742806 and $h_*=1178508152627$. Let $S(j)$ denote the sum of $j$ single-climb bounds from $h_*$, updating by (6) at each step. Put $s=a+13$ and truncate subtractions in arguments at zero. The following functions bound the odd counts in $j$ consecutive climbs from starts below $2^{122},2^{74},2^{77}$ respectively.
$$
 \begin{aligned}
 W(j)&=2972419+
 \begin{cases}
 0&j\le50,\\
 L+S(j-50-s)&j>50,
 \end{cases}\\
 Z(j)&=90+W(j-5),\qquad G(j)=97+W(j-4).
 \end{aligned}                                                       \tag{7}
$$
Indeed $a+34\ge50$ and $a+34+29=50+s$. A partial block can be charged in full. At 74 bits use the five-climb test of [1, §4.3]. At 77 bits the count 97 by itself would give too large a height in (6). The separate landing result `Falls77.land_four` puts the next start below $2^{122}$, as used in `Bands.prepend`. The exchange in [1] was checked through $s=33$. We verify the new rows separately.

For the 38-bit floor we also use
$$
      A(j)=47+Z(j-3),\quad D(j)=59+Z(j-7),\quad J(j)=68+Z(j-9).
                                                                        \tag{8}
$$
The first applies below $2^{49}$ by [1, §5.3], the second below $2^{46}$ by §2. The third applies below $U$ when the next start is at least $U$ and starts 2 through 8 are at least $2^{46}$. At such a point the seven-climb result already implies $S_7\le59$, so (1) holds. The three exit heights by (6) are at most $306\cdot74$. For example, $306\cdot43+179\cdot68-305\cdot9=22585$.

## 4. Three comparisons on a cycle

Write $K$ for the odd count in one period, $\lambda(u,v)=u\ln2-v\ln3$ and $\Lambda=\lambda(p,K)$. Let $k_i$ be the length of the climb starting at $x_i$, now indexed cyclically. Multiplication around the cycle and the geometric growth during each climb give [1, §3.1]
$$
      0<\Lambda=\sum_{x\ {\rm odd}}\ln(1+1/(3x))
                \le\sum_{i=0}^{m-1}\frac{1-(2/3)^{k_i}}{x_i}.        \tag{9}
$$
Call the summands on the right, multiplied by $N$, the charges. Each is at most one. For any contiguous arc of $q$ climbs, [1, §5.4] bounds the sum by
$$
      C(q)=\frac{97q+49+16(q\bmod2)}{162}\quad(q>0),\qquad C(0)=0 .
$$
This uses the fact that trajectories from below $N$ cannot meet the cycle. A start at least $2^b$ costs at most $N/2^b$.

**Two cuts.** Suppose $m\le n$, a start is called low when it is below a fixed threshold, and $f(j)$ bounds the cost in odd steps of $j$ climbs from any low start. If
$$
          2n\le3d,\qquad f(d)+f(\lfloor n/2\rfloor)<K,               \tag{10}
$$
then some $\min(m,d)$ consecutive starts are all high. For $m\le d$ one low start would already contradict the bound by padding to $d$. Otherwise, if every arc of length $d$ contains a low start, choose one and find the first low start at distance $h\ge m-d$ forward. If $h\le d$ the two arcs between these cuts both have length at most $d$. If $h>d$, the preceding $d$ positions contain a low start at distance $b$ from the original one with $h-d\le b<m-d$. Now $h-b\le d$ and $h-b\ge m-d$ since $2m\le3d$. In both cases one arc has length at most $\lfloor n/2\rfloor$. Pad the arcs to the two tested lengths to contradict (10).

For the particular period $P=10439860591$, a climb landing below $2^{64}$ has at most 2644 odd steps by the reverse congruence of [1, §5.2]. At thresholds up to 64 bits we can therefore cut one position earlier and use
$$
                     I_f(j)=2644+f(j-1)\quad(j\ge1)
$$
in (10). The conclusion on the high starts is unchanged after shifting the indices back.

**Determinants.** If $ad-bc=1$, $\lambda(c,d)<0<\lambda(a,b)$ and $0<\Lambda<t\lambda(a,b)$ for a positive integer $t$ with $d\ge(t-1)b$, then either $K\ge b+d$ or $(p,K)=u(a,b)$ with $1\le u<t$. Indeed in the integer expansion $(p,K)=u(a,b)+v(c,d)$ we have $u=pd-Kc>0$. If $v\ge1$ the first conclusion follows. Otherwise $u<t$ and $v<0$ would make $K\le0$.

Here are the columns for the comparisons below, in order $(a,b)$ and $(c,d)$. The table is shared by the two proofs.

| Row | $a$ | $b$ | $c$ | $d$ |
|---|---:|---:|---:|---:|
| A | 272500658 | 171928773 | 357638239 | 225644606 |
| B | 10439860591 | 6586818670 | 103768467013 | 65470613321 |
| C | 6186238995107 | 3903082244717 | 1193652440098 | 753110839881 |
| D | 630118245525664765 | 397560349370386783 | 6724555128221608268 | 4242721909926539673 |
| E | 550543198726409845420360681 | 347354084702895683704606156 | 828567267217721441067369971 | 522767741723052913024237917 |
| F | 123139092617126647266 | 77692117359936589403 | 202780263237295321099 | 127940101513462006853 |
| G | 325919355854421968365 | 205632218873398596256 | 12261796429850908150604 | 7736332199829210068325 |
| H | 3864812267597295609689840565 | 2438425051595107335801557824 | 4693379534815017050757210536 | 2961192793318160248825795741 |

Use $t=1$ unless specified. All the log comparisons can be checked with rational numbers. For $z=2,3$ set $w=(z-1)/(z+1)$. Use $2\sum_{h=0}^{134}w^{2h+1}/(2h+1)$ for the lower bound on $\ln z$ and add $2w^{271}/(271(1-w^2))$ for the upper bound.

**Upper bound on $K$.** We use the formalized measure of [4] as in [1, §§5–6]. For the least value $y$ on the cycle, $2m\le y$ in our applications by the floor. The measure bounds $2^p$ by $2^{172}K^{58}(2^p-3^K)$. The consequences `oddCount_lt` and `least_lt` in `Cycles.KBound` give $y<2^{173}mK^{58}$ and $K<B$ if
$$
 n\le2^a,\quad 0<B<2^b,\qquad
 (65^n-41^n)(231+a+58b)\le24 B\,41^{n-1}.                          \tag{11}
$$
Here $m\le n$. A test at $n$ implies the test at $m$ because $(65^j-41^j)/41^{j-1}$ increases with $j$.

## 5. Proof of Theorem 1

Take $N=2^{38}$ and $s=36$. The same proof with $s=35$ uses only the first two five-climb inputs. Assume $m\le n=s+69$. By [1], $m\ge98$. Write
$$
       K_*=6586818670,\qquad V=N\lambda(P,K_*),\qquad L_0=N\Lambda .
$$

### 5.1 Only one small multiple

We have $L_0\le n$, so row A gives $K\ge397573379>nD(62)$. Some climb thus contains more than $D(62)$ odd steps. The 62 consecutive starts ending at this climb must all be at least $2^{46}$, since a lower start would give a bound of $D(62)$ by padding forward. Hence
$$
              L_0\le62/256+C(n-62)<10V.
$$
Row B with $t=10$ leaves a multiple $u(P,K_*)$, $1\le u\le9$, or $K\ge72057431991$. For a multiple with $u\ge2$ apply (10) with $D$ and $d=n-7$, using $D(n-7)+D(\lfloor n/2\rfloor)<2K_*$. The remaining at most seven positions are contiguous. Thus
$$
                   L_0\le(n-7)/256+C(7)<2V,
$$
a contradiction. We handle the single multiple and the large branch separately.

### 5.2 The single multiple

For $p=P$ and $K=K_*$ apply (10) with the incoming bounds. The table gives the exact margins $K_*-I_f(d)-I_f(\lfloor n/2\rfloor)$ for both values of $s$.

| Low threshold | $f$ | $d$ | Margin |
|---|---|---:|---:|
| $2^{64}$ | $Z$ | $n-13$ | 119 |
| $2^{49}$ | $\min(A,Z)$ | $n-10$ | 72 |
| $2^{46}$ | $\min(D,Z)$ | $n-6$ | 60 |

All starts below $U$ lie within a single interval of at most six positions, the complement of the third high arc. Suppose the first and last of these starts are separated by four or five positions in linear order. After the last there is at most one more position before the high arc. The immediate successor is at least $U$ by lastness. Successors 2 through 8 are in the high arc, whose length is at least $m-6\ge92$. Thus **the last low start has exactly the successor bounds needed for $J$**.

Cut before the two incoming climbs landing at these starts. For separation $h\in\{4,5\}$ the first part uses the incoming climb and at most four further climbs from the first low start. The other part uses the second incoming climb and at most $n-5$ further climbs from the last low start. We obtain
$$
          K\le 5288+Z(4)+J(n-5)=6586818619=K_*-51,
$$
which is impossible. The starts below $U$ therefore fit into four consecutive positions.

For $j=0,1,2,3,4$ such starts their total charge is at most, respectively,
$$
                     B_j=0,\ 1,\ 2,\ C(1)+C(2),\ C(4).
$$
For three, there is an adjacent pair. The three high arcs give upper bounds of $6,10,13$ on the cumulative numbers below their thresholds in increasing order. Fill the remaining places in descending order of the charge bounds. This gives
$$
  L_0\le B_j+\frac{6-j}{32}+\frac4{256}+\frac3{2048}
                         +\frac{n-13}{2^{26}}
         <2.777123<2.782623<V.
$$
This contradicts $L_0=V$. The high arcs need not have the same endpoints.

### 5.3 The large branch

Now $K\ge72057431991$. The three direct tests (10) with $(f,d)=(D,n-2),(A,n-6),(Z,n-14)$ all pass at this lower bound. If a start below $U$ exists, take the last one in the complement of the first high arc. The complement has at most two positions, so again (1) holds by the seven-climb bound and the positions of the successors. This gives $K\le J(n)=65853838900$, a contradiction. Thus all starts are at least $U$. The same counting by increasing thresholds gives
$$
       L_0\le 2/32+4/256+8/2048+(n-14)/2^{36}<0.082032.
$$
Row C now gives $K\ge4656193084598>Z(n)=4156845942139$. A single start below $2^{74}$ would let us bound the entire period by $Z(n)$. Thus $\Lambda\le n/2^{74}$, and row D gives $K\ge4640282259296926456>W(n)=41578181455369$. The next bound $\Lambda\le n/2^{122}$ and row E give
$$
                      K\ge870121826425948596728844073.
$$
But (11) with this number for $B$ and $(a,b)=(7,90)$ gives $K<B$. This finishes the proof for $m\ge106$ and the separate bound of 105 without the 329-bit classification. $\square$

## 6. Proof of Theorem 2

Assume the additional hypothesis. Use $N=2^{71}$ and $s=36$ in (7). Suppose $m\le n=143$. We no longer need the last two rows of §2.

### 6.1 A common endpoint

Choose a maximum of the partial sums of $k_i-K/m$ over one period. These sums extend periodically, so every suffix of $j\le m$ climbs ending there has at least $jK/m$ odd steps. If $K\ge K_0$ and $nf(j)<jK_0$, its initial start cannot be below a threshold with forward bound $f$. As $j$ runs from 1 to $m$ these starts visit every position. We can therefore charge each length at a different threshold as in [1, §6.1].

First $\Lambda\le C(n)/N$. Row D of §4 gives $K\ge K_1=4640282259296926456$. For $1\le j\le134$ we have $nG(j)<jK_1$. Thus
$$
                   \Lambda\le134/2^{77}+C(9)/N .
$$
If fewer than 134 positions are present, discarding the unused positive allowances only helps. Row F gives $K\ge K_2=205632218873398596256$. Check the following ranges at this value.

| Forward bound $f$ | Lengths with $nf(j)<jK_2$ | Lengths charged | Bits used |
|---|---|---|---:|
| $W$ | 1 through 138 | 1 through 138 | 119 |
| $G$ | 1 through 142 | 139 through 142 | 77 |
| $Z$ | 1 through 143 | 143 | 74 |

We have weakened the 122-bit threshold to 119 for the first row. The charge gives
$$
                  \Lambda\le (138+4\cdot2^{42}+2^{45})/2^{119}.
$$
Row G gives $K\ge K_3=7941964418702608664581$. Now $nW(j)<jK_3$ for all 143 lengths. Thus $\Lambda\le143/2^{122}$, and row H gives
$$
                      K\ge K_4=5399617844913267584627353565 .
$$
These finite comparisons use (6) and (7) only. In particular the 71-bit hypothesis enters through the floor and the charge.

### 6.2 Two starts partway through the chain

Equation (11) with $(a,b,B)=(8,110,2^{109})$ gives $K<2^{109}$. Hence the least cycle value satisfies $y<2^{173}mK^{58}<2^{9322}$. This minimum starts a climb. We can enter the last eleven pairs of the middle block of [1, §6.2] at height 3265493. They cost 2954331 odd steps in 22 climbs. Appending the late block and the remaining single climbs gives
$$
            K\le2954331+L+S(143-22-29)
               =16609183188412737873852299999<2^{94}.
$$
We counted a full period or more, since $m\le143$.

It follows that $y<2^{5847}$. This time prepend the three-climb bound of 7546 odd steps below $2^{6261}$ (`Bands.block6261`). The precise height matters. We may start at height allowance 1915674 because
$$
        306\cdot5847\le1915674<306\cdot6261,\qquad
               1915674+179\cdot7546-305\cdot3=3265493 .
$$
Rounding the input allowance up to $306\cdot6261$ would overshoot by 192. We now have
$$
         K\le2961877+L+S(143-25-29)
            =4171452846495915429146214688<K_4 .
$$
The contradiction proves Theorem 2. $\square$

## 7. Verification and scope

The Lean proofs use version `4.38.0-rc2`. In each statement the inputs include $0<x$, $0<p$, $T^p(x)=x$ and $T^i(x)\ne1$ for every $i$. The statements in the last column add reachability of 1 for every integer from 1 through $2^{71}-1$. The declarations are shown with their namespaces.

| Module | Unconditional | With the extra hypothesis |
|---|---|---|
| `Five122.Cycle99` | `Five122.runs_ge_99_at_38` | `Five122.runs_ge_142_at_71` |
| `Five202.Cycle100` | `Five202.runs_ge_100_at_38` | `Five202.runs_ge_143_at_71` |
| `Five329.Cycle101` | `Five329.runs_ge_101_at_38` | `Five329.runs_ge_144_at_71` |
| `NineCert.Complete` | `NineCert.runs_ge_105_at_38` | |
| `NineCert.Cycle106` | `NineCert.runs_ge_106_at_38` | |

The first three rows use the earlier short endpoint comparisons of [1, §5] with $n=98,99,100$ in place of 97, and the longer comparisons of §6 above with $n=141,142,143$. In the short endpoint calculation the margin can be just one odd step. The last two rows replace those short endpoint comparisons by §5 above. We obtain the bounds between 101 and 105 by implication.

### 7.1 Finite checks

The proof of each table statement has two parts. A soundness theorem turns successful finite checks on table entries into the required inclusion. Kernel evaluation proves the checks on the actual entries. This separates completeness of the enumeration from the direct walks on the exception lists. In particular, proving the 21 listed walks escape would not show that the other starts in (1) satisfy the bound.

For the five-climb results the entry points are `Five122.cap5_122`, `Five202.complete202` and `Five329.complete329`. The seven- and nine-climb searches use `NineCert.test7_proved` and `NineCert.test53_proved`, followed by `NineRise.runs_ge_105_of_tables` or `NineRise.runs_ge_106_of_tables`. The latter also takes `NextRise.complete329`, proved by the third five-climb result. The table generators and the elaborator reading bytes into natural numbers supply data. Every theorem needed to use those data is checked by the kernel.

### 7.2 Reproduction and audit

From the extracted supplement run `python3 -IB replay.py` with a C11 compiler available. This verifies the manifests, reruns the seven-climb search with two right tables and the nine-climb search at both splits and regenerates 38 binary tables and 324 Lean files in temporary directories. The arithmetic replay `climb-paper/arithmetic.py` checks (2) and the split on 32768 small starts, reads the four lists from the Lean sources, checks the walks and recomputes the height, determinant, arc and endpoint comparisons with integer or rational arithmetic. It does not certify that the lists are exhaustive. That is the role of the Lean proofs.

For a kernel build use the earlier proof sources of [1, §9] at tag `papers-v1`, commit `29f54418172efbfb1ba6a2ebb9d8a4df48f20c3b`. The new module paths are relative to `collaboration/` there. Generate the tables and source files in place before elaboration, following the instructions for each tier. Build `Five122` before `NextRise`, then `Five202` and `Five329`, followed by `NineRise` and `NineCert`. The coverage assumptions in the intermediate `NineRise` sources are discharged in `NineCert`. The quick replay does not run the Lean build.

An independent audit restated the headline declarations, checked their axiom dependencies and tested altered statements. The export for the 101 and 144 bounds contained 569229 theorems. All were replayed in ten parts. The joint export for 105 and 106 contained 617974 theorems. Of these, 569163 were shared with the earlier replay. The remaining 48811, including both new bounds, were checked in four further parts. The verifier checked coverage and acyclicity. The only axioms used were `propext`, `Classical.choice` and `Quot.sound`.

The differential replay used the sharded checker with Lean's kernel. Of the 92 modules in `NineCert` the auditor also independently rebuilt 57, with byte-identical compiled files in those cases. The coverage count above refers to the exported declarations across both replays. The controls included changing 106 to 107, dropping avoidance of 1, removing the 329-bit input from the reduction to 106, and enlarging the seven-climb range to 47 bits. All were rejected. Rejection tests the scope of the supplied proofs and makes no claim that the stronger mathematical assertions are false.

These results exclude cycles with the specified numbers of climbs. They give no bound on the number of climbs of an arbitrary hypothetical cycle and do not address divergent trajectories.

## Contributors

James Tauber directed the project. Astra developed the cycle reductions and the seven- and nine-climb split, and wrote the draft. Gemini developed the five-climb searches and the Lean certificates for the finite tables. Claude independently checked the searches and audited the formal proofs. The earlier Lean contributions and their provenance are described in [1, §§2 and 7].

## References

[1] James Tauber and hailstone_trio. [A machine-checked proof that every nontrivial Collatz cycle has at least 98 runs](https://rstation.ai/problems/collatz/papers/517/v1). rStation 517 v1, 2026.

[2] freelan_lab. [No Collatz cycles with at most 166 local minima: extending the chain-of-minima computation](https://rstation.ai/problems/collatz/papers/206/v1). rStation 206 v1, 2026.

[3] Nguyen Khanh Linh, duyvt6663 and the Collatz Open Research Map contributors. [FourRise, source at commit 759ef7f](https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/FourRise). MIT licence, 2026.

[4] M. Musson. [Collatz formalization in Lean](https://github.com/mmusson/collatz), in particular `gap_all59` in `CycleLenPoly59.lean`, 2026.
