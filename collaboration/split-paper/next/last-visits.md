### 23. A shorter logarithmic window

**Proposition IV.18.** In Proposition IV.7 it suffices to have $cA>1/2$. In particular the loss in the exponent at $cA=1$ in §14 can be removed. The window estimate itself remains open.

**Proof.** The proof of §12 up to the first restart gives $\Pr(X_j>x)\ll e^{-w x}$ for $0\le x\le H_0\ln(j+1)$ under unit Haar, with $X_j=C_j-s_j^*$ and $wH_0=cA$. We show how to go beyond this range. We count possible observations of a high path. Last visits select the observations retrospectively. All probabilistic restarts in the count use first returns.

**A maximum estimate.** Let $X_0=0$ and let $X_i$ be a real process adapted to a filtration $\mathcal F_i$, with $X_{i+1}\le X_i+4$. Suppose for some constants $D,C>0$ and $B>1/2$ that for integers $i\ge0$, $l\ge1$,
$$
 \Pr(X_{i+l}-X_i>D\ln(l+1)\mid\mathcal F_i)
                 \le C(l+1)^{-B}\quad\text{a.s.}
$$
There are constants $K_0,c_0>0$ depending only on these parameters such that
$$
       \Pr\{\max_{j\le n}X_j>z\}\ll e^{-c_0 z}
                 \qquad(z\ge K_0\ln(n+1),\ n\ge1).
$$
No independence or lower bound on increments is required.

Indeed for the costs use the conditional comparison in §14 with $X_0=0$ and the low trits as filtration. Given a prefix cylinder,
$$
 X_{i+l}-X_i\le4+\beta\ln(l+1)+X'_l
$$
with $X'_l$ of the ordinary law. Here $\beta=3/(2q\ln2)$. This gives the increment hypothesis with $B=wH_0$ and $D=H_0+\beta+4/\ln2$. The one-step cost increase is at most four. Once we have the maximum estimate with $K_0\ge H_0$, the intervening range $H_0\ln(n+1)\le z\le K_0\ln(n+1)$ at date $n$ costs at most $O((n+1)^{-B})=O(e^{-Bz/K_0})$ by the endpoint of the original window. Proposition IV.6 then gives the exponential estimate on every row.

**Selecting levels.** Fix $1/2<B'<\min(B,1)$, and choose an integer $r\ge2$ large enough that
$$
                  \eta=\tfrac12(1-1/r)-(1-B')>0.
$$
We will choose a large integer $M\ge2$ and then a spacing $K$. Write $H=\lceil\log_M(n+1)\rceil$. Increase $K$ so that $K/4-1>M^r$ and for all integers $\Delta\ge2$,
$$
         K(\Delta-1)\ge D\ln(1+(\Delta+1)M^\Delta).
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
 \end{split}
$$
Indeed, zero accounts for at most $H$ indices and any subsequent selection accounts for fewer than $2h_i$. For the second assertion any two selected indices have distance at least both heights. An intervening index is deleted by a selection of at least its height. That selection must lie in $[i,j]$, since its deletion interval cannot contain a different selected index. Hence it is $i$ or $j$.

Choose **any** observation $t_j\in(u_j,u_{j+1}]$ for each selected $j>0$. There are at least
$$
                     M^{(1-1/r)(L-H)/2}
$$
such ordered lists for this path and these selected indices, by $d_j\ge M^{h_j-1}$.

**Counting lists without looking ahead.**

Fix in advance a possible index list containing zero with successive distances at least two. Put $\tau_0=0$. After the observation $t_i$ at index $i>0$, whenever another index follows, put
$$
            \tau_i=\inf\{v\ge t_i:X_v\le K(i+1)\}.
$$
Only observations with $\tau_i\le n$ can be continued. For consecutive indices $i<j$, put $\Delta=j-i$ and count every choice
$$
        \tau_i<t_j\le\min(n,\tau_i+(\Delta+1)M^\Delta),
                     \qquad X_{t_j}>Kj.
$$

Every list counted in the lower bound passes these tests. For $i=0$ use $j\ge H$, so $n\le M^j$. For $i>0$ we have $\tau_i\le u_{i+1}$ since $i+1<L$, and $t_j>u_j\ge u_{i+1}$. On the other hand $t_j-\tau_i\le u_{j+1}-u_i=\sum_{k=i}^j d_k\le(\Delta+1)M^\Delta$ by the second selection bound. No test requires a return after the final observation.

For any fixed previous observations passing the tests and finite $\tau_i\le n$, conditional on $\mathcal F_{\tau_i}$ the expected number of choices in the observation test is at most
$$
 C\sum_{l\le(\Delta+1)M^\Delta,\ l\ge1}(l+1)^{-B}
                   \le C_* M^{(1-B')\Delta}.
$$
Indeed each choice requires a gain strictly greater than $K(\Delta-1)$, using also $X_0=0$ at the first step. Apply the spacing inequality and the conditional hypothesis on each event $\{\tau_i=v\}$. To see that $C_*$ is independent of $M,K$ and $\Delta$, first decrease $B$ to a fixed number strictly between $B'$ and $\min(B,1)$, then absorb the polynomial in $\Delta+1$ using $M\ge2$.

For clarity, one can sum over deterministic partial time lists. For each, the indicator of success so far is measurable by its last observation and hence at the return, which is a stopping time. Its expected number of successful extensions is bounded by the extension bound times its probability, including the case of no return. Iterate to bound the expected number of whole lists by $\max(1,C_*)^L M^{(1-B')L}$. This calculation never conditions on the retrospective selection.

There are at most $2^L$ possible index lists. Sum the expected counts and divide by the lower count. Thus
$$
 \Pr\{\max_{j\le n}X_j>KL\}
       \le (2\max(1,C_*))^L M^{-\eta L+(1-1/r)H/2}.
$$
Choose $M$ so the parenthesised factor is at most $M^{\eta/4}$, then choose $K$ as specified. For $L\ge 2H/\eta$ the bound is at most $M^{-\eta L/2}$. Taking $L=\lfloor z/K\rfloor$ and increasing $K_0$ proves the maximum estimate.
