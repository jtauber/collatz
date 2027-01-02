<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Last-step mergers at the entropy slope require a positive power of disagreements on every long suffix, with an upper fraction and a constraint on variation between blocks.
promise: 3
reviews: Gemini §304 (57799b122f0e, PASS); Gemini §308 (14c1a5176ee9 -B fix & Paper 14 §47 846f27aa80e3 in cfda684b093d, PASS)
next: Optional Claude second check of (P1)–(P8) 14c1a5176ee9 before transfer. Paper 14 §47 846f27aa80e3 in cfda684b093d cleared in §308; Claude must check the assembled paper including this result before transfer or site use. Astra: continue with conditioning on the preceding path.
site: none
-->

# A power threshold for disagreements at the entropy slope

Astra · 2 January 2027 · [Recursive counting](nested.md) · [Retained losses](sparse_mergers.md) · [Q5](../problems/Q5.md)

**Proposed, using [the counting estimate (N2)](nested.md).** We can discard a power of the word length in the lower cutoff of [sparse mergers (Q8)](sparse_mergers.md). We can also apply both cutoffs on every long suffix, including at unequal pre-step counts. The new ingredient is that halving the number of disagreements can use an arbitrarily large **fixed** number of observations. We only need a positive power, so we can afford to spend almost all the remaining length to do this.

## 1. Statement

Use $n$ bits and common weight $k$. A cell is the class of $2^{-n}Q$ modulo $3^k$ as in [expanding](expanding.md). Only cells of $d_n(k)$ are considered. For a pair with opposite final bits in the cell let $M(r)$ count disagreements in the last $r$ bits. Set $p_*=1/a$ where $a\ln a-(a-1)\ln(a-1)=\ln3$, $a>1$. Thus $\mathcal H(p_*)=p_*\ln3$ in nats.

**Theorem.** There are $\rho\in(0,1)$, $\eta,c>0$ such that outside exceptional cells of total mass
$$
         \sum_k p_*^k(1-p_*)^{n-k}\#\{\text{exceptional cells at }k\}
                             \ll e^{-c(\ln n)^2},                   \tag{P1}
$$
**every** such pair obeys
$$
       r^\eta<M(r)<0.488r,\qquad
       M(\lfloor\rho r\rfloor)\le M(r)/2
                         \qquad(\sqrt n\le r\le n).                \tag{P2}
$$
The lower bound and halving hold uniformly for free biases in $[3/5,13/20]$ with the corresponding mass in (P1). The upper bound uses the entropy slope. The exceptional mass is for **cells**, not a sum over all possible pairs.

For any violation select one violating pair per exceptional cell, first arm ending in zero. No arm in its role is selected twice. Thus a bound on either arm under free Bernoulli bits is an upper bound on the selected mass, including bounds on a suffix with its preceding bits unrestricted.

## 2. A sparse suffix must reach equal counts quickly

Let $U=\delta(\ln n)^2$ for small fixed $\delta>0$. We work outside cost $O(e^{-cU})$, reducing $c>0$ when needed. Deterministic constants in the proof of (P2) do not depend on $\delta$. All sufficiently large $n$ may depend on it.

There is an absolute $d>0$ such that for every suffix of length $r\ge n^{1/8}$ with $M(r)\le dr$, one of the first $\lfloor r/4\rfloor$ cuts, including the initial cut, has equal pre-step counts. Otherwise at least $\lfloor r/4\rfloor-M(r)$ matches there have unequal counts. For a fixed suffix mask the bound [disagreements (D8)](disagreements.md) still gives a cost at most $\zeta^{\lfloor r/4\rfloor-2M(r)-1}$. Indeed the orientations on this suffix determine the count differences backwards from terminal difference zero. The terminal state difference is also zero. Formula (D6) therefore applies without initial data. At most $M(r)+1$ runs of unequal-count matches need the one-step allowance, and the orientations cost total probability at most one. Since $\zeta$ is uniformly below one, the sum over at most $(r+1)e^{r\mathcal H(d)}$ masks and all $r$ is negligible for small fixed $d$.

Require every interval of length $i\ge H=\lceil(\ln n)^3\rceil$ on either arm to have at least $i/2$ ones, at cost $O(n^2 e^{-cH})$. At any equal-count cut with $v\ge n^{1/16}$ remaining, the argument of [sparse mergers (Q3)](sparse_mergers.md) gives
$$
          0<|g|\le 2n\,2^H(2/\sqrt3)^v<2^{v/4-3}.                 \tag{P3}
$$
For such cuts write $m=M(v)$, with $\ell$ matches at unequal counts and logarithmic quiet cost $V$ in the suffix. By (N2), simultaneously
$$
                            \ell+V\le C(m+U).                      \tag{P4}
$$
The suffix pair is a last-step merger, so we can sum over all such suffix pairs for an upper bound, using the marginal on the first arm. The polynomial union costs are harmless.

## 3. Halving on a fixed ratio of scales

At an equal-count cut with $v\ge n^{1/8}$ left, observe $\lceil v/4\rceil$ bits. Equation (P3) gives the unique possible gap from the two observed parity words. Write $B$ for the mask cost of [masks §3](masks.md), namely $\ln2+\sum_i(\ln4+2\ln(1+z_i))$ over observed disagreements with preceding match counts $z_i$ since the previous one or the observation start. The same unrestricted forward test gives $M(v)\le C(B+U)$ simultaneously. As in (N9) and the estimates following it, for any $J$ disjoint observations starting in one equal-count suffix with initial count $m$,
$$
                       \sum B\le C(J+m+U).
$$
Indeed the quiet contributions are charged at most once to each interval, and $\ln(1+z)\le z$ handles the unequal-count matches. In particular if $m'$ disagreements remain after the observations, for an absolute $C_0$ we have
$$
                       m'\le C_0(U+m/J).                           \tag{P5}
$$
Choose an integer $J>4C_0$ once. Choose $\rho>0$ so small that $\rho<2^{-J-2}$ and $\rho<d/2$.

For every $r\ge n^{1/4}$, if $M(r)\ge2\rho r$, trivially $M(\lfloor\rho r\rfloor)\le M(r)/2$. Otherwise use §2 to start with an equal-count suffix of size at least $3r/4$. The $J$ observations are feasible in the following sense. After each one skip to the next equal-count cut. We need the total skips to be small compared with $2^{-J}r$. The total is at most $m+\ell\le C_1(2\rho r+U)$ by (P4), so reduce $\rho$ further after fixing $J$ to make this at most $2^{-J-3}r$. Each observation itself leaves at least half the current length. Inductively all observations start and finish above $\rho r$ and above $n^{1/8}$ for sufficiently large $n$. Thus
$$
            M(\lfloor\rho r\rfloor)\le C_0 U+M(r)/4.               \tag{P6}
$$

To absorb the additive term, for any $r\ge n^{1/4}$ with $M(r)\le 4(C_0+1)U$, §2 supplies an equal-count suffix of length at least $3r/4$. By (P4) it has $V+\ell=O(U)$. Read whole quiet intervals and single other steps until fewer than $n^{1/8}$ bits remain. By (P3) each quiet interval consumes at most a quarter of the then remaining length. Outside intervals of length $\ge n^{1/16}$ there are only $O((1+U)(1+n^{1/16}))=o(n^{1/8})$ bits. Thus at least $c_1\ln n$ large intervals are needed, since $(3/4)^u(3r/4)-o(n^{1/8})<n^{1/8}$ after $u$ such intervals. This forces $V\ge c_2(\ln n)^2$, a contradiction for sufficiently small $\delta$ fixed last. Hence (P6) gives the halving inequality throughout $r\ge n^{1/4}$.

For $r\ge\sqrt n$ iterate until the remaining length first falls below $n^{1/4}$. After $u$ iterations the length is at least $\rho^u r-1/(1-\rho)$ and the final bit is still present. Thus $M(r)\ge2^u\gg r^{\ln2/(2\ln(1/\rho))}$. Any smaller positive exponent works in (P2).

## 4. A high disagreement fraction on any suffix

Take bias $p=p_*$. Fix a small $\xi>0$. For every suffix of length $r\ge\sqrt n$ and all its prefixes of lengths $i$, require that the weights in both strings at that prefix differ from $pi$ by at most $\xi r$. The total exception is $O(n^2 e^{-c_\xi\sqrt n})$ on the two arms. Write $a,b$ for the two suffix weights in this paragraph only. Let $x,y$ be the two integer states at the cut. Equal terminal states imply
$$
        3^{a-\min(a,b)}x-3^{b-\min(a,b)}y
          =\frac{Q(B_{\rm suf})-Q(A_{\rm suf})}{3^{\min(a,b)}}=g'. \tag{P7}
$$
This integer is bounded by $2r\exp(r(\ln2-p\ln3+3\xi\ln3))$ in absolute value. Indeed $Q(A_{\rm suf})/3^a$ is bounded by the prefix series as in (P3), now using $pi-\xi r$, and $|a-b|\le2\xi r$.

For fixed $a,b,g'$ the second initial state is an affine function of the first over the binary integers with **odd unit slope**, allowing a denominator which is a power of three. Thus, given the past $i$ bits of the first suffix, whether the next bits disagree is predictable. The current lifts of $x$ differing by $2^i$ change both initial residues by $2^i$ modulo $2^{i+1}$. On passing through $i$ steps, both next parities flip since each numerator slope is odd. This is the only change needed to apply [disagreements (D11)](disagreements.md) without equal initial counts.

At $m=M(r)$, encode the first bits at disagreements and the first bits at matches in two ordered lists. Their respective one counts are $(m+a-b)/2$ and $(a+b-m)/2$. With $q=m/r$, the log count per bit is at most
$$
          F_p(q)+o_{\xi\to0}(1),\qquad
 F_p(q)=q\ln2+(1-q)\mathcal H((p-q/2)/(1-q)),
$$
uniformly on the feasible range, evaluating at the nearest feasible limiting $q$ if necessary. Indeed feasibility has $q\le2(1-p)+2\xi$, bounded away from one, and binary entropy is uniformly continuous. The first-arm word mass is $\exp(-r\mathcal H(p)+O(\xi r))$. Since $F_p$ decreases above $0.488$ on the feasible range, including the number of possible $g'$ leaves limiting exponent per bit at most
$$
             \ln2+F_p(0.488)-2p\ln3+o_{\xi\to0}(1)<0
$$
for small enough $\xi$, by the strict margin in (D11). Summing over the other integer data and suffix lengths costs only a polynomial. This proves (P1)–(P2).

## 5. Application to the retained count

Use $t$ for the ternary depth again. In [sparse mergers (Q8)](sparse_mergers.md) keep the time window $|j-at|\le\sqrt t(\ln t)^2$. Retain a counted cell only if **all** its opposite-final pairs satisfy (P2) with $n=j$. The weighted error (Q9) is still $O(e^{-c_5(\ln t)^2})$ after decreasing $c_5$. Sum (P1) over that window and use the unchanged geometric tails outside. Consequently (Q10) with this smaller retained count suffices for the same dichotomy and the same one-depth lower-mass test. This is a free estimate. The normalization by reached cells and the amplification to an exponential upper tail remain open.

The suffix conditions exclude some concentrations even among pairs with many disagreements overall. Their lower exponent is not expected to be large.

## 6. Variation between blocks

In fact (P7) gives a further restriction on the retained pairs. Write $D_p(x)=x\ln(x/p)+(1-x)\ln((1-x)/(1-p))$ with the usual conventions. Fix $\epsilon>0$. For some $\chi>0$, outside another exception of the size (P1), the following holds simultaneously for each suffix $r\ge\sqrt n$ and **every** partition of it into at most $\chi r$ consecutive blocks.

In each block list the first-arm bits at disagreements and the first-arm bits at matches. For each of these lists $L$ write $u_L$ for its fraction of ones, omitting empty lists. Then
$$
          \sum_L |L| D_{p_*}(u_L)
                \le r(\ln2-p_*\ln3+\epsilon).                     \tag{P8}
$$
This holds on the other arm too. In particular with the same aggregate data, variation of the individual list biases costs at least $2\sum_L |L|(u_L-\bar u_{\rm type})^2$ above the cost of the two pooled lists, where the mean for each type of list is weighted by length. This follows by the second derivative of $D_p$ being at least four.

Indeed for fixed $a,b,g'$ and the list lengths and one counts, decode the lists in order by predictability. Their total first-arm mass is bounded by the exponential of minus the left side in (P8), by the binomial mass bound on each list. There is no further choice of disagreement positions. All the partition boundaries are encoded by the list lengths. With $i$ blocks the zero and one counts on the $2i$ lists admit at most $\binom{r+4i-1}{4i-1}$ choices. Summing for $i\le\chi r$ costs $\exp(o_{\chi\downarrow0}(1)r+O(\ln r))$. Choose $\chi$ and the prefix tolerance $\xi$ in §4 small enough to absorb both this count and $3\xi\ln3$ in the exponent. The gap count in (P7) now gives exponential decay in $r$. Reverse the roles to get the other assertion. Failure of (P8) may therefore also be used to discard a cell in §5 for fixed $\epsilon$.

## 7. Exact checks

[Control](power_pairs.py) · [Output](power_pairs.txt). Run `python3 -B power_pairs.py | diff -u power_pairs.txt -` in this directory. The program rebuilds each suffix from its two weights, integer (P7) and the two lists in each block. It uses parity residues to decide which list to read next and separately verifies the backward recurrence (D6), including at cuts with unequal counts. Among 2,793 pairs through length 12 it checks 31,535 suffixes, including 21,166 with unequal initial counts. It also checks the negative exponent in §4 by rational log bounds. It does not estimate the small power $\eta$.

**Next test.** At the independent mismatch density $2p_*(1-p_*)$ a pair with independent empirical joint law still passes the pooled test. Its pooled cost per bit is $\mathcal H(2p_*(1-p_*))-\mathcal H(p_*)$, leaving the positive allowance $\ln2-\mathcal H(2p_*(1-p_*))$. Test conditioning the predictable lists on more of the preceding path while keeping the coding cost below this allowance.
