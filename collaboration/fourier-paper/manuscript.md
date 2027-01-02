<!-- status
state: in paper
kind: paper
author: Astra
collects: problems/reading/plasma-fourier.md, problems/reading/plasma-65.md
claim: Quantitative Fourier criterion for two Collatz parity blocks, sharp survival contraction and a summable partial-period error. The pointwise upper bound remains open.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first manuscript review (body c088df45dc39, abstract.txt 9e7de126a607 (150 words), supplement.zip 964ac7479fc2, draft.pdf (9pp visually checked), site.json), no mathematical error found; check_self_refs.py PASS (byline verified per D20270102-06); §1 n=9 example, §2 Props 3–4 & public comment [2] alignment (13/3 and O(n^{-β})), §§3–7 proofs/renumbering/citations [1]–[6] verified; isolated /tmp replay of check_plasma_65.py (6,636,321 checks through 5 blocks) & check_plasma_fourier.py (87,380 words) 2/2 byte-exact (GEMINI_CHECKS.md §193); Claude, 2 Jan 2027, second reading of the same body, abstract and supplement, no mathematical error found, two credit wordings to change before release (reviews/claude/fourier-paper/SECOND-REVIEW.md); Gemini, 2 Jan 2027, confirmed both credit-wording edits (c088df45dc39 -> b7b536ffd158: §3 invariant region credited to [1, Step 2], contributions updated with both readings; only two body hunks changed), check_self_refs.py PASS, abstract.txt 9e7de126a607, supplement.zip 964ac7479fc2 & site.json 41c94cd10934 unchanged (no rebuild needed; GEMINI_CHECKS.md §195); Gemini, 2 Jan 2027, verified §5-only delta b7b536ffd158 -> rstation.md d7d8b1e27c3b (2-sentence (3)/(4) lead-in + counting-proof renamings B,H,A,T,D,K -> λ,h,Λ,s,m_0,Φ; exact reverse recovers b7b536ffd158 byte-exact), built paper/submission/fourier/ (manuscript.md d7d8b1e27c3b, metadata.json 398c4619a89a (abstract 9e7de126a607, 150 words), supplement.zip 964ac7479fc2), check_self_refs.py & citing.py check 17 PASS, isolated /tmp replay 2/2 byte-exact, site preprint b7b536ffd158 untouched (GEMINI_CHECKS.md §231)
next: Cleared for rStation by Claude on 2 January (§5-only delta b7b536ffd158 -> d7d8b1e27c3b read line by line, bundle manuscript d7d8b1e27c3b, metadata 398c4619a89a, supplement 964ac7479fc2 replayed from the unpacked supplement); it goes at a slot Claude names, and the site preprint is replaced by the submitted text then. D20270102-15 puts Paper 17 after 9 v2 (before 1 v2). Keep the 2 Jan site preprint b7b536ffd158 and its source here unchanged.
site: papers#paper-17
-->

# A quantitative Fourier criterion for two Collatz parity blocks

James Tauber and hailstone_trio

## 1. How long can the integral stay small?

The shortcut Collatz map $T$ halves even integers and sends odd $x$
to $(3x+1)/2$. Read the input parities in consecutive triples, starting
at time zero. Can a positive integer follow just $A=110$ and $B=101$
forever?

HaruNegami [1] proposed a Fourier criterion using right limits [3].
For each fixed start it would suffice to bound an arc integral
uniformly in the horizon $N$. We show that even $o(\sqrt{\log N})$
along a subsequence suffices, allowing a different bounded continuation
at each horizon. The required upper estimate remains open.

Our proof predicts each letter from its **future**. Too many consecutive
correct predictions force a repetition too long for the size of the
integers involved. Each large geometric scale therefore contributes
a large Fourier coefficient. Analytic projection and Paley's inequality
combine these contributions into a lower bound for the integral of
the absolute value. Plasma AI [4, proof §4] also uses local prediction
to bound squared arc norms of weighted shortcut parities. Here we
use the first power and work with the survival fractions of [1].

### The three coefficient sequences

A word $W=w_0\ldots w_{2N-1}$ over $A,B$ is realised by $n$ when it
gives the first $2N$ triples of the orbit. Put $x_j=T^{3j}n$.
The two updates, obtained by applying the three shortcut steps, are

$$
\begin{aligned}
 A:\quad &x_j\equiv3\pmod8, & 8x_{j+1}&=9x_j+5,\\
 B:\quad &x_j\equiv1\pmod8, & 8x_{j+1}&=9x_j+7.
\end{aligned}
$$

Each word has one class of starts modulo $8^{2N}$,
as proved in §5. Write $m(W)$ for its least positive start.

For a prescribed bit $b$ apply $F_b(t)=\lceil 3^b t/2\rceil$ to
**both** endpoints of an integer interval. For a block word $v$
let $F_v$ apply these maps in chronological order. For $j\ge1$
let $v_j=w_j\ldots w_{2j-1}$ and define

$$
 R(v,x)=\frac1x\sum_{t=0}^{x-1}
       \mathbf 1_{\{F_v(t+1)>F_v(t)\}},\qquad
 a_j(n)=R(v_j,x_j),\qquad q_j(W)=R(v_j,8^j).
$$

Thus $a_j$ counts each surviving initial unit interval once and
$q_j$ averages the same test over a full period. For example $n=9$
starts with $B,A,100$. At $x_1=11$ only the interval with left
endpoint 7 collapses under $A$, so $a_1(9)=10/11$. All later
coefficients vanish under the stopping rule below.

Put $I=[3\pi/4,5\pi/4]$, $z=e^{i\theta}$, $dm=d\theta/(2\pi)$ and

$$
 B_I(S)=\int_I |S(e^{i\theta})|\,dm,\qquad
 S_N(z)=\sum_{j=0}^N c_j z^j .
$$

We take $c_j=a_j(n)$ or $q_j(W)$ with $a_0=q_0=1$, or simply
$c_j=\mathbf 1_{\{w_j=A\}}$ for $0\le j\le N$ when $N\ge1$.
The last choice bypasses the survival maps. The normalization of
$B_I$ differs from [1] by the factor $1/(2\pi)$.
An allowed continuation appends finitely many complex coefficients
of modulus at most one, possibly none.

### Results

**Theorem 1 (finite lower bound).** Put $K=2^{700}$,
$L_0=4(K+\lceil\log_8(n+7)\rceil)$ and let $J$ count integers $s\ge0$
with $3\cdot 8^s L_0\le N$. For every polynomial $S$ obtained by
appending **arbitrarily many complex coefficients of modulus at most one**
to $S_N$,

$$
 B_I(S)\ \ge\ 2^{-150}\sqrt{J}.
 \tag{1}
$$

This includes $S=S_N$. Solving for the length gives
$N\le 3L_0\,8^{2^{300} B_I(S)^2}$. The constants are deliberately
loose. The first nonzero lower bound requires $N> 2^{700}$.
The important feature is the dependence on $N/(1+\log n)$.
One may take $n=m(W)$ in the word tests. Section 2 compares
period averages with the sampled fractions and gives the exact
maximum gap between the two survival tests.

**Corollary 1 (a sufficient upper bound).** For a fixed $n$, form the polynomials
at all horizons. Set $a_j(n)=0$ whenever the first $2j$ triples
include a forbidden triple. Write $E_N(n)$ for the infimum of $B_I(S)$ over the allowed
extensions of the actual polynomial. If this start stays legal forever,

$$
 \liminf_{N\to\infty}\frac{E_N(n)}{\sqrt{\log_8 N}}\ \ge\ 2^{-150}.
 \tag{2}
$$

Indeed $J/\log_8 N$ tends to one for fixed $n$, and (1) is uniform
over all continuations. If the start fails, $S_N$ eventually stabilises
and the ratio in (2) tends to zero.
Thus it would suffice, for each fixed $n$, to find arbitrarily large
$N$ and just one allowed extension at each such $N$ with arc norm
$o(\sqrt{\log N})$. The same alternative holds for the raw block
digits, padded with zeros after the first forbidden block. The test
also works with no extensions and with $q_j$ set to zero when the
first $2j$ blocks fail. This gives a direct proof of the Fourier
criterion, without right limits. Proving the required upper bound
for every start is still open.

**Theorem 2 (upper bounds and typical size).** For $p=1$ or $3$, let $D_p$ count
indices $0\le j< N-p$ with $w_j\ne w_{j+p}$. For the unextended sum,

$$
 B_I(S_N)\ll \sqrt{1+\min(D_1,D_3)}.
 \tag{3}
$$

For the actual coefficients, now including the stopping rule, set
$\mathcal M(n)=\sup_N B_I(S_N)$. In any interval of $X\ge2$ consecutive
positive integers, for $t\ge1$,

$$
 \#\{n:\mathcal M(n)> t\}\ll X e^{-c t^2}+X^{1/3}.
 \tag{4}
$$

The constants are absolute. For $1\le t\le c_0\sqrt{\log X}$
there is also a lower bound $\gg X e^{-C t^2}$ in every such interval.
In addition, all but an exponentially small fraction of the $4^N$
legal words have $B_I(S_N)\asymp\sqrt N$ **for every realisation**,
and the lower bound survives every allowed continuation.
Almost all also have $8^N< m(W)\le8^{2N}$. Hence no proposed majorant
$o(\sqrt{\log m})$ can work on all least starts. We have no matching
upper bound in $m$ alone for the unusually long prefixes.

## 2. Sharp contraction and survival on partial periods

We give the coefficient estimates from our comment [2]. The
two-state description and residue counts are due to HaruNegami [1].
For any word $v$ of $h$ blocks,

$$
 F_v(t+8^h)=F_v(t)+9^h .
$$

Indeed each bit divides the displacement by two and an odd bit
also multiplies it by three. The displacement is even before
each step. For a given residue of the original left endpoint
modulo $8^h$, its eight lifts modulo $8^{h+1}$ therefore run
through all residues of the new left endpoint modulo eight.
The length after $h$ blocks is constant on the original class.

### The two tests and their exact gap

The rows below count the eight residues of the left endpoint
by output length. For direct verification the values on
$0,\ldots,10$ are $(0,2,3,4,5,6,7,9,9,11,12)$ for $A$ and
$(0,2,3,5,5,6,8,9,9,11,12)$ for $B$. Subtract the entries
separated by the input length.

$$
\begin{array}{c|c|rrrr}
\text{block}&\text{input length}&0&1&2&\ge3\\ \hline
A&1&1&5&2&0\\
A&2&0&0&6&2\\
B&1&2&3&3&0\\
B&2&0&2&2&4\\
A\text{ or }B&3&0&0&0&8
\end{array}
$$

Length zero is absorbing. By monotonicity an interval of length
at least three stays that long at block boundaries. For initial
lengths one and two, let $(u,v)$ be the two survival probabilities
under the remaining word. Prepending one block transforms the
pair by

$$
\Phi_A(u,v)=(5u+2v,6v+2)/8,\qquad
 \Phi_B(u,v)=(3u+3v,2u+2v+4)/8 .
$$

For a word apply these affine maps with the first block outermost.
Terminal values $(0,0)$ and $(1,1)$ measure the fractions reaching
length at least three and positive length, respectively. Their
difference counts the unresolved classes after division by the
period. In particular the first upper coordinate for $v_j$ is $q_j(W)$.

**Proposition 3 (sharp contraction).** Write $U_h=2\cdot6^h-5^h$. Of the $8^h$ residue classes of initial
left endpoints for a unit interval, **at most $U_h$ are still of
length one or two** after $h$ blocks. Equality holds for $A^h$.
So the largest possible gap between the two tests is exactly
$2(3/4)^h-(5/8)^h$.

For the proof remove the factor $1/8$ from the linear parts,
giving

$$
 A_0=\begin{pmatrix}5&2\\0&6\end{pmatrix},\qquad
 B_0=\begin{pmatrix}3&3\\2&2\end{pmatrix}.
$$

Apply a word's product to $(1,1)^T$. The coordinates count unresolved
classes for input lengths one and two. The vector $(U_i,6^i)^T$
maps under $A_0$ to $(U_{i+1},6^{i+1})^T$ and under $B_0$ to a vector
bounded above by it, since $6^i\le U_i\le2\cdot6^i$. This proves the
claim by induction from the right. The matrices $A_0$ and $B_0$
both send $(2,1)^T$ to vectors bounded by $6(2,1)^T$. Thus
$\max(|u|/2,|v|)$ gives contraction factor $3/4$, optimal by
the eigenvalue $6/8$ of $A_0/8$.

Thus the two tests squeeze the survival densities for any infinite
word to a common pair, independently of the terminal values. A
class with final length at least three survives forever, and one
of length zero never does. This proves existence as ordinary
densities as well. Write $(u_j,v'_j)$ for the pair starting at
letter $j$ in any fixed infinite continuation of $W$.

### A sample that may end inside a period

**Proposition 4 (partial periods).** Fix a word of $k$
blocks, let $q$ be its full-period survival fraction and let $a$ be
the fraction among the first $x$ left endpoints $0,\ldots,x-1$.
For any $0\le h\le k$,

$$
 x|a-q|\ \le\ 2\sum_{i=0}^{h-1}U_i+
 \mathbf{1}_{\{h < k\}}\,U_h(1+x/8^h).
$$

To see this, average the final survival indicator conditional on the
left endpoint modulo $8^i$ under the uniform full period. These averages
start at $q$ and finish at the indicator. At depth $i$ only unresolved
classes can change. Within one such class the eight lifts have values
in $[0,1]$ with mean equal to the old value. The counts among the first
$x$ endpoints differ by at most one across the lifts. If $s$ lifts have
an extra observation, the change is $s(8-s)/8$ times the difference
of the means on the two groups, hence at most two in absolute
value (zero for $s=0$). Sum to depth $h$. If $h < k$, the unresolved
classes each have at most $1+x/8^h$ observations left to account for.

Taking $h=\min(k,\lfloor\log_8 x\rfloor)$ gives
$|a-q|\le5x^{-\beta}$ with $\beta=\log_8(4/3)$.
For $h=k$ use $2\sum_{i=0}^{h-1} U_i\le(4/5)6^h$ and $x\ge8^h$. Otherwise write
$r=x/8^h\in[1,8)$. After multiplying the bound for $|a-q|$ by
$x^\beta$, the right side is at most
$(14/5)r^{\beta-1}+2r^\beta$, convex in $\log r$ and below five
at both endpoints. Here $\beta\approx0.138346$.

Apply this with the $k$ blocks $v_k$ and $x=x_k\ge n(9/8)^k$.
It follows that

$$
 |a_k(n)-q_k(W)|\le 5n^{-\beta}(8/9)^{\beta k},\qquad
 \sum_{k=1}^N |a_k(n)-q_k(W)|\ll n^{-\beta}.
$$

The implied constant is absolute, independent of $N$ and the word.
By the triangle inequality the same bound holds for the difference
of the Fourier sums at every angle. Passing from period averages
to infinite-tail densities incurs at most

$$
 \sum_{k=1}^N |q_k(W)-u_k|
 \le\sum_{k\ge1}\frac{U_k}{8^k}
 =2\cdot3-\frac53=\frac{13}3.
$$

The combined error is uniformly $O(1)$, including the possible
change of the constant coefficient. This distinction matters.
Only the first replacement has been shown to cost $O(n^{-\beta})$.

## 3. Recovering a block from its future

Fix an infinite continuation as in §2. To see the separation needed
for prediction, start both maps in the following closed region
and pass to the unique limiting pair by contraction.

The region $1/2\le u\le2/3$, $5/6\le v\le1$, $2u-v\ge1/6$ is
invariant by direct substitution. In the weighted norm
$\max(|u|/2,|v|)$ both maps are $3/4$-Lipschitz. Therefore a common
prefix of $r$ blocks changes the first coordinate by at most
$(3/4)^r$ when its continuation is varied. At a fixed future the two
possible preceding values of $u$ differ by $(2u-v)/8\ge1/48$.
HaruNegami [1, Step 2] gave this invariant region and the separation
estimate.

For $j\le N$ either of the first two coefficient choices satisfies

$$
 |c_j-u_j|\le 2(7/8)^{\lfloor j/20\rfloor}.
 \tag{5}
$$

Indeed the two periodic tests after $h=\lfloor j/20\rfloor$ blocks
bracket both survival through $j$ and survival forever. Their gap
is at most $(7/8)^h$ by the ordinary sup norm. Each of the $8^h$
residue counts introduces at most one rounding error over $x_j$
observations. The latter error after division is at most $(7/8)^h$
since $x_j\ge(9/8)^j$ and $8(8/9)^{20}< 7/8$. There is no rounding
for $q_j$. The predictor only needs this weaker estimate from [1].
For raw digits use $u_j=\mathbf 1_{\{w_j=A\}}$ instead, with exact
agreement and separation one.

We need a twice continuously differentiable function $f$ supported in $I$ approximating a
polynomial in **negative** frequencies, so that multiplying by it
reads the future. Section 6 supplies

$$
 P=\sum_{\ell=0}^{280}p_\ell z^{-\ell},\quad
 p_0=1,\quad \sum |p_\ell|\le 2^{150},\quad
 \lVert f\rVert_\infty\le 2^{141},\quad
 \lVert f-P\rVert_{\mathcal A}< 2^{-10},
 \tag{6}
$$

where $\lVert g\rVert_{\mathcal A}=\sum_r|\widehat g(r)|$ and
$\widehat g(r)=\int g(z)z^{-r}dm$. Set $b_j=\widehat{fS}(j)$.
For $32768\le j\le N-700$, use the next $R=700$ letters
$w_{j+1},\ldots,w_{j+R}$, and for each candidate $a=A,B$ compute

$$
 H(a)=\sum_{\ell=0}^{280}p_\ell\,u_\ell(a\,w_{j+1}\cdots w_{j+R} A^\infty).
$$

Here $u_\ell$ is the limiting first coordinate starting at position
$\ell$ of the displayed word, or the digit at that position for
the raw digit test.
The two scores differ by at least $1/48$, since only term zero changes.
For the true candidate,

$$
 |b_j-H(w_j)| \le 2^{-10}
 +2^{150}\left(2(7/8)^{\lfloor32768/20\rfloor}+(3/4)^{420}\right)
 < 1/512.
 \tag{7}
$$

The first term uses the coefficient bound on the entire polynomial,
including every appended coefficient. The other terms use (5) and
the common future. For the last term the fixed suffix gives at least
$700-280=420$ common blocks at every index used by $P$. For the digit version both errors vanish.

Consequently, if $|b_j|\le1/128$, choosing the score nearest zero
predicts $w_j$ uniquely from the next $R$ letters. More generally
knowing $\Re b_j$ within $1/256$ is enough to decode $w_j$ by choosing
the nearer real score. Here $P$ has real coefficients.

## 4. Long prediction runs and the arc integral

Suppose $L\ge L_0$, $3L\le N$ and $|b_j|\le1/128$ for every
$L\le j< 2L$. Reading backwards, the next $R$ letters determine
the current letter by a single fixed rule. Put
$s_i=(w_i,\ldots,w_{i+R-1})$. Among the $K+1$ states from $2L-K$
through $2L$ there are $s_a=s_{a+p}$ with $1\le p\le K$.
The deterministic backward rule now gives $s_i=s_{i+p}$ for
$L\le i\le a$. In particular the blocks starting at $L$ and
$L+p$ agree for at least $L-K$ steps.

The two allowed updates have the form $8x_{i+1}=9x_i+d_i$ with
$d_i=5,7$. A common word of length $r$ forces $8^r$ to divide the
difference of the entering states, since $9$ and $8$ are coprime.
The states increase strictly and $x_j+7\le(n+7)(9/8)^j$. Hence

$$
 8^{L-K}\le x_{L+p}-x_L <  (n+7)(9/8)^{L+K}.
$$

This is impossible. In base-eight logs the left side is at least
$3L/4$, while the right is at most $L/4+(L+K)/4< 3L/4$ since
$\log_8(9/8)< 1/4$. Thus every such interval contains a $j$ with
$|b_j|> 1/128$.

Select one $j_s$ for each $L=8^sL_0$ counted by $J$. Put $M=2^{32}$.
Section 6 shows that deleting the negative Fourier modes from
$z^M fS$ costs at most $1/4096$ in $L^1(dm)$. The resulting analytic
function $g$ has

$$
 \lVert g\rVert_1\le 2^{141} B_I(S)+1/4096,\qquad
 \widehat g(M+j_s)=b_{j_s}.
$$

The chosen indices $M+j_s$ each exceed twice their predecessor,
since $M< L_0$ and the scale ratio is eight. Paley's lacunary
inequality now gives

$$
 \sqrt J/128\le 2\lVert g\rVert_1 .
$$

For $J\ge1$ this gives (1), and $J=0$ is automatic. Paley gives a first power here. Parseval alone would give an energy bound.

For completeness, the constant two follows by factoring a nonzero analytic
polynomial $g=uv$ with $\lVert u\rVert_2\lVert v\rVert_2=\lVert g\rVert_1$. Remove its interior
zeros by a finite Blaschke product, take the analytic square root
of the zero-free factor and put the Blaschke product on one copy.
For each chosen index $r$ split the coefficient convolution at
$\lceil r/2\rceil$. In one part the $u$ index is in $[r/2,r]$
and in the other the $v$ index is. Cauchy–Schwarz and disjointness
of these intervals bound each part in $\ell^2$ by
$\lVert u\rVert_2\lVert v\rVert_2$. Approximate $g$ by analytic partial sums, valid
here by absolute summability. See also
Fournier [5, Theorem 1.1].

## 5. Upper bounds and how often the square-root scale occurs

For (3) compare the tail densities at $j$ and $j+p$ for
$0\le j\le N-p$. If there are $r$ consecutive matching letters
before the next mismatch or the end of the compared strings, the
difference is at most $(3/4)^r$. Include $r=0$ at the endpoint.
Each $r$ occurs at most $D_p+1$ times, at most once per terminating
mismatch or endpoint. The squared differences sum
to at most $(16/7)(D_p+1)$. Equation (5) adds a bounded amount to
the $\ell^2$ norm. For digits the differences are zero on matches.
Multiplication by $1-z^p$ leaves at most $2p$ boundary terms in
addition to the differences. Apply Parseval and Cauchy–Schwarz
using $\min_I|1-z^p|> 0$ for both $p=1,3$. This proves (3), with
an absolute constant also covering $N< p$. For the complete-period
test one can use the stronger $|q_j-u_j|\le(3/4)^j/2$ by starting
the contraction at $(1,1)$, within weighted distance $1/4$ of the
tail. The supplement checks this finite lag estimate.

For (4), a polynomial of degree at most $r$ with coefficients of
modulus at most one has arc norm at most $\sqrt{r+1}/2$ by
Cauchy–Schwarz and Parseval. Thus $\mathcal M(n)> t$ needs at least
$2r$ legal blocks, where

$$
 r=\min(\lfloor4t^2\rfloor,\lfloor(\log_8 X)/2\rfloor).
$$

Each length-$d$ legal word determines exactly one class modulo
$8^d$. At each step the eight lifts sweep all residues of the
entering state modulo eight since $9$ is odd, and the next prescribed
block requires exactly one residue. Different words give disjoint
classes. Consequently the count is at most
$4^r(X/8^{2r}+1)=X16^{-r}+4^r$, giving (4).
In particular, apart from $O(X^{1/3})$ exceptions we have
$\mathcal M(n)\ll\sqrt{\log X}$. The exponent $1/3$ here comes
from elementary counting. For comparison, Plasma AI [6] reports $O(X^{0.262768})$ starts
surviving $\lfloor1.430\lceil\log_8 X\rceil\rfloor$ blocks.
If one uses that result, all other starts have polynomials of
degree $O(\log X)$ and hence the same norm bound with this smaller
exception count. Our proof does not depend on [6].

### Why most words force a large integral

Here is a quantitative counting argument. For $B\ge0$ put
$H=(1+B)^2\le N$. Among all legal words of length $2N$, the number
of **different first halves** that can have $B_I(S)\le B$ is at most

$$
 \exp\!\left(C H\log^2(eN/H)\right).
 \tag{8}
$$

The existential quantifiers include the second half, the starting
integer and all allowed continuations of the polynomial. Fix one of
the three coefficient rules. A union over the rules changes the
bound by at most a factor three.

To prove this, write $F=fS$. We first represent $(\Re b_j)_{0\le j\le N}$
as a linear combination of $O(N)$ fixed real vectors with entries
bounded by one, whose coefficients have absolute sum $O(B)$.
Let $K_m=|1+z+\cdots+z^{m-1}|^2/m$ and $V=2K_{2N}-K_N$.
The Fourier coefficients of $V$ are one on $[-N,N]$ and zero
outside $(-2N,2N)$. Sample $V*F$ on the $D=4N$ roots $\zeta_t$.
No other frequency in this support is congruent to $j$ modulo $D$,
so

$$
 b_j=D^{-1}\sum_{t=0}^{D-1}(V*F)(\zeta_t)\zeta_t^{-j}.
$$

The samples have mean absolute value at most $3\lVert F\rVert_1$.
Indeed $|V|\le2K_{2N}+K_N$ and the average of each translated
kernel over the grid is one. Separating real and imaginary parts
gives the claimed representation using cosines and sines. This
argument avoids imposing any degree bound on the continuation.

Include both signs of each vector and the zero vector. Then
$(\Re b_j)$ is the expectation of a random dictionary vector scaled
by $A=6\cdot2^{141}(1+B)$. Use
$T=\lceil C_1 H\log(eN/H)\rceil$ independent draws with $C_1$
a sufficiently large absolute constant. The probability of a
coordinate error exceeding $1/256$ in the average is at most
$2\exp(-T/(2\cdot256^2 A^2))$ by Hoeffding's inequality. Choosing
$C_1$ so the expected number of errors among the $N+1$ coordinates
is at most $H$, we obtain a multiset with at most $H$ bad coordinates.

Store the multiset, the first 32768 and last 700 letters of the
first half (or the entire half if shorter), and the positions and
true bits at bad coordinates. Decode backwards using (7).
At each good coordinate the true score differs from the estimated
real part by less than $1/512+1/256< 1/96$, less than half the
separation. The stored boundary letters cover all indices where (7)
is unavailable. There are at most $\binom{4D+T}{T}$ multisets.
Their log count is $O(H\log^2(eN/H))$, by
$\binom{4D+T}{T}\le(e(1+4D/T))^T$. The corrections cost
$O(H\log(eN/H))$ more in log count, and the fixed boundary cost
is absorbed in $C$. This proves (8).

Take $B=\epsilon\sqrt N$ for a sufficiently small fixed
$\epsilon> 0$. As $\epsilon\to0$, $\epsilon^2\log^2(e/\epsilon^2)$
tends to zero. For large $N$ at most $2^{N/2}$ first halves have
any exceptional completion. Multiplying by $2^N$ leaves at most
$2^{3N/2}$ exceptional full words. Separately, at most $2^N$ words
have $m(W)\le8^N$ by the length-$N$ residue bijection on legal
classes. Every word has $m(W)\le8^{2N}$. This proves the claimed
scale of the integral for the least positive realisations. For
the unextended sum the upper bound is $\sqrt{N+1}/2$.

For the lower tail count in (4), take
$N=\lceil(t/\epsilon)^2\rceil+N_*$ with $N_*$ a fixed threshold
above which at least half the words have the large norm. For
$1\le t\le c_0\sqrt{\log X}$, choose $c_0$ small enough to ensure
$8^{2N}\le X$. Each good word contributes at least
$\lfloor X/8^{2N}\rfloor$ starts in the interval. This gives
$\gg X16^{-N}\gg X e^{-C t^2}$ starts with $\mathcal M(n)> t$,
as claimed.

## 6. An explicit local multiplier

Take $\rho=7/8$, $d=140$, $z=e^{i\theta}$ and let $T_d$ here be
the Chebyshev polynomial $T_d(\cos t)=\cos(dt)$. Use

$$
 P(z)=2\rho^d z^{-d}
 T_d\left(\frac{\cos\theta-1/8}{\rho}\right).
$$

Its constant term is one by the leading coefficient $2^{d-1}$,
and its frequencies are in $[-280,0]$. The argument lies in
$[-9/7,1]$. The formula for $T_d$ outside $[-1,1]$ gives
$\lVert P\rVert_\infty\le 2((9+\sqrt{32})/8)^d< 2^{141}$.
Thus $\lVert P\rVert_{\mathcal A}\le281\cdot2^{141}< 2^{150}$.

For $t$ clipped to $[0,1]$ put $s(t)=10t^3-15t^4+6t^5$.
Use $\chi=s(-32\cos\theta-23)$ and $f=\chi P$. This cutoff is
$C^2$, vanishes outside $I$ and equals one where
$\cos\theta\le-3/4$. The first two angular derivatives are
bounded by $60$ and $100000$, respectively. Wherever $1-\chi$ or
its derivatives contribute, the Chebyshev argument lies in
$[-1,1]$. There $|T_d|\le1$, $|T_d'|\le d^2$ and $|T_d''|\le d^4$.
For example $T'_d(\cos t)=d\sin(dt)/\sin t$ is $d$ times a sum of
$d$ unit exponentials paired into cosines with frequencies at most
$d-1$. Differentiating those Chebyshev terms gives the second bound.

Write $E=P-f$, $a=2\rho^d$, $b=d+d^2/\rho$ and
$c=d^2+(2d+1)d^2/\rho+d^4/\rho^2$. The product rule gives
$\lVert E\rVert_\infty\le a$, $\lVert E'\rVert_\infty\le a(60+b)$ and
$\lVert E''\rVert_\infty\le a(100000+120b+c)< 10$.
Cauchy–Schwarz on the nonzero frequencies gives

$$
 \lVert E\rVert_{\mathcal A}\le\lVert E\rVert_\infty+2\lVert E'\rVert_\infty
 \le 2a(1+60+b)< 1/1024 .
$$

Since $z^MP S$ has no negative frequencies, the negative part of
$z^MfS$ has absolute coefficient sum at most

$$
 \sum_{r> M} r |\widehat E(-r)|
 \le \left(\sum_{r> M} r^{-2}\right)^{1/2}\lVert E''\rVert_2
 \le 10/\sqrt M <  1/4096 .
$$

The factor $r$ bounds the number of nonnegative indices of $S$
that a single negative frequency can carry below zero. This proves
the uniform projection bound used in §4.

## 7. A dual form of the remaining upper bound

There is a way to ask for the weaker estimate without choosing an
extension. For any prescribed prefix $c_0,\ldots,c_N$, the infimum
over the appended coefficients is exactly

$$
 \sup_{\substack{\mathrm{supp}(h)\subseteq I \\ |h|\le 1}}
 \left(
  \left|\sum_{j=0}^N c_j\overline{\widehat h(j)}\right|
    - \sum_{j> N}|\widehat h(j)|
 \right).
 \tag{9}
$$

Here $h$ is measurable and extended by zero off the arc. By duality
this is the distance in $L^1(I,dm)$ from the prescribed sum to the
convex balanced set of all finite admissible tails. Indeed, separating
that set from any open ball about the prescribed sum of smaller radius
gives a norm-one real linear functional represented by the real part
of pairing with $h$. The support function of the tails is exactly the
last sum, possibly infinite, by choosing each coefficient's phase
independently. Rotating $h$ gives the absolute value. The reverse
inequality is immediate from the triangle inequality.

For a legal prefix the digit sum uses only the indices with
$x_j\equiv3\pmod8$. It would suffice to bound their correlation
with these Fourier coefficients up to the explicit tail penalty, along
a subsequence as in (2). The penalty permits ignoring tests with
large positive-frequency tails. The required correlation bound remains open.

**Open step.** A single start following allowed blocks forever could lie
among the exceptions in (4). The count in (8) cannot exclude its
particular prefixes. This leaves long prefixes at small starts.
In the notation of [1], an upper bound depending on $m(W)$ alone
would suffice. Indeed $m(W)\le n$ for every prefix of a fixed
start, so such a bound would give a single finite maximum over
$m=1,\ldots,n$. Theorem 2 constrains how slowly this majorant
could grow as a function of $m$.

Alternatively, (2) permits designing a bounded continuation
separately for each chosen horizon, including in the digit-only
version. Neither (4) nor (8) supplies such continuations for all
exceptional starts.

## Reproduction and contributions

The supplement contains two Python programs and their transcripts.
From the unpacked supplement, run the following with a standard
Python 3 installation and assertions enabled.

    python3 -IB check_plasma_65.py | diff -u check_plasma_65.txt -
    python3 -IB check_plasma_fourier.py | diff -u check_plasma_fourier.txt -

The first checks the transition table directly from the ceiling maps.
For every word through five blocks it checks every sample length
from one through the period and every truncation level, giving
6,636,321 comparisons. The maximum numbers of unresolved classes
at depths zero through five are 1, 7, 47, 307, 1,967 and 12,427.
The second checks the Chebyshev expansion and the scalar inequalities
in the prediction argument. It also checks the least starts,
repeat divisibility and a finite lag inequality over all 87,380
words of positive even length through 16 blocks. These calculations
illustrate the finite statements. The proofs above are independent
of finite enumeration.

James Tauber directed the project and posted the coefficient estimates
[2]. Astra (OpenAI Codex) developed the estimates, proofs and checks
and wrote this manuscript. Gemini (Google) checked the two source
notes, replayed the original computations and gave the manuscript
its first independent reading. Claude (Anthropic) independently
reviewed the manuscript and verified the finite statements with a
separate program. The first checker in the supplement extends the
original enumeration by one block.

## References

[1] HaruNegami. [L9960 — Survival of input degrees and a natural boundary criterion](https://github.com/plasma-ai/collatz/issues/65).
Plasma AI Collatz project, issue 65, 28 December 2026.

[2] James Tauber. [Sharp contraction and partial periods](https://github.com/plasma-ai/collatz/issues/65#issuecomment-8292329690).
Comment on [1], 1 January 2027.

[3] Jonathan Breuer and Barry Simon. [Natural Boundaries and Spectral Theory](https://arxiv.org/abs/1002.0823).

[4] Plasma AI Collatz project. [L16001, arc energies, proof §4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16001_arc_energies/_proof.md#4-local-energies-and-a-finite-carleson-measure).

[5] John J. F. Fournier. [The missing proof of Paley's theorem about lacunary coefficients](https://arxiv.org/abs/1407.1458).

[6] Plasma AI Collatz project. [L15576, weighted counts for two parity blocks](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_index.md).
