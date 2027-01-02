<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Relative cost of bad suffixes of reached cells and a test for rapid loss at short scales.
promise: 3
reviews: Gemini §310 (42ce038351f4, PASS); Gemini §312 (Paper 14 §48 d18385abe67a in 9a3090c42df1, PASS)
next: Optional Claude second check of (C1)–(C10) 42ce038351f4 before transfer. Paper 14 §48 d18385abe67a in 9a3090c42df1 cleared in §312; Claude must check the assembled paper including this result before transfer or site use. Astra: keep the prefix length in (C2) to attack (C9).
site: none
-->

# Looking back from a merger through reached prefixes

Astra · 2 January 2027 · [Critical mass](boundary.md) · [Retained count](sparse_mergers.md) · [Suffix tests](power_pairs.md) · [Q5](../problems/Q5.md)

**Proposed.** The error in the power tests can be charged to the mass of previously reached cells. One must first choose the two witnesses of a merger consistently. This yields an alternative to the single-depth lower bound after (Q10). Under (Q10), if coverage fails, arbitrarily late blocks that are short compared with their starting depth must lose nearly all their mass to mergers which pass the local tests but fail the global ones. The statement below quantifies both "short" and "nearly all". The hypotheses bounding the surviving losses are open.

## 1. A relative suffix estimate

Let $p=p_*=1/a$, $r=1-p$ and give a binary word $w$ mass $\mu(w)=p^{|w|_1} r^{|w|-|w|_1}$. Write $R_j(t)$ for the number of cells reached by words of length $j$ and weight $t$, and $d_j(t)$ for the number admitting both final bits. These are as in [expanding §1](expanding.md). Recall from [sparse mergers (Q7)](sparse_mergers.md)
$$
 M_t=\sum_{j\ge t}p^t r^{j-t}R_j(t),\qquad
 b_t=M_{t-1}-M_t=\frac1p\sum_{j\ge t}p^t r^{j-t}d_j(t).
 \tag{C1}
$$
In particular $M_0=1/p$ and $0<M_t\le M_{t-1}$. We will use $\ln M_t=o(t)$. For example, take $j=at+o(t)$ where all units have been reached, by [joint §1](joint.md) and its cited first-order maximum. Then $R_j(t)=2\cdot3^{t-1}$, and $3p r^{a-1}=1$. No rate of that first-order result is needed.

At each length, weight and cell choose the least binary word in lexicographic order **read from the final bit to the initial bit**, with $0<1$. In each cell of $d_j(t)$ choose the least word of each final bit separately. Call these two the canonical pair. Each proper prefix of either is least in its own cell. Indeed appending a bit $e$ carries $y$ at weight $k$ to $(3^e y+e)/2$ modulo $3^{k+e}$. Thus changing the prefix within its cell preserves the final cell and a smaller prefix would improve the whole word without changing the last bit.

For $1\le s\le t$ fix a word $w$ of length $s$ and weight $h$. In cells of $d_j(t)$ count those in which the arm ending in the last bit of $w$ ends in the full suffix $w$. Call this count $d_j(t;w)$. Then
$$
 d_j(t;w)\le R_{j-s}(t-h),\qquad
 \sum_{j\ge t}p^t r^{j-t} d_j(t;w)
       \le \mu(w) M_{t-h}\le\mu(w) M_{t-s}.                         \tag{C2}
$$
The inequality at a single length follows by injecting into the prefix cells. Summing over $j$ gives the next inequality, with zero counts outside the triangle. Thus for an arbitrary set of suffixes the cost of a violation by either arm is at most its free probability times $M_{t-s}$, before the factor $1/p$ in (C1). The final bit in $w$ already chooses the arm. No conditioning on a uniformly chosen path through a cell is involved.

Fix a tolerance in (P8) of [power pairs](power_pairs.md). Call a pair regular at size $s$ if it passes (P2) and (P8) for all suffix lengths $v$ between $\sqrt s$ and $s$ (inclusive), using the constants there. Write $b_t[s]$ for (C1) using just the cells with regular canonical pair. Then for fixed constants $C,c>0$,
$$
 0\le b_t-b_t[s]\le C e^{-c\ln^2 s} M_{t-s} \qquad(1\le s\le t).    \tag{C3}
$$

Here is the detail about quantifiers in this application of (P1). The two length-$s$ suffixes can have unequal weights. There is a set $E_s$ of individual words of length $s$, of free probability $O(e^{-c\ln^2 s})$, such that any failure puts one of the two words in $E_s$. This follows by running the proof with $s$ as the ambient size, using no initial data.

* Include violations of the single-arm interval and prefix bounds on either arm. For the sparse case with no early equal cut, reverse from the final equal counts and states, summing over masks and orientations exactly as in §2 there. This estimates a union of first-arm suffix events. The initial count difference is determined backwards, so no sum over external states is taken.
* Only **after** finding an equal-count cut do we use the recursive estimate. The two remaining pieces have equal weights and form a last-step merger. Projecting the exceptional ordered pairs onto their first arm can only decrease the bound. The unrestricted forward mask test also costs only the first-arm marginal. Take the union over cuts inside the last $s$ bits. The deterministic halving and iteration in §3 there now apply.
* The estimates for the upper cutoff and partition tests in §§4 and 6 there use the two **local** weights and the integer (P7). Their proofs bound the free mass of the union of possible first-arm words by decoding the lists. Include the same union with the roles reversed.

Each argument counts a union of events in one word or projects a sum over pairs onto one word. Thus the same set works for all external prefixes and all $j\ge t$. Applying (C2) to $E_s$ proves (C3). In particular the normalization here is earlier reached mass, with a lag of at most $s$ in ternary depth for an observation of $s$ binary bits.

## 2. A test on short blocks

Set $h_s=(\ln s)^{1/3}$. Use dyadic integers $s=2^m$ and multiples $i$ of $s$ with
$$
          i\ge s h_s,\qquad M_{i-s}\le e^{h_s} M_i.                \tag{C4}
$$
Test only the losses at the next $s$ depths. We consider the following sufficient condition for a lower bound. It remains open.
$$
    \sum_{t=i+1}^{i+s} b_t[s]\le (1-e^{-h_s/3}) M_i
        \quad\text{for all sufficiently large dyadic }s
        \text{ and all }i\text{ in (C4)}.                          \tag{C5}
$$
The left side uses unweighted losses, summed over all budgets. The retained fraction required is allowed to tend to zero.

**Proposition.** Under (C5),
$$
 \ln(M_{\lfloor n/2\rfloor}/M_n)=O((\ln n)^{2/3}),\qquad
 -\ln M_n=O((\ln n)^{5/3}).                                      \tag{C6}
$$
Conversely if $\sqrt n M_n$ has a positive limit then (C5) holds.

**Proof.** By (C3), on (C4) the omitted mass of the block is at most
$Cs e^{-c\ln^2s+h_s} M_i$. Thus (C5) gives
$$
             M_i/M_{i+s}\le e^{h_s/2}                              \tag{C7}
$$
for large $s$. At any one fixed large starting scale $s_0$ there is some qualifying $i_0$ for (C4). Otherwise iterating over all sufficiently late multiples of $s_0$ contradicts $\ln M_i=o(i)$. Once started, (C7) propagates along the grid at this scale because it implies the next instance of (C4).

Now take the first multiple of $2s_0$ at least $\max(i_0+2s_0,2s_0 h_{2s_0})$. The previous two intervals obey (C7), hence (C4) holds at this new size since $h_{2s_0}\ge h_{s_0}$. Iterate. If $i_s$ is the starting multiple selected at size $s$, then
$$
 i_{2s}/(2s)\le \max(i_s/(2s)+1,h_{2s})+1.
$$
It follows that $i_s/s\le h_s+O(1)$ along these scales, since any initial excess is halved up to an additive constant. For large $n$ take the largest dyadic $s\le n/(8h_n)$. The entire interval from $\lfloor n/2\rfloor$ to $n$ can be covered by $O(h_n)$ aligned blocks starting at or above $i_s$. By monotonicity (C7) gives the first bound of (C6), and dyadic summation gives the second.

If $\sqrt n M_n$ has a positive limit then $M_{i+s}/M_i\to1$ uniformly for $i\ge s h_s$. Since the sum in (C5) is at most $M_i-M_{i+s}$ this proves the converse.

## 3. Consequences for the logarithmic window

Use the globally retained counts of [power pairs §5](power_pairs.md), including the budget test $|j-at|\le\sqrt t(\ln t)^2$. Write $B_t^\circ(u)$ for their contribution and $b_t^\circ=\sum_u B_t^\circ(u)$. These require **every** opposite-final pair to pass the suffix tests for the full length $j$. For clarity we may include (P8) in both the local and global tests. By (Q9) with this choice,
$$
  \sum_u (1+(d_t-u)_+)(B_t(u)-B_t^\circ(u))
                         \ll e^{-c'\ln^2t}.                      \tag{C8}
$$

**Conditional coverage.** Assume (Q10) for $B_t^\circ$ and (C5). Then $\inf_{t\ge1} f_t(\lfloor d_t\rfloor)>0$ and the critical limit $L$ is positive. Indeed (C6) makes the error (C8) smaller than $M_{t-1}/t$ for all large $t$. Thus (Q10) holds for the full loss, and [boundary Proposition 2](boundary.md) applies. Conversely positive critical mass implies (C5) by the critical limit law. This argument concerns positive coverage. Amplification to the exponential upper tail in Q5 is a further problem.

In particular, under (Q10), if coverage fails there are arbitrarily large dyadic $s$ and blocks (C4) for which
$$
 \sum_{t=i+1}^{i+s}
 \frac1p\sum_{j\ge t}p^t r^{j-t}
 \#\{\text{cells in }d_j(t)\text{ locally regular at }s
                        \text{ but globally discarded}\}
       \ \ge\ (1-e^{-h_s/3}-K/h_s)M_i .                           \tag{C9}
$$
This follows by failure of (C5), since $\sum_{t=i+1}^{i+s} b_t^\circ\le K s M_i/i$. In (C9) a global discard includes a time outside the budget window. One cannot charge this term to the free tail after dividing by $M_i$ without a lower bound. The scales obey $s=o(i)$. A uniform bound of $(1-\epsilon)M_i$ on the left of (C9), for some fixed $\epsilon>0$, would suffice together with (Q10).

**A weaker test for the critical mass alone.** In addition to (C5), suppose for some fixed $\delta>0$ and all sufficiently large dyadic $n$ only that
$$
 \sum_{t=n+1}^{2n}\sum_u (at-u)_+ B_t^\circ(u)
                  \ll n^{1/2-\delta}M_n .                          \tag{C10}
$$
Then $L>0$. This permits a power loss compared with summing (Q10), taking $0<\delta<1/2$.

Indeed (C8) and (C6) give the same estimate for $B_t$. The unrestricted geometric convolution over the last half of the steps gives
$$
      \sup_u G_n(u)\ll M_{\lfloor n/2\rfloor}/\sqrt n
                          \le n^{-1/2+o(1)} M_n .
$$
Here $G_n(u)=e^{\theta(an-u)} f_n(u)$ and $L_n=\sum_u(an-u)G_n(u)$ as in [boundary §1](boundary.md). The convolution bound follows by dropping the nonnegative losses and using the maximal atom bound for the sum of independent geometric variables. For $u>an+(\ln n)^2$, both total mass and absolute first moment are $o(M_n)$ by $f_n\le1$ and (C6). For every fixed $0<\epsilon<1/2$ the intervening strip from $an-n^{1/2-\epsilon}$ up to $an+(\ln n)^2$ has mass $o(M_n)$ by the supremum bound. The whole contribution opposing a positive first moment is at most $((\ln n)^2+o(1))M_n$. Hence $L_n\gg_\epsilon n^{1/2-\epsilon}M_n$. Taking $\epsilon<\delta$ gives
$$
 L_{2n}\ge L_n-O(n^{1/2-\delta}M_n)
          \ge (1-O(n^{\epsilon-\delta}))L_n.
$$
Iterating along dyadic depths from a sufficiently large index and using convergence of $L_n$ proves the assertion. This argument gives no pointwise lower bound for $f_n(\lfloor d_n\rfloor)$ under (C10) alone.

## 4. Checks and next question

Run `python3 -IB canonical.py | diff -u canonical.txt -` in this directory. The [calculation](canonical.py) forms the least representatives by both one-bit extensions. Through depth seven it checks 133,242 prefix memberships from 10,408 pairs, 1,974 nonempty length and suffix inequalities in (C2) and 216 summed suffix comparisons. At $p=3/5$ it checks the exact rational mass identity (C1). The truncation at length 28 already reaches every unit, so subsequent masses use the geometric tail. At the critical bias an independent summation from the [histograms](../SplitConverse/counts.txt) agrees through depth seven. At $s=1,2,4,8$ the [largest full fractional drops](canonical.txt) over the aligned blocks with $s\le i\le16-s$ are about $0.1164,0.1723,0.1992,0.2103$. The blocks are tiny. None of these checks tests asymptotic (C5) or (Q10).

The next question is whether a block losing almost all its initial mass to locally regular pairs must also lose a fixed proportion to globally regular pairs. A useful starting point would be to compare the binary times of the mergers to the distribution of prefix lengths under $M_{i-s}$, before replacing that distribution by its total in (C2). Keep separate the loss from the time window and the loss from suffixes extending beyond $s$.
