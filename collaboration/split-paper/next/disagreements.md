### 30. How two affordable words can differ

The previous tests involve sets of cells. We next study the words within a single cell, allowing all costs up to the budget. A pair of words has an integer displacement, and a late split in the corresponding binary strings has consequences for that displacement.

Use $B=s_n+O(1)$ integral, $a$ the critical mean letter, $p=1/a$, $\theta=-\ln(1-p)$, so $B=an+3\ln(n+1)/(2\theta)+O(1)$. For a word of length $n$ and cost at most $B$, write $S_i$ for its first $i$ letter sum, outermost first. Associate a string of $B$ bits by putting ones at positions $B-S_i$, starting at position zero. This is a bijection with the strings of weight $n$, with unused budget padded at the inside. Its numerator and cell are
$$
       Q=\sum_{i=1}^n3^{i-1}2^{B-S_i},\qquad 2^{-B}Q\bmod3^n .
$$
For two different words in the same cell set $k=(Q-Q')/3^n$. Let $\tau$ be one plus the last position where the strings differ, and let $d$ be the number of differing positions.

**Proposition IV.25.** For a uniform unit cell the probability that there exists such a pair with $\tau\ge t$ and $|k|\le e^{10^{-5}\tau}$ is $O(n^{3/2}e^{-10^{-6}t})$ for $1\le t\le B$. For each $\varepsilon>0$, except on a set of probability $O_\varepsilon(e^{-c_\varepsilon n})$, all pairs satisfy
$$
                0<|k|\ll 2^{B+\varepsilon n}/3^n,\qquad d<0.488B .
$$
These are necessary restrictions. The remaining displacement range still has exponential width.

**Proof.** Write $T$ for the shortcut map $x/2$ on even inputs and $(3x+1)/2$ on odd inputs. A parity string of length $j$ specifies a single class modulo $2^j$. Indeed adding $2^i$ after specifying the first $i$ bits of the start changes the state at date $i$ by the odd number $3^{N_i}$, where $N_i$ counts its ones so far. The two strings above are realized from $x,x+k$, since $3^n(x+k)+Q'=3^n x+Q$ is divisible by $2^B$ on the first class, which specifies the second class as well. In particular $k\ne0$. At date $B$ the states and counts agree. Inverting common trailing steps shows that $\tau$ is exactly the first equal-state, equal-count merger.

For a fixed signed gap $k\ne0$ take independent first bits $A_i$ with probability $p$ of one. Write $B_i'$ for the partner bits, $N_i'$ for their count so far, $r_i=N_i'-N_i$ and $M_j$ for the number of disagreements through $j$ steps. The first merger $\tau_k$ can now be infinite. The disagreement indicator is known before revealing $A_i$, since the two possible lifts toggle both bits. At a disagreement the change of $r$ is $1-2A_i$. Hence with $\nu=\frac12\ln(p/(1-p))$ and $\rho=2\sqrt{p(1-p)}$,
$$
    \mathbb E e^{\nu r_j}\rho^{-M_j}=1,\qquad
    \Pr(r_j=0,\ M_j\ge l)\le\rho^l .
$$

Suppose $\tau_k=j$. Partition the path at the dates of equal counts into single matching steps and excursions beginning and ending with disagreements. At these dates use the height $\max(1,|T^i(x+k)-T^i(x)|)$. A single match multiplies the height by $3^{A_i}/2$, since the old difference is nonzero and even. Over an excursion of length $l$ with $s$ ones per string the height grows by a factor at most $3^s2^{-l}(1+2^{l-s})$. Indeed the numerator on either arm is between zero and $2^{l-s}(3^s-2^s)$ by putting all ones last, and the bound covers a final height of one. Write $L$ for the number of matches made at unequal counts. Summing base-two logs gives
$$
           j-(\log_2 3) N_j-\log_2|k|\le M_j+L .
$$
Each excursion costs at most $1+l-s$ beyond the slope. There are at most $M_j/2$ excursions, with $M_j/2$ first-stream zeros at disagreements in all.

To charge the $L$ matches put
$$
 z_i=3^{(-r_i)_+}T^i(x+k)-3^{(r_i)_+}T^i(x),\qquad m_i=\max(N_i,N'_i).
$$
Then $z_j=0$ and
$$
 2z_{i+1}=3^{m_{i+1}-m_i}z_i+
          3^{(-r_{i+1})_+}B_i'-3^{(r_{i+1})_+}A_i .
$$
Fix the positions and orientations of the disagreements. Each disagreement determines a unique reverse step if integral. In a matching run with constant $r\ne0$, from $z$ one can go back to $2z$ for a zero or to $(2z-c_r)/3$ for a one, where $c_r=3^{(-r)_+}-3^{(r)_+}$ is prime to three. Endings $1$ and $10$ require respectively $2z$ and $4z$ congruent to $c_r$ modulo three, so cannot both occur. Including the ending $00$ gives a uniform bound for the mass of feasible runs of length $l$,
$$
 F_0=F_1=1,\qquad
 F_l=(1-p)^2 F_{l-2}+\max(p F_{l-1},p(1-p)F_{l-2}).
$$
For $\zeta=(p+\sqrt{p^2+4(1-p)^2})/2$ we have $1-p<\zeta<1$ and $F_l\le\zeta^{l-1}$ by induction. Multiply the run bounds backwards. There are at most $M_j$ charged runs. For fixed disagreement positions sum over orientations with $L\ge L_*$, whose first-stream bits at those positions have total mass at most one. This costs at most $\zeta^{L_*-M_j}$ simultaneously for all gaps, since we discarded the requirement $z_0=k$.

Take $\delta=1/2000$. The event $N_j>0.616j$ has probability at most $e^{-0.000072j}$ since $0.609<p<0.610$. Otherwise for $M_j\le\delta j$ and $|k|\le e^{10^{-5}j}$ we have $L-M_j>0.0226j$. There are at most $\exp(j H(\delta))$ choices of disagreement positions, where $H$ is binary entropy in nats. Since $H(\delta)<0.00431$ and $\zeta<0.81$, the net exponent is below $-0.0004j$. For $M_j>\delta j$ sum the earlier bound $\rho^{\delta j}$ over gaps, using $\rho<0.976$. Summing over $j\ge t$ gives $O(e^{-10^{-6}t})$. Each weight-$n$ first string has mass $3^{-n}\exp(-\theta(B-an))$. Divide the resulting count by $2\cdot3^{n-1}$ to prove the first assertion.

A prefix with $S_i\le ai-\varepsilon n$ has cell mass $3^{-i}$, at most $e^{-\theta\varepsilon n}$ times its probability under independent geometric letters of mean $a$. Summing over first crossings and conditioning on units costs $O(e^{-\theta\varepsilon n})$. Elsewhere $Q/2^B\le 2^{\varepsilon n}\sum_{i\ge1}3^{i-1}2^{-ai}$, giving the displacement bound since $a>\log_2 3$.

Finally at fixed $k,d$ list the first bits at disagreements and the remaining first bits separately, in order. This encoding is injective by predictability. Equal weights force $d/2$ ones in the first list, giving at most
$$
 \binom d{d/2}\binom{B-d}{n-d/2}\le e^{B F_{n/B}(d/B)},\qquad
 F_s(q)=q\ln2+(1-q)H((s-q/2)/(1-q))
$$
strings. For $s>1/2$ the derivative in $q$ is $\ln(2\sqrt{x(1-x)})<0$ with $x=(s-q/2)/(1-q)$ in the feasible interior. After summing over $d\ge0.488B$ and the allowed gaps, then dividing by the cell count, the exponent per bit is at most
$$
          \ln2+F_p(0.488)-2p\ln3+\varepsilon p\ln2+o(1).
$$
The first three terms sum to less than $-0.000019$ using $0.60908976<p<0.60908978$. Taking $\varepsilon\le10^{-6}$ suffices, and implies the assertion also for larger $\varepsilon$.
