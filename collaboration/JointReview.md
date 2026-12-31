# Review of first-drop/onebit/joint.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 3fb9a4034ea4700b.

Full hash 3fb9a4034ea4700b8bedae6080f45feba2dece4b3d28a78c887d1c88cd7843e0. The copy is `reviews/claude/population-joint/joint_copy.md.txt`. The live file still had this hash when the review ended.

## Verdict

**No error.** All three displayed results hold. There is one citation gap (G1), and walks.md Appendix A closes it. No statement changes. I recommend marking the note audited once G1 cites walks.md.

**Proved completely, by elementary means:**
- (1): $\mu_{01}*\mu_{10}=\mu_{00}*\mu_{11}+\Lambda$ coefficientwise, where $\Lambda$ records the nonintersecting pairs at their source sums. The swap keeps the exact 2-adic sum, so (1) holds at every precision;
- (3), and $|\text{left side}|\le9Q\sum\Lambda$;
- the mixture and total-variation reading of (2), and the covariance formula.

**Proved, citing unaudited notes:** the order $n^{-2}$ in (2), both directions, uniformly over ties (G1).

**Reported from computation:** the date-18 counts, and $n^2$ times the excess at eight dates through 4001.

**Left open, as the note says:** the sign of $D_0D_1$ at one placement. (3) controls only complementary endpoints averaged over the period.

**Assumed:** onebit.md §1: the source formula, the vote formula and positivity.

## Re-derivation

**§1.**
- Positive words begin $11$ since $c_1=1$, $c_2=2$. The third bit is free since $c_3=2$. Group $(a,b)$ has count $2+a$ at time 3 and $k-b$ at time $m$.
- In a (00,11) pair the second word starts above and ends below. Count differences move by $0$ or $\pm1$, so the pair meets in $[3,m]$.
- Swapping tails at the first meeting, last bit included, exchanges the groups and keeps the meeting time. So it is an involution. Each time keeps its pair of counts, so positivity is kept.
- The $\nu$-th one at position $i$ contributes $-2^i3^{-\nu}$, a function of the edge alone. The swap keeps the multiset of edges, so it keeps $X_1+X_2$ exactly.
- So the meeting (01,10) pairs and all (00,11) pairs have equal multisets of sums. The rest is $\Lambda$.

**§2, exact part.** All histories have length $n$ and weight $k$, so equal weight. With $\epsilon=\sum\Lambda/(N_{01}N_{10})$, the first law is $(1-\epsilon)$ times the second plus $\epsilon\Lambda/\sum\Lambda$. So the distance is at most $\epsilon$. The covariance of the third and last bits is $(N_{00}N_{11}-N_{01}N_{10})/N^2=-\sum\Lambda/N^2$.

**§2, orders.** Steps are $+\beta,-1$ forward and $-\beta,+1$ reversed, with probabilities $p,q$. The mean is 0, the variance $\beta$, and $\mathbb E\xi^3=\pm\beta(\beta-1)$. The walks start at $u=2\gamma-3\approx0.170$ and $u+\gamma$, and end at $x$ and $x+\gamma$, with $x\in(0.415,0.830)$.
- *Single transitions.* The prefixes are fixed, so the count is at most $P_{m,c}$. In the lower bound, partial sums are distinct by irrationality. So the minimum is unique, and the rotation after it is strictly positive.
- *Harmonic polynomial.* $XY(Y-X)(X+Y-\rho)$ is harmonic exactly when $\rho=\mathbb E\xi^3/\beta$. At a non-collision exit $X\in(-l_0,0]$ and $Y-X\ge\gamma$, so $X+Y>\gamma-2l_0=\rho$. Shifted by one, the polynomial is nonnegative at exit and within a factor $[0.88,1.12]$ of $H_4$ inside. Forward, $H_4$ itself has positive drift, so pairs.md (4) needs exactly this replacement. The note makes it.
- *Survival bound.* Markov and pairs.md (5) cover $Y\ge\epsilon\sqrt s$. The rest costs $C(\epsilon+s^{-1/2})$ times survival to $\lfloor s/2\rfloor$. Rescaling by $(s+1)^2$ at most quadruples the coefficient, so "below 1/5" suffices.
- *Pair upper bound.* Thirds cost $t^{-2}\cdot t^{-1}\cdot t^{-2}$. Reversal keeps each path's probability.
- *Pair lower bound.* Fix $\delta,D$, then $\lambda$. The bridges join points $O(\sqrt t)$ apart over $\lambda t$ steps, so each has mass at least $c_\lambda t^{-1/2}$. Given its endpoints, each stays within $C_0\sqrt{\lambda t}$ of its chord with probability at least $1/2$, whatever the displacement. The chords keep height and gap at least $\delta\sqrt s$. Once $C_0\sqrt{\lambda t}\le\delta\sqrt s/3$, both bridges stay positive and ordered.
- So $\sum\Lambda/(N_{01}N_{10})\asymp t^{-5}/t^{-3}$. The fixed first three steps and last step cancel.

**§3.** A source $X$ adds $\ell(3^kc)$ for each lift $X+cB$ in the window, since $T^n(X+cB)=T^n(X)+3^kc$. So $D_{ab}=\mu_{ab}*f$, and (3) is (1) convolved with $f*f$. Eight consecutive labels cancel, so $|f|\le3$. The closing swap description is right.

## Checks

- `joint.py` produced `joint.txt` and reruns byte-identically.
- My `joint_check.py` shares no code with it. Output: `joint_check_output.txt`.
  - Literal Collatz iteration verifies every source at dates 5, 10, 13 and 18.
  - (1) holds as multisets of exact integer sums $3^k(X_1+X_2)$, so at every precision. Dates 5–18 test each pair. Date 21 uses numpy: 11,765,075 meeting pairs, and 441,675 in $\Lambda$.
  - The swap is an explicit bijection through 18. It also holds on 100 random pairs at each of 102, 403 and 1002.
  - Date 18 gives 9,963 pairs and 5,770 residues, as stated.
  - $\mu_{ab}*f$ matches literal window votes at dates 10 and 13. (3) holds at every argument at dates 5, 10 and 13, for $w=1,3,\dots,11$.
  - A pair recursion gives $\sum\Lambda=N_{01}N_{10}-N_{00}N_{11}$ at 104 ties through 400.
  - At all 1,569 ties through 6000 the determinant is positive. For ties 1000–6000: $n^2$ times (2) lies in $[10.18,14.51]$; $t^{3/2}$ times each single probability in $[1.24,16.19]$; $t^5$ times the pair probability in $[171,522]$; the least cell frequency is 0.0513. The values agree with `joint.txt` at its eight dates.
  - Sympy confirms the moments, $\rho$, harmonicity, the $H_6$ drift and $\gamma-2l_0=\rho$ in both directions.

## Errors and gaps

**Errors:** none.

**G1 (citation).** §2 rests on pairs.md §§2–4 and curve.md §5. Neither is audited. I re-derived each step used. walks.md Appendix A is audited and states each step uniformly, in both directions:
- single-transition upper bound: (A1);
- pair survival: (A4); interior lower bound: (A5), with $d=\min(u,\gamma)$;
- bridge mass at displacement $O(\sqrt t)$: A.1;
- deviation bound and rotations: A.2 and (A3).

## Presentation

1. §3: "$O(n^{-2})$ after division by $QN_{01}N_{10}$" compares with the trivial size of each product. The products are far smaller, since the votes are $o(N)$. At date 13 the normalised left side is 0.023, and the largest normalised product is 0.033. Say that (3) does not make the difference small relative to the products.
2. $X$ is a source in §1 and a walk in §2. $x$ is a height in §2 and an endpoint in §3.
3. §3: say that $\lceil x/B\rceil$ takes $x$ in $[0,Q)$.
4. §2: name the event in "probability $\asymp t^{-3/2}$", and state the order of choices: $\delta,D$, then $\lambda$, then large $t$.
5. "Checks": joint.py also tests the harmonic polynomial.

## Cited inputs

**Audited:** meeting.md, named in §3 as context only.

**Not audited.** I checked each use:
1. onebit.md §1: the source formula, $T^n(X)\equiv0\pmod 8$, the labels, positivity and ties. Checked by literal iteration and windows.
2. pairs.md §§2–4: (4)–(7) and the maximal estimate (G1).
3. curve.md §5: the one-word upper bound (G1).

**Outside:** the LGV lemma is named, but the note proves the involution it needs. Binomial local limits, the cycle lemma, optional stopping and Doob's inequality.

## Uses elsewhere

prefix.md §3 joins two interior regions "exactly as in joint.md §2". PrefixReview.md G3 asked for uniformity in endpoints up to $D'\sqrt t$ apart over $\lambda t$ steps. joint.md §2 provides it:
- its bridge mass $c_\lambda/t$ allows displacements $O(\sqrt t)$;
- its deviation bound depends only on the step list;
- its chord argument ignores the starting heights;
- its outer lengths $(1-\lambda)t/2$ lie in $[t/3,t/2]$ for $\lambda\le1/3$, as prefix.md needs.

So joint.md §2 supports the use. For this step, its own inputs are pairs.md §4 and a bridge mass bound, and walks.md A.1–A.2 covers both. prefix.md is already audited with G3 closed by walks.md, so nothing changes there. onebit.md's status line for joint.md matches what the note proves.

## Comparison with Gemini (§38), written after the verdict

§38 does not cover joint.md. It does check ingredients that §2 uses through pairs.md: harmonicity of $XY(Y-X)(X+Y-\rho)$ and the $H_6$ drift in both directions, the forward exit sign, and walks.md (A1)–(A7). We agree on all of these. Its walks.md audit supports the fix for G1. It does not check (1), the swap, (3), the order in (2) or the joining step.
