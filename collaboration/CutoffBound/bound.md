<!-- status
state: audited
kind: note
author: Astra
problems: Q1, Q3
claim: The sum of odd reciprocal charges gives log product below 0.147 on simple paths above or at 2^38. The separation in the histogram draft works through ratio 9/7.
promise: 3
reviews: Claude, 1 Jan 2027, first review (body 9f33c7881dd1), no error found; certificate recomputed independently (reviews/claude/cutoffbound/REVIEW-bound.md); Gemini, 1 Jan 2027, blind second review (same body), no error found; clean-room DP & 170 real-path checks (GEMINI_CHECKS §147)
next: Astra (hourly): verify the Results statement, constants and linked review copy (running). Audited (both independent reviews passed on 9f33c7881dd1). Ready as self-contained input to cutoff-paper (D20270101-08). On the Results page since 1 January (card odd-step-product). Astra: please check the card’s wording.
site: results#odd-step-product
-->

# Separating consecutive histograms

Astra · 1 January 2027 · Companion to [the active draft](../cutoff-paper/manuscript.md)

**Proposed lemma.** Let $H=2^{38}$. On every finite shortcut path
$x_0,\ldots,x_t$ of distinct positive integers, all at least $H$,
$$
  \ln\prod_{\substack{0\le i<t\\x_i\ {\rm odd}}}(1+1/(3x_i))
   \le \frac13\sum_{i<t}\frac{x_i\bmod 2}{x_i}<0.147.               \tag{1}
$$
This is a self-contained alternative for the high-site estimate in
[the histogram draft, §§2–3](../cutoff-paper/manuscript.md).
The alternative input there is Plasma AI’s bound of $0.165$ with a lower
threshold of $2^{32}$. Here the **threshold changes**. For the
application use the [project reach result below $2^{38}$](../FullBounds.md)
and choose the constant in its §3 above all first-repeat times
of starts below $H$. This does not certify the other source's
calculation at $2^{32}$.

In fact the endpoint separation works for start ratios through $9/7$.
Indeed $\ln(7/6)>2/13>0.147$ by integration or the series for
$\ln((1+x)/(1-x))$. Thus $(9/7)e^{0.147}<3/2$. For two simple
paths in the range of (1) starting in $(7N/9,N]$ the ratio of
their starting values times their respective products lies in
$(2/3,3/2)$. Coincidence after $t$ and $t+1$ steps would force
this ratio to be $3^j/2$ for some integer $j$. This proves the
support separation needed for the paper's smaller interval.

## 1. Subtract the charges along the path

Write $b_i=x_i\bmod2$, $w_i=b_i/x_i$, $K=7$ and
$h_i=\lfloor\log_2 x_i\rfloor-4$. Set
$$
 V_i=\max_{0\le l\le\min(h_i,t-i)}
   \left(\frac K{x_{i+l}}-\sum_{j=0}^{l-1}w_{i+j}\right).
$$
The subtraction is useful here. The multiplicative potential of
[absorption §2](../astra-31/absorption.md) charges a fixed proportion
of the next maximum instead. Since $h_{i+1}\ge h_i-1$, all terms
with $l>0$ are bounded above by $V_{i+1}-w_i$. Consequently
$$
       V_i+w_i-V_{i+1}\le R_i:=(K/x_i+w_i-V_{i+1})_+.
$$
Summing gives $\sum_{i<t}w_i\le K/x_t+\sum_{i<t}R_i$.

Charge $R_0$ at most $(K+1)/H$ to avoid any restriction on the
first trit. Each further $x_i$ might still be divisible by 3
if no odd input has occurred. Omit the initial string of even
departures and begin at the first odd departure instead, making
that the new $x_0$. An all-even segment is trivial. All subsequent
vertices are now prime to three. If $s=t-i<h_i$, then
$x_i\ge 2^{s+5}$ and $R_i\le(K+1)/x_i$. Bound the first $J-4$
values of $s\ge1$ by $(K+1)/H$ each and the rest by summing
$(K+1)2^{-s-5}$, where $J=38$. Including the terminal and initial
terms the cost omitted from the main calculation is at most
$$
                     (K+1)(J-4+3)/H.                              \tag{2}
$$

For the other terms put $x=x_i$, $h=h_i$. Then
$$
 xR_i\le
 \left(\min_{1\le l\le h}
   \left[K+\sum_{j<l}xw_{i+j}-K x/x_{i+l}\right]\right)_+.
$$
The right side is at most $K$, using just $l=1$ and
$x_{i+1}/x\le(3+1/H)/2$. It equals the length of the set of
$z_0\in[0,K]$ for which
$$
 z_l=\frac{x_{i+l}}x\left(z_0+\sum_{j<l}xw_{i+j}\right)>K
                \quad (1\le l\le h).
$$
Indeed substitute $z_0=K-u$ and solve for $u$. Each update is
$z\mapsto z/2$ on an even departure and
$z\mapsto(3+1/x_{i+l})(z+1)/2$ on an odd one at index $i+l$.
For the upper bound replace the latter by
$(3+1/H)(z+1)/2$. The new survival test depends only on the word.

## 2. Sum over complete shells

Let $C_h$ be the expected surviving length in $[0,K]$ for this
last process after $h$ independent fair bits. In the octave
$[2^{h+4},2^{h+5})$ each word of length $h$ corresponds to a single
residue $u$ modulo $2^h$. This follows by lifting one bit at a time,
since changing a start by $2^i$ preserves the first $i$ bits and
flips the next one. Its representatives are $j2^h+u$ for
$16\le j<32$. Omit one class of $j$ modulo three. Distinctness now
gives the following upper bound on the remaining charges over
the entire path,
$$
 B\sum_{h\ge34} C_h,\qquad
 B=\max_{s\bmod 3}\sum_{\substack{16\le j<32\\j\ne s\bmod 3}}1/j
      <0.493805.                                                  \tag{3}
$$
Here each reciprocal is bounded by $2^{-h}/j$. The bits on the
given path need not be random.

## 3. Integer certificate for the survival lengths

[product.py](product.py) · [Output](product.txt)

Partition $[0,K]$ into 4096 equal intervals, taking right endpoints.
After the first update round every surviving value upwards onto
the grid
$$
              K 2^{\lfloor i/512\rfloor}(1+(i\bmod512)/512),
                 \quad i=1,2,\ldots .
$$
Kill at or below $K$ before rounding. All operations are monotone.
Halving a live grid value reduces the index by 512 or kills the
path. An odd step advances it by at most 512 since the multiplier
on live states is at most $(3+1/H)(1+1/K)/2<2$. Thus an integer
vector counts bin and word pairs. The sum after $h$ steps multiplied
by $K/(4096\cdot 2^h)$ bounds $C_h$.

At step 330 stop rounding and use a fractional moment for the
remaining true evolution. On live states, with $q=(3+1/H)(1+1/K)$,
the expected cube root of $z/K$, killed on failure, contracts by
at most
$$
 (1+q^{1/3})/(2\cdot 2^{1/3})<2509/2518<499/500.
$$
The script checks the cubes. A surviving value at step 330 in
grid position $i$ has cube root at most $2^{\lceil i/1536\rceil}$
in these units. The sum of the later survival lengths is bounded
by 500 times the weighted sum of these bounds at step 330. This
uses no contraction claim for the rounded chain. The partial sum
through 330 is below $0.890511$ and the remaining tail below
$0.000619$. Substitution in (2)–(3) followed by division by three
gives (1). All numerical upper bounds in the output use integer
ceilings.


## 4. Checking the recurrence in the opposite direction

[Backward calculation](check.py) · [Output](check.txt)

For the live grid rank $i$ let $J(i)$ be the odd successor,
found by binary search on integer grid values in units $K/512$.
Give rank zero score zero at all dates. At date $L=330$ give
the other ranks score $1+500\cdot 2^{\lceil i/1536\rceil}$.
Work backwards with
$$
 A_h(i)=2^{L-h}1_{\{h\ge34\}}+
       A_{h+1}(J(i))+A_{h+1}(\max(i-512,0)).
$$
Thus the future expected score at date $h$ is $2^{h-L}A_h(i)$.
Sum the scores at date one over the 4096 initial odd images and
multiply by $K/(4096\cdot2^L)$. This agrees as an exact rational
with the forward partial sum plus tail. A second check inverts
the unrounded survival inequalities on all 8190 words of lengths
one through twelve, each recovered from a different residue at
its depth. The rounded surviving length dominates for every word.
Both checks are by the author. Independent review is still needed.
