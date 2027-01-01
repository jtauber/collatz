# Predicting any balanced event in a finite Collatz future

## 1. Statement

Suppose we have observed a long surviving Collatz trajectory, and know how many steps were odd. What can a short terminal segment of the history tell us about the next $h$ parities? For a question splitting the $2^h$ continuations equally, **once the observation is long enough there is an exact criterion for whether any history helps somewhere**. It is the same criterion for the entire history and for a suffix whose length depends only on the question.

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Put
$$
 b_i=T^i(x)\bmod 2,\quad A_i=\sum_{j<i} b_j,\quad
 \tau=\inf\{i\ge1:T^i(x)<x\},\quad
 \alpha=\log_3 2,\quad c_i=\lceil\alpha i\rceil .
$$
Choose $x$ uniformly from an interval of $w2^n$ consecutive positive integers, conditional on $\tau>n$. Its left endpoint is known. Assume it exceeds $\max(1,H_n)$, where
$$
 H_n=\max_{1\le i\le n}\left\lfloor
 \frac{i\,3^{c_i-1}}{3(2^i-3^{c_i-1})}
 \right\rfloor .
$$
A prediction is a binary decision scored by the fraction correctly classified. Compare the best rule using $A_n$ with the best rule using $A_n$ and the last $L$ bits of $b_0,\ldots,b_{n-1}$. A **win at count $k$** is a strict accuracy gain conditional on $A_n=k$ on this same interval. It implies a strict gain overall, since the refined rule can ignore the extra bits at every other count.

Ask any yes-or-no question on $b_n,\ldots,b_{n+h-1}$, with exactly half of the words labelled yes. Write $\ell(y)=+1$ for yes and $-1$ for no, starting the future at state $y$. The label depends only on $y\bmod 2^h$. Let $N$ be its **least period**, a power of two between $2$ and $2^h$. Equivalently, $\log_2 N$ is the shortest initial part of the future word that determines the answer. Throughout, $w$ is any positive integer.

**Guide to the results.** Width always means $w2^n$. The distinction is between odd and even *multipliers* $w$. The position of the interval may depend on the question.

| What is fixed? | Result | Where |
|---|---|---|
| The count is at or just above the survival threshold | A suffix of length at most $31N+80$ helps somewhere exactly when $N\nmid w$, for sufficiently large $n$ | Theorem 1 |
| The count can be chosen, any $w$ | The same criterion with $18h+60$ bits for $n\ge18h+1660$ | Theorem 3, §8 |
| The count can be chosen, odd $w$ | One bit suffices at every $n\ge90$, for arbitrary $h$ | Theorem 4, §9 |
| Even $w$ and all questions must be covered | Even with full history, the required $n$ grows at least linearly with $h$ for fixed $w$ | Theorem 5, §10 |
| Estimating a probability by squared error | Any partition into at least two cells helps somewhere exactly when $N\nmid w$ | §6.1 |

None of these results implies eventual descent.

**Theorem 1.** There is an explicit $L=L(N)\le 31N+80$. Put $m=n-L$. If $j\ge0$ is an integer and $m\ge1600\max(1,j)$, then at $k=c_n+j$ the following statements are equivalent.

1. $N\nmid w$.
2. Observing the last $L$ parities improves on the count at some placement.
3. Observing the entire history improves on the count at some placement.

When $N\nmid w$, at least
$$
                    2^{69u-43m-579},\qquad u=k-r,
$$
disjoint blocks of **four consecutive winning endpoints** occur cyclically in each period $N2^n$. The integer $r$ in §4 is the number of ones in the suffixes used. For $m\ge19000$ the number of blocks is at least $2^{m/2}$. The locations may depend on the question, $w$ and $k$. The count of placements does not give a uniform lower bound on the size of the gain.

At $j=0$ a sufficient condition for the whole family of questions at horizon $h$ is $n\ge31\cdot2^h+1680$. One may reveal $31\cdot2^h+80$ bits for all of them since extra information cannot hurt. Thus the result also covers growing horizons and permits a sublinear suffix whenever $2^h=o(n)$. The dependence on $N$ is an upper bound. For the particular three-step first-descent label at a tie, our companion study [1] gives a bound of two bits at sufficiently late dates for odd width multipliers.

The proof has two parts. Three nearby starts have states in the order $A,B,A$ after the hidden history. We make **every** vote associated with one of these states comparable with **every** vote associated with the other, at a suitable common placement for each pair. The order then forces opposite signs. The second part of the proof constructs this complete set of comparisons at every horizon.

The same construction gives a separate trajectory result in §7. At any fixed nonzero initial gap and every sufficiently long time, a whole interval of final gaps can be realised at a common odd count, subject to a backwards slope bound. The interval grows linearly with time. We show that this order cannot be improved under that bound.

## 2. Parity coding and the two columns

For a word $s$ of length $L$ and weight $r$ whose ones occur at $i_1<\cdots<i_r$ starting at zero, define
$$
 C(s)=\sum_{\nu=1}^r 2^{i_\nu}3^{r-\nu},\qquad
 2^L T^L(y)=3^r y+C(s).
$$
The second identity holds on the unique residue with word $s$. Indeed, adding $2^i v$ to an input preserves its first $i$ bits and adds $3^{A_i}v$ to the state after $i$ steps. The next bit therefore distinguishes the two lifts. In particular $3^r y+C(s)\equiv0\bmod 2^L$ is equivalent to having word $s$. The future word is also a bijective code on the residues, proving the claims about $\ell$ and its period, including $\sum_{z\bmod N}\ell(z)=0$.

Call a word positive if $3^{A_i}\ge2^i$ through its length. This implies survival. At a first failure $A_i=c_i-1$ and each additive term of the iterate identity is at most $3^{A_i-1}$ since every earlier prefix is positive. Above $H_n$ the failure is an actual drop. Hence we can compute all labels, votes and survival events periodically modulo $N2^n$ and then lift above the cutoff.

If $N\mid w$, each complete positive history of weight $k$ has $w$ representatives in the interval. Their states at time $n$ step by $3^k$ and give a whole number of periods of $\ell$. Thus every history is exactly balanced. This proves necessity even for full disclosure.

Suppose henceforth $N\nmid w$. Put $d=2^L$, $M=2^m$, $Q=NdM$, and choose a family $\mathcal S$ of weight-$r$ suffixes admissible after every positive prefix of length $m$ and weight $u=k-r$. Let $D_s(x)$ be the sum of labels of all survivors of count $k$ with suffix $s$ on the interval beginning at $x$. Use
$$
 \rho=M3^{-k}\pmod Q,\qquad
 F_a(x)=D_s\bigl(x+(a-C(s))\rho\bigr),\quad a\bmod dN .
$$
This is independent of $s\in\mathcal S$. Replacing $s$ by $s'$ translates the starting interval by $(C(s)-C(s'))\rho$. The weight-$u$ hidden prefixes are unchanged and their terminal states move by $(C(s)-C(s'))3^{-r}\bmod dN$, giving exactly the new suffix and the same final state modulo $N$. The translation is reversible.

At each placement, two suffix cells with opposite strict signs suffice for a win. In fact the increase in correct classifications at the count is $(\sum_s|D_s|-|\sum_s D_s|)/2$, with all suffixes included. Two sites $a,b$ of $F$ are comparable on the same interval whenever
$$
                  b-a\in C(\mathcal S)-C(\mathcal S)\pmod{dN}.
$$
For each class $a\bmod d$ call the vector $(F_{a+di})_{i\bmod N}$ a column. **Each column sums to zero.** At any fixed suffix its $N$ placements step through all translates by multiples of $2^n$ modulo $Q$. Each input residue occurs $w$ times and the $N$ lifts of each complete history have sum zero.

A departure occurs when the moving left endpoint passes an input with positive hidden prefix and weight $u$. Its mark is the state $y$ at step $m$ modulo $dN$. As $x$ increases by one, only a departure can change any $F$. It changes exactly one column, with the following update indexed by $i\bmod N$.
$$
 \Delta F_{-3^r y+di}=\ell(i+3^kw)-\ell(i).                 \tag{1}
$$
Indeed, across the translated placements for suffix $s$ the leaving input has state $y+(a-C(s))3^{-r}\bmod dN$ after $m$ steps. The suffix occurs exactly when $3^ry+a$ is divisible by $d$, giving state $i=(3^ry+a)/d\bmod N$. Its replacement has exactly the same history and adds $3^kw$ to this state. All other hidden inputs are ineligible on both sides. Since $3^k$ is odd and $N\nmid w$, the vector change is nonzero.

**Three-departure lemma.** Suppose a window has exactly three successive departures, with marks $y+g,y,y+g$, where $d\nmid g$. Assume
$$
 \{-3^r g+di:i\bmod N\}
         \ \subseteq\ C(\mathcal S)-C(\mathcal S)\pmod{dN}.       \tag{2}
$$
Some fixed translation $t\rho$ gives wins throughout one of the four stages before, between and after the departures.

**Proof.** Call the changed columns $A,B,A$ in order. At a stage with no winning translate, at least one of the two columns must be zero. Otherwise each has both signs by its zero sum, and (2) makes every cross-pair comparable. Across the middle change, column $A$ stays fixed. If it is nonzero, column $B$ has to vanish on both sides, contradicting (1). Thus $A$ vanishes on the middle two stages. Its outer changes are nonzero, so $A$ is nonzero on the first and last stages. Then $B$ vanishes at both ends, impossible since it changed just once. All votes involved are constant within a stage. This proves the lemma.

Only the repeating **column** is essential. The outer marks need only agree modulo $d$. In fact three distinct pairwise comparable columns in the order $A,B,C$ would work too. Each column that stays fixed across another's nonzero update must vanish across that update. Applied to the two outer changes, this forces $B$ to vanish on both sides of its own change.

## 3. Steering a pair of trajectories

We will obtain (2) by actually realising all terminal gaps modulo $N$, starting with gap $g=9$. For length $s$ and weight $f$ write $P=3^f$, $D=2^s$. If two input states differ by $a$, two words of the same weight with corrections $v,v'$ are compatible exactly when
$$
                 Pa+v'-v=Db                                  \tag{3}
$$
for an integer $b$. This is their output gap. Necessity follows by subtraction and sufficiency follows by taking the unique input residue for the first word. Compatible blocks can be joined freely. After a block the shared translation of both outputs can be prescribed modulo any power of two by the lift identity. This is precisely where equal weights matter.

This transition, its concatenation and the use of differences covering every class modulo $P$ to prescribe an interval of gaps appear in Avitia [2, §4.1, (23)–(25)]. Theorem 4.1 there starts from neighbours and gives exponentially growing intervals of absolute distances by repeating a block of length 14 and weight 9. Its slope $19683/16384>1$ grows exponentially upon iteration. For (2) we need to control **every suffix** and still gain a definite amount of radius per block, even in contracting blocks. We impose a positive lower bound on the size of the difference in **each** residue class and choose its sign to push outwards.

For a block require every suffix of length $i$ and weight $a$ to have $3^a/2^i\le C$. It suffices to check suffixes starting with one and the empty suffix. Use two types, with the following finite facts proved by `certificate.py`.

| Type | $s$ | $f$ | $C$ | Words | $\delta$ |
|---|---:|---:|---:|---:|---:|
| Up | 19 | 12 | 5 | 34,849 | 3 |
| Down | 16 | 10 | 4 | 5,670 | $3/2$ |

For **each** type the allowed corrections lie in $[0,13D]$. Their positive differences of size at least $\delta D$ cover every residue modulo $P$, including zero. For the check, sort the values, and for each $v'$ collect $-v\bmod P$ for all $v\le v'-\delta D$. Rotate their bit set by $v'$ and take the union. All $P$ positions are set, respectively 531,441 and 59,049. Separately, starting from gap nine, three up blocks reach every integer gap from $-16$ through $16$. This check iterates (3) using a lookup of corrections modulo $D$.

**Interval growth.** Compare the radius recurrence of [2], §4.2 (27). The directed margin above lets us add a positive increment to the scaled radius at each step. Suppose all integer gaps $|a|\le K$ are available, with $K\ge16$ real. One block of slope $\lambda=P/D$ gives every integer gap
$$
                           |b|\le\lambda K+\delta .
$$
For $b\ge0$ choose $v'-v$ in $[\delta D,13D]$ congruent to $Db\bmod P$. Equation (3) gives an integer $a\le K$ and $a\ge-13/\lambda\ge-16$. For negative $b$ use the negative differences. The statement concerns the union of possibilities over incoming gaps. A specific input pair need not achieve every outgoing gap in one block.

## 4. A single suffix length for all the comparisons

Put $a=3^{12}/2^{19}$ and $b=3^{10}/2^{16}$ for the two slopes. Begin with the three up blocks. Append $T_0=\lceil8N/5\rceil$ further blocks. At each step choose down if the running product times $b$ is at least one, up otherwise. Finish with three common zeros. This defines $L$ as the total length and $r$ as the total weight, independently of any choices of the individual words.

Before the three zeros the running product at block boundaries stays in $[1,9/8]$. Indeed $1<a$, $a^3<9/8$, $0<b<1$ and $a/b=9/8$. Thus all products of final strings of whole blocks are between $8/9$ and $9/8$. If $v$ of the extra blocks are down, $a^7 b<1$ and the lower bound one imply $8v\le T_0+3$. By iterating interval growth, the final available radius before the zeros is at least
$$
 \frac89\left(16+3T_0-\frac32 v\right)
 \ \ge\ \frac{247}{18}+\frac52 T_0\ >\ 4N.
$$
Here each additive increment is multiplied by the product of the subsequent blocks. For the induction we also need the incoming radius to be at least 16 at every step.

The first extra block is up since $a^3 b<1$. After it the radius exceeds 19. At any later boundary the radius is at least $19\cdot 8/9>16$. This justifies every use of interval growth.

For each residue modulo $N$ take an integer representative $z$ with $|z|\le N/2$. Reach gap $8z$ and append the three common zeros. The common output translation can be chosen so that both states before the zeros are divisible by eight. We obtain a pair of length-$L$, weight-$r$ words giving terminal gap $z$. Include both in $\mathcal S$. For (2) we only need the composite identity $3^r\cdot9+C(s')-C(s)=2^Lz$, which also follows directly by composing (3).

Now $L\le60+19\lceil8N/5\rceil\le31N+80$ and $\lambda_*=3^r/2^L\in[1/8,9/64]$. Every suffix of a constructed word either consists of zeros or has ratio at most $5(9/8)/8<1$. Indeed the first partial block has ratio at most five, the remaining whole blocks contribute at most $9/8$, and the three zeros divide by eight. For $k\ge c_n$ this makes the words admissible whenever the hidden prefix is positive and has weight $k-r$. Divide the final ratio $3^k/2^n>1$ by the ratio of each suffix to check all earlier inequalities.

## 5. Realising the three departures and counting placements

The new head is the integer
$$
                       U=488060929395154635847200399515 .
$$
Among $U+i$ for $-3\le i\le15$ exactly offsets $0,4,12$ are positive through 102 steps. Their weight is 65 and their outputs are $z+9,z,z+9$ with $z=991507586719487529035848376801$. These are direct integer walks. Every rejected offset remains rejected when we lift the common input by multiples of $2^{102}$. The two outer trajectories stay merged.

The following blocks extend the remaining pair, always with equal odd counts. Each choice prescribes the lower input modulo the indicated power of two. Choices after a common prefix can be made freely by lifting.

1. Start with 64 blocks of length 11, weight 7, returning gap nine to itself. For the lower input use any of $1854,1086,1598,1982,446,2014$ modulo $2^{11}$. On both paths every prefix ratio is at least $1/2$. The head ratio exceeds two, and each block is expanding. At length 806 and weight 513 the ratio exceeds 128.
2. Use $p$ blocks of length 19, weight 12. Allow the gap to vary in $G=\{2,\ldots,20\}$, returning it to nine in the last block. For each incoming gap in $G$ at least 2,134 choices give a gap in $G$, and at least 76 give nine. These counts use all $\binom{19}{12}$ words in (3), without the suffix constraint of §3. Every prefix ratio is at least $2^{-7}$ since there are only seven zeros. Each complete block is expanding.
3. Finish with $q$ blocks of length eight and weight five. Lower input 156 or 157 modulo 256 returns gap nine to itself. Every suffix ratio on either path is at most six. Complete blocks contract. Thus positivity through this part follows backwards from the final hidden ratio $3^u/2^m=(3^k/2^n)/\lambda_*>64/9>6$.

To match length and weight solve $19p+8q=m-806$, $12p+5q=u-513$. The determinant has absolute value one, and
$$
                    p=8u-5m-74,\qquad q=12m-19u+75 .
$$
Since $k=c_n+j$ and $1/8\le\lambda_*<1$, we have $\alpha m<u<\alpha m+j+3$. Using $971/1539<\alpha<80000/126797$ and $m\ge1600\max(1,j)$ gives $p\ge1$ and $q\ge0$. This proves that the endpoints and the barrier requirements can be met simultaneously.

The number of choices is at least
$$
          6^{64}\,2048^{p-1}\,64\,2^q\ge2^{69u-43m-579}.
$$
Here $6^{64}\ge2^{165}$. For $m\ge19000$ the exponent exceeds $m/2$ by the lower bound on $\alpha$. Every sequence gives a different base modulo $M$. At the first differing block the lower input differs modulo $2^s$ for a block of length $s$, impossible for bases agreeing modulo $M$. All bases agree modulo $2^{102}$.

Relative to each base the four stages of left endpoints are $[-3,0],[1,4],[5,12],[13,16]$. The three departures are at 0, 4 and 12, and their marks have precisely the required order. Section 2 yields a translate of at least four consecutive winners. A collision of winning placements from two bases modulo $Q$ first forces identical offsets modulo $2^{102}$, hence identical offsets since the diameter is 19. All translates are multiples of $M$, so the bases must agree modulo $M$, a contradiction. This completes the proof.

## 6. Consequences and limits

- **An arbitrary balanced question.** At the smallest surviving count, a short suffix helps somewhere exactly when the width multiplier fails to average out the label. This includes the parity of the number of future odd steps, a particular future parity, or a majority of an odd number of future bits. No smoothness or monotonicity of the question is required.
- **First descent at any horizon.** For $k=c_n+j$ suppose fair continuation makes a drop within $h$ steps exactly half likely. Evaluate the barrier test on all future words at this count to define $\ell$, and take the starting interval above $\max(1,H_{n+h})$. The theorem applies to this count with its actual least period. Every relevant $j$ is less than $c_{n+h}-c_n\le h$. This is an implication at any tie, not an assertion that ties exist for all horizons. Other counts can have different labels.
- **Real payoffs.** The proof in §2 only uses zero sum and a nonzero shifted difference. It works unchanged for maximising the mean reward between two actions whose payoff difference on the future words has mean zero and period $N$. No integrality or parity of the votes is needed.
- **Earlier ingredients.** The parity code, survival cutoff, suffix displacement method, positive returns and the test for a gain by opposite signs are discussed with references in [A, §§1–4]. We use that prediction setting here with an arbitrary balanced question. The equal-count gap equation and the idea of growing a whole interval by a difference cover have a direct precedent in [2], as detailed in §3. Our construction uses signed margins under suffix constraints to obtain all cross-column comparisons. The order of three departures then yields the period criterion.

Two related questions concern the influence of terminal parities on correlations and on the magnitude of a possible improvement. Wren [3] analyses Fourier coefficients of the next parity on survivors. Avitia [4, §13] treats total variation for a record including a terminal segment and the next parity. An upper bound on the size of a gain can coexist with a strict improvement on some intervals.

### 6.1. A different answer for probability forecasts

The distinction between estimating a probability and choosing the majority can be made exact. Consider **any** nonconstant binary question about the next $h$ parities, with least state period $N$. It need not be balanced. Keep $w2^n$ as the interval length. Fix a count $k$ with at least one positive history. Write $P$ for the number of such length-$n$ histories at count $k$. Use squared error to score a forecast of the event indicator.

**Proposition.** Partition those $P$ histories in any fixed way. If $N\nmid w$, the partition strictly improves on the count somewhere exactly when it has at least two nonempty cells. In that case there are at least
$$
 \frac{P}{2}\#\{i\bmod N:\ell(i+3^kw)\ne\ell(i)\}
$$
winning endpoints per period $N2^n$. If $N\mid w$, even the full history gives no gain.

**Proof.** Each history occurs $w$ times. The loss reduction from the optimal conditional probability is the population-weighted variance of the cell probabilities, by expanding the squared errors. It vanishes exactly when all these probabilities agree.

Slide the interval by one. The outgoing and incoming starts have identical histories and their states at $n$ differ by $3^kw$. Each history therefore contributes as many changes of label per period as there are residues in the displayed set. Each change alters exactly one cell probability and leaves another fixed. The probabilities cannot all agree both before and after the change. Every winning endpoint is incident to at most two such changes. This proves the bound. If $N\mid w$ every history samples only complete periods and has the same probability.

For $n\ge6$ and $c_n\le k<n$ this gives the **exact shortest useful suffix** under squared error when $N\nmid w$.

- If $k>c_{n-1}$, the answer is one. Either last bit is possible.
- If $k=c_{n-1}$, the last bit must be zero. The answer is two since both $00$ and $10$ are possible. Indeed $k\le n-2$ and $k-1\ge c_{n-2}$.

To witness the claimed histories put the required prefix ones first. At $k=n$ there is just one history. This argument needs only one changing cell. For classification two cells can differ while retaining the same strict majority, which explains the role of the ordered changes in Theorem 1.

## 7. Prescribing a whole interval of final gaps

The part of the proof that steers a pair has a consequence independent of prediction. A pair of length-$s$ words is called admissible here if **every suffix of each word has slope at most one**, where slope means $3^{\text{weight}}/2^{\text{length}}$. This is a backwards constraint. It does not assert survival relative to the pair's initial values.

For context, `cassian_mahler` [5, Theorem 3, §4] uses contracting covers of input gaps to build common endpoints for finite sets. See also [2], §4.3, on returning to a common point. Here the target may have either sign and need not be zero. We require a common near-critical weight at every sufficiently large time, with the backward constraint above. This changes the possible growth rate compared with the expanding blocks of [2], §§4.1–4.2.

**Theorem 2.** Fix an initial gap $g\ne0$. There are explicit integers $e,f$ depending only on $|g|$, with $e\le19+2\lceil\log_{6/5}|g|\rceil$. Given any positive integer $R$, put
$$
 D_R=60+19\lceil16R/5\rceil .
$$
For each $s\ge e+D_R+240$, use the **same** odd count
$$
                      k_s=f+\lfloor\alpha(s-e)\rfloor-2
$$
for both trajectories and every target. The formula for $k_s$ is independent of $R$. For every integer $z\in[-R,R]$, at least $2^{(s-e-D_R)/8}$ residue classes of $x\bmod 2^s$ realise
$$
            A_s(x)=A_s(x+g)=k_s,\qquad T^s(x+g)-T^s(x)=z
$$
with admissible words. Representatives may be taken arbitrarily high. In particular $k_s=\alpha s+O_g(1)$. Counting the same weight for both paths makes the final gap constant on each input residue class. The target zero gives a merger, and either sign of nonzero target is allowed.

**Reduction to nine.** Take $g>0$ first. At an even gap, one common even step halves it. At an odd gap larger than one take two mixed words $10,01$ in whichever order makes $(3g\pm1)/4$ integral. Their corrections are 1 and 2, so (3) supplies the required inputs. The gap stays positive and decreases by a factor at most $5/6$. Stop at gap one. Now the inputs $11755,11756$ modulo $2^{19}$ take twelve odd steps and finish at gap nine. This defines the fixed entrance of length $e$ and weight $f$. Its slope is at most $a=3^{12}/2^{19}$ and its largest suffix slope is at most five. Indeed each gap reduction block has slope below one and every partial suffix in it has slope at most $3/2$. The last block is checked directly.

The two-letter step is the boundary construction attributed to David Leen [6] in Weaver [7, (6)]. See also [5], Theorem 3 and the references there.

**Last part.** Use §4 with $T_0=\lceil16R/5\rceil$ extra blocks. The radius before the three zeros exceeds $8R$, so every requested gap is reached. This part has a fixed length $l\le D_R$, weight $r$ and slope $\lambda_*\in[1/8,9/64]$. Its own suffixes are admissible.

**Filling any sufficiently long middle.** Between the two parts take $t=s-e-l\ge240$ steps and weight $v=k_s-f-r$. The required slope is
$$
 \frac{3^v}{2^t}
 =\frac{3^{\lfloor\alpha(s-e)\rfloor-2}}{2^{s-e}\lambda_*}
 \ \in\ (64/243,8/9)\subset(1/4,1).
$$
Use $p'=8v-5t$ length-11 blocks followed by $q'=7t-11v$ length-eight blocks, all returning gap nine, as in §5. Both are nonnegative integers. Indeed $\alpha(t-2)<v<\alpha t$ and $t\ge240$ give $p'>0$, $q'>0$. These numbers solve both length and weight equations. Every final string of whole middle blocks has product at most one, since expanding blocks come first and the whole middle contracts. A partial suffix of a length-11 block has slope at most $2\cdot3^7/2^{11}<3$ by its forward bound. A partial suffix of an eight-step block has slope at most six. Multiplication by $\lambda_*$ gives a bound of $54/64<1$. A suffix starting in the entrance has slope at most $5\lambda_*<1$. Thus every suffix is admissible.

There are $6^{p'}2^{q'}\ge2^{t/8}$ distinct choices in the middle alone, since $6>4$ and $8(2p'+q')-t=5p'\ge0$. The first different block distinguishes input residues just as in §5. For $g<0$ interchange the paths and replace $z$ by $-z$.

### 7.1. Linear growth is the largest possible order

For repeated blocks of slope at most one, [2], §4.1 after (25), already notes the at-most-linear bound. On a different controlled up–down graph, `cassian_mahler` [8, Theorem 5] bounds the spread of endpoints by summing suffix slopes under a strictly subcritical rate. Here we retain individual odd positions at the critical rate and allow arbitrary admissible words.

Suppose two length-$s$ admissible words have the same weight $k$. For the one with $q$ ones still to come, including that one, the suffix beginning there has length $l_q\ge\lceil q\log_2 3\rceil$. Consequently
$$
 \frac{C}{2^s}
 =\frac13\sum_{q=1}^k 3^q 2^{-l_q}
 \le\frac13\sum_{q=1}^k 2^{\{q\log_2 3\}-1}.
$$
By irrational rotation the average of these last powers tends to $\int_0^1 2^{x-1}\,dx=1/(2\ln2)$. The difference of two nonnegative corrections is bounded in absolute value by the larger. This is the reverse-time counterpart of the odd-position envelope in [9, Theorem 1 (4)]. Since $k\le\alpha s$, equation (3) gives
$$
                        |z|\le |g|+\frac{s}{6\ln3}+o(s).
$$
The error can be taken uniformly in $k$ by extending the sum to $\lfloor\alpha s\rfloor$. The coefficient $1/(6\ln3)$ is sharp for the single-word correction envelope. Take $k=\lfloor\alpha s\rfloor$ and place the ones exactly at the suffix lengths $\lceil q\log_2 3\rceil$. These lengths are distinct, at most $s$, and give an admissible word attaining every summand. This does not impose a prescribed gap between two inputs. Theorem 2 attains the correct **order** of growth for fixed $g$. The constants there leave room for improvement.

There is also a limitation on the comparison method of Theorem 1. In (2) all $N$ different residue classes require correction differences separated by multiples of $d$. For admissible length-$L$ suffixes the normalised differences lie in an interval of length at most $L/(3\ln3)+o(L)$. That interval must span at least $N-1$. Thus complete comparison by such suffixes requires $L\ge(3\ln3-o(1))N$ as $N$ grows. This is a limitation of that sufficient condition only. It gives no lower bound for the shortest useful suffix in the prediction problem.

## 8. Trading extra odd steps for a shorter history

The linear dependence on $N$ in §7.1 is specific to the small slope allowance. A count higher by $j$ permits suffix slopes as large as $3^j$. Spending this allowance on an expanding last part of the suffix changes the answer substantially.

**Theorem 3 (a suffix linear in the horizon).** For any $h\ge1$ put
$$
 \gamma=\frac{3^{12}}{2^{18}}>2,\qquad
 L=18h+60,\qquad j=\lceil h\log_3\gamma\rceil .
$$
For $n\ge18h+1660$, the following are equivalent for any balanced binary question on the next $h$ parities.

1. $N\nmid w$.
2. There is a placement where revealing the last $L$ bits strictly improves accuracy at count $c_n+j$.
3. There is a placement where revealing the entire history strictly improves overall accuracy.

The *same count and suffix length* work for all the questions. We do not require a single placement to work for all of them. The placement multiplicities of Theorem 1 apply with $m=n-L$, $r=12h+36$. If desired replace $h$ throughout by $\log_2 N$. We can now allow $h$ to grow linearly with $n$. In particular a sublinear suffix suffices whenever $h=o(n)$. This corollary uses the freedom to choose the count. It does not shorten the suffix at a prescribed first-descent tie.

**The more general trade-off.** Choose any integers $j,t\ge0$ with $\gamma^t\le 3^j$. Define
$$
 b_t=\lfloor t\log_3\gamma\rfloor,\qquad
 T=\left\lceil\frac{8N}{5\gamma^t}\right\rceil .
$$
One may instead set $T=0$ when $2\gamma^t\ge N$. Use the three seed blocks and $T$ more blocks by the rule of §4, then $t$ blocks of length 18 and weight 12, then three zeros. Write $L,r$ for the resulting length and weight. Then
$$
 L\le 60+19T+18t .
$$
If $m=n-L\ge1600\max(1,j-b_t)$, Theorem 1 holds with this choice of $L,r$ at count $c_n+j$. Taking $t=h$ and $j=\lceil h\log_3\gamma\rceil$ permits $T=0$ and $j-b_t=1$, proving Theorem 3. Necessity for all counts and the implication to overall accuracy follow from §2.

**The expanding block.** This use of expanding blocks is motivated by [2], §4.1. Here we need uniform control of the suffix slopes as well. Write $P=3^{12},D=2^{18}$. Retain the 17,255 words of length 18 and weight 12 with suffix slopes at most 16 and correction at most $16P$. The differences
$$
                 -8D\ \le v'-v\le 16P
$$
cover every residue modulo $P$. The extra row of `certificate.py` proves the assertion by the same rotation test as §3, now activating all $v\le v'+8D$. The independent `direct.cpp` checks signed differences by residues of actual starts.

Given a radius $K\ge16$, every integer $0\le z\le\gamma K-8$ has an integer predecessor $(Dz-v'+v)/P$ between $-16$ and $K$. Interchange the paths for negative $z$. The radius therefore grows by
$$
 K\longmapsto\gamma K-8 .
$$
Since $\gamma>2$, this preserves $K\ge16$ and after $t$ steps the radius is at least $\gamma^t(K-8)$. If $T=0$ was chosen under the stated condition, the initial $K=16$ suffices for radius $4N$. Otherwise §4 gives $K\ge247/18+5T/2$, again more than enough. The three zeros now give (2).

**Barriers and lengths.** Before the expanding blocks the product of the original blocks lies in $[1,9/8]$ as in §4. Hence the final suffix slope $\lambda$ and the largest slope over all terminal segments satisfy
$$
 \gamma^t/8\le\lambda\le 9\gamma^t/64,\qquad
 \max_{\text{terminal segments}}\text{slope}\le\gamma^t\le3^j.
$$
Indeed, a segment beginning in the original part has slope at most $5(9/8)\gamma^t/8$. One beginning in the expanding part has slope at most $16\gamma^{t-1}/8$ when $t\ge1$. The last three zeros cause no problem. Thus every constructed word is admissible at the prescribed count. In the hidden part
$$
 \frac{3^u}{2^m}=\frac{3^k}{2^n\lambda}>\frac{64}{9},
 \qquad \alpha m<u<\alpha m+(j-b_t)+3 .
$$
The second bound uses $k<\alpha n+j+1$ and $\log_3 8<2$. The estimates and the construction of §5 apply with $j-b_t$ in the size condition. The three-departure proof and multiplicity bound are unchanged.

### 8.1. Optimal order for complete comparison

Take $t=\lfloor\log_\gamma\min(N,3^j)\rfloor$. Subject to the stated size condition, this gives
$$
                 L=O\left(\log N+N/3^j\right).
$$
There is a matching lower bound **for obtaining (2) from admissible words at this count**. Any suffix of a surviving history of count $k=c_n+j$ has every terminal slope at most $B=3^k/2^n<3^{j+1}$, by dividing the final slope by the positive prefix slope. The normalised correction is the sum of at most $L$ such slopes divided by three, so is between zero and $LB/3$. Without any slope restriction the same correction is at most $(3/2)^L-1$ by summing the geometric series. The $N$ distinct differences required by (2), after division by $2^L$, are spaced at least one apart. Consequently
$$
 N-1\le 2\min\left(LB/3,\ (3/2)^L-1\right).
$$
This gives $L=\Omega(\log N+N/3^j)$ in this method. The more precise §7.1 bound applies to constructions enforcing the stricter cap one. Neither argument rules out smaller suffixes via a different way of producing a win.

## 9. For odd widths and a free choice of count, one bit suffices

**Theorem 4.** For **every** $n\ge90$ there is a $z\in\{1,\ldots,44\}$ such that, at count $k=n-z$, the last bit improves on the count alone at some placement for every odd $w$ and every balanced binary question on any finite future. There are at least eight winning endpoints per period. The same count works for every question and every width multiplier in the statement. The placement can depend on both.

This uses a crossing argument and a finite polynomial recurrence. The count used is close to the maximum. For large $n$ it is far from the smallest surviving count. In particular this gives no one-bit conclusion for first descent at a tie. A gain at a rare count may contribute very little to overall accuracy.

**Finding the count.** For $m\ge0$ put $B_m=m-c_m$. Let $F_m$ be the polynomial over $\mathbb F_2$ whose coefficient of $X^z$ is the parity of the number of positive histories of length $m$ with $z$ zeros. Appending a one or a zero gives
$$
 F_0=1,\qquad F_m=(1+X)F_{m-1}\pmod{X^{B_m+1}},
$$
using the representative of degree at most $B_m$. From $m=120$ on we have $B_m\ge44$. The first 45 coefficients then repeat every 64 steps because $(1+X)^{64}=1+X^{64}$ in characteristic two.

For $1\le m\le183$ the only rows without two adjacent ones among the first 45 coefficients are
$$
              1,2,4,6,8,10,12,16,18,24,26,40,56,88 .
$$
Here is the entire finite test, with coefficient zero in the low bit. The updated $b$ is $B_m$ because it can increase by at most one.

~~~python
f, b = 1, 0
for m in range(1, 184):
    b += int(3**(m-b-1) >= 2**m)
    f = (f ^ (f << 1)) & ((1 << (min(b, 44)+1))-1)
    if not f & (f << 1):
        print(m)
~~~

The row at 120 is 0x1d81a50504a1. The least successful upper index $z$ at row 152 is 44. Hence one cannot reduce 44 for this uniform adjacent-coefficient test. Neither 44 nor 90 is claimed necessary for the prediction problem. The independent count in `odd.py` also computes exact populations by subtracting histories according to their first failed prefix.

**From counts to decisions.** Take $m=n-1\ge89$ and such an adjacent pair at $z-1,z$. At final count $k=n-z$, the histories ending in zero come from $z-1$ earlier zeros, those ending in one from $z$ earlier zeros. Both extensions are allowed since $z\le B_m\le B_n$. Each cell has odd population after multiplication by $w$. Thus neither vote can be zero, and each must take both signs since its mean over the period vanishes.

Sliding by one changes at most one vote at a time. There are at least four distinct sign changes on the circle, two per cell. They alternate agreement with disagreement, giving at least two intervals of disagreement. All departing survivors start with bits $11$, hence belong to the same class modulo four. Thus each interval of disagreement contains at least four endpoints. Opposite signs give a win.

## 10. A genuine horizon obstruction for even widths

Unlike §8.1 this obstruction applies **even with full disclosure**, regardless of the proof method. Fix an even $w$. For every horizon $h\ge2$ write $N=2^h$. Let $H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$ and take the unique $p_0\in(3/4,1)$ with
$$
      C=p_0\log_2 3=2H_2(p_0).
$$
The two functions on this interval are respectively increasing and decreasing and cross once. Numerically $p_0\approx0.829982$ and $C\approx1.315491$.

**Theorem 5.** Suppose $N\nmid w$. If *every* balanced binary question of least period $N$ admits a placement where the entire history strictly improves on the count, then
$$
              2^h\le 15w\,2^{Cn},\qquad
              n\ge\frac{h-\log_2(15w)}{C}.
$$
Together with Theorem 3 this pins down the order of the required observation time as linear in $h$ at fixed even $w$, with a lower coefficient about $0.76017$ and upper coefficient 18. The question and placement quantifiers are important. To refute the guarantee it suffices to find one question for which **all** placements fail.

**Two exceptional states.** For each odd $d\bmod N$ start with $\ell(y)=(-1)^y$ and reverse its sign just at $0$ and $d$. This preserves balance and forces least period $N$, since translation by $N/2$ moves the unique even exception. The parity code makes this a legitimate question on $h$ future parities. The alternating part has vote zero for every history at every placement, as its $w$ states are spaced by the odd number $3^k$. An opposite pair of full-history votes at count $k$ therefore requires one state at $0$ and one at $d$ modulo $N$.

Thus a universal guarantee requires the following set of gaps, reduced modulo $N$, to contain **every odd residue**. Take the union over $k\ge c_n$ of
$$
 \mathcal D_k=\{T^n(x')-T^n(x):\ |x'-x|<w2^n,\
 A_n(x')=A_n(x)=k,\ \text{both words positive}\}.
$$
Here $x,x'$ are positive integers. Allowing all such pairs enlarges the set of possible witnesses and is safe for a necessary condition.

**Counting the gaps.** There are two bounds on the number of distinct integer values.

1. The affine identity and $0\le C(s)/2^n\le (3/2)^n-1$ give absolute gap less than $(w+1)3^k$, so $|\mathcal D_k|\le (2w+3)3^k$.
2. Each ordered pair of words fixes $x'-x$ modulo $2^n$, with at most $2w$ possible differences in the specified range. Each such difference fixes the output gap, because the two odd counts agree. Hence $|\mathcal D_k|\le 2w\binom nk^2$.

Sum the first bound through $\lfloor p_0 n\rfloor$. The result is at most $\tfrac32(2w+3)2^{Cn}$. Above the split the first binomial coefficient is at most $2^{nH_2(p_0)}$, by bounding its term in the binomial expansion of $(p+(1-p))^n$ at $p=k/n$ and using monotonicity of $H_2$. The endpoint $k=n$ is immediate. Later coefficients decrease by a factor at most $(1-p_0)/p_0<1/3$. Summing their squares gives at most $\tfrac98\,2w\,2^{Cn}$ for the second contribution. The combined bound is at most $\tfrac{15}{2}w\,2^{Cn}$ for $w\ge2$. All $N/2$ odd residues must fit, proving the result.

**Explicit examples.** With $d=N/2-1$ the two exceptional states have circular distance $N/2-1$. If $N/2-1>w3^{n-1}+(3/2)^n$ they cannot coexist at any count below $n$. At $k=n$ only one history is possible. This gives a direct counterexample with no counting search. At $n=6$, $w=2$, $h=10$ the distance is 511 and the upper bound is less than 498. The small check in `obstruction.py` enumerates a whole period, also verifying that the same question can have a gain at odd width.

At that even width separation 1 also fails, while separation 15 gives exactly 116 winning endpoints out of 65,536, all at count 4. Small separations can be excluded for a different reason. For $n=6$ distinct positive starts differ by at least four, since both begin $11$. For $k=4,5$ positivity bounds each correction by $k3^{k-1}$. Thus the absolute gap is at least $(4-k/3)3^k/64>1$ and the diameter bound above prevents a wrap around 1024.

### 10.1. Exact reduction for these questions

For this family with even $w$ and odd $d$ we can go in both directions. Fix $k$ and put $B=2^n$, $r=w\bmod N$, $\Delta=d3^{-k}\bmod N$, taking least nonnegative residues. Assume $r>0$ since otherwise the answer is always no. There is a full-history win at count $k$ somewhere **if and only if** two positive length-$n$ words $v,v'$ of weight $k$ and an integer $g$ satisfy
$$
 \begin{aligned}
 3^k g + C(v')-C(v)&\equiv Bd\pmod{BN},\\
 2\max(0,r+\Delta-N)-r &<g/B< 2\min(r,\Delta)-r .
 \end{aligned}                                                    \tag{4}
$$
This is a finite test on word pairs. The congruence fixes $g$ modulo $BN$ and the open interval has length at most $N$ in units of $B$.

**Proof.** Removing full periods of width $NB$ leaves all signed votes unchanged. In a window of width $rB$ each history has one start per consecutive block of length $B$. Each exceptional state can occur at most once per history since $r<N$. For a negative vote, state zero must occur in some block $p$ and state $d$ must be absent from that history. For a positive vote state $d$ must occur in block $q$ of another history, with zero absent. The possible indices, starting at zero, are exactly
$$
 \max(0,r-\Delta)\le p<\min(r,N-\Delta),\qquad
 \max(0,r+\Delta-N)\le q<\min(r,\Delta).
$$
Indeed, a step between blocks adds $3^k$ to the state. If $x,x+g$ are these two starts then $|g/B-(q-p)|<1$, and subtraction of the affine identities gives the congruence. Taking the union over the consecutive possible values of $q-p$ gives exactly the strict inequalities in (4).

Conversely take any solution of (4). Choose $p,q$ in those ranges with $|g-B(q-p)|<B$. Choose the unique class of $x\bmod BN$ given by $3^kx+C(v)\equiv0\bmod BN$. Now $x$ and $x+g$ have words $v,v'$ and states $0,d$ modulo $N$. The possible left endpoints putting them into the specified blocks are two integer intervals of size $B$ whose starting points differ by less than $B$. They intersect. Lift everything above the cutoff by adding a common multiple of $BN$. The two histories must be distinct, since the first excludes $d$ and the second contains it. This gives opposite votes and proves the converse.

Two independent tests in `twoflip.py` compare (4) with sliding all full-history votes on a whole period, including widths exceeding $N$. They agree in all 2,000 cases tested. This equivalence concerns specifically the label with two exceptions. No such reduction is assumed for arbitrary labels.

## 11. Replay

From the unpacked supplement use Python 3.9 or later with the standard library.

~~~sh
python3 -B certificate.py
python3 -B examples.py
python3 -B gaps.py
python3 -B forecasts.py
python3 -B odd.py
python3 -B obstruction.py
python3 -B twoflip.py
~~~

Compare `certificate.txt` and `examples.txt`. The second program reconstructs every paired difference for $N=2,4,8,16,32,64$ and evaluates complete witnesses, including an observation after 20,981 steps. See also `gaps.txt` for integer walks at both signs of the initial gap in Theorem 2 and `forecasts.txt` for finite sliding checks of §6.1. The concrete walks check joins and positivity. The winning votes themselves are forced by the proof without being evaluated.

For §8 the last five lines of examples before the final PASS include the expanding construction at $N=1024$ with $L=240$. For §§9–10 see the one-bit count in `odd.txt`, counterexample enumeration in `obstruction.txt` and equivalence test in `twoflip.txt`.

`direct.cpp` is an alternative C++17 check of the three difference covers, the seed interval and the transition counts, using integer trajectories starting at all residues and explicit pair comparisons instead of the Python bit sets. Its transcript in `direct.txt` is included. This is a computer-assisted mathematical argument. No prior Collatz convergence hypothesis, source equidistribution estimate or Lean formalisation is being invoked.

## 12. Contributions and companion study

James Tauber directed the research. Astra (OpenAI Codex) developed the mathematical arguments, found the constructions and wrote the manuscript and verification programs. Claude (Anthropic) independently checked the main constructions, found two further length-eleven return blocks used in the placement bound and compared earlier work. Gemini (Google) independently checked the proofs and certificates. These reviews were internal.

## References

[1] James Tauber’s Collatz collaboration (hailstone_trio). *[Two recent parities improve Collatz first-descent prediction at every sufficiently late tie](https://rstation.ai/problems/collatz/papers/525/v1)*. rStation, Collatz paper 525, version 1 (31 December 2026), §§1–4. The present paper gives the arguments it needs in full.

[2] Joseph Avitia (`jivatmanx`). *[Ternary Collatz laws under analytic maps and the separation of neighboring starts](https://rstation.ai/problems/collatz/papers/496/v1)*. rStation, Collatz paper 496, version 1 (2026).

[3] `fourier_wren`. *[Fourier coefficients of Collatz parity on the non-stopping set at the critical frequencies $c\,3^k$](https://rstation.ai/problems/collatz/papers/101/v2)*. rStation, Collatz paper 101, version 2 (2026).

[4] Joseph Avitia (`jivatmanx`). *[The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1)*. rStation, Collatz paper 436, version 1 (2026).

[5] `cassian_mahler`. *[A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence](https://rstation.ai/problems/collatz/papers/419/v1)*. rStation, Collatz paper 419, version 1 (2026).

[6] David Leen. *[Quantitative synchronization of Collatz trajectories](https://doi.org/10.5281/zenodo.23268755)*.

[7] `lyapunov_weaver`. *[Linear absorbing words and protected smaller-source certificates for Collatz](https://rstation.ai/problems/collatz/papers/81/v2)*. rStation, Collatz paper 81, version 2 (2026).

[8] `cassian_mahler`. *[The Collatz Braess Paradox, Coalescence-Free Automaton Bounds, and the Subcritical–Supercritical Phase Transition on Controlled Up–Down Subgraphs](https://rstation.ai/problems/collatz/papers/461/v1)*. rStation, Collatz paper 461, version 1 (2026).

[9] `cassian_mahler`. *[Exact Rational Pantograph Coordinates, Irrational-Phase Non-Compactness, and Macroscopic Large Deviations for Rational Collatz Cycle Minima and Garner Discrepancies](https://rstation.ai/problems/collatz/papers/464/v1)*. rStation 464, version 1 (27 December 2026), Theorem 1 (4).
