### 12. How far an upper estimate would have to reach

Proposition IV.6 reduces the problem to one row. We can also restrict the excess over the proposed logarithmic correction. Write $\ln$ for the natural logarithm.

**Proposition IV.7.** Fix $\epsilon>0$. Suppose that on the row with $i=r=0$ there is $c>0$ such that
$$
 Q_0\{R_{0,l}>B_l+z\}\ll e^{-cz}
 \quad\text{for}\quad 0\le z\le g(l)=(1+\ln l)^{2+\epsilon},\quad l\ge1 .
$$
Then the same conclusion, with possibly smaller positive rate, holds for all $z\ge0$ on every row of (IV.24), uniformly in the parameters.

**Proof.** First $U(X_l>z)\le K e^{-u z}$ on the indicated range, for some $K\ge1$ and $0<u\le1$. Indeed the comparison with $U_l(v)$ in §11, with $q<v<2$, needs the row bound only at excess $(2-v)z/2-O(1)$ and the unconditional estimate (IV.27) at $(2-v)z/2$. Enlarge $K$ for bounded $z$.

For $l\ge2$ put $k=\lfloor l/2\rfloor$. Choose a cheapest prefix from the first $k$ trits alone. Given these trits the remaining input $y$ is Haar on the whole ring. Among $y,4y+1,16y+5$ exactly two are units. Pick one of those two uniformly. Its law is $U$ independently of the prefix, since all three maps preserve Haar probability. Increasing the last prefix letter by at most four realizes this choice. Thus we can couple
$$
 X_l\le X_k+X'_{l-k}+4+s_k^*+s_{l-k}^*-s_l^*
$$
with independent costs on the right. The deterministic allowance is $O(1+\ln l)$.

If both shorter costs have tails bounded by $K e^{-w z}$ for all $z\ge0$, with $0<w\le1$, then
$$
 U(X_l>z)\le K\exp\{-wz+D(1+\ln l)\}
$$
for a constant $D$ independent of $w,l$. Condition on the first cost and apply the second bound even at negative thresholds. Since $X_k\le4k$, integration gives $\mathbb E_U e^{wX_k}\le1+4kwK$.

Choose a large integer $J$ and put $A=4\cdot2^J$. Monotonicity gives the initial bound with rate $u/A$ through $Ag(l)$ for every $l$, covering the entire support for $l\le2^J$. At each stage $2^j<l\le2^{j+1}$, $j\ge J$, reduce the common rate by
$$
                 \frac{D(1+(j+1)\ln2)}{A g(2^j)} .
$$
For $z>Ag(l)$ the reduction pays for the preceding error, since both shorter lengths are at most $2^j$. Below that threshold use the initial bound. The sum of the reductions is smaller than $u/(2A)$ for $J$ sufficiently large, by convergence of $\sum_{j\ge1}j^{-1-\epsilon}$. Induction gives a uniform exponential tail at all excesses. Proposition IV.6 completes the proof.

The estimate in the hypothesis remains open.
