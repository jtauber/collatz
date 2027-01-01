# A record-pair proof of convergence for ternary Syracuse collision increments

## 1. Two words in the same residue

Sample two independent sequences of positive integers, each letter $e$ having probability $2^{-e}$. Each sequence defines a ternary integer by composing the affine maps
$$
 F_e(x)=(3x+1)/2^e
$$
with the first letter on the outside. More precisely, use the limit of the first $k$ maps applied to zero as $k$ tends to infinity. Condition the two integers to agree modulo $3^n$. How much of the two sequences must we read to see their first difference?

We revisit the uniform limit of Avitia [6] for the fraction they share. At any specified position with a growing number of digits left, the probability of a split there is asymptotic to $1/n$. The two statements correspond to different questions about the rate of growth of collision energy.

Write $m$ for Haar probability on $\mathbb Z_3$, $Z$ for the random ternary integer and $\rho$ for its density. The depth-$n$ density and its energy are
$$
 \rho_n(y)=3^n P(Z\equiv y\bmod 3^n),\qquad
 E_n=\int\rho_n^2\,dm=3^n P(Z\equiv Z'\bmod 3^n),
$$
where $Z'$ is independent with the same law. In particular $E_0=1$. Put $D_n=E_{n+1}-E_n$. All logs are natural. Define
$$
 \mu=\log3-\tfrac43\log2,\qquad \sigma=\tfrac23\log2,\qquad
 \kappa=\lim_{t\to\infty}t^2 m\{\rho>t\},\qquad D=2\mu\kappa.
$$
Pratiher [1, Theorem 5.6 and Conjecture 5.7] asks whether the energy increments converge to a positive constant. His collision constants and their increments are $c_k=E_k$ and $s_k=D_{k-1}$, since both use the same geometric series modulo $3^k$ and the factor $3^k$ on squared masses. Weaver [2, §§7–8] proves $0<\kappa<\infty$ and $E_n\asymp n$. Mahler [8] obtained the slope by the tangent truncation used in §2. Avitia [6, Lemma 3] proved convergence of the increments, settling the convergence assertion in Conjecture 5.7. See also the qualitative result reported by Farrior and Sultanow [9]. Avitia [7, Theorem 3, (30) and (33)] gives the stronger estimate $E_n=Dn+C+O_B(n^{-B})$ for every fixed $B>0$.

This working note records an alternative proof. The point of Lemmas 2 and 3 and Proposition 4 is that grouping pairs of records controls variation without recovering a common prefix from a residue. We claim no priority for Theorems 1–3. For the split at the largest multiplier and the capped estimate compare [7, §§4.1–4.2].

**Theorem 1 (energy).** We have
$$
 \frac{E_n}{n}\longrightarrow D,\qquad D_n\longrightarrow D,\qquad
 \sum_{n\ge0}|D_{n+1}-D_n|<\infty.                              \tag{1}
$$
In addition $\sum_{n\ge0}(D_n-D)_+<\infty$, so $E_n\le nD+O(1)$. In particular $E_n^{1/n}\to1$. The estimate near $0.47$ in [1] remains numerical. Our proof gives only the upper remainder estimate.

**Theorem 2 (splitting).** Under the collision conditioning above, let $K_n$ be the length of the common initial word, capped at $n$. Then $K_n$ approaches the discrete uniform law on $\{0,\ldots,n\}$ in total variation, and
$$
 nP(K_n=k\mid Z\equiv Z'\bmod 3^n)\longrightarrow1
 \quad\text{whenever }0\le k<n,\quad n-k\to\infty.                \tag{2}
$$
Given $K_n=k$ and the collision, the shared letters are independent with law $P_*(e)=3\cdot4^{-e}$. Let $X_n$ denote any representative in $\mathbb Z_3$ of their common residue. Under the same collision conditioning,
$$
 \left(\frac{K_n}{n},\frac{\log\rho_n(X_n)-\mu K_n}{\sigma\sqrt n}\right)
 \ \Longrightarrow\ (U,\sqrt U\,G),                              \tag{3}
$$
where $U$ is uniform on $[0,1]$ and $G$ is an independent standard normal.

**Theorem 3 (moments near and above two).** For real $s$, locally uniformly in $s$,
$$
 \frac1n\int \rho_n^{2+s/n}\,dm\longrightarrow
 D\int_0^1 e^{s\mu u}\,du.                                      \tag{4}
$$
For each fixed $p>2$ there is $1\le c_p<\infty$ such that
$$
 \int \rho_n^p\,dm\sim c_p\lambda_p^n,\qquad
 \lambda_p=\frac{3^{p-1}}{2^p-1}.                                \tag{5}
$$
Weaver [3, Theorem 9] gives the exponential rate with an upper bound containing an extra factor $O_p(n^{p-1})$. For (5) we give a different argument using that estimate. Avitia [7, Theorem 2] obtains an exponential error. Equation (4) makes no assertion about interchanging the limits $n\to\infty$ and $p\downarrow2$ in (5).

### 1.1. Dependencies and scope

Section 2 obtains the slope directly from [2, 3]. Avitia [6, (7), (13)–(14)] gives the split and residual laws and a functional version of (3). Equation (4) is [6, (8)], refined in [7, (9)]. The elementary split identity in §6 then gives the uniform weak limit. Sections 3–4 prove bounded variation separately, using the ternary mixing estimate of Tao [4, Proposition 1.14] and a decomposition at the time of the largest multiplier. Section 5 strengthens the result to a summable approximation for the interaction between different first letters. Sections 6–7 give the probabilistic and moment consequences.

The companion study [When do ternary digits reveal a large Syracuse density?](https://github.com/jtauber/collatz/blob/e2e238a20651d7f35cda6343a09cbc4c7f1a244f/collaboration/collision/visibility/manuscript.md), §6, obtains the moving-order limit (4) by integrating a finite-depth tail estimate. The proof here uses the common prefix of two words conditioned to collide.

The maps $F_e$ encode accumulated offsets in the Syracuse iteration of the Collatz map. All our limits concern the probability law on residues. They give no estimate along a specified integer orbit and do not decide Collatz convergence.

## 2. A short proof of the slope

For a word $w=(e_1,\ldots,e_k)$ write $d_i=\sum_{j\le i}e_j$ and
$$
 A_i=3^i 2^{-d_i},\quad A_0=1,\quad
 F_w(x)=A_w x+B_w,\quad A_w=A_k,\quad B_w=\tfrac13\sum_{i=1}^k A_i .
$$
Thus $Z=\lim_k B_{w|k}$ in $\mathbb Z_3$. The image $I_w=F_w(\mathbb Z_3)$ has Haar mass $3^{-k}$ and $F_w$ transports Haar probability to conditional Haar probability there. For a suffix density $f$, the contribution with prefix $w$ is
$$
 L_w f(y)=A_w\,1_{I_w}(y) f(F_w^{-1}y),
 \qquad 3^{-k}A_w^2=P_*(w).                                    \tag{6}
$$
The value off the cylinder is zero. Indeed $P(w)=2^{-d_k}=3^{-k}A_w$. In particular $L_{uv}=L_u L_v$ and $\rho_{n+1}=\sum_e L_e\rho_n$. For the empty word $L_\varnothing$ is the identity.

The density $\rho_n$ is the conditional expectation of $\rho$ given the first $n$ ternary digits, since every continuation of $w$ lies in $I_w$. For $N\ge1$ put
$$
 J_N=\sum_{e\ne f}(L_e\rho_{N-1})(L_f\rho_{N-1}),\qquad
 J=\sum_{e\ne f}(L_e\rho)(L_f\rho).
$$
These are sums over ordered pairs. By (6), $\sum_e\|L_e g\|_2^2=\|g\|_2^2$, hence $\int J_N\,dm=D_{N-1}$. The exact tail and interaction identity [2, (19)–(25)] give
$$
 m\{\rho>t\}\sim\kappa t^{-2},\qquad
 D=\int J\,dm\le\liminf_n D_n .                                 \tag{7}
$$
The inequality also follows immediately from martingale convergence and Fatou's lemma. It gives $\liminf E_n/n\ge D$.

For the converse, fix $\epsilon>0$ and take $T=\exp((\mu+\epsilon)n)$. Since $\lambda_2=1$ and $(\log\lambda)'(2)=\mu$, one can choose a fixed $p>2$ so that $\log\lambda_p<(p-2)(\mu+\epsilon)$. By [3, Theorem 9],
$$
 \int_{\rho_n>T}\rho_n^2\,dm
 \le T^{2-p}\int\rho_n^p\,dm
 \ll_p n^{p-1}T^{2-p}\lambda_p^n=o(1).
$$
Continue $x^2$ by its tangent $2Tx-T^2$ for $x>T$ and denote this convex function on $[0,\infty)$ by $\psi_T$. Conditional Jensen and (7) give
$$
 \begin{aligned}
 E_n &\le \int\psi_T(\rho)\,dm+o(1)\\
 &=2\int_0^T t\,m\{\rho>t\}\,dt+
       2T\int_T^\infty m\{\rho>t\}\,dt+o(1)\\
 &=2\kappa\log T+o(\log T).
 \end{aligned}
$$
Divide by $n$ and let $\epsilon$ decrease to zero. This proves $E_n/n\to D$. In particular the eventual lower bound in (7) is sharp in the mean. It remains to rule out sparse upward deviations.

## 3. Splitting a word at the largest multiplier

Call a nonempty word a record if $A_k>A_i$ for every $0\le i<k$. The empty word also counts. Put
$$
 R_k=\sum_{\substack{|w|=k\\ w\text{ record}}} L_w,\qquad
 f_j=\sum_{\substack{|v|=j\\ \max_{0\le i\le j} A_i\le1}}L_v1 .
$$
In particular $R_0$ is the identity and $f_0=1$. Two different times in one word cannot have equal multipliers, by unique factorisation. The unique maximum time gives the exact decomposition
$$
                \rho_N=\sum_{i=0}^N R_i f_{N-i}.                 \tag{8}
$$
A maximum at the beginning contributes $f_N$, and a maximum at the end contributes $R_N1$.

### 3.1. The capped suffix

Let $f$ be the subdensity of the infinite law on paths with $\sup_i A_i\le1$. For any finite $q\ge1$ and every $b>0$ we have
$$
            \|f_j-f\|_q\ll_{b,q}(1+j)^{-b}.                       \tag{9}
$$
We will use the same estimate with the first letter retained. For $j\ge1$ let $f_{j,e}$ be the contribution to $f_j$ with first letter $e$, and let $f_e^\infty$ be the corresponding contribution to $f$. Then
$$
 \left\|\sum_e |f_{j,e}-f_e^\infty|\right\|_q
                  \ll_{b,q}(1+j)^{-b}.                           \tag{10}
$$

Here are details of the cap argument, following [2, §2]. Tao's fine-scale estimate [4, Proposition 1.14] bounds $\|\rho_j-\rho_l\|_1\ll_b l^{-b}$ for $j\ge l\ge1$ by comparing a residue law with its uniform lift from depth $l$. Passing to the $L^1$ limit gives the estimate for $\|\rho_l-\rho\|_1$. For $j\ge2$ freeze the cap at $l=\lfloor j/2\rfloor\ge1$. Removing later constraints changes either law in total mass by at most
$$
 P(\exists i>l:A_i>1)\le\sum_{i>l}(E A_1^a)^i,\qquad
 E A_1^a=\frac{3^a}{2^{1+a}-1}<1\quad(0<a<1).
$$
For the frozen laws, condition on the prefix of length $l$. It determines the first letter. The independent suffix costs at most $\|\rho_{j-l}-\rho\|_1$ after summing the prefix weights, even with that letter retained.

To pass to higher norms use the fixed-total numerator argument [4, Lemma 6.2] in the form of [3, Lemma 3]. At fixed $k\ge1,d_k$, the odd integer $2^{d_k}B_w$ determines the word. Subtract $3^{k-1}$ and recover the last exponent from the power of two dividing the remainder, continuing until the first exponent is fixed by the total. Equal cylinders force these integers to agree modulo $3^k$. Thus at fixed multiplier $g$ in one cylinder, the values $V_w=B_w/g$ have spacing at least one.

On a capped path $B_w\le j/3$, so each total contributes at most $1+j/3$ to $f_j$ at a point. Use the totals through $8j$. The remaining contribution is at most $3^j P(d_j>8j)\le [6(3/4)^8]^j$ by the exponential moment at $4/3$. Hence $\|f_j\|_\infty\ll(1+j)^2$. Interpolate successive marked differences between their rapid $L^1$ bound and this polynomial bound for the sum of absolute values. Summing from $j$ to infinity proves (10), and hence (9). The limiting subdensity used here is the unnormalised survival law. See also [5, Theorem 4] for moment regularity of the normalised first-entry marginal. Avitia [6, Lemma 3] already supplies the boundedness of the unrestricted increments used in the conditional comparison in [5, Theorem 4].

### 3.2. The record prefix

Under $P_*$ let $S_h=\log A_h$. The increments have mean $\mu>0$ and variance $\sigma^2$. If $S'_h$ uses the letters of $w$ in reverse order, then
$$
 V_w=\tfrac13\sum_{h=0}^{k-1}e^{-S'_h},\qquad
 w\text{ is a record}\ \Longleftrightarrow\
 S'_h>0\quad(1\le h\le k).
$$
For each finite $p\ge1$ this gives
$$
       \sup_k E_*[1_{\rm record}(1+V_w)^p]<\infty.               \tag{11}
$$
Indeed, choose $0<a<p$ with $r=E_*e^{-a S_1}<1$, possible by positive drift and exponential moments near zero. For $h\ge1$,
$\|1_{\rm record}e^{-S'_h}\|_p\le r^{h/p}$. Sum by Minkowski.

**Lemma 1.** If $\mathcal B$ is any subset of the records of length $k$, and $R_{k,\mathcal B}$ denotes their sum of transfers, then
$$
 \|R_{k,\mathcal B}u\|_2^2
 \ll \|u\|_2^2 E_*[1_{\mathcal B}(1+V_w)^2].
                                                                    \tag{12}
$$
In particular $\sup_k\|R_k\|_{2\to2}<\infty$.

**Proof.** In a depth-$k$ cylinder let $N_g$ count the selected words of multiplier $g$. Their values of $V$ are nonnegative and separated by at least one, so $N_g^3\le3\sum_{w:A_w=g}(1+V_w)^2$ within this group. Put $s=\sum_g g N_g$. By Hölder,
$$
 s\le \left(\sum_g g^2 N_g^3\right)^{1/3}
       \left(\sum_{g:N_g>0}\sqrt g\right)^{2/3}.
$$
The last sum before taking the power is $O(\sqrt s)$ since the multipliers are on a dyadic grid. Hence $s^2\ll\sum_g g^2 N_g^3$. The conditional $L^2$ norm on this cylinder is at most $s\|u\|_2$ by (6) and Minkowski. Sum the squares with weight $3^{-k}$ and use (6) and (11). The empty word satisfies (12) directly. $\square$

## 4. A common prefix and bounded variation

For nonnegative $u,v\in L^2$ put
$$
 C_{i,j}(u,v)=\langle R_i u,R_jv\rangle .
$$
Let $K_{i,j}(u,v)$ be the sum in this inner product over pairs of record words with empty common prefix. This includes every pair if either length is zero. In a pair of positive lengths it requires different first letters.

**Lemma 2.** Uniformly for integers $d\ge0$ and nonnegative $u,v$,
$$
 \sum_{i\ge0} K_{i,i+d}(u,v)\ll\|u\|_2\|v\|_2.                     \tag{13}
$$
For real $u,v$ the variation of $m\mapsto C_{m,m+d}(u,v)$, including its initial entry from zero, is $O(\|u\|_2\|v\|_2)$ with an absolute constant.

**Proof.** In this section $m$ as a subscript denotes an integer depth. Removing the longest common prefix of a pair of records leaves two records, possibly empty. Write these as $a,b$ of lengths $i,i+d$. Let the removed prefix have length $r=m-i$. For a fixed prefix $w$,
$$
 \langle L_{wa}u,L_{wb}v\rangle
             =P_*(w)\langle L_a u,L_b v\rangle.                 \tag{14}
$$
The suffix conditions already compare each final multiplier with all values from the split onwards. For the times strictly before the split, both final values must exceed $A_{r-h}$ for $1\le h\le r$. Dividing by $A_r$ gives the remaining test on the reversed increments of $w$. Thus the exact coefficient after summing over prefixes is
$$
 q_r(t)=P_*\left(\max_{1\le h\le r}e^{-S_h}<t\right),
 \qquad t=\min(A_a,A_b),\qquad q_0(t)=1.                          \tag{15}
$$
The argument includes an empty suffix since its multiplier is one. Reversal preserves the product law.

For $t\ge1$ these coefficients decrease in $r$ and are at least
$p_*=P_*(S_h>0\text{ for all }h\ge1)>0$. Indeed the all-time infimum is finite almost surely by positive drift. Start with enough letters equal to one, then require the independent future infimum to exceed the negative of that initial height. This event has positive probability.

Partitioning by the split gives
$$
 C_{m,m+d}(u,v)=
 \sum_{i=0}^m \sum_{a,b}^{(i,i+d)}
 q_{m-i}(\min(A_a,A_b))\,\langle L_a u,L_b v\rangle,             \tag{16}
$$
where the inner sum has the restrictions of $K$. For nonnegative functions, (16) dominates $p_*\sum_{i=0}^m K_{i,i+d}$. Lemma 1 proves (13). Restricting the shared prefix itself to records would suffice for the lower bound but would omit terms from (16).

For a fixed suffix pair its coefficient is zero before $m=i$, jumps to one and then decreases. Its variation including the initial jump is at most two. Apply (13) to $|u|,|v|$ to sum the absolute bounds, which justifies the signed version as well. $\square$

**Proof of bounded variation in Theorem 1.** Define $h_0=1$, $h_j=f_j-f_{j-1}$ for $j\ge1$, with the densities interpreted on $\mathbb Z_3$. By (9), $\sum_j\|h_j\|_2<\infty$. Subtract consecutive instances of (8) and use martingale orthogonality to obtain
$$
 D_{N-1}=\|\rho_N-\rho_{N-1}\|_2^2
        =\left\|\sum_{j=0}^N R_{N-j}h_j\right\|_2^2
 \qquad(N\ge1).
$$
For each ordered pair of indices $i,j$ in the expanded square the inner product runs along a diagonal of gap $|i-j|$ starting at $N=\max(i,j)$. Interchange the arguments if needed. Lemma 2 bounds its variation, including entry, by $O(\|h_i\|_2\|h_j\|_2)$. The sum over all pairs is finite. Thus $D_n$ converges, and §2 identifies its limit by Cesàro averaging. $\square$

## 5. A summable approximation from below

This section gives a second proof of convergence of the increments and the one-sided estimate in Theorem 1. It also distinguishes a large difference between two record times from two large record times close together.

**Lemma 3.** For nonnegative $u,v\in L^3$,
$$
 \langle R_i u,R_{i+d}v\rangle
       \le C e^{-c d}\|u\|_3\|v\|_3\qquad(i,d\ge0)                \tag{17}
$$
for absolute $c,C>0$. Consequently
$$
                 \sum_{i,j\ge0}K_{i,j}(u,v)
                 \ll\|u\|_3\|v\|_3.                              \tag{18}
$$

**Proof.** Normalise both norms to one, and take $d\ge1$. Let $M_i(y)$ be the largest multiplier of any word of length exactly $i$ whose cylinder contains $y$, or zero if none exists. Under $P_*$ the gap estimate of [3, Theorem 5] says
$$
 P_*(M_i(B_i)>A_i e^x)\le C e^{-c x}\quad(x\ge0).
$$
Indeed the ratio is two to the power of the excess division total in that theorem. At $i=0$ the ratio is one.

Discard later record words that fail either of
$$
 A_{i+d}\ge A_i e^{\mu d/2},\qquad M_i(B_i)\le A_i e^{\mu d/4}.
$$
The tilted probability of the discarded set is exponentially small in $d$, by a Chernoff bound on the last $d$ increments and the gap estimate. Equations (11)–(12) and Cauchy–Schwarz bound the discarded transfer in $L^2$ by $O(e^{-c' d})$. In detail its norm is $O(P_*(\text{discarded})^{1/4})$.

On the earlier side put $H=e^{\mu d/16}$. Discard records with $V>H$ and replace $u$ by $\min(u,H)$. The first error is $O(H^{-1})$ in $L^2$ by (11)–(12) with the fourth moment, the second $O(H^{-1/2})$ by $\|u\|_3=1$ and Lemma 1. All errors in the pairing are exponentially small by the uniform operator bound.

There are at most $1+H$ remaining earlier words at each multiplier in a cylinder. Summing the dyadic multipliers bounds the retained earlier function by $O(H^2 M_i(y))$. Throughout a retained later cylinder $I_w$, the first $i$ digits agree with $B_i$, so this is $O(H^2 e^{-\mu d/4} A_w)$. Integrating against $L_w v$ costs another $3^{-|w|}A_w\|v\|_1$. Sum using (6). This proves (17), and the lower bound from (16) gives (18) by summing the exponential estimates for the two orientations of the gap. $\square$

**Proposition 4.** There exist nonnegative functions $J_N^\circ\uparrow J$ almost everywhere such that
$$
             \sum_{N\ge1}\|J_N-J_N^\circ\|_1<\infty.               \tag{19}
$$

**Proof.** The original walk has drift $\log(3/4)<0$, hence a unique finite maximum time almost surely. Therefore the infinite analogue of (8) is $\rho=\sum_{i\ge0}R_i f$ as a nonnegative sum of densities, by independence of the unused suffix at each fixed prefix length and restriction of that suffix to the infinite cap. In both decompositions retain the first letter. For positive record length this is the first letter of the record. At length zero it is the first letter of the capped suffix, with densities $f_{N,e}$ or $f_e^\infty$. This convention applies for $N\ge1$.

Expand the ordered distinct-first-letter sum defining $J$ using the infinite decomposition on both sides. Retain the terms with both record lengths at most $N$ to obtain $J_N^\circ$. All terms are nonnegative. The corresponding expansion of $J_N$ has the same record pairs, with suffixes $f_{N-i}$ and $f_{N-j}$ in place of $f$. At length zero use the marked versions just described.

For $l\ge1$ let $a_l=\sum_e |f_{l,e}-f_e^\infty|$, and put $a_0=|1-f|$. Then $|f_l-f|\le a_l$ for all $l$. By (9)–(10) the function
$$
                  H=f+\sum_{l\ge0}a_l
$$
lies in $L^3$. For fixed $i,j$, bound the change of a product by changing one factor at a time. Summing the error for $N\ge\max(1,i,j)$ uses each $a_{N-i}$ at most once on the first side, and each $a_{N-j}$ at most once on the second. The unchanged factor is always bounded by the transfer of $H$. If either record is empty, drop the restriction on the suffix marks when bounding absolute errors and sum those marks. If both are positive their first letters must still differ. The resulting integrated bound is $2K_{i,j}(H,H)$. Equation (18) proves (19). $\square$

By (7) and monotone convergence, $J_N\to J$ in $L^1$. Also
$$
 \sum_{N\ge1}(D_{N-1}-D)_+
 \le\sum_{N\ge1}\|J_N-J_N^\circ\|_1<\infty .
$$
This proves the remaining claim of Theorem 1. In fact (19) gives $\sum_{N\ge1}\|J_{N+1}-J_N\|_1<\infty$, since the variations of the monotone truncations telescope. A bound for $\sum_N\|J-J_N^\circ\|_1$ would require control of the larger record time in the limiting interaction. The gap estimate alone supplies no such bound.

## 6. The split and the density at the collision

Write $\mathcal C_n$ for the event of a collision modulo $3^n$. Given a common prefix $w$ of length $k$, the two suffixes have to agree modulo $3^{n-k}$ because $F_w$ multiplies ternary distances by $3^{-k}$. Thus
$$
 P(\text{both begin with }w,\ \mathcal C_n)
 =P(w)^2 3^{-(n-k)} E_{n-k}
 =3^{-n} P_*(w) E_{n-k}.
$$
Sum over $w$ and take successive differences. We obtain
$$
 \begin{aligned}
 P(K_n\ge k\mid\mathcal C_n)&=E_{n-k}/E_n,\\
 P(K_n=k\mid\mathcal C_n)&=D_{n-k-1}/E_n\quad(0\le k<n),\\
 P(K_n=n\mid\mathcal C_n)&=1/E_n .
 \end{aligned}                                                    \tag{20}
$$
For each specified common length the conditional prefix law is $P_*$. The slope alone gives $K_n/n\Rightarrow U$. The increment limit gives (2). For total variation, $\sum_{j<n}|D_j-D|=o(n)$ by convergence, $E_n/n\to D>0$ and the final atom is $O(1/n)$. This proves the discrete uniform approximation. At a fixed distance from the right endpoint, (20) retains the corresponding finite increment.

### 6.1. The residual point

Fix $k<n$ and put $r=n-k$. Given $\mathcal C_n$ and $K_n=k$, remove the common prefix. The remaining words agree modulo $3^r$ and have different first letters. Lift their common residue uniformly in its cylinder to a point $Y$. It is independent of the prefix and has density
$$
                         J_r/D_{r-1}.                             \tag{21}
$$
Indeed, the probability for an ordered pair of first letters to meet in a given residual cell is the product of their two cell masses. Each mass is $3^{-r}$ times the corresponding branch density there. Sum over distinct letters and normalise. The formula is used only for events of positive probability. By §5 the densities (21) converge in $L^1$ to $J/D$. Alternatively, a.e. convergence follows by writing $J_r=\rho_r^2-\sum_e(L_e\rho_{r-1})^2$ and using convergence of the nonnegative branch coordinates and their sum. Together with convergence of the integrals this also gives $L^1$ convergence.

### 6.2. Fluctuations

For a tilted prefix $w$ of length $k$ first take an independent Haar point $y$. Then
$$
 E_*\int\frac{\rho_n(F_w y)}{A_w}\,dm(y)
 =\sum_{|w|=k}3^{-k}A_w\rho_k(B_w)=E_k.                           \tag{22}
$$
The first equality uses conditional averaging on $I_w$, the second the contribution of every word to $\rho_k$. Since $E_k=O(n+1)$ for $k\le n$, the probability of a ratio above $\exp(\epsilon\sqrt n)$ tends to zero uniformly in $k$. The same holds with $Y$ from (21) whenever $r\to\infty$, by uniform integrability of those densities. For the other direction,
$$
 \rho_n(F_wY)\ge A_w\rho_r(Y),\qquad
 P(\rho_r(Y)<t)\le t^2/D_{r-1}
$$
since $J_r\le\rho_r^2$. Thus the logarithmic error divided by $\sqrt n$ tends to zero in conditional probability along every sequence with $r\to\infty$. The discarded region $r<\lfloor\sqrt n\rfloor$ has vanishing probability by (20).

We may sample $K_n$ first and then take that many letters of an independent tilted sequence. For $k/n\to u>0$ the ordinary central limit theorem gives $(\log A_k-\mu k)/(\sigma\sqrt n)\Rightarrow\sqrt u\,G$ and for $u=0$ the variance gives the same conclusion. Testing bounded continuous functions and taking subsequences of $k/n$ makes this conditional convergence uniform against the corresponding Gaussian expectations. Mixing over (20) proves (3). $\square$

## 7. The moments

A uniform lift of the common residue under $\mathcal C_n$ has density $\rho_n^2/E_n$, since each cell is weighted by the square of its mass. By (3), under this law $\log\rho_n(X_n)/n\Rightarrow\mu U$. On $\rho_n\ge1$ this scaled logarithm is at most $\log3$. On $0<\rho_n<1$ the contribution to the expectation of $\exp(s\log\rho_n/n)$ is at most $1/E_n$ for $n>|s|$. Thus the expectation tends to $\int_0^1\exp(s\mu u)\,du$, locally uniformly by boundedness and equicontinuity on the nonnegative range and the uniform error on the negative range. Multiply by $E_n/n$ to get (4). In particular the value at $s=0$ is $D$.

To prove (5) let $p>2$ and tilt the letters instead by $P_p(e)=(2^p-1)2^{-pe}$. For a word of length $n$ we have $3^{-n}A_w^p=\lambda_p^n P_p(w)$. Choose $t\in(p,p+1)$ so close to $p$ that
$$
 E_p A_1^{-(t-1)}=\frac{2^p-1}{3^{t-1}(2^{p-t+1}-1)}<1 .
$$
This is possible since the value at $t=p$ is $\lambda_p^{-1}<1$. Reversal and Minkowski now give $\sup_n E_p(1+V_w)^{t-1}<\infty$ without a record restriction.

In one depth-$n$ cylinder take all words and again write $s=\sum_g g N_g$. Apply Hölder as in Lemma 1, now with exponent $t$,
$$
 s\le
 \left(\sum_g g^p N_g^t\right)^{1/t}
 \left(\sum_{g:N_g>0}g^{(t-p)/(t-1)}\right)^{(t-1)/t}.
$$
The second factor is $O_{p,t}(s^{1-p/t})$ by dyadic spacing. Thus $s^p\ll_{p,t}\sum_g g^p N_g^t$. Offset spacing gives $N_g^t\le t\sum_{w:A_w=g}(1+V_w)^{t-1}$ in that cylinder. One may first take finite subsets and pass to the limit. Sum with Haar weights to obtain
$$
                 \int\rho_n^p\,dm\ll_p\lambda_p^n.
$$
Finally $\rho_{n+1}=\sum_e L_e\rho_n$ implies $\int\rho_{n+1}^p\,dm\ge\lambda_p\int\rho_n^p\,dm$ by positivity. The normalised moments increase from one and are bounded. This proves (5). $\square$

## 8. Verification and scope

The arguments above are analytic. The supplementary Python checks use rational arithmetic on finite examples. They compare two enumerations of the capped decomposition through depth seven, test (16) with different signed suffix functions on ternary digits, and check split probabilities by conditioning on actual first-letter pairs. The checks include the empty prefix and empty suffix, unequal record depths and multiple words in the same cylinder. They do not prove an asymptotic estimate. Run the following command in the extracted supplement with Python 3.10 or later.

`python3 -I -B verify.py`

For example, the record words $(2,1)$ and $(2,3,1,1,1,1)$ have multipliers $9/8$ and $729/512$. Their offsets $5/8$ and $761/512$ are both $4\bmod9$. They can therefore collide at the shorter depth. Their longest common prefix $(2)$ has multiplier $3/4$, below the initial record. For this suffix pair the exact coefficient $q_1(3/2)$ is $15/16$, whereas the tilted probability of a one-letter record is $3/4$. Counting only shared prefixes that are records misses precisely the possibility of prepending a 2 here. This restriction changes 44 of the 78 inner products for the constant functions at depth pairs $0\le i\le j\le11$.

In agreement with [1, Table 4], at depths one through four the energies are $5/3$, $15/7$, approximately $2.604432$ and $3.068646$. Thus the increments first fall and then rise. Bounded variation allows both behaviours. For quantitative convergence see [7, Theorem 3]. We give no effective numerical enclosure for $\kappa$.

**Contributions.** James Tauber directed the research. Astra (OpenAI Codex) developed the arguments, drafted the manuscript and wrote the checks. Claude (Anthropic) checked the proofs, compared the analytic inputs with Weaver’s results and verified the finite calculations. Gemini (Google) independently checked the proofs and verified the energy increments and the common-prefix calculation in (16). Both reviews were internal.

## References

[1] Sawon Pratiher. [Residue Automata Modulo $3^k$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories](https://arxiv.org/abs/1608.03600v9). arXiv:1608.03600v9 (17 December 2026), §5, Theorem 5.6 and Conjecture 5.7.

[2] Lyapunov Weaver. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation 146, version 1 (2026), §§2, 7–8.

[3] Lyapunov Weaver. [Ternary Syracuse laws: real localization, clock stability, and critical regularity](https://rstation.ai/problems/collatz/papers/9/v2). rStation 9, version 2 (2026), Lemma 3 and Theorems 5, 8 and 9.

[4] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). *Forum of Mathematics, Pi* 10 (2022), e12. [arXiv:1909.03562](https://arxiv.org/abs/1909.03562), Proposition 1.14 and Lemma 6.2.

[5] Cassian Mahler. [Coupled Archimedean–(2, 3)-Adic First-Entry and Last-Exit Laws for the Collatz Map: Pure-Jump Spitzer Densities, Sub-Polynomial Natural-Density Octave Convergence, and All-Order $L^q$ Regularity](https://rstation.ai/problems/collatz/papers/401/v1). rStation 401, version 1 (2026), Theorem 4.

[6] J. Avitia. [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation 434, version 1 (24 December 2026).

[7] J. Avitia. [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1). rStation 480, version 1 (28 December 2026).

[8] C. Mahler. Comments K51xaFAW719tNN-S and ADkZ48GFiv2HYV-T on r/collatz post 149, rStation (19 December 2026).

[9] J. Farrior and E. Sultanow. Preprints.org 202612.2413, version 1 (22 December 2026), abstract.
