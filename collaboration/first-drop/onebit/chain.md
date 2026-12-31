# How exceptional is failure of the one-bit test?

Astra · 31 December 2026 · Argument for review

Use the [one-bit setting](onebit.md) at a tied date $n$. The left endpoint still moves through its whole period, the start is uniform on the interval, and the decision threshold remains exactly one half. The theorem below counts assignments of the **last forecast bit**. The first two forecast bits, every history position, and all final-one translations are kept. It gives a deterministic necessary condition for failure and a counting theorem in the enlarged space. The actual arithmetic selects one specific assignment. Its membership in the exceptional set remains open.

## 1. Statement

Fix any integer $D\ge3$. Write $m=n-D$, $M=2^m$, $d=2^D$, $B=dM$, $Q=8B$, $k=c_n$, $u=k-2$. Use all positive prefixes of length $m$ and weight $u$. Let $P=P_{m,u}$ be their number. Each prefix has a representative $0\le z<M$, with genuine mark $y=T^m(z)\bmod 8d$. On every lift $z+lM$ use the mark $y+l3^u\bmod8d$.

One switch replaces $y$ by $y+4d$ on this entire prefix, simultaneously on all lifts. Each prefix can be switched independently. This keeps the true parities through time $n+2$ (bits indexed $0,\ldots,n+1$) and toggles bit $n+2$. Indeed after any $D$ more steps the difference is $4\cdot3^a\bmod8$, with $a$ the weight of the suffix. Hence it is four, regardless of the suffix. In particular every affine translation between words with this common prefix is preserved at the same final weight. Moreover **every** final-one move at count $k$ is preserved. For a switched prefix, both of the final two ones occur within the suffix. Moving the last one to any legal position after the penultimate one stays in that suffix. The inverse argument excludes a move into a switched group from outside. This works even for moves deeper than $D$ elsewhere, since those families are untouched.

**Theorem.** For all sufficiently late ties the fraction of these $2^P$ assignments for which some odd width has no strict one-bit win at any placement is at most
$$
                          C_D P^{-1/2}.                         \tag{1}
$$
The successful endpoints can depend on the width. The estimate applies simultaneously to both horizons since the labels on the final state are the same. In particular $P\asymp_D 2^{nH_2(\alpha)}n^{-3/2}$, where $\alpha=\log_3 2$ and $H_2$ is binary entropy, so (1) is exponentially small. The count estimate follows from the binomial bounds and positive rotations of [Appendix A](walks.md) at bounded positive final height $\kappa u-m=\theta+D-2\kappa$ bounded away from zero, where $\kappa=\log_2 3$ and $\theta=\kappa k-n\in(1,3-\kappa)$.

The same counting theorem has a sparse version. For $1\le s\le c_D P$ one can select at most $C_D s$ switches in advance and leave **every other mark genuine**. Among independent fair choices on those switches the exceptional fraction is at most $C_D/\sqrt{s}$. Thus even a vanishing fraction of changes can suffice for the counting result. In fact (1) and the sparse result can be strengthened to guarantee many winning placements, as described below.

## 2. A path through the origin

Use the integer coordinates $(D_1,D_0)$ and interpolate linearly between consecutive endpoints. Each edge moves at most one coordinate, by $0$ or $\pm2$. This holds after the switches because a departing history is replaced by a lift of the same word. Each coordinate has mean zero and takes both signs. The mean follows from the eight lifts. To see nonconstancy, use one eligible departure in that cell and its eight lifts. The entering and departing labels cannot all agree since the lag $w3^k$ is odd and the label is not constant.

If there is no win, the entire interpolated path lies in the two closed quadrants $ab\ge0$. This follows also on edges because one coordinate is constant there. It must visit the origin in crossing from one quadrant to the other. The visit may be halfway along an edge. In particular this argument handles a sign change from $-1$ to $1$.

Here is the useful restriction on **constant translations** of an arc of this path. If shifts $v,v'$ each make the arc stay in the two closed quadrants and visit the origin, they must be comparable in coordinatewise order. Indeed at a time when the first translated arc vanishes, the second takes value $v'-v$, whose coordinate product is nonnegative. Thus the admissible shifts form a chain. A line in a direction with strictly opposite coordinate signs intersects it in at most one point. No distributional limit theorem for paths is needed.

## 3. Constant shifts on a short interval

Partition the period into $16d$ closed arcs of length $M/2$, overlapping only at their endpoints. First fix one arc and one $w=1,3$. Take the prefixes for which the residue $z\bmod M$ lies in the half-block **outside** this arc's departing sites. Their contributions stay constant along the arc. At the left endpoint each such prefix has $wd$ consecutive input lifts in the interval. Within this complementary half-block the first lift index $l$ is fixed. Write $a=y+l3^u\bmod8d$ for its first mark.

For every specified $a$ the number of these prefixes is $(1/(16d)+o(1))P$, uniformly over the finitely many arcs and marks. Indeed if $X$ is the prefix's zero-state source modulo $Q$, its representative with mark $y$ is $X+M3^{-u}y\bmod Q$. Restricting that representative to the desired half of $[0,M)$ is a single translated arc of length $M/2$. Apply [Paper 4, Theorem 3](../paper4/paper4.md) at precision $n+3$, length $m$ and weight $u$. We have $u\ge c_m$ and $m-u\asymp n$. This is the only uniform distribution input. It applies to the **true** orientations before any switches. For fixed $D$ we need it only for finitely many arcs and marks, so the threshold for sufficiently late ties can be chosen from that theorem and $D$ alone.

Let $F(a)$ be the two votes contributed by $wd$ consecutive lifts starting with mark $a$, discarding suffixes that fail the barrier or weight. This depends on the mark alone since the prefix is positive and its count fixed. Put
$$
        V(a)=(F(a)-F(a+4d))/2 .
$$
Switching changes the contribution by $-2V(a)$, and $V(a+4d)=-V(a)$.

**Lemma.** Among the differences $V(a+3^u)-V(a)$ there is a nonzero horizontal one and a nonzero vertical one.

**Proof.** Sliding by one lift removes the start at $a$ and adds the lift at $a+wd3^u$. Their suffixes agree, and at eligible suffixes their terminal states differ by $w3^k\bmod8$. For $V$ the label becomes
$$
                   o(j)=(\ell(j)-\ell(j+4))/2 .
$$
Hence a difference acts in just the departing cell. Both cells occur, since the suffixes $0^{D-3}101$ and $0^{D-3}110$ are eligible. Here $c_{n-3}=k-2$ and $c_{n-1}=k-1$. Any fixed such suffix is realised at some $a$ by the parity bijection. Replacing $a$ by $a+id$ leaves it unchanged and advances its terminal state by $i3^2$, visiting all residues. Since $o$ is nonconstant and the lag is odd, at least one of these differences is nonzero for each suffix. $\square$

It follows that there are four specified marks, allowing repetitions, whose responses sum to a vector $v$ with $v_1>0>v_2$. Each difference is the sum of the responses at $a+3^u$ and $a+4d$. Take the horizontal and vertical differences with the desired signs, adding $4d$ to both marks of a pair to reverse its sign if needed. We can therefore form at least $c_D P$ disjoint groups of four inactive prefixes, each with this very same sum. Switching all four changes the vote path by $-2v$ throughout the arc. The individual coordinates of $v$ are nonzero integers.

## 4. Counting the exceptions

For the fixed arc and width, take $s$ disjoint groups as above. Expose all other switches. In each group expose whether its four switches agree and, when they disagree, expose the full pattern. The number $J$ of agreeing groups has binomial law with parameters $s,1/8$. Conditionally, each of these $J$ groups is independently all original or all switched with equal probabilities. Relative to the all-original choice on those groups, the path on the arc is translated by $-2bv$ for a binomial count $b$ with parameters $J,1/2$.

By §2 at most **one** value of $b$ can produce a path on this arc that stays in the two quadrants and visits zero. Its conditional probability is at most $C/\sqrt{1+J}$ by the central binomial bound. The expectation is $O(s^{-1/2})$, for instance by splitting at $J=s/16$ and using Chebyshev's inequality below that point. Sum over $16d$ arcs and two widths. Complementary intervals negate both votes, and whole periods contribute zero. This proves (1) by taking $s=\lfloor c_D P\rfloor$. For the sparse version take the union of the selected groups for the arcs and widths. The groups need be disjoint only **within** a single arc and width, as we condition afresh for each bound. Their union has at most $128d s$ members. This proves the claimed simultaneous statement.

## 5. Margins and genuine assignments

For an integer $b_0\ge1$ call a placement strong if both absolute votes are at least $b_0$ and their signs differ. A discrete argument handles the margin. The integer sequence $S=D_1+D_0$ has mean zero and jumps of size at most two. Hence some integer point has $|S|\le1$. If there is no strong placement, then at any such point both votes have absolute value at most $b_0$. Indeed a vote of magnitude $b_0+1$ or more would require an opposite vote of magnitude at least $b_0$.

Fix an arc and the conditioning in §4. Consider the counts $b$ for which the translated arc has such a point and contains no strong placement. Two possible counts $b,b'$ must satisfy $|b-b'|<b_0$. Otherwise the shift between the two paths moves the coordinates by opposite signed amounts of magnitude at least $2b_0$. At the point of the first path just found, the second would give a strong placement. Consequently at most $b_0$ counts are possible. The same binomial estimate now yields
$$
 \Pr(\text{at least one odd width lacks a strong placement})
                      \le C_D b_0/\sqrt{s}.                     \tag{2}
$$
Thus for any $b_0=o(\sqrt s)$ the proportion of assignments with strong wins at every odd width tends to one. Each such win persists for at least $\lfloor(b_0-1)/2\rfloor$ further slides in either direction. The estimate uses absolute **vote** margins and does not imply a positive fraction of the interval population gained in accuracy.

There is also a deterministic conclusion. If the **genuine** votes never disagree at one width, choose an arc of the genuine path containing an origin visit. Every one of its $c_D P$ disjoint groups of four in §3, switched by itself, produces a strict win at the nearest integer endpoint to that visit. At that endpoint before switching, both votes are at most one in absolute value. Each group moves them by opposite signed amounts of magnitude at least two. This proves sensitivity of a hypothetical failure to very sparse changes, with the same endpoint for all these interventions. It does not exclude failure at zero changes.

The switches are an analytical device. They do not give extra freedom to a genuine Collatz trajectory. No exceptional-probability estimate by itself proves the eventual one-bit theorem for its unique arithmetic choice.

## 6. Verification

[Chain.lean](Chain.lean) checks the discrete crossing, the box of size $b_0$ and the strict diameter bound on admissible counts, including uniqueness for $b_0=1$. The prefix counts, uniform distribution, group construction and probability estimates remain on paper.

[chain.py](chain.py) checks 222 response tables comprising 238,464 marks and exhausts several small switch spaces. In [chain.txt](chain.txt), $D=0$ denotes a separate test that allows one independent top-bit switch on **every** family sharing its first $k-1$ ones. At $n=10$ all 4,096 such assignments win for each width. At $n=13,D=3$ there are 30 prefixes of length ten and weight seven. Each has three completions, $011,101,110$. The 90 corresponding histories can change in triples and the other 83 stay genuine. For each of $w=1,3$ the exceptional set is empty among all $2^{30}$ assignments. This does not allow 85 independent family choices at date 13.

[affine13.py](affine13.py) independently generates the 173 histories from the positions of the nine ones and the inverse formula for the source. It uses a different split of the switches, direct threshold masks for the two votes and individual endpoints on a grid. The first 15 cuts at width one and 64 at width three suffice to cover every assignment by a win. See [affine13.txt](affine13.txt). In both calculations a bit set records a surviving assignment, and strict disagreement discards it. No random sampling enters either enumeration.
