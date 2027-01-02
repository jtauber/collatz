### 32. The maximum number of odd steps on one interval

The word lift of §30 also gives a test for the bounded means in §15. It asks for the expectation of one maximum on an ordinary interval of starts. No terminal congruence or prescribed total is imposed on the maximizer.

Let $B=s_n$, $K=2^B/3^n$, $X=C_n(3u-1)-B$ with $u$ uniform modulo $3^{n-1}$, and $p(l)=\Pr(X>l)$. For a uniform integer $z$ modulo $2^B$ let $N_B(x)$ count odd inputs in the first $B$ shortcut steps from $x$. Fix $c_0>0$ and put
$$
          M=\max_{0\le i\le\lfloor c_0K\rfloor}N_B(z+i).
$$
Write $D_+$ and $D_{\rm eq}$ for the least nonnegative shifts giving respectively $N_B(z+i)\ge n$ and $N_B(z+i)=n$, and put $Y_\bullet=\log_2(1+D_\bullet/K)$.

**Proposition IV.27.** We have $\Pr(M\ge n+d)\ll e^{-c d}$ for $d\ge0$. Uniformly for $0<s\le\infty$,
$$
 1+\mathbb E\min(s,X_+)\asymp 1+\mathbb E\min(s,(n-M)_+)
       \asymp 1+\mathbb E\min(s,Y_+)\asymp 1+\mathbb E\min(s,Y_{\rm eq}).
$$
Thus $\mathbb E M\le n+O(1)$ and the reverse bound up to a constant is equivalent to bounded terminal means. With $\theta=\ln(a/(a-1))$ and $\beta=3/(2\theta)$, this places the target at $B/a-(\beta/a)\ln B+O(1)$. The lower estimate for the expectation is open.

**Proof.** We first extend the search in §20. For $m\ge1$ put $y=3u-1$ and
$$
 W_m=\min_{h,j,q} C_{n-q}((2^h y+j)/3^q)-B
$$
over integers $0\le h,q\le m$, $q<n$, $|j|\le 2^m$, with $3^q\mid 2^h y+j$. Use infinite cost at nonunits. The quotient is well-defined modulo $3^{n-q}$. For $l<r$, $f(x)=\min(r-l,(x-l)_+)$, we claim
$$
                   \mathbb E[f(X)-f(W_m)]\ll m p(l).
$$
Choose a minimizing triple given $u$. Dividing the target by $2^v$ for $v=\min(h,v_2(j))$ costs at most $v$ by increasing the outer letter. Denote the reduced indices again by $h,j$, so $j$ is odd if $h>0$, and $w=(2^hy+j)/3^q$ has $C_{n-q}(w)\le B+W_m+m$.

Run $U_0=u$, $U_{i+1}=(3U_i+K_i)/2^{l_i}$ with $l_i=1$ for $i<8m$ and $l_i=3$ thereafter. The $K_i$ are independent uniform integers in $[0,3\cdot2^{l_i})$, independent of $u$. The states are uniform modulo $3^{n-1}$. With $g(u)=f(X(u))$ the variation argument in §20 gives, for fixed $d_0$,
$$
           \mathbb E\max_{b\le19m,\ |d|\le d_0}|g(U_b-d)-g(u)|
                        \ll_{d_0}m p(l).
$$
Indeed the mean variation bound for a step with denominator four holds for each of the twelve digit choices at cost at most twelve times the average. For a larger digit add a bounded integer after division by four. Conditional on the digit the state has density at most three relative to uniform, so the bounded translation and change of scale by a factor two cost $O(p(l))$ by §20. Sum these costs and the bounded translations at the tested dates.

Write $t_b=\sum_{i<b}l_i$ and put
$$
 L_0=-j,\qquad L_{i+1}=3L_i+(3K_i+3-2^{l_i})2^{t_i+h}.
$$
Then $2^{t_b+h}(3U_b-1)\equiv3^{b+q}w+L_b\bmod3^n$. Decode one positions $p_1<p_2<\cdots$ by
$$
       L_b/3^{b+q}\equiv\sum_{p_a<t_b+h}2^{p_a}/3^a\pmod{2^{t_b+h}} .
$$
There are $h$ forced bits followed by $t_b$ independent fair bits, consistently across dates. Indeed the successive coefficients $(3K_i+3-2^{l_i})/3^{i+q+1}$ are uniform modulo $2^{l_i}$ and decoding is triangular. If $h>0$ the first bit is one.

Require $b+q$ ones with $p_1=0$ and $p_{b+q}=t_b+h-1$. Their gaps, including the final gap to $t_b+h$, give $b+q$ letters in order of application. With $N=\sum_{a=1}^{b+q}3^{b+q-a}2^{p_a}$ we have
$$
            N\equiv 2^{t_b+h-1}\equiv -2^{t_b+h}\equiv L_b\bmod3 .
$$
Thus $d=(L_b-N)/(3\cdot2^{t_b+h})$ is integral. Prepending these letters to a cheapest representation of $w$ and truncating $b$ letters gives
$$
            C_n(3(U_b-d)-1)\le C_{n-q}(w)+t_b+h-b .
$$

Let $F$ be the number of forced ones. Test the dates from $b_*=16m+2q-2F$ to $b_*+\lfloor\sqrt m\rfloor$. Here $14m\le b\le19m$, $t_b=3b-16m$ and $|b+q-F-t_b/2|\le\sqrt m/2$. The required fair-bit count with prescribed endpoints therefore has probability $\asymp m^{-1/2}$ by Stirling for large $m$. The ratio $|L_b|/2^{t_b+h}$ is bounded. Its initial contribution is at most $2^m3^b/2^{t_b}$, and the bounded additive terms have multipliers $3/2$ for the first $8m$ steps then $3/8$ for at least $6m$, with $(3/2)^8(3/8)^6<1$.

The forced bits contribute at most $3^{15m}/2^{26m}$ to $N/2^{t_b+h}$. Given the requirements the free bits are sampled without replacement with fraction at most $0.51$ for large $m$. As in §20 the conditional mean of $3^{S_i/2}$ for the number $S_i$ of ones in the $i$ highest fair positions is at most $3(1+0.51(\sqrt3-1))^i$. Since the base is below $\sqrt2$, summing the square roots of the contributions $2^{-i}3^{S_{i-1}}$ bounds the conditional half moment. A fixed bound $d_0$ for $|d|$ keeps at least half the probability. Two hits $j'$ dates apart require exactly $j'$ ones in $3j'$ fresh bits, costing $O(e^{-c j'})$ after the first hit. Hence the number of hits has mean bounded below and bounded second moment. With fixed positive probability given $u$ a hit occurs. On a hit the drop $f(X)-f(W_m)$ is at most the maximum variation above plus $O(m)1_{\{X>l\}}$. Multiply by the hit indicator before averaging to prove the claim. Bounded $m$ follow by enlarging the search.

**The two coordinates.** Take $Z$ uniform real modulo $2^B$, $z=\lceil Z\rceil$, $Y=Z/K$, and $y=3u-1$ the first integer in that progression at or above $Y$. Thus $Y$ is uniform real modulo $3^n$, $u$ is uniform and $0\le y-Y<3$. For $k$ ones at times $t-S_i$ in the first $t$ steps,
$$
         T^t(x)=3^k x/2^t+R,\qquad R=\sum_{i=1}^k3^{i-1}2^{-S_i}.
$$
Conversely for any such word of cost at most $t$ and any $w\equiv R\bmod3^k$, $x=2^t(w-R)/3^k$ is integral and has these bits by §30. At a uniform integer cell $w$ modulo $3^k$,
$$
 \Pr(C_k(w)\le s_k-h)\ll(1+h)e^{-\theta h},\qquad
 \Pr(\exists\text{ representation at }w:\ R\ge 2^r)\ll e^{-\theta r}
                 \qquad(h,r\ge0).
$$
The first follows from the weighted cell bound of Part IV by retaining a cheapest word. The second follows from the first-crossing argument of §30 since the geometric series with ratio $3/2^a<1$ forces $S_i-ai\le-r+O(1)$ somewhere.

If $M\ge n+d$, stop a witness at its $(n+d)$th one at time $B-h$. Write $r=\lfloor\log_2\max(1,R)\rfloor$. The output is within $O(2^h3^d+2^r)$ integer shifts of $\lfloor 2^h3^dY\rfloor$, uniform modulo $3^{n+d}$. Its budget lies at least $ad+h-O(1)$ below $s_{n+d}$. Taking the better bound for each shift costs in total at most
$$
 C\sum_{h,r\ge0}(2^h3^d+2^r)(1+h+d)e^{-\theta\max(h+ad,r)}
                       \ll e^{-c d}
$$
since $a>\log_2 3$ and $\theta>\ln2$. This proves the upper tail.

For $1\le d<n$ take $h=\lfloor(a+\log_2 3)d/2\rfloor$, $A=c_0 2^h/3^d$. Take the first trit-two integer $w$ above $2^hY/3^d+A/2$. It is uniform in that trit class modulo $3^{n-d}$. If $C_{n-d}(w)\le B-h$ and the correction of a cheapest word is at most $A/4$, pad to $B-h$ steps. The start $K3^d2^{-h}(w-R)$ lies between $Z$ and $Z+c_0K$ for large $d$. The correction exception costs $O(e^{-c d})$. The allowed cost exceeds $s_{n-d}$ by at least $(a-\log_2 3)d/2-O(1)$. By the persistence estimate in §15 on a fresh lift of this marginal, conditioning on trit two at a cost of two,
$$
                   \Pr(M<n-d)\le p(c_1 d)+O(e^{-c_2 d})
$$
for positive constants. Integrating gives one comparison.

Conversely if $M\ge n-d$ stop at the $(n-d)$th one at time $B-h$. With $r$ as above the output $w$ satisfies
$$
 3^d w=2^h y+j,\qquad |j|\ll 2^h+3^d2^r,\qquad C_{n-d}(w)\le B-h .
$$
For each fixed $h,j$, conditional on divisibility the quotient is uniform modulo $3^{n-d}$, since divisibility specifies the first $d-1$ trits of $u$ when possible. As $B-s_{n-d}\le C_2 d$, the cost of each $h,r,j$ is at most $C(1+h)e^{\theta C_2d-\theta\max(h,r)}$. Summing over shifts and $\max(h,r)>C_3d$ costs $O(e^{-cd})$ for large $C_3$. Otherwise $W_m\le0$ with $m=\lceil C_4 d\rceil$. Use the search estimate on $[s/2,s]$ with $d=\lfloor\eta s\rfloor$, $\eta$ sufficiently small. For large $s$ this gives
$$
          p(s)\le \Pr(n-M>\eta s/2)+O(e^{-c s})+\tfrac14 p(s/2).
$$
It suffices to take $s\le4n$ since $C_n$ on units is at most $4n$. Integrate through the cap and absorb half the capped first moment.

**Spacings.** For $Y_+\le b$, stop at the $n$th one at time $B-h$. This time $w=2^h y+j$ with $|j|\ll 2^{h+b}+2^r$. Each shifted cell is uniform conditional on its low trit. The probability of any witness with $\max(h,r)>C_5 b$ is at most
$$
             C 2^b\sum_{i>C_5 b}(1+i)^2 e^{-(\theta-\ln2)i}
                     \ll e^{-c b}
$$
for large $C_5$. Thus the last integrated argument works with $Y_+$ in place of $n-M$. For the reverse comparison search the $3^b$ arguments starting at $u+2^{3b}$ for a cell of cost at most $B$. By §21 a miss has probability at most $p(b/16)+O(e^{-c b})$. Any correction above $2^{3b}$ in this interval costs $O(3^b e^{-3\theta b})$. Otherwise a hit padded to $B$ steps gives an exact-weight start $K(w-R)$ between $Z$ and $Z+O(K2^{3b})$. Thus $\Pr(Y_{\rm eq}>3b+C)\le p(b/16)+O(e^{-c b})$. Integrating and using $Y_+\le Y_{\rm eq}$ finishes the proof.
