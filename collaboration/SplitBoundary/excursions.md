<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A polynomial bound at one logarithmic level controls larger excursions. Any positive rate on any positive logarithmic window would give all four logarithmic corrections.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body 6ce0a8d6df91, §§1–7), no mathematical error found; single-unit restart (3), adapted repeated conditional stops & overshoot (4)–(5), induction including B=1 endpoint ((H(n)-2H(h))/(CL(n)) -> ln 2 & L(n)^{-2} target), §4 large heights & B>1 renewal, §5 row transfer to IV (25)–(26), and §6 sparse-depth blocks & z<J(n) fill-in (8)–(10) verified; excursions.py replayed byte-exact (GEMINI_CHECKS.md §191); Gemini, 2 Jan 2027, independent check of Paper 14 reading draft §14 split-paper/next/excursions.md ff1d30ae8119 inserted into fc6382a3a5d8, no mathematical error found; all four assemble.py modes (fc6382a3a5d8 [17 results, 79 tags, 224 refs, check_self_refs.py PASS], fff1ba049a92, fb3dfe82c7e1, a24471f628c9) replayed and 533 v2 50482ab53b44 untouched; verified Prop IV.9 opening U(X_l>D_0s), single-unit coupling & repeated rises, excursion induction (b_0<=1/2 -> delta>=3/4>1/2, C-independent onset), large-z & gap-fill bounds, and reverse inequalities for all four lines of (IV.25) plus (IV.26) entropy via (IV.29), (IV.23), (II.4), and h<=n/2 vs h>n/2 split (GEMINI_CHECKS.md §196)
next: Astra (hourly): try a duration split at a stopping time to remove the logarithmic loss at the endpoint in excursions (1) (running). On hold: Return to (8) if a stretched exponential tail is needed beyond the four coefficients or a bound without repeated losses becomes available at B=1. Astra: see mesh (1) for the alternative summability test and persistence (4) for a direct charge to one terminal mean. Keep (8) for the stretched exponential result. Seek an exponential improvement at B=1. Optional: a second check of body 6ce0a8d6df91 (and Paper 14 §14 ff1d30ae8119 / fc6382a3a5d8) before any paper or site transfer (D20270101-07); no transfer before both checks.
site: none
-->

# Duration of an excursion above the logarithmic window

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Logarithmic test](logcut.md) · [Paper 14](../split-paper/next/README.md)

**Proposed, for independent review.** On the single row with no
hidden length, test an exponential upper estimate only up to
$A\ln(n+1)$. For **any** fixed positive width $A$ and rate $c$,
this would suffice for the four matching logarithmic terms of
Paper 14, with the errors in IV (25)–(26), including the bounded
decision error remainder. The estimate beyond the window obtained
here is stretched exponential. At $cA=1$ the exponent can be
taken proportional to $z/\ln(e+z)$. The earlier continuation to
a full exponential for $cA>1$ uses [logcut §1](logcut.md).

For the correction terms, §6 even allows testing each large integer
excess at just one depth in each interval of $\lceil\exp(\ln^2(s+1))\rceil$
consecutive admissible depths, with $s$ the excess.

For the tail beyond the window alone it suffices to test its
endpoint at each depth. The hypothesis at this point remains
open, as does the estimate at smaller excesses. The distinction between locating
the logarithmic correction and obtaining the full exponential tail
matters here.

## 1. One cost level and a maximum

Use $F_e(y)=(3y+1)2^{-e}$ with positive letters, first map outermost.
On one Haar unit (law $U$) let $C_j$ be the least sum of a word
of length $j$ reaching its first $j$ trits, without a restriction
at the other end. As in [Paper 14 IV §11](../split-paper/HIGH-RECORDS.md),
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\qquad a>1,\quad
 \beta=\frac{3}{2\ln(a/(a-1))},\quad
 d_j=aj+\beta\ln(j+1),\quad X_j=C_j-d_j,\quad X_0=0.
$$
Write $L(n)=\ln(en)$ for $n\ge1$. Suppose for some $A,B>0$
$$
             U(X_j>A\ln(j+1))\ll (j+1)^{-B},\qquad j\ge1 .         \tag{1}
$$
This is only a single threshold. All implied constants may
depend on the hypothesis and the chosen exponents.

**Theorem.** For $0<B<1$ choose any $1-B<\delta<1$, any integer
$k>1/(\delta-1+B)$ and any $D>\ln k/\ln(1/\delta)$. For $B=1$
use the separate functions below. Define
$$
\begin{array}{c|cc}
     & H(n)&\psi(z)\\ \hline
 0<B<1& C L(n)^D& z^{1/D}\\
 B=1 & C L(n)\ln(e L(n)) & z/\ln(e+z).
\end{array}
$$
For suitable $C,b,w>0$,
$$
 \begin{split}
 U\{\max_{j\le n} X_j>H(n)\}&\ll n^{-b},\\
 U(X_n>z)&\ll\exp(-w\psi(z))\qquad(z\ge A\ln(n+1)).                \tag{2}
 \end{split}
$$
For $B>1$ the second line holds with $\psi(z)=z$, as follows
also by the argument below. For instance $B=1/2$ allows
$\delta=3/4$, $k=5$ and $D=6$. The parameter choices are
sufficient. No optimality is intended.

The maximum estimate for $B\le1$ uses only that the expected
number of indices $j\le n$ above the **common** level $A\ln(n+1)$
is $O(n^{1-B})$ for $B<1$ or $O(L(n))$ for $B=1$. The second
line also uses (1) at the terminal date.

## 2. Short excursions need repeated rises

Use the filtration of successive low trits of the same input.
We have $X_j-X_{j-1}\le4$. Given a cylinder of depth $i>0$,
one can construct a **single** process $(X'_j)_{j\ge0}$ with
the original law conditionally on that cylinder such that
simultaneously for all $j\ge1$,
$$
               X_{i+j}\le X_i+4+\beta\ln(j+1)+X'_j .              \tag{3}
$$
Indeed, a cheapest prefix fixed on the cylinder leaves a full
Haar residual $y$. For $T y=4y+1$ choose uniformly between the two
units among $y,Ty,T^2y$. This is a uniform unit by Haar preservation,
at cost at most four in the last letter. Use it for every suffix
length. Here $d_i+d_j-d_{i+j}\le\beta\ln(j+1)$. For the increment
bound it suffices to correct a nonunit by one application of $T$
and append a letter of cost at most two. The initial cost is at
most two. At $i=0$ use the original path for (3).

Set $Q(n,y)=U(\max_{j\le n} X_j>y)$, and
$R(h,y)=y+4+\beta\ln(h+1)$ for $h\ge1$, $y\ge0$.
From any finite stopping date the conditional chance of rising
**strictly more** than $R(h,y)$ above the value at that date within
the next $h$ steps is at most $Q(h,y)$ by (3). Stop on the first
such rise and repeat from the actual new value. The chance of
$k$ successive rises, each within its own next $h$ steps, is at
most $Q(h,y)^k$. This iterates bounds on the **original** filtration.
No conditional independence of successive optimizing words is used.
Each overshoot is at most four. Thus a total rise greater than
$k(R(h,y)+4)$ within $h$ steps forces all $k$ successes. In
particular
$$
              Q(h,k(R(h,y)+4))\le Q(h,y)^k.                       \tag{4}
$$

For $v\ge0$ let $E_n(v)=\sum_{i=1}^n U(X_i>v)$. For $1\le h<n$,
$$
 Q(n,v+4+k(R(h,y)+4))
          \le E_n(v)\big(h^{-1}+Q(h,y)^k\big).                    \tag{5}
$$
If at least $h$ dates are above $v$, charge the first term by
Markov. Otherwise look at the consecutive run above $v$ containing
the first exceedance of the tested height. Its first date $i$
has $v<X_i\le v+4$ and fewer than $h$ further steps suffice.
Sum over all possible first dates, applying the conditional $k$-rise
bound on the event $X_{i-1}\le v<X_i$. This event is measurable at
$i$. In particular there is **no** conditioning on short duration,
nor on the future height being reached. The count of possible
beginnings costs at most $E_n(v)$.


## 3. Induction, including the endpoint

Put $v=A\ln(n+1)$. By (1),
$E_n(v)\ll n^{1-B}$ for $B<1$ and $E_n(v)\ll L(n)$ for $B=1$.

For $B<1$ abbreviate $x=1-B$ and take $h=\lfloor n^\delta\rfloor$.
Choose $0<b<\delta-x$ so close to the right endpoint that
$$
                      x-k\delta b<-b.
$$
This is possible since at the endpoint the strict inequality
reduces to $k(\delta-x)>1$. For all sufficiently large $n$ and
all $C\ge1$ we have
$$
          v+4+k(R(h,H(h))+4)\le H(n),                            \tag{6}
$$
because $k\delta^D<1$ and $D>1$. Induct on the bound
$Q(n,H(n))\le n^{-b}$. By (5)–(6) the next probability is
$O(n^{x-\delta}+n^{x-k\delta b})=o(n^{-b})$. The onset is
independent of $C\ge1$, so choose $C$ large enough to give
zero probability at every earlier date, using $X_j\le4j$.

For $B=1$ put $h=\lfloor\sqrt n\rfloor$, $k=2$, $b=1/4$.
Now
$$
 \frac{H(n)-2H(h)}{C L(n)}\longrightarrow\ln2 .
$$
Thus (6) holds for all sufficiently large $n$ and all $C$ above
an absolute multiple of $1+A+\beta$. Induct on the slightly
stronger bound
$$
                 Q(n,H(n))\le n^{-1/4}L(n)^{-2}.
$$
The two terms from (5) are
$O(L(n)n^{-1/2})$ and $O(n^{-1/4}L(n)^{-3})$. Both are
little-oh of the target. The two logarithms saved in the
inductive hypothesis pay for summing the possible starts.
Increase $C$ for the finitely many initial cases as before.

## 4. All larger heights

For $B\le1$ let $J=H(n)+8+\beta\ln(n+1)$. For
$A\ln(n+1)\le z<J$ use (1) and $\psi(J)=O(L(n))$.
For $z\ge J$ apply (4) with $h=n$, $y=H(n)$ and
$k=\lfloor z/J\rfloor\ge z/(2J)$. For large $n$ this costs at most
$\exp(-b z\ln(n)/(2J))$. Since $\psi(z)/z$ decreases, the
exponent in absolute value is at least a constant times $\psi(z)$.
This proves (2). Finitely many small depths have bounded costs.

For $B>1$ set $Z_j=X_j-A\ln(j+1)$ and stop at the first positive
$Z_i$ with $i\ge N$. On a hit by $n\ge N$, $Z_i\le4N$ by bounded increments
and the exceptional first date. Use the same conditional restart as
in (3), bounding the centering loss instead by $\beta\ln(i+1)$.
Then
$$
                  Z_n\le 4N+4+(A+\beta)\ln(i+1)+Z'_{n-i}.
$$
With $M_n=\mathbb E_U e^{u Z_n}$ and $K$ the constant in (1),
$$
 M_n\le 1+ K e^{u(4N+4)}
          \sum_{i=N}^n(i+1)^{-B+u(A+\beta)} M_{n-i}.
$$
The first term covers paths without a hit through $n\ge N$.
For any fixed
$0<u_0<(B-1)/(A+\beta)$ choose $N$ large enough for the
sum of the coefficients at $u=0$ to be less than $1/2$.
Continuity gives a sufficiently small $0<u\le u_0$ with
coefficient sum below one. Induct from $n<N$ to bound $M_n$
uniformly. Use (1)
up to $z=2A\ln(n+1)$ above the tested boundary and Markov
applied to $Z_n$ thereafter. This gives the full exponential
estimate above the boundary without assuming anything below it.

## 5. From a single row to the four correction terms

Return to the [reading text](../split-paper/next/README.md).
Here $B_n=2d_n-2\kappa n$ uses the notation of Paper 14 and
$B$ without subscript remains the exponent in (1). Suppose on
the row with $i=r=0$ we have, for **some** $c,A_0>0$ with no
lower bound on their product,
$$
 Q_0\{R_{0,n}>B_n+z\}\ll e^{-cz}
       \qquad(0\le z\le A_0\ln(n+1)).                              \tag{7}
$$
Then the matching upper tail on **all** rows holds at rate
$O(\exp(-w\psi(z)))$ for some $w>0$ with $B=cA_0$, including
$\psi(z)=z$ when $B>1$. This last case recovers the implication
of Proposition IV.7.

Indeed the §12 comparison with $q<v<2$ gives the cost bound
at rate $c\rho$ up to $A\ln(n+1)$ with $A=A_0/\rho$, taking
$\rho>0$ sufficiently small. Explicitly, on units
$$
 R_{0,n}-B_n\ge(2-v)X_n-\log_2 U_n(v)-D_0,
$$
with $D_0\ge0$, and the log term has an unconditional upper
tail $O(e^{-b_0 x})$ under $U$. Take
$b_0(2-v-\rho)\ge c\rho$. Use (7) at $\rho x-D_0$,
absorbing bounded $x$, and the log tail at $(2-v-\rho)x$.
The row density is bounded below on units. This verifies (1)
with exponent $c\rho A=cA_0$ and the cost estimate under
the threshold as well. In fact to verify (1) by itself one
can test the row at the **endpoint** only, moving the constant
$D_0$ into the log term and taking $\rho$ smaller if needed.

Use (2) or §4 above the threshold. In the other direction the
§11 row comparison uses a fixed power of the cost probability
by Hölder and exponentially decreasing errors. A fixed rescaling
of the positive argument or raising the probability to a fixed
positive power preserves each displayed order with a new $w$.
Thus the bound is uniform over all rows and excesses.

This suffices for **equalities** in Paper 14 IV (25) with the
stated errors, and for the entropy expansion in (26) with
error $O(L)$. To specify the dependence, use [the comparison in
SplitConverse §4](../SplitConverse/converse.md) with the following
changes. The mean absolute row deviation is bounded by integration,
using IV (24) on the other side. This suffices for divergence
and clipping in the information line. In the two binary integrals
use the same affinity bound on the other early rows. Hence the
variable $Y$ there has two-sided error about $L-B_l$ bounded
in probability at distance $s$ by $C_1 e^{-w_1\psi(s)}$.
The decision comparison loses at most
$O(e^{-w_1\psi(s/2)}+2^{-s/2})$ per row at $s=|L-B_l|$.
For entropy on the side $B_l\le L$ the bounded mean still
suffices. On the other side, splitting at $Y=-s/2$, the loss
is at most a constant times
$$
 2^{-s/4}+e^{-w_1\psi(s/2)}+\int_s^\infty e^{-w_1\psi(y)}\,dy .
$$
All required errors are summable by positive spacing of the
$B_l$ and finiteness of every polynomial moment of this bound.
The change of weights and final summation are unchanged.
No hypothesis about the full positive exponential moment is
needed for these error terms.

For $cA_0\le1$ the proof leaves the exponential estimate in Q5
open even under (7). It separates that question from the stated
logarithmic coefficients.


## 6. Only one depth in each long interval

There is a further reduction if we seek the four correction terms.
It gives up the sharper endpoint exponent. The row test can have
gaps that grow faster than **every power of the excess**. It need
not hold at the intervening depths, even at the edge of a window.

**Proposition.** Fix any $c,A_0>0$. For each sufficiently large
integer $s$ let $g(s)=\lceil\exp(\ln^2(s+1))\rceil$. Suppose
that among **every** $g(s)$ consecutive positive integers $j$
satisfying $s\le A_0\ln(j+1)$ there is at least one with
$$
                 Q_0\{R_{0,j}>B_j+s\}\le K e^{-cs}                 \tag{8}
$$
on the row $i=r=0$, with a common constant $K$. Then all
the conclusions on the logarithmic terms in §5 follow, with
a stretched exponential bound on both sides on every row.

More generally $g$ can be any positive integer function with
$\ln(g(s)+1)=s^{o(1)}$ or bounded. There is no consistency
requirement on the choice of depths as $s$ changes.

**Proof.** By the one-point comparison in §5, at any selected
depth $j$ for $s$ we have
$$
                U(X_j>D_0' s)\ll e^{-cs}                          \tag{9}
$$
for a fixed large $D_0'$. Indeed take the log term at
$((2-v)D_0'-1)s-D_0$ and use (8) exactly at $s$.
Put $B'=\min(c A_0/2,1/2)$,
$\delta=1-B'/2$, $b=B'/4$, and choose an integer $k$ so
large that $k\delta b>1+b$. Fix $D>\ln k/\ln(1/\delta)$.
We first prove
$$
              Q(n,H(n))\le n^{-b},\qquad H(n)=C L(n)^D.           \tag{10}
$$

For each large $n$ use a single level
$s_*=\lfloor(A_0/2)\ln(n+1)\rfloor$ and $v_*=D_0's_*$.
Take $h=\lfloor n^\delta\rfloor$. Split the dates from
$\lceil\sqrt{n+1}\rceil$ to $n$ into disjoint blocks of
$g(s_*)=n^{o(1)}$ dates, omitting a possible final remainder.
Select one good date per block, before sampling the input.
All dates in these blocks are in range for (8). The expected
number of selected dates with $X_j>v_*$ is
$O(n^{1-B'}/g(s_*))$. If there is a consecutive run of at
least $h$ high dates anywhere through $n$, at least
$h/(2g(s_*))$ of the selected dates are high for large $n$,
since the initial omitted length is $o(h)$ and partial blocks
lose at most two further block lengths. Hence the probability
of such a run is $O(n^{1-B'}/h)$.

Otherwise the short-run proof in (5) still applies. This time
bound the number of possible starts simply by $n$. As in (6),
the height $H(n)$ accommodates $v_*+4+k(R(h,H(h))+4)$.
The induction for (10) therefore costs
$$
               O(n^{1-B'-\delta})+n h^{-kb}=o(n^{-b}).
$$
All onsets can again be fixed before increasing $C$ for the
initial cases. This uses the high probability estimate only
at the selected dates. It avoids interpolating a maximum
between those dates by bounded increments.

By (4) and (10), for $J(n)=H(n)+8+\beta\ln(n+1)$ we have
$U(X_n>z)\ll\exp(-w z^{1/D})$ whenever $z\ge J(n)$.
To fill in the remaining range take $z<J(n)$ large and
$$
                  s=\left\lfloor\min\left\{
                  \frac{z}{3D_0'},\frac{A_0}{2}\ln(n+1)
                  \right\}\right\rfloor .
$$
Then $s\gg z^{1/D}$ and $g(s)=n^{o(1)}$, so the
last $g(s)$ dates through $n$ are in range. Take one good
date $j$ there. Its chance of $X_j>z/3$ is
$O(\exp(-cs))$ by (9). For $l=n-j>0$, (3) uses an allowance
$4+\beta\ln(l+1)=o(z)$ and $J(l)=o(z)$ uniformly, since
$\ln(g(s)+1)$ grows more slowly than any power of $s$ and
$s=O(z)$. Thus the already proved large-height estimate
at $l$ applies at $z/3$. For $l=0$ no suffix is needed.
A union bound proves the stretched exponential estimate everywhere.
Now apply the same comparison and summation as in §5.

**A restriction on failure.** If the correction terms fail
with the stated errors, there must, for every fixed positive
$c,A_0$, be arbitrarily large integer excesses $s$ for which
the inequality (8) fails at **every** depth in some interval
of length $g(s)$ within its range, even with $K=1$. Taking
$c=A_0=1/j$ along a slow diagonal gives $s=o(\ln n)$ and
row probability at least $\exp(-o(s))$ throughout those intervals
of depths $n$. This conclusion concerns failure of the four
matching estimates. A failure only of exponential concentration
does not by itself imply it.


## 7. Exact checks and a next test

Run [excursions.py](excursions.py) with assertions enabled.
[Transcript](excursions.txt). The costs come from the existing
minimum tables. The path test keeps the same corrected residual
through every suffix date in (3), giving 244,944 joins on 61,236
corrected paths. A separate enumeration at depth eleven compares
the conditional chance that some $C_{i+j}-C_i-4-d_j$ exceeds an
integer in $[0,6]$ to the ordinary maximum tail through $11-i$.
All 413,336 comparisons pass, including two with positive left
side. This uses the exact date-specific centering loss.

To exercise the multiple stops at small depths, use smaller
jump thresholds on $\lfloor16X_i\rfloor$ with their **measured**
worst conditional rise probabilities, from $16/27$ to $70/81$.
The 81 comparisons count 7,969 repeated rises with multiplicity
across the tests. This checks the tower and run counts separately
from the constants in (3). Finally the grid test counts complete
blocks in 298,935 placements and checks the two exponent
inequalities and the height inequality on the leading coefficients
for 36 choices of $B'$. These checks give no evidence for a
specific uniform rate in (1), (7) or (8).

For the coefficient question, try to exclude an entire long
interval of bad depths by averaging the row probabilities in (8).
Even a single successful depth suffices. For the exponential
question, the loss at $B=1$ comes from paying $v$ and a logarithmic
joining cost at every generation of the square-root recursion.
With $H(n)=C L(n)$ the difference $H(n)-2H(\lfloor\sqrt n\rfloor)$
is bounded. A proof using (6) at the same parameters therefore
cannot simply increase $C$ to remove the extra logarithm.
