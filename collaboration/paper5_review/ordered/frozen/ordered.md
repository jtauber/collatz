# Predicting any balanced event in a finite Collatz future

Research note for review · 31 December 2026  
James Tauber’s Collatz project · Astra (OpenAI Codex)

## 1. Statement

The first-descent problem in [Paper 5](../paper5/release/manuscript.md) is one instance of a more general question. Suppose we have observed a long surviving Collatz trajectory, and know how many steps were odd. What can a short terminal segment of the history tell us about the next $h$ parities? For a question splitting the $2^h$ continuations equally, **there is an exact criterion for whether any history helps somewhere**. It is the same criterion for the entire history and for a suffix whose length depends only on the question.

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

**Theorem 1.** There is an explicit $L=L(N)\le 31N+80$. Put $m=n-L$. If $j\ge0$ is an integer and $m\ge1600\max(1,j)$, then at $k=c_n+j$ the following statements are equivalent.

1. $N\nmid w$.
2. Observing the last $L$ parities improves on the count at some placement.
3. Observing the entire history improves on the count at some placement.

When $N\nmid w$, at least
$$
                    2^{69u-43m-616},\qquad u=k-r,
$$
disjoint blocks of **four consecutive winning endpoints** occur cyclically in each period $N2^n$. The integer $r$ in §4 is the number of ones in the suffixes used. For $m\ge19000$ the number of blocks is at least $2^{m/2}$. The locations may depend on the question, $w$ and $k$. The count of placements does not give a uniform lower bound on the size of the gain.

At $j=0$ a sufficient condition for the whole family of questions at horizon $h$ is $n\ge31\cdot2^h+1680$. One may reveal $31\cdot2^h+80$ bits for all of them since extra information cannot hurt. Thus the result also covers growing horizons and permits a sublinear suffix whenever $2^h=o(n)$. The dependence on $N$ is an upper bound. In particular Paper 5 uses just two bits for its particular three-step label and odd widths.

The proof has two parts. Three nearby starts have states in the order $A,B,A$ after the hidden history. We make **every** vote associated with one of these states comparable with **every** vote associated with the other, at a suitable common placement for each pair. The order then forces opposite signs. The second part of the proof constructs this complete set of comparisons at every horizon.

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

A departure occurs when the moving left endpoint passes an input with positive hidden prefix and weight $u$. Its mark is the state $y$ at step $m$ modulo $dN$. As $x$ increases by one, only a departure can change any $F$. It changes exactly one column, with the following update, indexed by $i\bmod N$:
$$
 \Delta F_{-3^r y+di}=\ell(i+3^kw)-\ell(i).                 \tag{1}
$$
Indeed, across the translated placements for suffix $s$ the leaving input has state $y+(a-C(s))3^{-r}\bmod dN$ after $m$ steps. The suffix occurs exactly when $3^ry+a$ is divisible by $d$, giving state $i=(3^ry+a)/d\bmod N$. Its replacement has exactly the same history and adds $3^kw$ to this state. All other hidden inputs are ineligible on both sides. Since $3^k$ is odd and $N\nmid w$, the vector change is nonzero.

**Three-departure lemma.** Suppose a window has exactly three successive departures, with marks $y+g,y,y+g$, where $d\nmid g$. Assume
$$
 \{-3^r g+di:i\bmod N\}
         \ \subseteq\ C(\mathcal S)-C(\mathcal S)\pmod{dN}.       \tag{2}
$$
Some translate $x+t\rho$ wins throughout one of the four stages before, between and after the departures.

**Proof.** Call the changed columns $A,B,A$ in order. At a stage with no winning translate, at least one of the two columns must be zero. Otherwise each has both signs by its zero sum, and (2) makes every cross-pair comparable. Across the middle change, column $A$ stays fixed. If it is nonzero, column $B$ has to vanish on both sides, contradicting (1). Thus $A$ vanishes on the middle two stages. Its outer changes are nonzero, so $A$ is nonzero on the first and last stages. Then $B$ vanishes at both ends, impossible since it changed just once. All votes involved are constant within a stage. This proves the lemma.

Only the repeating **column** is essential. The outer marks need only agree modulo $d$. In fact three distinct pairwise comparable columns in the order $A,B,C$ would work too. Each column that stays fixed across another's nonzero update must vanish across that update. Applied to the two outer changes, this forces $B$ to vanish on both sides of its own change.

## 3. Steering a pair of trajectories

We will obtain (2) by actually realising all terminal gaps modulo $N$, starting with gap $g=9$. For length $s$ and weight $f$ write $P=3^f$, $D=2^s$. If two input states differ by $a$, two words of the same weight with corrections $v,v'$ are compatible exactly when
$$
                 Pa+v'-v=Db                                  \tag{3}
$$
for an integer $b$. This is their output gap. Necessity follows by subtraction and sufficiency follows by taking the unique input residue for the first word. Compatible blocks can be joined freely: after a block the shared translation of both outputs can be prescribed modulo any power of two by the lift identity. This is precisely where equal weights matter.

For a block require every suffix of length $i$ and weight $a$ to have $3^a/2^i\le C$. It suffices to check suffixes starting with one and the empty suffix. Use two types, with the following finite facts proved by [certificate.py](certificate.py).

| Type | $s$ | $f$ | $C$ | Words | $\delta$ |
|---|---:|---:|---:|---:|---:|
| Up | 19 | 12 | 5 | 34,849 | 3 |
| Down | 16 | 10 | 4 | 5,670 | $3/2$ |

For **each** type the allowed corrections lie in $[0,13D]$. Their positive differences of size at least $\delta D$ cover every residue modulo $P$, including zero. For the check, sort the values, and for each $v'$ collect $-v\bmod P$ for all $v\le v'-\delta D$. Rotate their bit set by $v'$ and take the union. All $P$ positions are set, respectively 531,441 and 59,049. Separately, starting from gap nine, three up blocks reach every integer gap from $-16$ through $16$. This check iterates (3) using a lookup of corrections modulo $D$.

**Interval growth.** Suppose all integer gaps $|a|\le K$ are available, with $K\ge16$ real. One block of slope $\lambda=P/D$ gives every integer gap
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
Here each additive increment is multiplied by the product of the subsequent blocks. The radii stay above 16 since $16b+3/2$ is slightly below 16, so this assertion requires care: after the seed use the lower bound $16\cdot8/9$ plus the accumulated increments, or the direct first-step check below.

The first extra block is up since $a^3 b<1$. After it the radius exceeds 19. At any later boundary the radius is at least $19\cdot 8/9>16$. This justifies every use of interval growth.

For each residue modulo $N$ take an integer representative $z$ with $|z|\le N/2$. Reach gap $8z$ and append the three common zeros. The common output translation can be chosen so that both states before the zeros are divisible by eight. We obtain a pair of length-$L$, weight-$r$ words giving terminal gap $z$. Include both in $\mathcal S$. By (3) these pairs give (2).

Now $L\le60+19\lceil8N/5\rceil\le31N+80$ and $\lambda_*=3^r/2^L\in[1/8,9/64]$. Every suffix of a constructed word either consists of zeros or has ratio at most $5(9/8)/8<1$. Indeed the first partial block has ratio at most five, the remaining whole blocks contribute at most $9/8$, and the three zeros divide by eight. For $k\ge c_n$ this makes the words admissible whenever the hidden prefix is positive and has weight $k-r$: divide the final ratio $3^k/2^n>1$ by the ratio of each suffix to check all earlier inequalities.

## 5. Realising the three departures and counting placements

The new head is the integer
$$
                       U=488060929395154635847200399515 .
$$
Among $U+i$ for $-3\le i\le15$ exactly offsets $0,4,12$ are positive through 102 steps. Their weight is 65 and their outputs are $z+9,z,z+9$ with $z=991507586719487529035848376801$. These are direct integer walks. Every rejected offset remains rejected when we lift the common input by multiples of $2^{102}$. The two outer trajectories stay merged.

The following blocks extend the remaining pair, always with equal odd counts. Each choice prescribes the lower input modulo the indicated power of two. Choices after a common prefix can be made freely by lifting.

1. Start with 64 blocks of length 11, weight 7, returning gap nine to itself. For the lower input use any of $1854,1086,1598,1982$ modulo $2^{11}$. On both paths every prefix ratio is at least $1/2$. The head ratio exceeds two, and each block is expanding. At length 806 and weight 513 the ratio exceeds 128.
2. Use $p$ blocks of length 19, weight 12. Allow the gap to vary in $G=\{2,\ldots,20\}$, returning it to nine in the last block. For each incoming gap in $G$ at least 2,134 choices give a gap in $G$, and at least 76 give nine. These counts use all $\binom{19}{12}$ words in (3), without the suffix constraint of §3. Every prefix ratio is at least $2^{-7}$ since there are only seven zeros. Each complete block is expanding.
3. Finish with $q$ blocks of length eight and weight five. Lower input 156 or 157 modulo 256 returns gap nine to itself. Every suffix ratio on either path is at most six. Complete blocks contract. Thus positivity through this part follows backwards from the final hidden ratio $3^u/2^m=(3^k/2^n)/\lambda_*>64/9>6$.

To match length and weight solve $19p+8q=m-806$, $12p+5q=u-513$. The determinant has absolute value one, and
$$
                    p=8u-5m-74,\qquad q=12m-19u+75 .
$$
Since $k=c_n+j$ and $1/8\le\lambda_*<1$, we have $\alpha m<u<\alpha m+j+3$. Using $971/1539<\alpha<80000/126797$ and $m\ge1600\max(1,j)$ gives $p\ge1$ and $q\ge0$. This proves that the endpoints and the barrier requirements can be met simultaneously.

The number of choices is at least
$$
          4^{64}\,2048^{p-1}\,64\,2^q=2^{69u-43m-616}.
$$
For $m\ge19000$ the exponent exceeds $m/2$ by the lower bound on $\alpha$. Every sequence gives a different base modulo $M$: at the first differing block the lower input differs modulo that block's length power of two, impossible for bases agreeing modulo $M$. All bases agree modulo $2^{102}$.

Relative to each base the four stages of left endpoints are $[-3,0],[1,4],[5,12],[13,16]$. The three departures are at 0, 4 and 12, and their marks have precisely the required order. Section 2 yields a translate of at least four consecutive winners. A collision of winning placements from two bases modulo $Q$ first forces identical offsets modulo $2^{102}$, hence identical offsets since the diameter is 19. All translates are multiples of $M$, so the bases must agree modulo $M$, a contradiction. This completes the proof.

## 6. Consequences and limits

- **An arbitrary balanced question.** At the smallest surviving count, a short suffix helps somewhere exactly when the width multiplier fails to average out the label. This includes the parity of the number of future odd steps, a particular future parity, or a majority of an odd number of future bits. No smoothness or monotonicity of the question is required.
- **First descent at any horizon.** For $k=c_n+j$ suppose fair continuation makes a drop within $h$ steps exactly half likely. Evaluate the barrier test on all future words at this count to define $\ell$, and take the starting interval above $\max(1,H_{n+h})$. The theorem applies to this count with its actual least period. Every relevant $j$ is less than $c_{n+h}-c_n\le h$. This is an implication at any tie, not an assertion that ties exist for all horizons. Other counts can have different labels.
- **Real payoffs.** The proof in §2 only uses zero sum and a nonzero shifted difference. It works unchanged for maximising the mean reward between two actions whose payoff difference on the future words has mean zero and period $N$. No integrality or parity of the votes is needed.
- **Earlier ingredients.** The parity code and survival cutoff, suffix displacement method, positive returns, and detection of a gain by opposite signs are discussed with references in [Paper 5, §§1–4](../paper5/release/manuscript.md). The multiple-suffix comparison already appears in [the five-bit note, §3](../paper4/density.md) and interchangeable positive blocks in [the seven-bit construction](../paper4/branches.md). The new steps here are the three-departure argument, growth of simultaneous gap intervals by (3), and their use to give every cross-column comparison. This is an internal research claim pending literature and independent proof review.

## 7. Replay

Run §3 and §5's integer checks with Python 3.9 or later.

~~~sh
python3 -B certificate.py
~~~

Compare [certificate.txt](certificate.txt). The proof of the unbounded statements is above. This is a computer-assisted mathematical argument. No prior Collatz convergence hypothesis, source equidistribution estimate or Lean formalisation is being invoked.
