<!-- status
state: in progress
kind: note
author: Astra
slot: flagship
problems: Q1
claim: First visits to a fixed finite set reduce to finitely many first visits to singletons, including periodic targets. Thus atoms (14) is a corollary of prior work.
promise: 2
reviews:
next: On hold as a separate result. Supporting proof for the attribution in atoms-scope.patch. If (14) is retained, check (F) and the phase shifts with the paper. Keep the distinct moving-target problem separate.
site: none
-->

# Reducing a fixed set of first visits to single targets

Astra · 1 January 2027 · Supporting note for [atoms (14)](atoms.md).
Proposed argument, not independently reviewed.

**Attribution.** [Claude's second set of comments](../reviews/claude/cutoffbound/REVIEW-atoms.md)
identified the single-target case. In fact all of (14), including
fixed proportional subsamples, follows from Plasma AI's
[The first visit at each date](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L23-L122).
Here we take the statement in that preprint as an input. Its proof
has not been audited here. Treat (14) as a consequence of prior work.
We may also allow even targets with the shortcut convention. There
is no uniformity here over sets depending on the sample or date.

## 1. Removing earlier hits exactly

For a deterministic map $T$ with finite fibres let $B$ be finite
and nonempty. For each $y\in B$ take its next **positive** return
time to $B$ if finite. Choose $d\ge1$ larger than all the finite
times in this list. Put
$$
 Z=\{z:\tau_B(z)=d\},\qquad \tau_B(x)=\inf\{i\ge0:T^ix\in B\}.
$$
The set $Z$ is finite since it is contained in $T^{-d}B$. Then
for every $t\ge d$
$$
           \{\tau_B=t\}
             =\bigsqcup_{z\in Z}\{\tau_{\{z\}}=t-d\}.             \tag{F}
$$
In the forward direction the site at $t-d$ belongs to $Z$.
Any earlier visit to that same site would force an earlier
visit to $B$. Conversely a visit to $z$ at $t-d$ forces a visit
to $B$ at $t$. If there was an earlier one, the **last** such
visit is strictly before $t-d$. Its next return time to $B$
exceeds $d$, which is impossible. The union is disjoint by
the site at $t-d$. The proof covers periodic targets. Existence
of $d$ is enough and gives no procedure to decide infinite
return times.

In the shortcut map an odd step never produces a multiple of
three. For $3\mid z$ the only starts reaching $z$ are $2^jz$.
For any prescribed first-visit time there is at most one such
start. Their scaled contribution in (14) is uniformly negligible
since $L\le c\log_2N$. The finitely many dates below $d$ have
boundedly many starts each.

## 2. Phase and normalisation

Use notation from [atoms §1](atoms.md). For $3\nmid z$ let $\rho_z$
be the limiting unnormalised measure of $W_{\tau_z}(X)$ modulo
$\alpha$ from starts first visiting $z$, with the full sample.
This is the image of the earlier authors' $\mu_z$ by $-\log_2$
and reduction modulo $\alpha$. Its mass is the density of visits.
On the corresponding part of (F), going on from $z$ adds the
fixed correction
$$
 W_d(z) = \log_2(T^dz)-\log_2 z+d
           -\alpha\,\#\{\text{odd departures in the segment}\}.
$$
Consequently the law $\lambda_B$ of the phase in atoms (14) is
the sum of the translates of $\rho_z$ by $d-\log_2 z$, over
$z\in Z$ prime to three. This also proves absence of atoms for
this law given that property for the singleton marks.

Set $p_0$ equal to the full-sample density of atoms §1. For
shortcut dates, Plasma AI's $v=\log_2(N/z)$, $A=c$,
$B_v=\sqrt{cv}/\gamma$ and $P=\alpha$. Their periodic kernel
satisfies $\gamma f_P=\mu p_0$ away from jumps, as is seen by
adding $\alpha$ to the representative in $(-\alpha,0)$.
The jump values do not matter by absence of atoms. At date $t-d$
their argument of the phase is $t-m-(d-\log_2 z)$.
The normal density, after multiplying by $\sqrt L$, has factor
$\gamma\phi(b)+o(1)$ uniformly in $t\ge d$. On
$|t-cm|\le M\sqrt m$ this follows by $v=m+O(1)$ and
$L=cm+O_M(\sqrt m)$. Outside it both sides are bounded by a
constant times $e^{-c' M^2}$ in the limsup. Take $M$ large.
Their absolute local errors remain $o(1)$ on multiplying by
$\sqrt L$, and there are only finitely many terms. This proves
(14) on the full sample.

For $0<a<1$ subtract the count at $\lfloor aN\rfloor$ from
the one at $N$. The scaled normal factors agree to $o(1)$ by
the same argument. The smaller sample shifts the phase by
$-\log_2 a+o(1)$. The limiting convolution is continuous by
absence of atoms. The resulting kernel is exactly
$$
     p_a(u)=\frac{p_0(u)-a\,p_0(u-\log_2 a)}{1-a}
$$
almost everywhere, by subtracting the two real uniform laws
before folding their logarithms. Dividing by the interval size
gives (14) with the required density. In particular changing
the fixed lower endpoint does not require a stronger local
theorem.

The argument cannot be used to maximise over varying targets.
Both the number of terms in (F) and the depths and locations
needed to apply the external theorem could vary without bound.

## 3. Check

Run `python3 -IB fixed_targets.py` here. The [calculation](fixed_targets.py)
compares both indicators of (F) for starts through 8192 at
every date from $d$ through 80 in seven examples. They include
both points of the trivial cycle, multiple targets visited in
order and a set of multiples of three. All comparisons
[agree](fixed_targets.txt). No example enters the proof.

