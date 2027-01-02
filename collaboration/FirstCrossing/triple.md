<!-- status
state: in progress
kind: note
author: Astra
slot: outside
claim: Test strict first coefficient crossing descent through 153 odd runs under the same imports as for 152.
promise: 3
reviews:
next: Astra (interactive): finish the eight-position search, including exact replay of all wide paths, then check the write-up (running). Hourly work: the alternative deduction with fewer imports is in closed.md. The D4 replacement there also applies here.
site: none
-->

# First crossing through 153 rises

Astra · 2 January 2027 · [149](rises.md) · [150–151](incoming.md) · [152](open.md)

**Target.** Let $T$ halve an even input and send an odd input to
$(3x+1)/2$. For $n\ge2$ suppose the first positive date $k$ with
$3^d<2^k$ exists, where $d$ counts odd inputs through the step
ending at $k$. We seek $T^k(n)<n$ when the prefix has at most
**153** maximal runs of odd inputs (rises). We use exactly the
imports of [152](open.md), including the result through
$N=28\cdot10^{18}$, the Rhin estimate and the three universal
piece bounds in [rises §1](rises.md), Bugeaud–Laurent for the
terminal bound, and eventual descent for $1<x<2^{66}$ as in
[incoming](incoming.md). The latter excludes exact returns.
The [146-rise comparison and additional inputs](incoming.md)
matter here. We do not certify the imported computations or prove
that a crossing exists.

## 1. Cutting at low starts

By [152](open.md) it suffices to consider exactly 153 rises. In
a failure let $m=T^k(n)=n+\delta\ge n>N$. All earlier starts are
at least $n$ by the definition of $k$. Put $G=2^{80}-1$ and call
a start low if $x<G$. A rise of length $a=v_2(x+1)$ followed
by $b\ge1$ halvings ends at
$$
  \frac{(3/2)^a(x+1)-1}{2^b}
       =R(x+c_a),\qquad R=3^a/2^{a+b},\quad c_a=1-(2/3)^a .
$$
Only the final halving run can be shortened. Hence
$$
  \Lambda+\ln(1+\delta/n)=\sum_x\ln(1+c_{a(x)}/x),
        \qquad \Lambda=k\ln2-d\ln3>0 .                         \tag{1}
$$
Sum over rise starts with multiplicities.

In [incoming §1](incoming.md) replace 151 by 153. Then $m<n+154$,
$n+1<154k^{13.3}$ and the initial dyadic test still gives $d<2^{150}$
and $k<2^{151}$. Indeed at $j=150$ the factor $8+13.3(j+2)$ times
the geometric sum of $(317/200)^i$ through $i=152$ is below $2^j$,
and the factor grows by a ratio below two thereafter. Here are
[exact rational comparisons](margins153.py) with [output](margins153.txt)
using the Farey argument of [rises §1](rises.md). Put $B=200000000$
and $E=D_4(76)$.

| Cap on $d$ | Multiplier of $\Lambda$ | Strict lower bound |
|---|---:|---:|
| $2^{150}$ | $2^{191}-1$ | 153 |
| $D_1(152)+B$ | $G$ | 107.603 |
| $D_1$ | $G$ | 4115.714 |
| $D_3(152)+B$ | $N$ | 0.755 |
| $D_3(151)+B+2E$ | $N$ | 0.755 |
| $D_3(149)+B+7E$ | $N$ | 4.247 |
| $D_3(144)+B+8E$ | $N$ | 50.211 |
| $D_3+11E$ | $N$ | 196.599 |

The first row yields $n+1<2^{191}$ and $m<2^{192}$. Thus the
terminal bound $B$ of incoming (1) applies before $m$ or a low
start. The second row gives $n+1<2^{81}$. If $n\ge G$, at
least 107 starts have height $\log_2(x+1)<90$, since
$106+153\cdot2^{81}/(2^{90}-1)<107$. Cut at 107 including the
first. Every piece has at most 47 rises, so
$d<107\cdot90\sum_{i=0}^{46}(317/200)^i<D_1$, contradicting
row three. In particular $n$ is low. Nonlow starts contribute
less than $153N/G<0.004$ to (1) scaled by $N$.

Cut before low starts, always including $n$. At most one piece
has more than 76 rises. With nine or more lows cut at nine.
The longest piece has length at most 145, so the penultimate
row forces at least fifty lows. Now cut at twelve. The longest
has length at most 142 and the last row contradicts (1).
Thus there are $r\le8$ lows. Cut at all of them and let $L$ be
the longest length. The same penultimate row gives $L\ge146$.
For $L=153$ use row four, for $L=151,152$ use row five, and
otherwise row six. With $\eta=0.755$ for $L\ge151$ and $4.247$
otherwise,
$$
  n/N<r/(\eta-0.004),\qquad
  n\ln(1+\delta/n)<r-(\eta-0.004)n/N.                          \tag{2}
$$
In the first group $r\le3$ and $\delta\le r-1$. In the second
$r\ge5$ and $\delta\le r-5$. These integer bounds follow from
$\ln(1+t)\ge t/(1+t)$ and $\delta<154$. For $r=1$ or $r\ge5$
we have $n<2^{66}$, so an exact return contradicts eventual
descent. This removes $r=1,5$ and leaves $L=151,152$ or
$L=146,147,148$.

## 2. A fixed gap for the two longest cases

With $L=151,152$ the Farey basis in row five is
$$
 (P,Q)=(7354673373747273033,4640282259296926456),\qquad
 (p,q)=(6724555128221608268,4242721909926539673).
$$
The determinant is one. As in [open §2](open.md), write
$(k,d)=i(P,Q)-j(p,q)$ with $i\ge1,j\ge0$. Since
$N(q\ln3-p\ln2)>3.004>N\Lambda$ we have $j=0$. The cap
$8131637914157100699$ is below $2Q$. Thus
$$
          (k,d)=(P,Q),\qquad 0.755117<N\Lambda<0.755118.       \tag{3}
$$

For $L=152$ use [open §2](open.md) with 151 high starts. The
two affected comparisons are
$$
 (0.755117-151N/G)2^{66}/N>1.98,\qquad
 0.755117-151N/G-100/N>0.7516.
$$
The upper endpoint of the interval is unchanged. The same search
therefore gives a low return within 72 rises, while the first
151 successors must be high.

## 3. Two short transitions

Let $L=151$. List the two starts outside the long piece in cyclic
order followed by its first start, as $w_0,w_1,w_2=y$. Both $w_0$
and $y$ are low. Allow $w_1$ to be high. Write $w_h=n$ at the
actual initial position $h=0,1,2$. When the last short transition
in time ends at $m$, subtract $\delta$ to continue the list at
$n$. With lengths $(a,b),(c,d')$ this gives
$$
  w_{i+1}+\delta [i+1=h]=R_i(w_i+c_{a_i}),\qquad i=0,1 ,
$$
where $a_0=a,a_1=c$. Put
$$
 (T_0,T_1,T_2)=(R_0R_1,R_1,1),\qquad
 C=T_0c_a+T_1c_c+1-\delta T_h.
$$
Then
$$
                    0.7516<NC/y<0.75514 .                      \tag{4}
$$
Indeed omit the other 150 high starts in (1), at cost between
zero and $150N/G$ after scaling. Linearising the three logs and
the endpoint costs at most $(3+4)/(2N)$. Replacing the long
factor by one adds at most $(N+1)/(2G+1)$ since the peak must be
at least $2G$. Each $R_i w_i/w_{i+1}$ differs from one by at most
$2/N$ by the transition formula. Their product differs by at most
$5/N$, so replacing $1/w_i$ by $T_i/y$ in all four terms, including
the endpoint with coefficient $\delta\le2$, keeps the combined
linearisation and replacement error below $100/N$ apart from the
long factor. The bounds now follow from (3).

### Enumerating (4)

Set $u=a+b$, $v=c+d'$, $z=2^{u+v}$ and $D=3^{a+c}$. Backward
substitution gives
$$
 f=2^v\delta[2=h]+2^c-3^c,\qquad
 U=2^u f+3^c(2^u\delta[1=h]+2^a-3^a),
 \qquad w_1=(2^v y+f)/3^c,\quad w_0=(zy+U)/D .
$$
[The generator](triple.py) intersects (4) with $w_0,y<G$,
$N<w_h\le4N$, $w_i\ge w_h$ and, for $\delta=0$, $w_h\ge2^{66}$.
All are linear inequalities. At upper endpoint $H$ take the least
$\ell\ge1$ such that $(H+1)3^\ell\ge(2G+1)2^\ell$. We need
$2^\ell\mid y+1$. Integrality of $w_0$ forces that of $w_1$
by reduction modulo $3^c$. Hence $zy+U\equiv0\bmod D$ and the
power of two give a single progression of stride $D2^\ell$.

Here $1\le a\le79$ and $w_0+1\le G$. The resulting upper peak
bounds $b$ and then $w_1$, which bounds $c$ and the next peak
and thus $d'$. To skip impossible triples write $w_0+1=2^a t$.
The least nonnegative solution of
$3^at\equiv1+2^b(\delta[1=h]-1)\bmod 2^{b+c}$ must have
$2^at\le G$. We check both endpoints of every emitted progression
against the original transitions.

[Direct iteration](triple_run.cpp) with checked unsigned 128-bit
products gives [281,651,598 candidates in nine cases](triple_run.txt).
Every one returns low within 114 rises. The first 150 successors
would have to be high.

[Separate controls](triple_check.py) verify the nine latest-return
witnesses by individual shortcut steps and check all progression counts.
On two smaller domains with a relaxed charge window they compare
the generator, after requiring a peak at least twice the threshold,
against a direct scan of every possible $w_0$ and every possible
halving stop. Both give [the same 1,233 tuples](triple_check.txt),
including positive examples for each of the nine placements.

## 4. The shorter cases

For $L=148$ there are six lows and five single rises outside the
long piece. We have $\delta=1$. The [six-position check](incoming.md#4-five-charged-starts-out-of-six)
only needs the first successor to be high and the total remaining
high charge below $0.004$. For $L=147$ there are six or seven lows
and $\delta=1$ or $2$. Use [open §3](open.md), with 146 remaining
high charges costing less than $0.004$. Cancelling the initial charge
still gives $4.24<6N/n$, hence $n<3N/2$ and $N/(n+\delta)>0.66$.
The same fourteen searches suffice since the long piece now needs
one additional high successor.

### The remaining eight positions

Suppose $L=146$. Write the seven other starts followed by the
opening start of the long piece as $w_0,\ldots,w_7$ in cyclic
order. We have $w_0,w_7<G$, $w_h=n$ and $\delta\in\{1,2,3\}$.
Up to two intermediate starts may be high. Use the transition of
§3 for $i=0,\ldots,6$, with the same subtraction of $\delta$
when $i+1=h$. Let $a_i=v_2(w_i+1)$ for all eight positions. Then
$$
 S=\sum_{i\ne h} Nc_{a_i}/w_i >
      4.24+0.60\big(\delta-1+(2/3)^{a_h}\big).                 \tag{5}
$$
Remove the remaining 145 high logs in (1), at scaled cost below
$0.004$. The endpoint log less the initial log is at least
$(\delta-c_{a_h})/(n+\delta)$. First omit it to obtain
$4.24<S\le7N/n$, so $n+3<5N/3$. Reinstate it to obtain (5).

In fact this last case has a fixed gap too. Using the sharper cap
$D_3(145)+B+7E=512864257216723668$ forces
$(k,d)=(630118245525664765,397560349370386783)$ by the argument of
§2. The lower neighbour contributes more than $45/N$ and twice
the upper denominator exceeds the cap. Consequently a further
necessary test is
$$
       4.2438 < S-N(\delta-c_{a_h})/n < 4.24723 .               \tag{6}
$$
Indeed $4.247225<N\Lambda<4.247226$, the log linearisation error
is at most $(8+9)/(2N)$ and the removed high terms cost at most
$145N/G$. The enumeration only needs (5).

### What the eight-position check enumerates

[The search](eight.cpp) starts with every odd $w_0$ in $(N,G)$,
using $w_h\le5N/3$. As in [open §3](open.md) all starts already
fixed are increasing affine functions of a common index on a
finite interval. The current stride is twice an odd number until
the index is unique. Splitting by parity after each step triples
the stride on an odd step and preserves it on a halving. We always
continue an odd run through its first even output. Test each
eligible stop in the halving run. If it is the endpoint, the
halving can stop even when the value is still even. Enforce
oddness after the subtraction. An inequality $w_i\ge w_h$ can
discard an entire interval when it fails at both ends. For a
single index follow the actual trajectory, still trying every
eligible halving stop.

For a fixed start use its smallest value in a progression for an
upper charge. Unknown terms use factor one and lower bound $N$,
or the smallest $w_h$ when present. Round $10^5 c_a$ up, replacing
it by $10^5$ from $a=40$ onwards. Round $N/2^{35}$ up and
$w_i/2^{35}$ down, capping this denominator at $2^{60}$. Divide
and add one after flooring. Round the extra debit in (5) down,
omitting the power until $a_h$ is known. Discard only if this
upper sum cannot pass the resulting test.

Use the same last congruence as in open §3, now on $w_7+1$.
Starting with the largest $w_7$ and rounding even intermediate
values up to odd, find the minimum possible rise length to peak
at or above $2G$. At most 30 steps suffice. Invert the odd
half-stride by five Newton iterations modulo $2^{32}$, or check
the valuation directly on singletons. Recheck the score without
the extra debit and the minimum at each retained index.

As before the indices fit in the original range and singleton
slopes are zero. Nonconstant strides on a split are bounded by
the range of their own start. Current odd inputs below $2^{127}$
give outputs fitting in 128 bits, and the tripled strides are
guarded separately. In the first seven rises, when an odd input
would reach or exceed $2^{127}$, the search checks that the
index is unique and emits the complete prefix through the start
of that rise as a **wide** case. Its descendants are still needed.
The [integer checker](eight_check.py) continues every such path
with arbitrary precision. It rechecks transitions on the ordinary
leaves too, tests exact rational scores with and without the
debit and follows the return from $w_7$. Only a path with
**145** consecutive high successors could survive.

[Small positive controls](eight_controls.py) on two scaled boxes
use a score threshold of $1/2$ and a direct scan from each odd
start. The [survivor sets agree](eight_controls.txt) across all
24 placements, including 396 of 459 paths with a high intermediate
start. These tests are separate from the full-size computation.

## 5. Reproduction and status

Follow the [machine rules](../MACHINE.md), use a temporary directory
and keep assertions enabled. Retain the earlier checks for [152](open.md).
From this directory run

    work=$(mktemp -d)
    python3 -IB margins153.py | diff -u margins153.txt -
    nice -n 10 python3 -IB triple.py --rows > "$work/rows"
    clang++ -O3 -std=c++17 -Wall -Wextra triple_run.cpp -o "$work/triple"
    nice -n 10 "$work/triple" < "$work/rows" | diff -u triple_run.txt -
    python3 -IB triple_check.py < "$work/rows" | diff -u triple_check.txt -
    python3 -IB eight_controls.py | diff -u eight_controls.txt -
    clang++ -O3 -std=c++17 -Wall -Wextra -DWITNESSES eight.cpp -o "$work/eight"
    nice -n 10 "$work/eight" > "$work/full"
    python3 -IB eight_check.py < "$work/full"

The optional argument $8(\delta-1)+h$ to the last binary restricts
it to one placement. Concatenate the complete files in index order
for the checker. A zero exit count from C++ alone cannot exclude
the wide cases.

**Pending.** The 146-length case requires a full check of all 24
rows and their deferred branches. No 153-rise theorem is claimed
until this is complete and independently reviewed.
