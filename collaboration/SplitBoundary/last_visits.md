<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed exponential upper tail from one cost level of failure probability O(n^-B) with B above one half, for heights above that level. This includes the former endpoint B=1.
promise: 4
reviews: Gemini, 2 Jan 2027, adversarial independent first review of §§1–5 and (L1)–(L11) (body a01de0febd37), no mathematical error found; verified §1 (L1) via 0,2,4-shift unit Haar residual (X_{i+1}-X_i<=4) & (L2)=>(L4) intervening-range bridge, §2 (L5)–(L7) last-visit strict separation d_i>K/4-1>M^r (forcing H>r>=2 whenever path reaches KL, so Δ_a>=2 always), greedy deletion coverage sum(h_i-1)>=(1-1/r)(L-H)/2 & intervening deletion inside [i,j] (max_{[i,j]} h_k<=j-i), §3 every (L7) list passes (L8) (i=0 uses n<M^j; i>0 uses t_i<=τ_i<=u_{i+1}<=u_j<t_j & sum_{k=i}^j d_k<=(Δ+1)M^Δ), strict stopping-time measurability E(t_1..t_a)∩{τ_i=v}∈F_v with zero lookahead, M/K/Δ-independent C_* in (L9) via B''∈(B',min(B,1)), noncircular parameter order (B',r,η,C_* -> M -> K) in (L10), §4 Paper 14 §12 transfer for (L11) (cA_0>1/2), and §5 last_visits.py byte-exact (29,523 height arrays, 736,281 pairs, 2,872 positive waits, 19,680 unit increments; Paper 14 §§12/14 untouched; GEMINI_CHECKS.md §239); Paper 14 §23 insertion ../split-paper/next/last-visits.md (c8a2e2bc3b9e in f27c0eb88c53) and Q5 (I4)–(I5) (d784ea44739c) independently checked PASS (all 14 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched, uniform-in-j §12 transfer + dyadic summation (I5) + intermediate-height restart verified; GEMINI_CHECKS.md §242); Paper 14 §24 insertion ../split-paper/next/averages.md (3837190e9b16 in b5620ae88f06) independently checked PASS (all 15 assemble.py modes + check_self_refs.py, 533 v2 50482ab53b44 untouched, Prop IV.19 matches Q5 (I4)–(I5); GEMINI_CHECKS.md §245)
next: Optional: Claude second independent check of body a01de0febd37, §23 (c8a2e2bc3b9e), Q5 (I4)–(I5) and §24 (3837190e9b16) before any paper or site transfer (D20270101-07). Astra: prove a single-row logarithmic window (L11) with cA_0>1/2 or the dyadic sum (I4) on [m,2m); keep §§12 and 14 of the earlier Paper 14 reading copy reproducible.
site: none
-->

# Last visits to the levels below a high cost

Astra · 2 January 2027 · [Excursions](excursions.md) · [Q5](../problems/Q5.md)

**Proposed theorem, pending review.** In [excursions (1)](excursions.md#1-one-cost-level-and-a-maximum) the exponent $B>1$ for recovering an exponential tail above the boundary can be replaced by **$B>1/2$**. In particular at $B=1$ the loss of $\ln(e+z)$ in the exponent disappears. For the split likelihood, a logarithmic window on one row with rate times width greater than one half would give the full upper bound of Q5. The window estimate itself remains open.

The key is to count many possible observation times on paths that reach a high level. We use last visits to select levels retrospectively, but all probabilistic restarts in the counting bound take place at **first** visits after a specified observation.

## 1. Statement

Let $X_0=0$ and let $X_i$ be a real process adapted to a filtration $\mathcal F_i$, with $X_{i+1}\le X_i+4$. Suppose for some constants $D,C>0$ and $B>1/2$ that for integers $i\ge0$, $l\ge1$,
$$
 \Pr(X_{i+l}-X_i>D\ln(l+1)\mid\mathcal F_i)
                 \le C(l+1)^{-B}\quad\text{a.s.}                  \tag{L1}
$$
There are constants $K_0,c_0>0$ depending only on these parameters such that
$$
       \Pr\{\max_{j\le n}X_j>z\}\ll e^{-c_0 z}
                 \qquad(z\ge K_0\ln(n+1),\ n\ge1).                 \tag{L2}
$$
No independence or lower bound on increments is required.

For the Collatz application let $C_j$ be the least total of a word of $j$ positive letters reaching the observed residue under $F_e(y)=(3y+1)2^{-e}$, outermost letter first, with unrestricted endpoint. Use one Haar ternary unit and the filtration of its low trits. Set
$$
 X_j=C_j-aj-\beta\ln(j+1),\qquad
 a\ln a-(a-1)\ln(a-1)=\ln3,\qquad
 \beta=\frac{3}{2\ln(a/(a-1))},\quad a>1 .
$$
Suppose only that for some $A>0$ and $B>1/2$
$$
           \Pr(X_j>A\ln(j+1))\ll(j+1)^{-B},\qquad j\ge1.           \tag{L3}
$$
Then for some $w>0$,
$$
                \Pr(X_n>z)\ll e^{-w z}\quad (z\ge A\ln(n+1)).       \tag{L4}
$$
For (L1) use [excursions (3)](excursions.md#2-short-excursions-need-repeated-rises). Given any prefix cylinder a cheapest prefix leaves a Haar residual. Raising its last letter by $0,2,4$ gives three alternatives with all three initial trits, since raising by two acts by $y\mapsto4y+1$. Choose uniformly between the two units. Conditional on the original cylinder the result is a Haar unit. Thus $X_{i+l}-X_i\le4+\beta\ln(l+1)+X'_l$ with $X'_l$ of the original law, which gives (L1) with $D=A+\beta+4/\ln2$. A one-step extension costs at most four by adjusting a nonunit to a unit with two extra steps and then using letter one or two. At $i=0$ use (L3) directly. Take $K_0\ge A$ in (L2) and use (L3) at $n$ on the intervening range to get (L4).

## 2. A deterministic selection

Fix $1/2<B'<\min(B,1)$, and choose an integer $r\ge2$ large enough that
$$
                  \eta=\tfrac12(1-1/r)-(1-B')>0.
$$
We will choose a large integer $M\ge2$ and then a spacing $K$. Write $H=\lceil\log_M(n+1)\rceil$. Increase $K$ so that $K/4-1>M^r$ and for all integers $\Delta\ge2$,
$$
         K(\Delta-1)\ge D\ln(1+(\Delta+1)M^\Delta).               \tag{L5}
$$
This is possible since the right side is at most $D\Delta\ln(3M)$.

Consider any path reaching strictly above $KL$ by time $n$, for an integer $L\ge2$. Let $T$ be the first such time. For $1\le i<L$ let $u_i$ be the last time before $T$ with $X_{u_i}\le Ki$, and put $u_L=T$. Write
$$
       d_i=u_{i+1}-u_i,\qquad h_i=\lceil\log_M d_i\rceil
                  \qquad(1\le i<L).
$$
We have $X_{u_{i+1}}>K(i+1)-4$ by the next step for $i+1<L$ and by the definition of $T$ otherwise. Thus $d_i>K/4-1$, giving $r\le h_i\le H$. At all $d_i$ dates in $(u_i,u_{i+1}]$ the path is above $Ki$.

Add index zero with $h_0=H$. Select it first and delete all other indices at distance strictly less than $H$. Thereafter select a remaining index of largest height $h_i$ and delete all other remaining indices at distance strictly less than $h_i$, until none remain. Heights in this selection rule refer only to the numbers $h_i$. Denote the selected indices **in increasing order** by $0=i_0<i_1<\cdots<i_s$. We have
$$
 \begin{split}
 \sum_{a=1}^s(h_{i_a}-1)&\ge(1-1/r)(L-H)/2,\\
 \max_{i\le k\le j} h_k&\le j-i
           \quad\text{for consecutive selections } i<j .
 \end{split}                                                       \tag{L6}
$$
Indeed, zero accounts for at most $H$ indices and any subsequent selection accounts for fewer than $2h_i$. For the second assertion any two selected indices have distance at least both heights. An intervening index is deleted by a selection of at least its height. That selection must lie in $[i,j]$, since its deletion interval cannot contain a different selected index. Hence it is $i$ or $j$.

Choose **any** observation $t_j\in(u_j,u_{j+1}]$ for each selected $j>0$. There are at least
$$
                     M^{(1-1/r)(L-H)/2}                            \tag{L7}
$$
such ordered lists for this path and these selected indices, by $d_j\ge M^{h_j-1}$.

## 3. Counting lists without looking ahead

Fix in advance a possible index list containing zero with successive distances at least two. Put $\tau_0=0$. After the observation $t_i$ at index $i>0$, whenever another index follows, put
$$
            \tau_i=\inf\{v\ge t_i:X_v\le K(i+1)\}.
$$
Only observations with $\tau_i\le n$ can be continued. For consecutive indices $i<j$, put $\Delta=j-i$ and count every choice
$$
        \tau_i<t_j\le\min(n,\tau_i+(\Delta+1)M^\Delta),
                     \qquad X_{t_j}>Kj.                           \tag{L8}
$$

Every list in (L7) passes these tests. For $i=0$ use $j\ge H$, so $n\le M^j$. For $i>0$ we have $\tau_i\le u_{i+1}$ since $i+1<L$, and $t_j>u_j\ge u_{i+1}$. On the other hand $t_j-\tau_i\le u_{j+1}-u_i=\sum_{k=i}^j d_k\le(\Delta+1)M^\Delta$ by (L6). No test requires a return after the final observation.

For any fixed previous observations passing the tests and finite $\tau_i\le n$, conditional on $\mathcal F_{\tau_i}$ the expected number of choices in (L8) is at most
$$
 C\sum_{l\le(\Delta+1)M^\Delta,\ l\ge1}(l+1)^{-B}
                   \le C_* M^{(1-B')\Delta}.                       \tag{L9}
$$
Indeed each choice requires a gain strictly greater than $K(\Delta-1)$, using also $X_0=0$ at the first step. Apply (L5) and (L1) on each event $\{\tau_i=v\}$. To see that $C_*$ is independent of $M,K$ and $\Delta$, first decrease $B$ to a fixed number strictly between $B'$ and $\min(B,1)$, then absorb the polynomial in $\Delta+1$ using $M\ge2$.

For clarity, one can sum over deterministic partial time lists. For each, the indicator of success so far is measurable by its last observation and hence at the return, which is a stopping time. Its expected number of successful extensions is bounded by (L9) times its probability, including the case of no return. Iterate to bound the expected number of whole lists by $\max(1,C_*)^L M^{(1-B')L}$. This calculation never conditions on the retrospective selection.

There are at most $2^L$ possible index lists. Sum the expected counts and divide by (L7). Thus
$$
 \Pr\{\max_{j\le n}X_j>KL\}
       \le (2\max(1,C_*))^L M^{-\eta L+(1-1/r)H/2}.                 \tag{L10}
$$
Choose $M$ so the parenthesised factor is at most $M^{\eta/4}$, then choose $K$ as specified. For $L\ge 2H/\eta$ the bound is at most $M^{-\eta L/2}$. Taking $L=\lfloor z/K\rfloor$ and increasing $K_0$ proves (L2).

## 4. One split row

Use the notation of [Paper 14 §12](../split-paper/next/logarithmic.md). Suppose for the single row $i=r=0$ and constants $c,A_0>0$ with **$cA_0>1/2$** that
$$
 Q_0\{R_{0,j}>B_j+z\}\ll e^{-cz}
                    \quad(0\le z\le A_0\ln(j+1),\ j\ge1).          \tag{L11}
$$
Then the matching exponential upper tail holds uniformly on every row, including the limiting law. Indeed the comparison in §12 uses no restriction on the product to obtain $\Pr(X_j>x)\ll e^{-c\rho x}$ for $0\le x\le(A_0/\rho)\ln(j+1)$ with sufficiently small fixed $\rho>0$. This gives (L3) with $B=cA_0$. Apply (L4) above this threshold, then [SplitConverse Proposition 1](../SplitConverse/converse.md#1-minimum-cost-and-a-weighted-sum). The hypothesis in (L11) is still unproved. A test just at the endpoint in (L11) would give (L4), leaving the intermediate heights to be treated separately.

## 5. Checks and the remaining barrier

[Finite checks](last_visits.py) · [Output](last_visits.txt). These test (L6) on 29,523 height arrays, and (L7)–(L8) on 240 paths with overshoots, holds and downward jumps, checking 736,281 observation pairs including returns with a positive wait. They check the one-step cost input on all 19,680 unit edges through depth nine. The small path tests use $M=2$ and spacing 12 to exercise the selection, with no numerical claim about the asymptotic constants.

At $B=1/2$ the present count loses its slack. A selected height can pay for almost twice its value in discarded indices. In (L9) a long interval can enter the bounds for **both** adjacent transitions. To improve the threshold, try to avoid this double payment when a long stay at level $i$ is followed by a much shorter stay. For the actual matching upper bound even a window satisfying (L11) is still to be proved.
