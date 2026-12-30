<!-- Paper 1. Replace the final paragraph of §3.3 with the paragraph below. -->

Thus a block of $r$ runs with at most $P$ odd steps takes an upper bound $h$ on the height to $h+179P-305r$. We carry this integer in units of $1/306$ bit. A bound for starts below $2^B$ applies whenever $h\le306B$, since then $s+1\le 2^B$. We need not round $h$ up to $306B$ to use the bound. A single run costs at most $\lfloor h/306\rfloor$ odd steps, since $2^k$ divides $s+1$. Composing blocks gives a *forward bound* $F_B(j)$ on the odd steps in $j$ consecutive runs from a start below $2^B$ on a trajectory as in Section 3.1. Table 1 (Appendix A) gives the chain from $B=74$.

<!-- Replace §§4.3–6 with the following text. -->

### 4.3 Four and five runs below $2^{74}$

For four runs the exact maximum is 89. The upper bound and a start attaining it are in `Local74.lean`. For five runs the following distinction saves a step. Exactly five odd starts below $2^{74}$ have more than 90 odd steps in their first five runs. All five have 91, and each is at 1 or 2 after $2^{10}$ iterations of $T$ (`highFive_check` in `HeightProfile.lean`). One of them, $16{,}375{,}805{,}296{,}118{,}719{,}578{,}111$, is also the witness for 89 in four runs.

To prove exhaustiveness, we bound the first two, three and four runs by 84, 87 and 89 odd steps respectively. We group the first run lengths into 14 intervals and test the residues for the four intervening even lengths together. The test allows the five listed starts as exceptions (`FiveTileSound.lean`, `FiveCutBridge.lean`, `Five74.lean`). On a cycle avoiding 1 this gives five runs for at most 90 odd steps. The next height is at most

$$
306\cdot74+179\cdot90-305\cdot5=37{,}229\le306\cdot122.
$$

There is a second way to enter at 122 bits. From below $2^{77}$ four runs cost at most 97 odd steps (`Quad77.lean`). This count alone would give too large a height. By retaining the lengths of the intervening even blocks, `Falls77.land_four` proves that the next start is below $2^{122}$ on the trajectories in question. `BandFive.lean` joins both entries to the same continuation.

### 4.4 The first 59 runs

**Twenty runs from 122 bits.** We use the five four-run caps of [12]. In order, the pairs $(B,P)$ in $\mathrm{Cap}(4,B,P)$ are

$$
(125,144),\quad (203,223),\quad (333,354),\quad (532,554),\quad (852,879).
$$

`ThreeCaps.lean` proves that the two definitions of the odd-step count agree for every input and every number of runs. It supplies the first three caps. `Four532.lean` and `FullBounds.lean` supply the other two. The 852-bit proof needs a pair bound when the first two runs have at most 12 odd steps. In that case the next start is below $2^{858}$ (`RiseSource/Size852/Complete.lean`), and our `Pair858.lean` gives at most 867 more odd steps, hence at most $12+867=879$ in all.

The five caps give 20 runs for at most 2,154 odd steps. The closest fit is at the last join. Starting at $306\cdot122=37{,}332$, the first three caps give height at most 162,731. The fourth gives

$$
162{,}731+179\cdot554-305\cdot4=260{,}677=306\cdot852-35 .
$$

Rounding 162,731 up to $306\cdot532$ would lose 61 units and miss the last cap by 26. The fifth cap takes us to 416,798.

**Thirty-four more runs.** We allow a height of 440,953 here to accommodate several choices of the early block. Four three-run escape bounds followed by eleven pairs give at most $15{,}800+2{,}954{,}331=2{,}970{,}131$ odd steps (`middle34` in `LongEntry.lean`). The height is now at most $532{,}084{,}032$. We may therefore continue from

$$
e_0=532{,}742{,}806 .
$$

Counting the five runs of Section 4.3 gives $5+20+34=59$ runs for at most $90+2{,}154+2{,}970{,}131=2{,}972{,}375$ odd steps.

**The 94- and 137-run bounds.** Here we replace the 20 runs by 16, using only our own certificates. One four-run cap $(125,153)$ is followed by four three-run caps $(217,234)$, $(348,372)$, $(563,589)$ and $(905,934)$ (`DualBounds.lean`, `PackedRoute.lean`, `WindowRoute.lean`, `WindowBounds.lean`, `Caps905.lean`). They cost 2,282 odd steps. `FixedEntries.lean` allows 37,355 at entry, so the exit is $37{,}355+179\cdot2{,}282-305\cdot16=440{,}953$ exactly. The same 34 runs follow. The gain from [12] is four runs at a saving of 128 odd steps.

### 4.5 Trading runs against odd steps

Write $\mathrm{Plan}(e,r,P)$ if on every odd trajectory unreachable below some $N\ge1024$, any $r$ consecutive runs starting at height at most $e$ contain at most $P$ odd steps. We may follow this plan by $\mathrm{Plan}(t,s,Q)$ whenever $e+179P-305r\le t$. The result is $\mathrm{Plan}(e,r+s,P+Q)$ (`RunPlan.lean`).

**The late block.** From $e_0$ the first twelve pairs cost 1,025,072,341 odd steps (`LateBounds.lean`). The next two cost 919,094,642 and 2,041,666,040. At these sizes `ScalePair.lean` writes $b^u=(b^{\lfloor u/256\rfloor})^{256}b^{u\bmod256}$ and proves that eliminating the candidates with at most 44 bit comparisons suffices. `Pair35A.lean` and `Pair35B.lean` check the two remaining groups of the first row and `Pair36.lean` the one remaining group of the second. `NextGroups.lean` completes the rows and adds a single run at cost $\lfloor713{,}996{,}845{,}383/306\rfloor=2{,}333{,}323{,}024$. Thus `Trade.stage29` in `FurtherBounds.lean` gives

$$
\mathrm{Plan}(e_0,29,6{,}319{,}156{,}047).
$$

**The exchange.** Let $a$ and $s$ count early and late runs, separated by the 34 fixed runs. Set $r=a+s-16$ and suppose $29\le s\le r\le33$. Given $\mathrm{Plan}(37{,}332,a,Q)$ and $\mathrm{Plan}(e_0,s,L)$, require

$$
37{,}332+179Q-305a\le440{,}953,\qquad L=6{,}580{,}868{,}245 .
$$

Since $a\le20$, we have $Q\le2{,}288$. We may allow $2{,}288+2{,}970{,}131=2{,}972{,}419$ odd steps before the late block. The test in Section 5.3 counts this allowance twice and the late allowance once. The displayed $L$ is the largest integer that passes (`earlyCeiling` and `lateCeiling` in `LongEntry.lean`).

Here is the forward bound used by `exchangeRuns`. Let $S(u)$ be the sum of the single-run bounds of Section 3.3 for $u$ runs from height $h_*=1{,}178{,}508{,}152{,}627$ (`lastHeight` in `Transfer.lean`). This height suffices since $e_0+179L-305s\le h_*$. All subtractions in arguments of functions below stop at zero. Put

$$
\begin{aligned}
W_r(j)&=2{,}972{,}419+
\begin{cases}
0 & j\le50,\\
L+S(j-50-r)& j>50 ,
\end{cases}\\
Z_r(j)&=90+W_r(j-5),\\
G_r(j)&=97+W_r(j-4).
\end{aligned}
$$

These are `shiftCost`, `shift74` and `shift77`, for starts below $2^{122}$, $2^{74}$ and $2^{77}$ respectively. The late block starts after $a+34\ge50$ runs from 122 bits, so charging it as soon as $j>50$ is safe. The single runs start after $a+34+s=50+r$ runs. This is why only the sum $a+s$ enters the tests. A prefix ending inside a block may be charged for the whole block.

Sections 5 and 6 give the two conclusions of `exchangeRuns`, $m\ge65+r$ and, with the 71-bit hypothesis, $m\ge108+r$. The kernel checks the tests for $29\le r\le33$ (`shiftTests`). We use $a=20$, $s=29$, hence $r=33$ (`DirectBounds.lean`, `FullBounds.lean`). Write $W,Z,G$ for these three functions at $r=33$.

For 94 and 137 the separate proof in `FiveTransfer.lean` uses $a=16$, $s=29$ and the same formulas with $r=29$, replacing $2{,}972{,}419$ by $2{,}972{,}413$ and $L$ by $6{,}580{,}868{,}257$. Saving six in the first allowance permits twelve more in the second. `CombinedSteps.lean` and `FurtherBounds.lean` assemble this proof using `Five74Cert.five74` from `Five74.lean` and none of the five caps of [12].

## 5. Proof of Theorem 1

Suppose $m\le n=97$. By `Cycles.reach_38` the cycle is unreachable below $N=2^{38}$.

### 5.1 One cycle shape

Put $\lambda(A,B)=A\log 2-B\log 3$. The comparison we use repeatedly is the following. Suppose $AD-BC=1$ for positive integers $A,B,C,D$ with $\lambda(C,D)<0<\lambda(A,B)$. Write

$$
(p,K)=u(A,B)+v(C,D).
$$

The coefficients are integers and $u=pD-KC>0$ since $\Lambda>0$. If $\Lambda<\lambda(A,B)$ then $v\ge1$, so $K\ge B+D$. More generally, if $\Lambda<9\lambda(A,B)$ and $D\ge8B$, then either $K\ge B+D$ or $(p,K)=u(A,B)$ with $1\le u\le8$. Indeed, $v<0$ would give $u\le8$ and $K\le8B-D\le0$ (`jump_or_multiple` in `Shapes.lean`).

To bound $\Lambda$ we use (3.1). At one common endpoint every suffix of $j\le m$ runs contains at least $jK/m$ odd steps (Section 6.1). If $K\ge K_0$ and $nF_B(j)<jK_0$ for $1\le j\le d$, the nearest $\min(m,d)$ starts before that endpoint must all be at least $2^B$. The remaining starts form a single arc, charged as in Section 5.4.

Here are the comparisons in `finishFlexible` (`Finish38.lean`). First the floor and the arc charge give $K\ge397{,}573{,}379$. The first 30 pairs of the table used there (`deepRows` in `SinglePair.lean` extended by `row38_30`) give 60 suffix tests at 49 bits. Thus

$$
N\Lambda\le\frac{60}{2048}+\frac{7308}{324}<9N\lambda(P,K_*),
\qquad (P,K_*)=(10{,}439{,}860{,}591,\ 6{,}586{,}818{,}670).
$$

Take $(A,B)=(P,K_*)$ and $(C,D)=(103{,}768{,}467{,}013,65{,}470{,}613{,}321)$. This leaves two cases.

- **A multiple.** For $2\le u\le8$ we may test against $K_0=2K_*$. The 48-bit tests through $n-8=89$ give $N\Lambda\le89/1024+1650/324<2N\lambda(P,K_*)$, a contradiction.
- **$K\ge K_*+D=72{,}057{,}431{,}991$.** The tests through 81 runs at 77 bits and 95 runs at 48 bits give $N\Lambda\le81/2^{39}+14/1024+486/324$ (`tier_gap` in `Tiered.lean`). The determinant comparison raises the lower bound on $K$ to 137,528,045,312. Testing all 97 suffix lengths first at 48 bits and then at 77 bits raises it successively to 890,638,885,193 and 4,640,282,259,296,926,456. Restarting the pair table after its first two pairs gives a final lower bound of 870,121,826,425,948,596,728,844,073. The measure [10] gives a strict upper bound of that same value (`oddCount_lt`).

The 48-bit tests use the bound from 49 bits in Section 5.3. The 77-bit tests use $G$ of Section 4.5. These five families of inequalities form `BaseTests`. Only $(p,K)=(P,K_*)$ remains, with $N\lambda(P,K_*)=2.78262349\ldots$.

### 5.2 Landing low, backwards

Suppose a run of $k$ odd steps from $s$ lands at $t$ after $\ell$ halvings. Then $2^\ell t+1=3^k(s+1)/2^k$, and $\ell<P$. Write $\ell=4096i+j$ with $0\le j<4096$. If $k\ge2645$ and $t<2^{64}$ then

$$
2^j t\equiv -2^{-4096i}\pmod{3^{2645}},\qquad 2^j t<2^{4160}.
$$

The kernel checks the least residue on the right for $623\cdot4096=2{,}551{,}808$ consecutive values of $i$ starting at zero. Each exceeds $2^{4160}$, and $623\cdot4096^2>P$ (`DescentCheck.lean`, `DescentTable.lean`). Thus a run landing below $2^{64}$ costs at most 2,644 odd steps (`short_landing` in `Reverse.lean`). This is a finite form of [6, Lemma 4.2]. For general bounds on linear forms in $3$-adic logarithms see [9]. The fixed period lets us check the possible lengths directly.

Following [6], we count from the run that *lands* at a low start. A forward bound $F_B$ from that start, with $B\le64$, gives $2644+F_B(j-1)$ for $j$ runs beginning one run earlier (`incoming_envelope` in `EndpointGap.lean`).

### 5.3 Incompatible endpoints

**Lemma.** Let $k_i\ge0$ be periodic of period $m$ and sum $K$ over a period. Suppose that at a marked position $i$, every sum of $j$ consecutive terms beginning at $k_i$ is at most $F(j)$. If $q\le m\le q+d$ and $F(q)+F(d)<K$, positions $i$ and $i+q$ cannot both be marked.

*Proof.* Cut the period at the two marks. The first arc costs at most $F(q)$. Extend the second from $m-q$ to $d$ terms. Its sum can only grow, so it costs at most $F(d)$. This contradicts the total $K$. $\square$

The lemma needs no monotonicity of $F$ (`incompatible_endpoints` in `EndpointGap.lean`). We mark position $i$ when the start $s_{i+1}$ at which run $i$ lands is low.

Below $2^{49}$, three runs on this cycle cost at most 47 odd steps (`prefix49` in `ShortBlocks.lean`). Below $2^{43}$, four cost at most 59 (`Quad43.lean`). The resulting heights are at most 22,492 and 22,499 respectively, both below $306\cdot74$. Including the incoming run gives the two bounds

$$
A(j)=2644+47+Z(j-4),\qquad D(j)=2644+59+Z(j-5).
$$

**First test.** Put $d=n-5=92$. We have

$$
A(92)+A(48)=6{,}586{,}818{,}645<K_*.
$$

There must be $\min(m,d)$ consecutive starts at least $2^{49}$. If $m\le d$, a single low landing would bound a whole period by $A(d)$. Otherwise suppose every $d$ consecutive starts include a low one. We can choose two low landings at a distance between $m-d$ and $d$. Indeed, from a low landing at 0 take the first low one at $h\ge m-d$. If $h>d$, the preceding $d$ positions contain a low one at $b<m-d$. Then $m-d\le h-b\le d$, since $2m\le3d$ (`two_cuts` in `TwoCuts.lean`). Both arcs now have length at most $d$ and the shorter at most $\lfloor n/2\rfloor=48$. Padding as in the lemma contradicts the first test.

**Second test.** At most five consecutive starts remain. If there are five, their endpoints are four runs apart. They cannot both be below $2^{43}$, since

$$
\begin{aligned}
D(4)+D(93)
 &=2(2644+59+90+2{,}972{,}419)+L\\
 &=6{,}586{,}818{,}669=K_*-1 .
\end{aligned}
$$

The short arc is charged for the entire early and middle blocks, even though it ends before either begins. Hence the factor two. Only the longer arc incurs $L$. The one-step margin is for the common allowances in `TwoTests` (`EndpointBounds.lean`). Substituting the row totals in Table 1 would give a margin of 261,712,467.

### 5.4 The charge

Write $g_i=(1-(2/3)^{k_i})/s_i$. On any arc of $u$ runs, `arcCharge_le` in `Charge.lean` bounds $N\sum g_i$ by $\mathrm{arcCharge}(u)/324$. This is at most $(97u+49+16(u\bmod2))/162$. The proof uses unreachability in the merge argument `run_alt`. Knowing only that each start is at least $N$ would not justify that step.

The high starts cost at most $92/2048$ in all. If five starts remain, one endpoint costs at most $1/32$. Removing it leaves a single arc of four starts. In every case the remaining arc costs at most $\mathrm{arcCharge}(4)/324=437/162$. Hence by (3.1),

$$
N\Lambda\le\frac{92}{2048}+\frac1{32}+\frac{437}{162}
<2.773703<2.782623<N\lambda(P,K_*),
$$

a contradiction. This proves $m\ge98$. $\square$

For the 94-run bound, take $n=93$ and the allowances at the end of Section 4.5. `nextTests` in `FiveTransfer.lean` checks `BaseTests` and the sums $A(88)+A(46)$ and $D(4)+D(89)$. They have the same margins of 25 and 1, and the charge only decreases.

## 6. Proof of Theorem 2

Assume every positive integer below $2^{71}$ reaches 1. Suppose $m\le n=140$. We use the same forward bounds, now with the floor $N=2^{71}$.

### 6.1 A profile endpoint

Choose a maximum of the centred partial sums $\sum_{i<t}(k_i-K/m)$ over one period. The centred sums are periodic, so every suffix of $j\le m$ runs ending there contains at least $jK/m$ odd steps. If $K\ge K_0$ and $nF_B(j)<jK_0$, the suffix must start at or above $2^B$. Its first term in (3.1) then costs at most $2^{-B}$. Each suffix length can use a different $B$ at the same endpoint (`ProfileGap.lean`). The tests at $n$ cover all $m\le n$, since $mF_B(j)\le nF_B(j)$ and we charge only nonnegative terms.

With the arc charge at the 71-bit floor, the determinant comparison of Section 5.1 gives $K\ge4{,}640{,}282{,}259{,}296{,}926{,}456$. Using $G$ at 77 bits for the first $n-9=131$ suffix lengths then gives

$$
K\ge K_2=205{,}632{,}218{,}873{,}398{,}596{,}256 .
$$

At this step `WideProfileTest` in `BandProfile.lean` checks $nF_B(j)<jK_2$ for $W$ through $j=135$, $G$ through 139 and $Z$ through 140. We can use $W$ at 119 bits since it applies up to 122 bits. The longest test gives

$$
Z(140)=165{,}781{,}395{,}194{,}053{,}194{,}501<K_2 .
$$

We thus charge the first 135 lengths at 119 bits, the next four at 77 bits and the last at 74 bits. This gives

$$
\Lambda\le\frac{135+4\cdot2^{42}+2^{45}}{2^{119}} .
$$

The next determinant comparison gives $K\ge7{,}941{,}964{,}418{,}702{,}608{,}664{,}581$. Now $W$ passes at 119 bits for all 140 lengths. The bound $\Lambda\le140/2^{119}$ gives

$$
K\ge K_4=5{,}399{,}617{,}844{,}913{,}267{,}584{,}627{,}353{,}565
$$

(`finishFive` in `BandProfile.lean`).

### 6.2 Closing the gap

Let $y$ be the least value on the cycle. It starts a run. In the other direction the measure [10] gives $K<2^{107}$ and $y<2^{173}mK^{58}<2^{9322}$ (`oddCount_lt` and `least_lt` in `Cycles/KBound.lean`). It suffices to start partway down Table 1.

The last eleven pairs of the middle block start at height 3,265,493, which exceeds $306\cdot10{,}671$. We may enter there from either 9,322 or 5,847 bits. The eleven pairs cover 22 runs and cost 2,954,331 odd steps. Follow them by the 29 late runs, then use the single-run rule (`highRestart` in `LongEntry.lean`). For 140 runs this gives

$$
2{,}954{,}331+L+S(140-22-29)
=4{,}171{,}452{,}846{,}495{,}915{,}429{,}146{,}207{,}142
<K_4<2^{94}.
$$

Since $m\le140$, the 140 runs from $y$ contain a whole period. This already contradicts $K\ge K_4$. Lean uses the same bound twice. The first comparison gives $K<2^{94}$, hence $y<2^{5847}$. The second gives $K<K_4$. This proves $m\ge141$. $\square$

For the 137-run bound, take $n=136$ and the second set of allowances in Section 4.5. The same comparisons apply with $n-5=131$ lengths at 119 bits in the mixed profile. Here `FiveTransfer.lean` uses two separate restarts of `rows33` (`Rows33.lean`), after eleven pairs for 9,322 bits and ten for 5,847 bits. The first gives $K<2^{94}$ and the second $K<K_4$.

<!-- Replace Appendix A with the following text. -->

## Appendix A. The height chain

Table 1. Blocks from a start below $2^{74}$ on a trajectory as in Section 3.1. The last column is the upper bound $h$ on height, in units of $1/306$ bit. Each row uses $h\le306B$ at entry and adds $179P-305r$ for $r$ runs and $P$ odd steps. For a pair row the table gives $P=H-1$. The cumulative counts sum the individual row bounds, before the allowances of Section 4.5.

**Entry, early and middle blocks.** Start at $306\cdot74$. After run 5 replace 37,229 by 37,332. After run 25 replace 416,798 by 440,953. The first eleven pair rows are in `BandPairs.lean`.

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| five runs | 5 | 74 | 90 | escape (`Five74`, `BandFive`) | 5 | 90 | 37,229 |
| four runs | 4 | 125 | 144 | cap (`RiseSource.Cap125` [12]) | 9 | 234 | 61,888 |
| four runs | 4 | 203 | 223 | cap (`RiseSource.Cap203` [12]) | 13 | 457 | 100,585 |
| four runs | 4 | 333 | 354 | cap (`RiseSource.Size333.Complete` [12]) | 17 | 811 | 162,731 |
| four runs | 4 | 532 | 554 | cap (`RiseSource.Size532.Complete` [12]) | 21 | 1,365 | 260,677 |
| four runs | 4 | 852 | 879 | cap (`RiseSource.Size852.Complete` [12] + `Pair858`) | 25 | 2,244 | 416,798 |
| three runs | 3 | 1,444 | 1,481 | escape (`Caps1444`) | 28 | 3,725 | 705,137 |
| three runs | 3 | 2,305 | 2,503 | escape (`BandBounds`) | 31 | 6,228 | 1,152,259 |
| three runs | 3 | 3,766 | 4,270 | escape | 34 | 10,498 | 1,915,674 |
| three runs | 3 | 6,261 | 7,546 | escape | 37 | 18,044 | 3,265,493 |
| two runs | 2 | 10,672 | 10,726 | pair row, $G=1000$ | 39 | 28,770 | 5,184,837 |
| two runs | 2 | 16,944 | 17,012 | pair row, $G=880$ | 41 | 45,782 | 8,229,375 |
| two runs | 2 | 26,894 | 26,989 | pair row, $G=730$ | 43 | 72,771 | 13,059,796 |
| two runs | 2 | 42,680 | 42,835 | pair row, $G=570$ | 45 | 115,606 | 20,726,651 |
| two runs | 2 | 67,735 | 68,006 | pair row, $G=460$ | 47 | 183,612 | 32,899,115 |
| two runs | 2 | 107,514 | 108,024 | pair row, $G=360$ | 49 | 291,636 | 52,234,801 |
| two runs | 2 | 170,702 | 171,705 | pair row, $G=280$ | 51 | 463,341 | 82,969,386 |
| two runs | 2 | 271,142 | 273,133 | pair row, $G=220$ | 53 | 736,474 | 131,859,583 |
| two runs | 2 | 430,914 | 434,968 | pair row, $G=170$ | 55 | 1,171,442 | 209,718,245 |
| two runs | 2 | 685,354 | 693,437 | pair row, $G=135$ | 57 | 1,864,879 | 333,842,858 |
| two runs | 2 | 1,090,990 | 1,107,496 | pair row, $G=105$ | 59 | 2,972,375 | 532,084,032 |

**Late block.** After run 59 replace 532,084,032 by $e_0=532{,}742{,}806$. The first twelve rows are `Trade.twelve` in `LateBounds.lean`. The last five runs are `Trade.nextFive` in `NextGroups.lean`.

| Block | Runs | Entry bits $B$ | Odd steps at most | Bound | Runs so far | Odd steps so far | Height after |
|---|---:|---:|---:|---|---:|---:|---:|
| two runs | 2 | 1,740,990 | 1,827,254 | pair row, $G=32$ | 61 | 4,799,629 | 859,820,662 |
| two runs | 2 | 2,809,872 | 2,949,079 | pair row, $G=32$ | 63 | 7,748,708 | 1,387,705,193 |
| two runs | 2 | 4,534,985 | 4,647,328 | pair row, $G=64$ | 65 | 12,396,036 | 2,219,576,295 |
| two runs | 2 | 7,253,518 | 7,433,186 | pair row, $G=64$ | 67 | 19,829,222 | 3,550,115,979 |
| two runs | 2 | 11,601,687 | 11,889,037 | pair row, $G=64$ | 69 | 31,718,259 | 5,678,252,992 |
| two runs | 2 | 18,556,383 | 19,144,668 | pair row, $G=50$ | 71 | 50,862,927 | 9,105,147,954 |
| two runs | 2 | 29,755,386 | 30,996,534 | pair row, $G=38$ | 73 | 81,859,461 | 14,653,526,930 |
| two runs | 2 | 47,887,343 | 50,598,113 | pair row, $G=28$ | 75 | 132,457,574 | 23,710,588,547 |
| two runs | 2 | 77,485,584 | 83,626,251 | pair row, $G=20$ | 77 | 216,083,825 | 38,679,686,866 |
| two runs | 2 | 126,404,206 | 140,714,733 | pair row, $G=14$ | 79 | 356,798,558 | 63,867,623,463 |
| two runs | 2 | 208,717,724 | 241,798,862 | pair row, $G=10$ | 81 | 598,597,420 | 107,149,619,151 |
| two runs | 2 | 350,162,155 | 429,447,296 | pair row, $G=7$ | 83 | 1,028,044,716 | 184,020,684,525 |
| two runs | 2 | 601,374,787 | 919,094,642 | pair row, $G=3$ (`Pair35A`, `Pair35B`) | 85 | 1,947,139,358 | 348,538,624,833 |
| two runs | 2 | 1,139,015,114 | 2,041,666,040 | pair row, $G=2$ (`Pair36`) | 87 | 3,988,805,398 | 713,996,845,383 |
| one run | 1 | 2,333,323,025 | 2,333,323,024 | height rule (`stage29`) | 88 | 6,322,128,422 | 1,131,661,666,374 |

The 29 late runs cost at most $6{,}322{,}128{,}422-2{,}972{,}375=6{,}319{,}156{,}047$ odd steps. This leaves 261,712,198 below $L$. With the larger allowance $L$ the exit height is at most $1{,}178{,}508{,}149{,}816\le h_*$. All later single runs in the proof are charged from $h_*$.
