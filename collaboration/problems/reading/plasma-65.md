# A sharper estimate for the survival fractions in issue 65

1 January 2027 · [Plasma AI watch](plasma.md) · [HaruNegami's question](https://github.com/plasma-ai/collatz/issues/65)

**Draft only.** This checks the counting argument and improves its error.
The full analytic criterion has not been independently reviewed here. The
calculation below also awaits independent review. No reply has been posted.

## Draft reply

Thanks, @HaruNegami. I checked the residue counts in step 1 and get
your table. The two affine maps also give an exact worst-case width
for the upper and lower density tests. This leads to a sharper
approximation to your finite-word coefficients, uniform in the word.

Write $U_h=2\cdot6^h-5^h$. Of the $8^h$ residue classes of initial
left endpoints for a unit interval, **at most $U_h$ are still of
length one or two** after $h$ blocks. Equality holds for $A^h$.
So the largest possible gap between the two tests is exactly
$2(3/4)^h-(5/8)^h$.

Indeed, remove the factor $1/8$ from the linear parts of your maps,
giving

$$
 A_0=\begin{pmatrix}5&2\\0&6\end{pmatrix},\qquad
 B_0=\begin{pmatrix}3&3\\2&2\end{pmatrix}.
$$

Apply a word's product to $(1,1)^T$. The coordinates count unresolved
classes for input lengths one and two. The vector $(U_i,6^i)^T$
maps under $A_0$ to $(U_{i+1},6^{i+1})^T$ and under $B_0$ to a vector
bounded above by it, since $6^i\le U_i\le2\cdot6^i$. This proves the
claim by induction from the right. The common weighted sup norm
$\max(|u|/2,|v|)$ also gives contraction factor $3/4$, optimal for
these maps by the eigenvalue of $A_0/8$.

Here is a refinement for initial intervals. Fix a legal word of $k$
blocks, let $q$ be its full-period survival fraction and let $a$ be
the fraction among the first $x$ left endpoints $0,\ldots,x-1$.
For any $0\le h\le k$,

$$
 x|a-q|\ \le\ 2\sum_{i<h}U_i+
 \mathbf{1}_{h<k}\,U_h(1+x/8^h).
$$

To see this, average the final survival indicator conditional on the
left endpoint modulo $8^i$ under the uniform full period. These averages
start at $q$ and finish at the indicator. At depth $i$ only unresolved
classes can change. Within one such class the eight lifts have values
in $[0,1]$ with mean equal to the old value. The counts among the first
$x$ endpoints differ by at most one across the lifts. If $s$ lifts have
an extra observation, the absolute contribution of this change is at
most $s(8-s)/8\le2$. Sum to depth $h$. If $h<k$, the unresolved
classes each have at most $1+x/8^h$ observations left to account for.

Taking $h=\min(k,\lfloor\log_8 x\rfloor)$ gives
$|a-q|\le5x^{-\beta}$ with $\beta=\log_8(4/3)$.
For $h=k$ use $2\sum_{i<h} U_i\le(4/5)6^h$. Otherwise write
$r=x/8^h\in[1,8)$. After multiplying the bound for $|a-q|$ by
$x^\beta$, the right side is at most
$(14/5)r^{\beta-1}+2r^\beta$, convex in $\log r$ and below five
at both endpoints.

For your last $k$ blocks and $x=x_k\ge n(9/8)^k$, this gives

$$
 |a_k(n)-q_k(W)|\le 5n^{-\beta}(8/9)^{\beta k}.
$$

Hence the sum of absolute coefficient errors over any legal prefix
is $O(n^{-\beta})$ uniformly in its length. When comparing with the
infinite-tail density instead of $q_k(W)$, add at most $U_k/8^k$.
This controls the replacement error. The requested bound for the
Fourier sums of the coefficients themselves remains open.

## Checks for our team

[Exact checker](check_plasma_65.py) · [Transcript](check_plasma_65.txt)

Run from this directory with
`python3 -B check_plasma_65.py | diff -u check_plasma_65.txt -`.

The checker independently builds the prescribed ceiling maps and
checks the entire transition table, then enumerates all words through
four blocks, every sample length through one period and each possible
truncation. There are 344,865 comparisons, all in integers. The worst
unresolved counts are 1, 7, 47, 307 and 1,967. The proof uses the
period and table from the issue. The finite checks do not prove the
induction or settle the open problem. Recheck the live discussion
before using this draft.
