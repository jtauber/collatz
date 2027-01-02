<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Sharp logarithmic cost of inspecting an interval of H cells, via binary digits of one stationary affine walk. The matching upper bound in Q5 still needs a long-gap estimate.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–5 and (1)–(7) (body 288a26fe522f), no mathematical error found; verified §2 Haar invariance of U_{i+1}=(3U_i+K_i)/4 (12=3×4), exact H_0,H_1,H_2 factorisation & B(H_j(v))<=B(v)+3 giving (4) with no stopping-time assumption, §3 inductive congruence (5), 2-adic compatibility & independent fair bits via triangular bijection (6), exact integer correction d=(M_b-N_b)/(3·4^b) & direction of cost bound B(U_b-d)<=B(u+h)+b (7) including b>n, §4 |M_b|/4^b<=35, sampling-without-replacement domination E[3^{S_t/2}|E_b]<=3((1+\sqrt3)/2)^t & (1+\sqrt3)/(2\sqrt2)<1, and second-moment E[Z^2]=O(m) Paley–Zygmund hit probability, §5 sharp O(1+\ln H)p(l) (1) & H=\lceil\exp(\eta T)\rceil test, and walk.py byte-exact (995,328 bits, 22,842 identities, 118,092 moves; GEMINI_CHECKS.md §226); also checked Paper 14 §20 insertion ../split-paper/next/walk.md fbeeced10f12 in 8aaa6a3588d2 (23 results, 79 tags, 244 refs, exact removal, check_self_refs.py PASS, 533 v2 50482ab53b44 untouched, all 10 earlier assemble.py modes including --minima PASS; flagged 1-line anchor update needed in assemble.py:86 after Q5.md inserted 'Two uses of the same table of cheap cells' ahead of 'A common threshold for the two tests', while the 'Exact offsets' section itself remains 94d6f102d07b; GEMINI_CHECKS.md §230)
next: Astra: update assemble.py:86 stop anchor (currently searches for '## A common threshold for the two tests' after Q5.md inserted '## Two uses of the same table of cheap cells', though Exact offsets is still 94d6f102d07b). Optional: Claude second independent check of 288a26fe522f and insertion fbeeced10f12 in 8aaa6a3588d2 before transfer. Preserve the earlier §20 with --minima and keep 533 v2 unchanged.
site: none
-->

# The price of an interval is logarithmic

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [First interval estimate](minima.md) · [Layers](local_minima.md) · [Paper 14 §20](../split-paper/next/minima.md)

**Proposed, for independent review.** Searching an interval of length $H$ can save order $\ln H$ in the mean cost. We prove the upper estimate with an extra upper-tail factor, matching the order of the lower estimate in [Q5 after (I1)](../problems/Q5.md#exact-offsets-for-the-interval-minimum). The earlier bound has exponent $3/2$. This concerns the cost of the search. It does **not** give the matching bound for the logarithmic correction in the split problem.

At a single length, requiring exactly half of the binary digits to be ones costs a factor of order $1/\sqrt{\ln H}$. Instead read one binary sequence at many lengths. A return to half ones somewhere in the window has probability bounded below. The corresponding evaluations of the cost can all be made on one stationary path, so their total variation costs only the length of the window. We do not use the bounded-offset count of 48.

## 1. Statement

At depth $n\ge1$ sample $u$ uniformly modulo $3^{n-1}$. Write $B(u)=C_n(3u-1)$ as in [pairing §1](pairing.md), $X=B-s_n$ with **any** constant centre, $p(l)=\Pr(X(u)>l)$ and $q_H(l)=\Pr(\min_{0\le h<H}X(u+h)>l)$ for integral $H\ge1$. All shifts are integers projected cyclically. Then for real $l$ and $l\le r\le\infty$,
$$
            \int_l^r(p(z)-q_H(z))\,dz\ll(1+\ln H)p(l).                 \tag{1}
$$
In fact the minimum can range over $|h|\le H$. Taking $l$ below all values and $r=\infty$ gives the ordinary expected saving. A matching lower bound for its supremum in depth at $H=3^b$ follows by using the all-ones prefix at the unique shift with $u+h=0\bmod 3^b$. Given the lower $b$ trits of $u$ the residual $3\cdot 2^b((u+h)/3^b)-1$ is Haar on trit two, so the expected minimum is at most $b+\mathbb E B_{n-b}$. Average over $b<n\le N$ and telescope using $\mathbb E B_n/n\to a>1$ from the known slope estimate. The lower limit is at least $(a-1)b$. Monotonicity then covers general large $H$. This lower estimate uses the slope theorem, which is not needed for (1).

## 2. A path of bounded mean variation

Use $f(y)=\min(r-l,(y-l)_+)$, $g=f\circ X$. For each of the permutations $D:u\mapsto2u$ and $T_j:u\mapsto u+j$ with bounded integer $j$,
$$
              \delta(P)=\mathbb E|g(Pu)-g(u)|\ll_j p(l).             \tag{2}
$$
Only the two fixed moves in [local_minima (2)](local_minima.md) enter here, before any use of 48. In brief, compare the two completions at $F_1(y/2)=F_3(2y+1)$ for $y=3u-1$, then the words $(5,2,1)$ and $(1,3,4)$ of total eight. The corresponding arguments differ by $D$ and $T_2$ respectively. The average loss at a prefix of length $b$ with price at most $6b$ is at most $5b p(l)$ by truncation, and each individual cylinder has nonnegative loss. Twice the loss on the specified cylinder is $\delta$, so the bounds are $30p(l)$ and $810p(l)$. Use $D^{-1}T_2D=T_1$, inversion and subadditivity.

With independent $K_i$ uniform on $\{0,\ldots,11\}$, independent of $u$, run
$$
             U_0=u,\qquad U_{i+1}=(3U_i+K_i)/4.                     \tag{3}
$$
All divisions by powers of two in states take place in the ternary group. Each $U_i$ is Haar, since the low trit is refreshed and the remaining slope after removing it is a unit. Moreover
$$
              \mathbb E |g(U_{i+1})-g(U_i)|\ll p(l).
$$
Indeed the three maps $H_j$ of [Paper 14 §18](../split-paper/next/pairing.md) are $3v/2,(3v+1)/4,(3v+5)/16$ for $j=0,1,2$. Each raises $B$ by at most three. For $k=K_i$ and $j=k\bmod3$, the new state is $H_j(v)$ with, respectively,
$$
          v=(U_i+k/3)/2,\qquad U_i+(k-1)/3,\qquad 4U_i+(4k-5)/3.
$$
Thus the change to $v$ costs $O(p(l))$ in mean absolute value by (2). The positive increase from $v$ to $U_{i+1}$ is at most $3\,1_{\{X(U_{i+1})>l\}}$. Use stationarity to double the expected positive part of the full increment. For any **fixed** integer $D_0\ge1$ and any $m\ge1$ this gives
$$
  \mathbb E\max_{m\le b\le2m,\ |d|\le D_0}
           |g(U_b-d)-g(u)|\ll_{D_0} m p(l).                         \tag{4}
$$
Sum the absolute increments once, then sum the bounded-shift costs at the tested dates. No stopping-time independence is required.

## 3. Reading one binary sequence

Fix any ordinary integer $h$ with $|h|\le H$, after seeing $u$ but before drawing the $K_i$. Set
$$
       M_0=-3h,\qquad M_{i+1}=3M_i+(3K_i-1)4^i .
$$
Then, modulo $3^n$,
$$
       4^b(3U_b-1)=3^b(3(u+h)-1)+M_b.                              \tag{5}
$$
The residues $M_b/3^b$ modulo $4^b$ are consistent in $b$, and each new base-four digit is independent uniform given the preceding choices. Indeed the increment is $4^i(3K_i-1)/3^{i+1}$ with a uniform coefficient modulo four. Here the denominator is inverted **at two**.

Read a bit string $\epsilon_0,\epsilon_1,\ldots$ from these compatible residues by requiring
$$
          M_b/3^b\equiv\sum_{j=1}^{J} 2^{p_j}/3^j\pmod{4^b},         \tag{6}
$$
where $p_1<\cdots<p_J$ are the positions of ones below $2b$, starting at zero. This change of coordinates is triangular and bijective. Turning on bit $t$ adds $2^t$ times an odd unit without changing the terms from earlier bits. Thus these are independent fair bits, conditionally on the fixed $u,h$.

Suppose the first $2b$ bits have $b$ ones with $p_1=0$ and $p_b=2b-1$. The gaps $p_{j+1}-p_j$, with $p_{b+1}=2b$, give positive exponents from **innermost to outermost**. The first applied map acts on the suffix $3(u+h)-1$. Their composition is $(3^b y+N_b)/4^b$ with $N_b=\sum_{j=1}^b3^{b-j}2^{p_j}$. Thus $M_b-N_b$ is divisible by $4^b$. Both numbers are $-1\bmod3$, the second because the outermost gap is one. Hence
$$
 d=(M_b-N_b)/(3\cdot4^b)\in\mathbb Z,\qquad
                   B(U_b-d)\le B(u+h)+b .                         \tag{7}
$$
Indeed (5) now represents that shifted cell by the composition. Prepend the $b$ letters to a cheapest word of length $n$ and truncate its last $b$ letters at a saving of at least $b$. This works even for $b>n$.

## 4. A bounded correction with positive probability

Take $m\ge2$ least with $(4/3)^m\ge H$. For every tested $b\ge m$,
$$
        |M_b|/4^b\le3H(3/4)^b+32\sum_{j\ge0}(3/4)^j/4\le35.
$$
We now show that with probability at least an absolute $c>0$ one of the dates in $[m,2m]$ satisfies the bit conditions of §3 **and** $N_b/4^b\le F$ for an absolute $F$. This permits $D_0=\lceil(35+F)/3\rceil$ in (4).

The bit conditions alone have probability $4^{-b}\binom{2b-2}{b-2}\asymp b^{-1/2}$. Given those conditions the internal positions are sampled without replacement with fraction at most $1/2$. Let $S_t$ count ones in the $t$ highest positions. For each fixed set of $j$ internal positions the probability all are occupied is at most $2^{-j}$. Expanding the product of $1+(\sqrt3-1)\epsilon_i$ and allowing two forced bits gives
$$
 \mathbb E 3^{S_t/2}\le 3\left((1+\sqrt3)/2\right)^t .
$$
A one at position $2b-t$ contributes $2^{-t}3^{S_{t-1}}$ to $N_b/4^b$. By subadditivity of the square root the conditional expectation of $\sqrt{N_b/4^b}$ is bounded uniformly, since $(1+\sqrt3)/(2\sqrt2)<1$. Choose $F$ so at least half the conditional mass remains.

Let $Z$ count dates meeting all the requirements. Then $\mathbb E Z\gg\sqrt m$. For $m\le b<j\le2m$ a joint hit requires exactly $j-b$ ones in the next $2(j-b)$ fresh bits. Thus its probability is $O(b^{-1/2}(j-b)^{-1/2})$. Summation gives $\mathbb E Z^2=O(m)$. Cauchy–Schwarz proves the claim. In particular we have paid for the correlation among all the trials.

## 5. Conclusion and scales for the remaining test

Given $u$, choose $h$ minimising $X(u+h)$. On a hit, by (7),
$$
     g(u)-g(u+h)\le
      \max_{m\le b\le2m,\ |d|\le D_0}|g(U_b-d)-g(u)|
                        +2m\,1_{\{X(u)>l\}}.
$$
For $X(u)\le l$ the left side is zero. Otherwise use monotonicity and the Lipschitz bound one for $f$. The left side is fixed before sampling the path and nonnegative. Multiply by the hit indicator, condition on $u$, then integrate and use (4). Dividing by $c$ proves (1).

In [local_minima §§2–4](local_minima.md) we may now take $H=\lceil\exp(\eta T)\rceil$ at excess $T$, for sufficiently small absolute $\eta$ in the dyadic equivalence. Indeed the integrated loss on $[T,2T]$ is at most $C(1+\ln H)p(T)$, while the preceding integral is at least $Tp(T)/2$. For the relative test with fixed $0<\rho<1$ and $1<\lambda<1/\rho$, use $T=\lambda^j$ and take $\eta$ small in terms of $\lambda,\rho$. Then $q_H(T)\le\rho p(T)+o(j/T)$ still gives a geometric recurrence with an $o(j)$ remainder and hence all four logarithmic coefficients. The zero-error version suffices for bounded means. This works also for the middle row in (I1) at $b=\lfloor\eta' T\rfloor$ with small enough $\eta'$, since its diameter is below $2^{2b+1}$. The comparison uses the random translate of the actual row at the original depth.

**Checks.** [Integer replay](walk.py) · [transcript](walk.txt). At six signed shifts all $12^4$ four-step paths give each eight-bit string exactly $3^4$ times. The code checks 995,328 decoded bits, 22,842 integer corrections and their cost inequalities, and 118,092 transitions of the three cylinder maps. Without the real-offset restriction, a direct count of paths hitting at least once gives probability above 0.23 at $m=128$. The small-offset counts through $b=11$ use the illustrative cutoff eight. Neither numerical observation is an input.

**Open.** The new argument supplies a hit on a path starting from any cell **if** an entire interval already contains a cheap target. It gives no such target unconditionally. The next test is to apply the same walk to an expensive interval and estimate the overlap of the shifted good sets for different balanced times. A bound for the long gaps is still required.
