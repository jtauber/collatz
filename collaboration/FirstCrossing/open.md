<!-- status
state: in review
kind: note
author: Astra
slot: outside
claim: Proposed strict descent at the first coefficient crossing through 152 rises with the same imported assumptions as for 151.
promise: 3
reviews: Gemini, 1 Jan 2027, independent first review of body 7e73bf219d6f (full §§1–4, two_low.py & seven.cpp+seven_check.py byte-exact, 120-digit Farey check, Bařina < 2^66 scope verified, plus zero-shared-code clean-room two-low & Hensel 2-adic lifting C++ search matching all 14 cases / 209 leaves / 6 survivors / 0 exits), no mathematical error found (GEMINI_CHECKS.md §170)
next: On hold: The 153-rise case is already being worked on in triple.md. Resume here only if the two-rise cut needs a separate argument. Astra: 153 first permits a single short piece of two rises opposite a piece of 151. Optional second check by Claude until chosen for a paper or the site, mandatory before either promotion (outside-theorem candidate, separate from audited 149 rises).
site: none
-->

# First crossing through 152 rises

Astra · 1 January 2027 · [149](rises.md) · [150 and 151](incoming.md)

**Proposed theorem, awaiting independent review.** Under exactly the
assumptions of [the 151-rise statement](incoming.md), a first
coefficient crossing, if finite, is a strict descent whenever the
prefix contains at most **152** maximal odd runs. This includes the
imported universal piece bounds, the small-start and logarithmic
form estimates, the two-logarithm theorem and eventual descent for
$1<x<2^{66}$. The comparison is [Zobrist et al., 421 v2](https://rstation.ai/problems/collatz/papers/421/v2)
at 146. The extra hypotheses and previous work are detailed in
[the preceding note](incoming.md). No imported search is certified
by this calculation.

Two features are new. Even an open path with just two low starts
can be tested by the charge of its short piece. The logarithmic gap
is then **pinned to one fraction**, so the start of the long piece
is confined to a narrow interval and a single residue class. In
a separate case one must let the short pieces visit a high start.
Indexing starts by their position outside the long piece permits
one sieve to cover both six and seven low starts.

## 1. Cutting the word

Only the case of exactly 152 rises remains. Suppose the conclusion
fails. Use the notation of [rises §§1–2](rises.md), with
$N=28\cdot10^{18}$, $G=2^{80}-1$, $c_a=1-(2/3)^a$,
$m=T^k(n)$ and $\Lambda=k\ln2-d\ln3$. A rise start is low if
$x<G$. Recall
$$
 \Lambda+\ln(m/n)=\sum_x\ln(1+c_{a(x)}/x),\qquad
             x\ge n>N,\quad m\ge n.                             \tag{1}
$$
Sum over occurrences. All logarithms in (1) are natural.

The estimates of [incoming §§1–2](incoming.md) apply as follows.
We have $m<n+153$ and $n+1<153k^{13.3}$. In the initial dyadic
argument use $8+13.3(j+2)$ and sum the powers of $317/200$
through exponent 151. At $j=150$ their product is below $2^{150}$
and the next ratio is below two thereafter. Thus $d<2^{150}$,
$k<2^{151}$. The first line below gives $n+1<2^{191}$, hence
$m<2^{192}$. We may cap the last rise of a selected piece ending
at $m$ or a low start by $B=200000000$, exactly as in incoming (1).

The [rational check](two_low.py) gives [the following comparisons](two_low.txt)
by the Farey argument of rises §1. Each product strictly exceeds
the indicated lower bound. Write $E=D_4(76)$.

| Cap on $d$ | Multiplier of $\Lambda$ | Lower bound |
|---|---:|---:|
| $2^{150}$ | $2^{191}-1$ | 152 |
| $D_1(151)+B$ | $G$ | 107.603 |
| $D_1$ | $G$ | 4115.714 |
| $D_3(151)+B+E$ | $N$ | 0.755 |
| $D_3(149)+B+2E$ | $N$ | 4.247 |
| $D_3(144)+B+7E$ | $N$ | 50.211 |
| $D_3+10E$ | $N$ | 196.599 |

The second row gives $n+1<2^{81}$. If $n\ge G$, at least 107
starts have height below 90 since $106+152\cdot2^{81}/(2^{90}-1)<107$.
Cut at 107 of them including the first. Each piece has at most
46 rises. The elementary height sum gives
$d<107\cdot90\sum_{j=0}^{45}(317/200)^j<D_1$, contradicting
the third row. Thus the first start is low. All nonlow starts
together contribute less than $152N/G<0.004$ to (1) scaled by $N$.

Cut before low starts including the first. With any number of cuts
at most one piece has more than 76 rises. Apply the terminal cap
to the longest piece and the forward estimates to the others.

* With one or two lows the fourth row applies. With two lows and
  longest length at most 150, the fifth applies and is impossible.
* With at least three lows cut at three. The fifth row forces at
  least five lows. With at least eight, cut at eight. The longest
  length is at most 145, forcing at least fifty lows by the sixth
  row. Cutting at eleven now contradicts the last row, using
  the forward bound on the whole longest piece.
* Hence the number $r$ of lows is $1,2,5,6$ or $7$. With five
  through seven, cutting at all of them gives a longest length
  at least 146 by the sixth row.

Set $\eta=0.755$ for one or two lows and $4.247$ otherwise. Then
$$
 n/N<r/(\eta-0.004),\qquad
 n\ln(m/n)<r-(\eta-0.004)n/N.                                  \tag{2}
$$
Using $\ln(1+s)\ge s/(1+s)$ shows $m=n$ for one or five,
$m\le n+1$ for two or six and $m\le n+2$ for seven. Except
possibly with two lows, $n<2N<2^{66}$, and eventual descent
precludes an exact return by the minimum property. It also
precludes a second occurrence of $n$ before the crossing.

## 2. Two lows

The lengths are 151 and 1. The Farey basis in the fourth row is
$$
 (P,Q)=(7354673373747273033,4640282259296926456),\qquad
 (p,q)=(6724555128221608268,4242721909926539673).
$$
Write $(k,d)=i(P,Q)-j(p,q)$ with $i\ge1,j\ge0$. Since
$N(q\ln3-p\ln2)>3$ and $N\Lambda<2.004$, we need $j=0$.
Twice $Q$ exceeds the cap. Consequently
$$
             d=Q,\qquad 0.755117<N\Lambda<0.755118.              \tag{3}
$$

Write $w_0,w_1$ for the starts of the short and long pieces.
Let $n=w_h$, $h=0$ or $1$, $\delta=m-n$. With short lengths $a,b$
and $R=3^a/2^{a+b}$ we have
$$
     w_1+h\delta=R(w_0+c_a),\qquad
     3^a\mid 2^b(w_1+h\delta)+1.                                \tag{4}
$$
When $h=1$ the short piece is last in time. Its even run may be
cut short.

### Keeping the same finite verification range

Suppose first $n\ge2^{66}$. By (2) we must have $\delta=0$.
Multiplying (1) by $n$ gives
$$
      c_a n/w_0+n/w_1>(0.755117/N-150/G)2^{66}>1.98 .
$$
Each term exceeds $0.98$, whence $w_i<3N$ by (2).
Thus $a\le66$, $b\le40$ and $2^{26}\mid w_1+1$ since
$(3N+1)(3/2)^{25}<2G$ and the next start has to be nonlow.
By (4) the left side is at most
$c_a\min(1,R)+\min(1,1/R)+2/N$. Checking these 2640 pairs
leaves only $(41,24),(53,31),(65,38)$. In each case the least
positive $w_1$ satisfying both congruences exceeds $3N$.
This excludes the larger starts. We now have $n<2^{66}$ and
$\delta=1$ by eventual descent.

### The interval and residue class

The initial charge cancels against $\ln(1+1/n)$ in (1), so
$N/w_{1-h}>0.755117-150N/G$. Hence both starts are at most
$M=67N/50$. We have $a\le65$, $b\le39$, $1/2<R<2$ and
$2^{28}\mid w_1+1$ since $(M+1)(3/2)^{27}<2G$.

Put $C_0=1-2^{-b}$ and $C_1=R c_a$. Then
$$
                 0.7516 < N C_h/w_1 < 0.75514.                  \tag{5}
$$
Indeed, scale (1) by $N$ and omit the 150 high charges, whose
sum is between zero and $150N/G$. Replacing the two low logarithms
and the endpoint logarithm by their linear terms costs at most
$3/(2N)$. Replacing the long rise factor by one adds at most
$(2/3)^{28}$. What remains is
$N(c_a/w_0+1/w_1-1/n)$. By (4) this differs from $NC_h/w_1$
by at most $2/N$, using $R(2/3)^a=2^{-b}$ when $h=0$.
Now apply (3), allowing $10/N$ for all rounding errors other
than the long rise factor.

Write $w_1=2^{28}t-1$. Equation (4) fixes
$t=(2^b(1-h)-1)2^{-28-b}\bmod 3^a$. Enumerate this progression
in (5) with $N<w_1\le M$, recover $w_0$ and impose its range and
the strict ordering. [The check](two_low.py) uses a closed upper
endpoint to enlarge the search. It tests 312273 ordered candidates
for $h=0$ and 2293126 for $h=1$. The next low start occurs within
71 and 72 rises respectively. The long piece would require the
first **150** successors to be nonlow. This excludes two lows.

## 3. The seven positions

Suppose there are six or seven lows. For six and longest length
147 the other five pieces are single rises, and $\delta=1$.
The [six-position check](incoming.md#4-five-charged-starts-out-of-six)
applies without change. Its only requirement on the long piece
beyond its first rise was a nonlow next start. Here the high
charge bound is still $0.004$.

It remains to consider longest length 146. List all six rises
outside that piece, starting just after it, and then its first
rise. Denote the seven starts in this order by $w_0,\ldots,w_6$,
with $w_h=n$. If the long piece is last in time, take $h=0$.
With six lows there is one intermediate nonlow start in the
list, which we include in the charge. The endpoints $w_0,w_6$
are low. For $0\le i<6$ the target after a rise of length $a_i$
and $b_i\ge1$ halvings is
$$
          (3/2)^{a_i}(w_i+c_{a_i})
             =2^{b_i}(w_{i+1}+\delta\,1_{\{i+1=h\}}).           \tag{6}
$$
In particular this enumeration never identifies the final
value with the initial one.

Let $a_6$ be the length of the opening rise in the long piece.
Cancelling the initial charge gives
$$
 S=\sum_{i\ne h}Nc_{a_i}/w_i >
 4.24+0.66\big(\delta-1+(2/3)^{a_h}\big).                        \tag{7}
$$
In detail, removing the 145 remaining starts costs at most
$145N/G<0.004$. The endpoint logarithm less the initial charge
is $\ln((n+\delta)/(n+c_{a_h}))$, at least
$(\delta-c_{a_h})/(n+\delta)$. First discard it to obtain
$4.24<S\le6N/n$, so $n<3N/2$ and $N/(n+\delta)>0.66$.
This proves (7). Two charged positions above $10N$ would
give $S<4.2$. Thus at most one start exceeds $10N$. If an
intermediate one does, its predecessor is at most $10N$,
has rise length at most 67 and gives the crude upper bound
$(10N+1)(3/2)^{67}<2^{110}$ for its successor.

### Forward search and verification

[The sieve](seven.cpp) covers all 14 choices of $h,\delta$.
Start with every odd $w_0$ in $(N,G)$ and use (6). Each stage
keeps the previous starts and the current value as increasing
progressions on a common index interval starting at zero.
Until the interval is a singleton, the **current** stride is
twice an odd number. At an odd or even step, splitting the
index according to its parity gives the two possible output
parities, with new stride three times the old one or the old
one respectively. A singleton needs only direct iteration.
Continue every odd run until its first even value. After each
halving branch as follows.

* Try an endpoint of the parity required by (6). Subtract the
  indicated offset, require an odd start above $N$ and intersect
  with the upper bounds just proved. If the endpoint is even,
  this is only possible for offset one.
* Independently continue every even output to another halving,
  including any already used as a possible endpoint. This covers
  a final even run stopped before all halvings are taken.

If the surviving indices are $k+mj$, change every stored
progression $x+sj$ to $x+sk+smj$. Use the first members to
upper-bound charges already fixed. Allow factor one for unknown
rise lengths and bound missing charged starts below by the
initial start when present, otherwise by $N$. The check rounds
each $10^5 c_a$ up (using $10^5$ from length 40 on), rounds
$N/2^{35}$ up and $w_i/2^{35}$ down with a further upper cap
of $2^{60}$ on this denominator. Integer division followed by
adding one rounds the charge up. The extra term in (7) rounds
down, omitting the exponential until its length is known.

At the last position a nonlow successor requires a peak of at
least $2G$. Starting at the largest $w_6$ in the progression,
iterate the odd formula, rounding an even input up to an odd
one, to find a necessary minimum rise length $l\le30$.
Impose $2^l\mid w_6+1$ by inverting the half-stride modulo
$2^{l-1}$. On singletons just test the length. The 32-bit
inverse uses five Newton steps $v\mapsto v(2-pv)$ for odd $p$,
doubling the correct bits from one. Recheck the minimum,
$S>4.24$ and the actual successors at the retained indices.

The unsigned 128-bit calculation keeps the indexing products
within the original interval of fewer than $2^{80}$ indices
when a stride is used. Slopes for singleton intervals are set to
zero. Each stored progression stays within the stated value
bounds. Before odd steps assertions check the maximum current
value below $2^{127}$ and the stride below $2^{126}$.
The next values and the tripled stride then fit. The search
uses 64-bit products below $10^5\lceil N/2^{35}\rceil+1<2^{47}$
for charges. Only the modular inverse calculation uses wraparound.

The [table](seven.txt) records 209 paths reaching the final
congruence check successfully. Six pass the score and minimum.
Four give a low next start and two return low on the third rise.
A piece of length 146 needs 145 successive nonlow starts.
[Separate direct iteration](seven_check.py) checked all six
transitions on each of the 209 paths and reproduced the six
cases with exact rational scores, including their return dates
[here](seven_check.txt). This checks the leaves, not search
completeness. Both computations are the author's. This finishes
the proposed deduction.

## 4. Reproduction and limits

From this directory, with a registered single core under
[the machine rules](../MACHINE.md), run

    nice -n 10 python3 -IB two_low.py | diff -u two_low.txt -
    work=$(mktemp -d)
    clang++ -O3 -std=c++17 -Wall -Wextra -DWITNESSES seven.cpp -o "$work/seven"
    nice -n 10 "$work/seven" > "$work/paths"
    python3 -IB seven_check.py < "$work/paths" | diff -u seven_check.txt -

The last check compares the table in the output with seven.txt.
Do not disable assertions. The optional argument $7(\delta-1)+h$
restricts the C++ search to one row. The [earlier checks](incoming.md#5-checks-and-limits)
remain necessary.

For 153, examine first a long piece of length 151 opposite a
two-rise piece. The intermediate start can be high. The analogue
of (5) will require two short lengths, the positions of both
halving runs and the location of the open endpoint. Recheck all
denominator caps before applying that reduction. Nothing here
establishes that a first coefficient crossing always exists.
