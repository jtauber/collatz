### 26. A sparse displacement made of actual words

The hypotheses on character averages in §18 hold for a single word of prescribed total. Its letters have lower average cost than the threshold for coverage. We use a switch of adjacent letters in the spirit of the renewal method of [8]. The estimate below keeps the total fixed and also controls the sum over primitive frequencies.

Let $S_i=e_1+\cdots+e_i$, $S_0=0$, for independent positive geometric letters of parameter $p=5/8$. Write
$$
     Y_m=\sum_{i=1}^m3^{i-1}2^{-S_i}\pmod{3^m}.
$$
This is the image of zero, first letter outermost. The powers with negative exponent denote modular inverses.

**Proposition IV.21.** For $h\ge1$ let $H_h(r)$ be the supremum of
$$
     \left|\mathbb E\,\omega(S_m)\exp(2\pi\mathrm i rY_m/3^h)\right|
$$
over $m\ge h$ and functions $|\omega|\le1$. For some $P>2$ and $c>0$,
$$
       \sum_{3\nmid r\bmod 3^h} H_h(r)^P\ll \exp(-c\ln^2(h+1)).
$$
The estimate also holds for the law conditioned on $S_m=\lfloor8m/5\rfloor$. In particular both laws meet both hypotheses of §18. The latter is uniform on the compositions and its support as a fraction of $\mathcal G_m$ is exponentially small, since $(8/5)\ln(8/5)-(3/5)\ln(3/5)<\ln3$ and the number of compositions is $\binom{\lfloor8m/5\rfloor-1}{m-1}$.

**Proof.** For the independent law one may take $m=h$ by averaging the multiplier over the remaining letters. Put $\gamma=\log_2 3$. Start with the centred representative of $r$ prime to three, and write $r_i$ for the centred representative of $r2^{-S_i}$ modulo $3^{h-i}$. Let $N$ count the $i<h$ with $|r_i|/3^{h-i}\ge1/8$.

At any such index with at least two letters left, test the next pair for $(3,2)$ or $(4,1)$. Consume both letters even on failure. Elsewhere move one step. The tests and the total are invariant under reversing any of these choices. Conditional on the remaining data all successful choices are independently fair. The change in the argument of the character, measured in turns and multiplied by 16, is $\pm r_i/3^{h-i}$ modulo one. Thus each independent averaging costs a factor at most $\lambda=\cos(\pi/128)<1$ in modulus. If there are $J$ successes in $R$ tests then $2R\ge N-1$. With $\zeta=1-2p^2(1-p)^3(1-\lambda^2)$,
$$
   \mathbb E\lambda^{2J}\zeta^{-R}=1,\qquad
   H_h(r)\le\mathbb E\lambda^J\le
               \zeta^{-1/4}(\mathbb E(\sqrt\zeta)^N)^{1/2}.
$$
The identity uses the fixed success probability on each fresh pair, padding the bounded procedure by factors one when it ends. The inequality is Cauchy–Schwarz.

**Recording a path.** Allow a jump of $T$ letters with sum $s$ to be described by
$$
      r=2^s r'+3^{h-T}2^l d,\qquad
      w=1+\ln((1+T)(1+s)(1+l)(1+|d|)).
$$
Allow integers $1\le T\le h$, $s\ge T$, $0\le l\le s$ and arbitrary integer $d$, requiring a centred primitive representative $r'$ at remaining length $h-T$, or zero at length zero. Let $K_h(r)$ be the minimum total $w$ in a description ending at zero. One jump with $T=s=h,l=0,d=r$ suffices for finiteness. For some $P_0$,
$$
                    \sum_{3\nmid r\bmod 3^h} e^{-P_0 K_h(r)}\ll1.
$$
Indeed choose $P_0$ so that $\sum e^{-P_0 w}<1$ over all the tuples even without length restrictions. A sequence determines the initial length by summing $T$, and then determines $r$ by reading backwards. Sum the geometric series.

**The discount.** Fix $0<\rho<1$. We show
$$
              \mathbb E\rho^N\ll
                   \exp(-\delta K_h(r)-\delta\ln^2(h+1))
$$
for some $\delta>0$. It suffices to find a stopping jump with $r'=r_T,s=S_T$ such that, writing $\Delta=\ln^2(h+1)-\ln^2(h-T+1)$ and $N_{<T}$ for the count before $T$,
$$
             \mathbb E[\rho^{N_{<T}}e^{\delta(w+\Delta)}]\le1
$$
when $h\ge2$. Induct on $h$ using fresh remaining letters, $K_h(r)\le w+K_{h-T}(r_T)$ and a common constant at lengths zero and one.

**Crossing a power of two.** Write $r=2^b r_*$ with $r_*$ odd, so $b<\gamma h$. Take $p<p_+<1/\gamma$. For large $b$ put $D=\lfloor(\log_2 b)/4\rfloor$. Generate the letters as waiting times for independent Bernoulli successes of probability $p$. Let $I$ count successes through trial $b$, and $J_d$ those in the next $d$ trials. Take $T=\min(h,I+J_D+1)$, the first letter crossing $b+D$ or the last available letter. On $\mathcal A=\{I+J_D+1\le p_+ b\}$ we have $T<h$ and $S_T=b+D+G$, where $G$ is the waiting time from trial $b+D$ to the next success. The excluded probability is $O(e^{-c_1 b})$ by the binomial tail. The geometric $G$ is independent of $\mathcal A$.

A success at trial $b+d$, $1\le d\le D$, has index $i=I+J_d<T$ on $\mathcal A$. Its phase modulo one is
$$
     \frac{r_i}{3^{h-i}}\equiv\frac{a_d+r_*/3^{h-i}}{2^d},
     \qquad a_d\equiv -r_*3^{I+J_d-h}\pmod{2^d}.
$$
Indeed $2^d r_i\equiv r_*\pmod{3^{h-i}}$. Since $|r_*|/3^{h-i}\le3^{p_+ b}/2^{b+1}$, the index counts if $a_d/2^d$ has distance at least $1/4$ from the integers.

Condition on the $D$ trials after $b$. The law of $A=-r_*3^{I-h}\bmod 2^D$ is bounded above by a constant times uniform on the odd classes. In fact three has order $M=2^{D-2}$ for $D\ge3$ by repeated squaring, since $v_2(3^{2^j}-1)=j+2$ for $j\ge1$. Each class of $I$ modulo $M$ has probability at most
$$
           M^{-1}\sum_{a\bmod M}\exp(-c_2 b\|a/M\|^2)\ll M^{-1}
$$
by Fourier inversion of the binomial law and $M\le\sqrt b$. Here $\|\cdot\|$ denotes distance to the integers. Use only the sufficient tests above, then drop the restriction to $\mathcal A$. Under uniform odd $A$ expose the bits from the low end. At each success $d\ge2$ the new bit moves $A3^{J_d}/2^d$ by a half turn. At least one choice passes. Thus
$$
 \mathbb E[\rho^{N_{<T}}1_{\mathcal A}]
    \ll \mathbb E[((1+\rho)/2)^{J_D-J_1}]
    =(1-p(1-\rho)/2)^{D-1}\ll b^{-c_3}.
$$

On $\mathcal A$ take $l=b$, which is possible since $S_T\ge b$. Then $|d|\le1+2^{D+G}$ in the jump description. Also $T\le\gamma p_+h$ gives $\Delta\ll T\ln(h+1)/h\ll\ln(b+2)$. Hence $w+\Delta\ll\ln(b+2)+G$. On the excluded event take $l=0$. Now $|d|\le(3^T+2^{S_T})/2$, $\Delta\ll T$, and $w+\Delta\ll b+1+G$ since $T\le b+D+1$ and $S_T\le b+D+G$. By Cauchy–Schwarz and the exponential tail of $G$, the required weighted expectation is at most
$$
           O(b^{-c_3/2+C\delta}+e^{(-c_1/2+C\delta)b}).
$$
Choose $\delta$ small and then fix the cutoff for large $b$.

For bounded $b$ use $T=2,l=0$. Either index zero counts or $e_1=b+1$ makes index one count, since the phase then equals $(1+3r_*/3^h)/2$ modulo one. That letter has uniformly positive probability. Now $w+\Delta\ll1+S_2$ uniformly, so decreasing $\delta$ gives the same stopping inequality. This proves the discount.

Take $\rho=\sqrt\zeta$ and then $P$ large enough to sum the estimates by the bound on descriptions. Finally conditioning at length $m$ multiplies the independent law on the first $h$ letters by a function of $S_h$ bounded by $C\sqrt{m/(m-h+1)}\le C\sqrt{h+1}$. Indeed the normalising probability is $\gg m^{-1/2}$ and any remaining prescribed total has probability $O((m-h+1)^{-1/2})$ by the negative binomial formula and Stirling's bounds. The extra polynomial factor is absorbed by reducing $c$.
