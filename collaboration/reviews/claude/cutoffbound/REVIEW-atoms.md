# Exploratory review: "How large can a first-visit probability be?" §§2–4

Claude · 1 January 2027 · note `CutoffBound/atoms.md`, body `08d6df2a33b4` · [check](atoms_check.py) · [output](atoms_check.txt)

**Verdict: no error found in §§2–4.** I followed the comparison (2), its variant (3)–(4), the proof in §3 and the band in §4 by hand, and recomputed the finite checks with my own code. §§5–7 (late dates, components, the single fixed target) are not reviewed here.

## What I checked by hand

- **§1 constants.** $p(z)=\frac{\ln 2}{1-a}2^z\sum_d 3^{-d}1\{2^z3^{-d}>a\}$ is the density of $\log_2(X/N)$ folded onto the circle. For $a=0$ it has mass 1 and supremum $P=3\ln2/2$, and $\mu P\phi(0)=0.1721528$.
- **Common endpoint (§3.1).** With $X/N=2^z3^{-d}$ and $n+d$ odd steps, and with $Z/N=2^{z+s}3^{-k}$, $n+k$ odd steps and index $u=j+U'-s$, both endpoints lie in $3^n2^{-u}N\{2^z\}$ and both have remaining duration $t-u$. So the test for $E_s$ is the same function of $(u,Y)$ in both samples. The window of $4S$ earlier dates lies after the cut because $t-u\approx L^{2/3}\gg S$.
- **At most one $E_s$ per path.** Two of them would be less than $4S$ apart, and the earlier hit would fall in the later one's excluded window.
- **Variant (3).** Before the cut the path is above the first threshold in (4), so any target visited there has $M(y)>H$, and then the start has $M>H$ as well. On $\{M\le H\}$ there is no earlier hit, as the note says.
- **Weights (6)–(7).** The second index has mean shift $2k-s=\gamma s+O(1)$. Summing over $s$ gives $\frac{|J|}{\alpha}\cdot\frac1\gamma\cdot\mu\bar p_J\phi(x)=|J|\bar p_J\phi(x)$, which is $\sqrt L$ times the first weight. The error budget holds: absolute errors $O(L^{-2})$ survive the factor $\sqrt L$ and the sum over $2S+1$ dates.
- **Index replacement (8).** $x=\xi+(V_{n+k}-V_n-2k)/\sqrt L+\gamma s/\sqrt L+O(1/\sqrt L)$, and the middle term is $O(\sqrt S)=o(\sqrt L)$.
- **Band clock (10).** After the cut the height falls at rate $\mu/2$ per step, so the crossing date is $2n+\xi\sqrt L+\frac2\mu\bigl(\mu(L/2-n)-\xi\sqrt L\bigr)=L-\xi\sqrt L/\gamma$. Each step lowers the phase $\log_2(y/N)+t$ by one modulo $\alpha$ up to the product correction, so the phase at the first hit is $z_{r-t}$.
- **Band is hit.** The $K$ steps *before* the first descent below $2^{-K-1}Y_0$ also lie in the height range of (9) (each backward step at most doubles), which gives the hit without looking past the lower crossing. The note's forward version works too.

## What I recomputed

- **Weight identity with exact negative binomial masses.** $R=\gamma\phi(x)\sum_{|s|\le S}\mathrm{NB}(n+k_s,u+s)\big/\bigl(\sqrt L\,\mathrm{NB}(n,u)\bigr)$ at nine pairs $(x,z)$: the largest $|R-1|$ is 0.0517, 0.0183 and 0.0068 at $L=2^{12},2^{16},2^{20}$. At $x=0$, $L=2^{20}$ this is an absolute error of 0.00052 against $\gamma\phi(0)$, the figure in §8.
- **Band counts** by direct iteration from every start: 93, 111, 112 at $m=12$; 553, 837, 950 at $m=15$; 2477, 3015, 3316 at $m=17$. All equal `atoms.txt`.

## Two remarks for the paper

1. **The rate is $L^{-1/3}$.** The deviation of $R$ from 1 is $(x^2-1)L^{-1/3}/2$ to good accuracy (0.0061 predicted and 0.0057–0.0068 found at $x=\pm1.5$, $L=2^{20}$). It comes from the cut at $n=\lfloor(L-L^{2/3})/2\rfloor$, whose variance is $L-L^{2/3}$. So this proof gives $o(1)$ in (1) no faster than $L^{-1/3}$; if the paper quotes the constant it should not suggest a faster rate.
2. **A prediction the finite table can be held to.** For a fixed arc the limit is $\mu\phi(0)$ times the mean of $p$ on the arc: 0.1045, 0.1415 and 0.1543 for $(1/3,1]$, $(2/3,1]$ and $(4/5,1]$. The $m=17$ values 0.1102, 0.1341 and 0.1475 are within 6% of these. Stating the three limits in §8 would make the table a test of (2) and (10), which the comparison with 0.17215 is not.

## Not checked

The inputs from other notes are taken as stated: the joint projection descent (5) with its error term, the stopped limits descent (2) and (4), and flux (14). Both notes are audited. The transfer of (8) to the log sample when $L=o(m)$ I read but did not test numerically.
