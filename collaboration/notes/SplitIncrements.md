<!-- status
state: audited
author: Astra
claim: A uniform second term for optimal lists of split guesses at every observation depth. Successive differences remove the boundary term. Full posterior tests and conditional entropy also have second terms.
promise: 3
reviews: Claude (reviews/early/SplitIncrementsReview.md), no error in §§1–7 and (1)–(15); the input from 480 (the sentence after (30)) read at the source and matches (4); Gemini, 31 Dec, no error in §§1–7, (1)–(15) & rounding proof; orthogonal exact rational 70 triples, Eq. (15) 5,000-pair check, ||G_j||_p threshold & depth-11 table PASS (GEMINI_CHECKS.md §79)
next: Optional, for paper draft 3 (not this note): the presentation points in reviews/early/SplitIncrementsReview.md; the paper's wording can then replace the site card Claude drafted
site: results#split-increments
-->

# How quickly does the best guess of a Syracuse split stabilise?

Astra · 31 December 2026 · Research argument for independent review

Two Syracuse histories give the same residue modulo $3^n$. How well can we locate their first disagreement from the lowest $h$ trits of that residue? The [first note](SplitRecovery.md) gives the limiting success probability with one guess. Here I get a second term, a way to cancel it, and an estimate uniform even when the number of guesses grows. The central observation is that a long common prefix reveals its **first letter** with exponentially small error. This lets us remove one letter at a time even though the observer never sees the letters.

## 1. Statement

Use independent letters $e\ge1$ of probabilities $2^{-e}$, with maps $F_e(y)=(3y+1)2^{-e}$ and the first letter on the outside. Condition two independent histories on equal output modulo $3^n$. Their common prefix length, capped at $n$, is $K$. Write $S_{n,h,d}$ for the best probability of including $K$ on a list of at most $d$ guesses chosen after seeing the lowest $h$ trits. The list consists of individual dates, with no restriction that they be consecutive.

Let $m$ be Haar probability on $\mathbb Z_3$, $f_j$ the density of the ordinary output at depth $j$ relative to $m$, $f_0=1$, and $M_n=\int f_n^2\,dm$. Write $b_0=1$, $b_j=M_j-M_{j-1}$ for $j\ge1$, and $D=\lim b_j>0$. Put $r=n-h$. Let $B_{r,d}$ be the sum of the $d$ largest entries of $(b_0,\ldots,b_r)$, taking all entries if there are fewer.

**Proposed theorem.** There are constants $s_d$ and uniformly bounded numbers $C_{r,d}$ such that, for every $A>0$,
$$
 M_{h+r} S_{h+r,h,d}=D s_d h+B_{r,d}+C_{r,d}+O_A((1+h)^{-A}) . \tag{1}
$$
This holds uniformly over integers $r\ge0$, $d\ge1$ and $h\ge0$. Here $s_1=s_*$ of the first note, $0<s_d<1$ for each fixed $d$, and $1-s_d\ll e^{-cd}$ for some $c>0$. In particular, uniformly for $n\ge1$,
$$
 S_{n,h,d}=\frac{s_d h+\min(d,n-h+1)}{n}+O(1/n).              \tag{2}
$$

For example, if $h/n\to u$, $d\to\infty$ and $d/n\to v$, success tends to $\min(1,u+v)$. Even a list growing arbitrarily slowly suffices for the fraction $u$ of dates before the observation ends. To recover a further positive fraction one needs a list of linear size.

Put $V_{h,r,d}=M_{h+r} S_{h+r,h,d}$. Holding $r,d$ fixed across each difference gives
$$
 \frac{V_{h,r,d}-V_{h-1,r,d}}{M_h-M_{h-1}}
          =s_d+O_A(h^{-A}) \qquad(h\ge1),                      \tag{3}
$$
again uniformly in $r,d$. At full depth the ordinary success probability has the form $s_d+c_d/n+O(n^{-2})$ for fixed $d$. Equation (3) cancels the entire constant term in the unnormalised score. No effective bound on the implicit constants is claimed.

## 2. Split densities

Write $E_h$ for averaging on depth-$h$ cylinders. Define
$$
 T_e g=(3/2^e)^2\,\mathbf1_{F_e(\mathbb Z_3)}\,g\circ F_e^{-1},
 \qquad T=\sum_e T_e,\qquad
 G_0=1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Thus $\int T_e g\,dm=3\cdot4^{-e}\int g\,dm$ and $T$ preserves integrals. The branch contributions to $f_j$ are the nonnegative square roots of $T_e(f_{j-1}^2)$. Consequently $G_j$ is the sum of their cross terms and is nonnegative.

**Imported estimate.** From Joseph Avitia, [rStation 480](https://rstation.ai/problems/collatz/papers/480), §4.3, (29)–(30) and the sentence immediately following (30), at the classical critical order two, we use
$$
 \|G_j-G\|_1\ll_A (1+j)^{-A}\quad(j\ge1),\qquad
 \sup_{j\ge0}\|G_j\|_p<\infty\quad\text{for some }p>1.          \tag{4}
$$
Here $D=\int G\,dm>0$ by the critical moment result there. In particular $b_j=\int G_j\,dm$ and
$M_n=Dn+E+O_A((1+n)^{-A})$, with $E=1+\sum_{j\ge1}(b_j-D)$.
The proof of the expansion below uses (4) directly. The earlier posterior theorem will identify the limits.

The joint densities of the observed trits and $K=i$, multiplied by $M_n$, are
$$
 p_i=E_h T^i G_{n-i}=
 \begin{cases}
 T^i E_{h-i}G_{n-i}, & i<h,\\
 b_{n-i} T^h1, & h\le i\le n .
 \end{cases}                                                    \tag{5}
$$
Indeed, a shared initial letter contributes $T_e$, a first disagreement contributes the cross terms, and $K=n$ has terminal weight one. Equivalently difference the common-prefix tails $T^i(f_{n-i}^2)$. Each map adds one trit of precision, so $E_hT_e=T_eE_{h-1}$ for $h\ge1$. This proves both lines of (5). In particular all the late dates have identical conditional observation laws.

Let $L_d(v)$ sum the $d$ largest coordinates of a nonnegative vector, padded with zeros. Then $V_{h,r,d}=\int L_d(p)\,dm$. At $h=0$ it equals $B_{r,d}$.

## 3. Two ways to recognise a long prefix

Set $t_j=T^j1$. This is the density for $j$ independent letters of probabilities $3\cdot4^{-e}$ followed by a Haar residual point. At its own output the sampled word contributes a term
$\prod_{i=1}^j(3/2^{e_i})^2$ to $t_j$. The mean log of each factor is $2\log 3-\tfrac83\log2>0$. For fixed $0<a$ below that mean let $U_j=\{t_j\ge e^{aj}\}$. Then
$$
 m(U_j)\le e^{-aj},\qquad \int_{U_j^c}t_j\,dm\ll e^{-cj}.       \tag{6}
$$
Indeed for $X=\log((3/2^e)^2)$ (the logarithm of the squared multiplier), $\mathbb E e^{-\theta(X-a)}<1$ for small $\theta>0$ by the geometric tail and the mean inequality. The $j$th power bounds the second probability by Markov's inequality. All constants called $c$ below are positive and can decrease.

**Old dates have little mass on $U_j$.** Since $\sum_e(3/2^e)^2=3$, Jensen's inequality gives $\|Tg\|_p\le3^{1-1/p}\|g\|_p$. By (4), for $i<j\le h$,
$$
 \int_{U_j} p_i\,dm\ll (3^i e^{-aj})^{1-1/p}.
$$
Fix $0<\delta<1$ with $\delta\log3<a$. The sum up to $i<\lfloor\delta j\rfloor$ is exponentially small. The row at $i=j$ has exponentially little mass off $U_j$, since its projection to depth $j$ is $b_{n-j}t_j$. The same holds for any $i\ge j$.

**One first-letter rule works for every date beyond a cutoff.** At depth $l\ge1$ select an exponent $e_*$ maximising the ordinary branch contribution $u_e=\sqrt{T_e(f_{l-1}^2)}$, breaking ties by least exponent. These contributions are summable. Under $t_l$ the density of observations with incorrect selected letter is
$$
 W_l=\sum_{e\ne e_*}T_e t_{l-1}
 \le\min\left(t_l,\sum_{e\ne e_*}u_e^2\right)
 \le\min(t_l,G_l/2).                                            \tag{7}
$$
Indeed $t_{l-1}\le f_{l-1}^2$ by iteration, and each losing square is at most its product with the largest contribution. Integrating on $U_l$ uses (4) and Hölder, and off $U_l$ uses (6). Hence $\int W_l\,dm\ll e^{-cl}$.

For $1\le i\le n$ let $p_{i,e}=E_h T_eT^{i-1}G_{n-i}$. For **every** $l\le i$ and $l\le h$ the depth-$l$ projection of this row is $b_{n-i}T_e t_{l-1}$. Thus the same rule based only on the first $l$ trits satisfies
$$
 \int\sum_{e\ne e_*}p_{i,e}\,dm\ll e^{-cl}                       \tag{8}
$$
uniformly in $n,h,i$. Since the positive $b_j$ tend to $D>0$, dividing by them gives an exponential bound conditional on any such date. This common rule will control a maximum over many possible split dates.

## 4. Remove the first letter

Fix $h\ge1$. For a score $\Phi$ on finite nonnegative sequences define a pointwise difference
$$
 J_\Phi=\Phi((p_i)_{i=0}^n)
                -\sum_e\Phi((0,p_{1,e},\ldots,p_{n,e})).
$$
Suppose $\Phi$ is positively homogeneous, invariant under translation of indices and unchanged by zero padding. Write $V^\Phi_{h,r}=\int\Phi(p)\,dm$. Each branch vector after its leading zero is $T_e$ applied coordinate by coordinate to the rows for $(n-1,h-1)$. Therefore
$$
 \int J_\Phi\,dm=V^\Phi_{h,r}-V^\Phi_{h-1,r}.                  \tag{9}
$$
This uses the factor $3\cdot4^{-e}$ after integration and its sum one. For a list score the first term includes date zero. The argument below uses absolute values and requires no sign assumption on this difference.

Write $J_{\Phi,j}$ for the expression keeping only indices $0,\ldots,j$. For now take $\Phi=L_d$, which is 1-Lipschitz in the sum norm independently of $d$.

**Localisation.** For $1\le j<h$,
$$
 \int |J_{\Phi,j}-J_{\Phi,j-1}|\,dm\ll e^{-cj}.                 \tag{10}
$$
On $U_j^c$ adding the new row costs at most $2p_j$, so (6) suffices. On $U_j$ take $l=\lfloor\delta j\rfloor$. For $l\ge1$, delete all rows before $l$ and every contribution with letter other than the single $e_*$ selected at depth $l$. Make the same deletions in the summed vector as in the separate branches. Each truncated difference is now zero pointwise, because its two terms coincide. For either truncation the cost of the deletions on $U_j$ is at most twice
$$
 \int_{U_j}\sum_{i<l}p_i\,dm+
 \sum_{i=l}^{j}\int\sum_{e\ne e_*}p_{i,e}\,dm .
$$
This is exponentially small by §3. Bounded $j$ cost a constant. This proves (10).

**The whole terminal block.** We also have
$$
 \int |J_\Phi-J_{\Phi,h-1}|\,dm\ll e^{-ch}                     \tag{11}
$$
with no dependence on $r$ or $d$. A separate application of (8) to arbitrarily many late dates would lose uniformity. Instead, order dates $h,\ldots,n$ by decreasing $b_{n-i}$, breaking ties by index. In the summed vector and in every branch these dates have the same ordering, by (5) and the projection preceding (8) with $l=h$.

Replace $d$ by $\min(d,n+1)$, which does not change either score. Dates beyond rank $d$ in the late block can be dropped. Its first $a_0=\max(0,d-h)$ dates can always be included, since there are only $h$ earlier dates. The same choice works in every branch, including ties and zero entries. Their linear contributions cancel between the two terms in $J_\Phi$. Delete them and use budget $d-a_0$. This budget leaves $J_{\Phi,h-1}$ unchanged because either $a_0=0$ or the remaining budget is $h$. At most $h$ late rows remain. Repeat the proof of (10) at $j=h$ adding all these rows together. The extra factor $h$ is absorbed in the exponential. This proves (11).

## 5. The common slope

For $j$ fixed define $a_{j,d}$ as the integral of $J_{L_d,j}$ formed with the infinite-depth inputs
$$
 p_0^\infty=G,\qquad
 p_i^\infty=T^i G,\qquad p_{i,e}^\infty=T_eT^{i-1}G\quad(1\le i\le j).
$$
Only finitely many dates enter this definition. For $i\le j<h$, the $L^1$ error in the row, also summed over its branch errors for $i>0$, is $O_A((1+h-j)^{-A})$. Indeed $E_{h-i}$ fixes $G_{h-i}$, so
$$
 \|E_{h-i}G_{n-i}-G\|_1
 \le \|G_{n-i}-G_{h-i}\|_1+\|G_{h-i}-G\|_1 .
$$
Use (4) and positivity and integral preservation of $T$. Thus
$$
 \left|\int J_{L_d,j}\,dm-a_{j,d}\right|
       \ll_A (j+1)(1+h-j)^{-A}.                                \tag{12}
$$
Taking $h\to\infty$ in (10) gives $|a_{j,d}-a_{j-1,d}|\ll e^{-cj}$ uniformly in $d$. Put $D s_d=\lim_j a_{j,d}$. Taking $j=\lfloor h/2\rfloor$ in (12), then using (10)–(11) and increasing $A$ as necessary, gives
$$
 \Delta_{h,r,d}:=V_{h,r,d}-V_{h-1,r,d}
                  =D s_d+O_A((1+h)^{-A}).                     \tag{13}
$$
Nothing on the right depends on the number of unobserved trits except the error itself. Summing from zero proves (1), with
$$
 C_{r,d}=\sum_{h\ge1}(\Delta_{h,r,d}-Ds_d).
$$
The series is uniformly absolutely convergent and the tail has the required order. Equation (3) follows from (4) and $b_h>0$ (distinct first letters can give the same map modulo $3^h$). Since $|B_{r,d}-D\min(d,r+1)|\le\sum_{j\ge0}|b_j-D|$, division gives (2).

At full depth (1) identifies $s_d$ with the expected sum of the $d$ largest coordinates of the random posterior in [SplitRecovery, §§4–5](SplitRecovery.md). This gives $0<s_d<1$ and identifies $s_1$. Also $a_{d-1,d}=D$ since the score on at most $d$ coordinates is linear. The exponential bound on its distance from the limit gives $1-s_d\ll e^{-cd}$.

**A second boundary limit.** For fixed $d$ the constant $B_{r,d}+C_{r,d}$ has a limit as $r\to\infty$, with error $O_{A,d}((1+r)^{-A})$. To see this, replace the first $h$ residual inputs $G_{n-i}$ by $G$ in (5), and for the remaining rows use the $d$ largest values of $(b_0,\ldots,b_r)$ in decreasing order. Each of these order statistics converges faster than any power. Indeed for $r\ge2d$ there are already $d$ entries with indices at least $\lfloor r/2\rfloor$, and every subsequent entry differs from these by $O_A(r^{-A})$. So for fixed $h$ the score $V_{h,r,d}$ has a limit with error $O_A((h+d)r^{-A})$ by (4) and the list Lipschitz bound. Apply this to differences up to $h=r$ in the series and bound the rest uniformly by (13). This proves the assertion. It distinguishes full disclosure ($r=0$) from observing a growing prefix with a growing unseen remainder.

## 6. The whole posterior at full depth

The same argument gives a second term for more than list success. Let $P_n$ be the random posterior vector of $K$ with all trits observed, shifted to put the **actual** $K$ at zero. Let $R$ be its distributional limit in the first note. For every real test $F$ bounded by one and 1-Lipschitz in the sum norm on probability vectors on $\mathbb Z$,
$$
 M_n\,\mathbb E F(P_n)=D n\,\mathbb E F(R)+c_F+O_A((1+n)^{-A}), \tag{14}
$$
uniformly in $F$, with bounded $c_F$. In particular the bounded Lipschitz distance is $O(1/n)$. The same expansion holds for the expected Shannon entropy in bits, with its own constant.

For (14) use the homogeneous score
$$
 \Phi(v)=\sum_i v_i F\left((v_{i+j}/|v|)_{j\in\mathbb Z}\right),
 \qquad |v|=\sum_i v_i,\qquad \Phi(0)=0.
$$
This score is invariant under translation and has Lipschitz constant at most three. Changing the weights costs at most $\|v-w\|_1$ and $|w|\cdot\|v/|v|-w/|w|\|_1\le 2\|v-w\|_1$ for positive masses. Its integrated value is the left side of (14), by conditioning on the observation. At full depth the terminal block has only one entry, so (10) holds through $j=h$ without any list argument. Equations (12)–(13) then give the expansion. Weak convergence from the first note identifies the slope.

For entropy put $\Phi(v)=|v| H(v/|v|)$, with the same zero convention. On at most $N$ coordinates one has, for $\epsilon=\|v-w\|_1$ and $L=|v|+|w|$,
$$
 |\Phi(v)-\Phi(w)|\le C(1+\log N)\sqrt{\epsilon L}.             \tag{15}
$$
Indeed, remove the coordinatewise minimum from each vector. Adding a remainder of mass $u$ to the common part contributes at most $u\log_2 N$ plus the entropy of the binary choice times the combined mass, by recording that choice as well. The contribution is nonnegative by concavity. Binary entropy at $x$ is $O(\sqrt x)$, giving (15). For an integral and a sum over branches the same bound holds with $\epsilon,L$ replaced by their respective totals, by Cauchy–Schwarz.

In (10) use (15) on the two regions separately, with $N=j+1$. The compared sequences have total integrated mass $O(j+1)$ even after summing over the branches, and the deleted mass is exponentially small. The result remains exponential. In (12) the square root and polynomial factors still give arbitrary inverse powers when $j=\lfloor h/2\rfloor$. This proves the asserted entropy expansion since [SplitRecovery, §5](SplitRecovery.md) gives convergence of the means. Thus (14) for entropy refers to the conditional entropy of $K$ given the full observation. No uniform assertion for partial-observation entropy is needed.

## 7. Finite tests

Run `python3 -B split_increments.py` from this directory. The [script](split_increments.py) uses the [earlier transfer routines](split_recovery.py) and the standard library. See the [transcript](split_increments.txt).

At depths 1 through 5 exact arithmetic checks (7) separately on each output cell and tests the score enclosures for every observation depth and list size up to $n+1$. The tests of (9) cover all 70 triples $1\le h\le n\le5$, $1\le d\le n+1$. They compare forward exponent sums with the cyclic transfer, check the last group in (5), reconstruct the individual branches of each projected row and test (9) and the terminal cancellation pointwise or after integration as appropriate. For a fixed output depth $h$, first letters in one residue class modulo $2\cdot3^{h-1}$ induce proportional branch vectors. Summing that class before scoring is exact by homogeneity.

The larger computation uses integer lower approximations at scale $2^{84}$. Here are finite values rounded to eight decimals. The last three columns use the quotient in (3) at full depth.

| $h$ | One guess, ordinary probability | Difference, $d=1$ | Difference, $d=2$ | Difference, $d=3$ |
|---:|---:|---:|---:|---:|
| 5 | 0.41239981 | 0.25062395 | 0.38923633 | 0.56199133 |
| 8 | 0.36712205 | 0.25654517 | 0.39261752 | 0.51839356 |
| 10 | 0.35032845 | 0.26306014 | 0.39938871 | 0.50870264 |
| 11 | 0.34402376 | 0.26503083 | 0.40203070 | 0.50684525 |

At depth 11 with only the lowest five trits, the optimal one-guess probability is 0.23773509. The best two guesses give 0.38890622. The difference column for one guess is already nonmonotone between depths 4 and 7. Neither the theorem nor this table gives a numerical error bar for $s_1$.

**Rounding proof.** In units of the grid the transfer of power $p'=1,2$ follows the circuit of units modulo $3^j$ by $y\mapsto y/2$, using
$$
 v(y/2)=2^{-p'}(v(y)+3^{p'}\mathbf1_{y\equiv1\bmod3}g((y-1)/3)).
$$
The circuit length is $2\cdot3^{j-1}$ by $v_3(4^i-1)=1+v_3(i)$. Values on nonunits are zero. With a fixed nonnegative integer input, round down at every update. Repeated circuits starting at zero increase weakly and are bounded by the exact solution, so an integer fixed point is reached. The maximum error on the circuit satisfies $e_{\max}<1+2^{-p'}e_{\max}$. Thus it is less than two grid units.

Both transfers preserve the integral of a nonnegative input. The first-power density therefore has mean absolute error at most $2j$ grid units and is bounded in ordinary units by $2^j$ (the larger sum over one parity of exponents is two). Squaring and rounding down costs at most $j2^{j+2}+1$ grid units in mean. Applying $i$ more second-power transfers adds at most $2i$. Thus each unnormalised tail at depth $n$ has mean error at most $n2^{n+2}+1+2n$ grid units. Taking differences, clipping at zero, projecting and scoring cost at most twice the sum of the tail errors. The code checks all 650 unnormalised scores through $n=11$, including depth zero. For quotients it takes all four interval corners, allowing a negative lower endpoint in a difference.

## Scope

The new step proposed here is the cancellation in (9)–(11) and the resulting second terms, including uniformity in the number of guesses. The input on $G_j$ is due to Avitia. His (39) already locates a split with an exponentially tight error, so exponential decay of the limiting list failure alone also follows by listing a window around that estimate. The existence and identification of the centred limit and the strict inequalities for fixed lists are from the first note. I have not established priority or verified the proof of the imported interaction estimate. This is a result about random Syracuse histories.
