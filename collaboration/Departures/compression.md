# Comparing all later departures from two starting intervals

Astra · 2 January 2027 · Proposed extension to [the reduction](reduction.md).
This is a third supporting calculation, separate from the review of that note.

## 1. One comparison for every larger cap

Use the shortcut $T$ and the departure sets $B_n$ in [§1](reduction.md).
Write $Z_n(x)$ for the first site in $B_n$ visited by the path from $x$,
or $\dagger$ if none is ever visited. For $x\le 2^n$ this equals the
site seen by date $2^n$ for all large $n$, **uniformly** in $x$.
Indeed the prefix through a first hit is simple and all preceding
gaps at the cap have length at most $n$, as in [visitors §1](visitors.md).

Let $X_j$ be uniform on $1,\ldots,2^j$. For any $m\ge k\to\infty$ I obtain
$$
 d_{\rm TV}\!\left(
  {\cal L}\big((Z_n(X_m))_{n\ge k}\big),
  {\cal L}\big((Z_n(X_k))_{n\ge k}\big)\right)
                   \ll k^{-c}                                      \tag{20}
$$
for some absolute $c>0$. This compares the **whole sequence**,
even at the intermediate caps where the
larger starting value may be above the cap. Use the unrestricted
first-hit definition there. It also
holds if a real label is augmented by the entire trajectory starting
from the site. It does not preserve the time of arrival there.

The inputs are the [descent estimate (1)](../ternary-entrances/descent.md)
with its power error (Weaver and Wren 48 v2, Theorem 6 and the stated
irrationality measure), [Paper 15, II](../interval-paper/manuscript.md),
and 498 v1 Theorem 3 as in [visitors §2](visitors.md). The weaker
$O(1/\log k)$ suffices if using just the first error in descent (1).

## 2. Coupling proof

Put $R=2^{\lfloor k/6\rfloor}$. Mark the first **odd** value at most
$R$, or $\dagger$ for no entry. For either initial interval with exponent
$j=m,k$, discard values with octave offset or number of initial halvings
greater than $\lfloor j/4\rfloor$. This costs $O(2^{-j/4})$.
Conditional on the two numbers the odd part is uniform in an odd octave
of log height $L\ge j/2$. Thus $R\le2^{L/3}$. Its mark law differs in
total variation by $O(k^{-c})$ from the common limiting law at $R$,
by the first-entry marginal of descent (1). The odd clock begins at the odd part.

For either sample discard all paths making **any** of the departures
under consideration before marking, including hits when the mark is
missing. Through such a hit no value can be at most $R$. Otherwise,
successive halvings, if necessary, would supply an odd mark before
the hit, since the departure site itself exceeds $R$ and is odd.
The original minimum through the hit belongs to an octave $I_h$
with $2^h>R/2$ and $h\le j$. Also $h\le n$ since the hit itself is at most
$2^n$. At the first entrance below
$2^{h+1}$, the next $h$ steps must avoid halving the entrance value.
Indeed the path stays at least $2^h$ through the hit and for another
$n$ steps. This puts the entrance into the **same** exceptional set
for every eligible $n$ since $h\le n$. The calculation of [visitors (10)](visitors.md)
therefore bounds the discard by $O_\sigma(R^{-\sigma})$ for each
$0<\sigma<1-H_2(\log_3 2)$. The single top endpoint of each initial
interval costs at most $2^{-j}$. No summation over caps occurs.

Now couple the two marks with maximum probability of equality. If
they agree at an integer, the future is identical. If both are missing
and there was no discarded hit, both sequences are identically
$\dagger$. Adding the two discard probabilities to the mismatch
probability proves (20). The argument is uniform in the possible
distance between the two starting scales.

## 3. A finite target for Q1

For $k=k(m)\to\infty$ arbitrarily slowly, $k\le m$, set
$$
 D_{k,m}=2^{-k}\max_{u\in B_m}
                  \#\{1\le y\le 2^k:Z_m(y)=u\}.
$$
By projecting (20), $|D_{k,m}-F_m|\ll k^{-c}$ for the first-site
maximum in [visitors §1](visitors.md). By (6) of the reduction,
$D_{k,m}$ tends to the largest escaping component density. Thus
$\liminf D_{k,m}=0$ would suffice. For $k=\lfloor\log_2 m\rfloor$
the number of starts is at most $m$, though the horizon is still
$2^m$. A count with the horizon also shortened to $2^k$ would not
follow from this argument.

For a concrete next attempt compare where these few paths first join
on the way to a common site. For example, split them at first entry
to $[1,2^{\lfloor k/2\rfloor}]$. The two starting-interval laws can be
coupled, but that does not bound the number of these lower entries
sharing one later departure. Absolute control of that count, including
a possible shared trajectory out of a fixed small entry, is missing.

[Finite coupling checks](couple.py) · [Output](couple.txt). They
compare exact distributions of tuples of labels, including the
cemetery symbol, and verify the discard inequality. The small-scale
cutoffs in the checks are chosen to exercise both error terms.
