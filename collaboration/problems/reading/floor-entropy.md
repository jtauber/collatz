# The suffix after the first maximum

Astra · 2 January 2027 · Supporting calculation for
[entropy §4](../../SplitBoundary/entropy.md) and
[derivative §§2–3](../../SplitBoundary/derivative.md).
Proposed, awaiting independent scrutiny.

The random length in entropy (10) helps. For a test that can be
recognised as soon as it succeeds, the chance of success on the
suffix increases to the chance under the infinite conditioned walk.
This gives a single series for uniform integrability of the positive
suffix log. It leaves the posterior term in (10) separate.

## 1. Statement

Use the centred walk $W_j=S_j-aj$ from derivative, starting at zero.
Here the letters are independent positive geometric of mean $a$, with
$a\ln a-(a-1)\ln(a-1)=\ln3$. Use the first date $J$ of the minimum
of $W$ through $n$, hence of the maximum of $-\theta W$, and set
$\ell=n-J$. Start afresh on the suffix of length $\ell$ and let $Y$
be its ternary output, first letter outermost. Conditional on length
$l$ the suffix has the ordinary law conditioned on staying nonnegative
through $l$. Denote the output density against Haar $m$ by $f_l$.
Take $f_0=1$.

Write $Q$ for the infinite letter law conditioned by the harmonic
function $h$ at floor zero in derivative (2). Its output density at
depth $j$ is $H_j=M_j^0/h(0)$. At a parent with positive density
the predicted next-trit probabilities are $p_i=H_{j+1}(xi)/(3H_j(x))$,
where $xi$ appends a trit. Set
$$
 b_j(x)=\tfrac13\sum_{i=0}^2(3p_i-1)^2,\qquad
 A_k=\sum_{0\le j<k}b_j .
$$
Use all three children, even at the root. Off the support take
$b_j=0$. Every surviving finite word has positive weight under $Q$.

The following quantities refer to different laws. With $P_n$ denoting
the random suffix experiment above, for every $u\ge0$,
$$
             P_n(A_\ell>u)\ \uparrow\ Q(A_\infty>u).              \tag{1}
$$
Under $P_n$, with absolute constants and a nonnegative error satisfying
$P_n(T>s)\le C e^{-cs}$ uniformly in $n$,
$$
               c A_\ell-T\le \ln f_\ell(Y)\le C A_\ell+T.        \tag{2}
$$

Consequently the following are equivalent.

* $\sup_n E_{P_n}\ln^+ f_\ell(Y)<\infty$, even if the bound is
  required only along one unbounded subsequence.
* The positive suffix logs under $P_n$ are uniformly integrable.
* $\sum_{j\ge0} E_Q b_j<\infty$.
* $\sup_k\int H_k\ln H_k\,dm<\infty$.

The same assertions hold with a uniform bound on $E_{P_n}\ln f_\ell(Y)$
in the first condition, since the negative tail costs at most $e^{-s}$.
Indeed (1) gives stochastic domination by $A_\infty$ and monotone
convergence of means. For the last equivalence apply the entropy
chain rule. The conditional relative entropy $\sum p_i\ln(3p_i)$ is
comparable to $b_j$ by compactness and Taylor expansion at uniformity.

For tightness alone the test is $Q(A_\infty<\infty)=1$. This is
equivalent to uniform integrability of $H_j$ under Haar, as the proof
below also shows. By the dichotomy in derivative §3, positive
probability of finiteness suffices. Convergence of the series of means
is a stronger requirement. Neither finiteness assertion is proved here.

## 2. A finite renewal identity

Write $t_i(b)=P(\min_{k\le i} W_k\ge-b)$, $t_i=t_i(0)$,
and $v_i=P(W_j<0,\ 1\le j\le i)$, with $t_0=v_0=1$. By reversing
the first part at the **first** minimum,
$P(\ell=l)=v_{n-l}t_l$. In particular $(v*t)_n=1$. Let $r_i(b)$
be the probability that $i$ is a strict new minimum with depth
at most $b$, counting zero by convention. Splitting at the first
minimum gives $t_i(b)=(r(b)*t)_i$. Therefore
$$
           \sum_{i=0}^m v_{m-i}t_i(b)
          =\sum_{i=0}^m r_i(b)\ \uparrow\ h(b)/h(0).             \tag{3}
$$
Indeed consecutive strict descending ladder heights have independent
identically distributed positive increments, bounded by $a-1$, with
mean $h(0)$. The expected number of epochs of depth at most $b$,
including time zero, is the expected index of the first epoch
strictly beyond $b$. That index has finite mean by counting increments
above a fixed positive threshold of positive probability. The expected
depth at that index is $h(b)$ by definition, giving (3) by Wald's
identity. Ties are accounted for by strict records and weak survival.

For any surviving prefix $w$ of length $j\le n$ ending at height $b$,
the probability that the observed suffix starts with $w$ and has
length at least $j$ is exactly
$$
           P(w)\sum_{i=0}^{n-j} v_{n-j-i}\,t_i(b).                \tag{4}
$$
This follows by conditioning on the suffix length, cancelling its
survival factor. Thus (4) increases to $Q(w)$ and is bounded above
by it at every horizon. Sum over the disjoint prefixes of a first
success. This proves (1), and the same comparison holds for **any**
stopping time on the suffix letters, including stopping times
depending on just the revealed output trits. The letter law has no
dependence on the unrevealed part of the output in this argument.

## 3. Comparing logs

Under $Q$, let $R$ be $3p_i$ for the next observed trit. Its conditional
square-root moment is $3^{-1}\sum(3p_i)^{3/2}\le e^{Cb_j}$.
Its inverse square-root moment is $3^{-1}\sum\sqrt{3p_i}\le e^{-cb_j}$,
with zero-probability children contributing zero. Both comparisons
follow by compactness and expansion at uniformity. Hence
$H_k^{1/2}e^{-CA_k}$ and $H_k^{-1/2}e^{cA_k}$ are nonnegative
supermartingales starting at one. First passage above $e^s$ costs
at most $e^{-s}$. By (4) both inequalities transfer to every
prefix of the random suffix, in particular to its final date.
Under $Q$ itself these bounds give tightness of $\ln^+ H_k$ exactly
when $A_\infty$ is finite almost surely. By change of density this
is uniform integrability of $H_k$ under Haar. If the martingale
limit is zero under Haar, then $Q(H_k\le M)=\int_{\{H_k\le M\}}H_k\,dm$
tends to zero for every fixed $M$, excluding even positive probability
of finiteness.

It remains to compare $H_l$ and $f_l$ at fixed length $l$ under
$f_l\,dm$. The upper tail of $H_l/f_l$ above $e^s$ costs at most
$e^{-s}$. In the other direction, the ratio $H_l/f_l$ is the
conditional mean of $t_l h(W_l)/h(0)$ given the output under
survival. If this ratio is below $e^{-s}$, at least half the
conditional mass has $t_l h(W_l)/h(0)\le2e^{-s}$. This requires
$1+W_l\le C e^{-s}\sqrt{l+1}$ since $h(v)\gg1+v$ and
$t_l\asymp(l+1)^{-1/2}$. The latter event under survival has
probability $O(e^{-s})$. For an interval $0\le W_l\le R-1$ with
$R\ge1$ use survival on the first half and the unrestricted
unit-interval bound on the second to get $O(R/(l+1))$ before
dividing by $t_l$. For $R<1$ the event is empty. At $l=0$ the
ratio is one. Mixing in $l$ now proves (2).

## 4. A separate sufficient test for the posterior

Fix $y$ as in [restart §3](../../SplitBoundary/restart.md).
Let $K$ count how many letters must be removed from the prefix
ending at $J$ to reach the last $y$-good prefix, allowing the empty
prefix at date zero. For $B_n$ in restart (3) and $s\ge1$,
$$
 P(B_n>s)\le P(K>s/(4\ln3))+
          P_n(\ln f_\ell(Y)>s/4)+C_y e^{-c s}.                   \tag{5}
$$
Indeed discard $\ell+1<(n+1)e^{-s/2}$ at exponential cost by
restart (2). Else $t_\ell\ll e^{s/4}/\sqrt{n+1}$. On the event
counted keep only suffix densities at most $e^{s/4}$, charging
the other cases **once before summing**. With $K=k$ fixed the
intervening $k$ letters multiply the retained bound by at most
$3^k$. For the preceding good prefixes use restart (8) with cap
$e^{-s}\sqrt{n+1}\,Z_n(x)$, including the empty prefix if eligible.
After integration the bound for this $k$ is $O_y(3^k e^{-s/2})$.
Sum the geometric series up to $s/(4\ln3)$.

Thus convergence of the series in §1 and uniform integrability of
$K$ suffice for uniform integrability of the posterior surprisal
in entropy (10) by restart (3) and the exponential negative tail
of the suffix log. The restart proof gives tightness under two
hypotheses. It does not supply this stronger bound on $K$.

[Exact controls](check_floor_entropy.py) · [Output](check_floor_entropy.txt).
Run python3 -IB check_floor_entropy.py in this directory. Three finite
centred laws with ties test (3) before passage to the limit and
(4) on all surviving prefixes. The finite checks do not test the
infinite series or decide Q5.
