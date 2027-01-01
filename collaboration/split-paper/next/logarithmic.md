### 12. A logarithmic window on one row

Proposition IV.6 reduces the problem to one row. Even on that row we need only a logarithmic range of excesses. The point is to restart at the first costly prefix. The overshoot there is bounded, and the remaining trits are still uniform.

**Proposition IV.7.** Write $\ln$ for the natural logarithm. Suppose that for some $c,A>0$ with $cA>1$, on the row with $i=r=0$ we have
$$
 Q_0\{R_{0,l}>B_l+z\}\ll e^{-cz}
       \qquad(0\le z\le A\ln(l+1),\ l\ge1).
$$
Then the exponential upper bound holds at all $z\ge0$ on every row of (IV.24), uniformly in the parameters, with a possibly smaller positive rate. In particular any fixed positive rate suffices on a window whose width divided by $\ln(l+1)$ tends to infinity.

**Proof.** Fix $q<v<2$. The comparison in §11 gives
$$
 R_{0,l}-B_l\ge (2-v)X_l-\log_2 U_l(v)-D
$$
on the units, for a constant $D$, since the density $Q_0$ is bounded below there. By (IV.27), $U\{\log_2 U_l(v)>t\}\ll e^{-b t}$ for some $b>0$ and all $t\ge0$. Choose $H$ large and set $\rho=A/H$ so that $\rho<2-v$ and $b(2-v-\rho)\ge c\rho$. To test $X_l>x$, use the hypothesis at $\rho x-D$ and the last bound at $(2-v-\rho)x$. Since $U$ is dominated by a constant times the row law, after increasing the constant for bounded $x$ we have
$$
 U(X_l>x)\le K e^{-w x}
       \qquad(0\le x\le H\ln(l+1)),\qquad w=c\rho,\qquad wH=cA>1 .
$$

Use successive trits of one Haar unit. Fix $N$ so large that $K\sum_{j\ge N}(j+1)^{-wH}<1/2$. Let $\tau$ be the first $j\ge N$ at which $X_j>H\ln(j+1)$. Then $U(\tau=j)\le K(j+1)^{-wH}$. On this event $X_j\le H\ln(j+1)+4N$, by the bounded increments in §11 for $j>N$ and by $C_N\le4N$ at the first monitored date.

The event $\{\tau=j\}$ depends only on the first $j$ trits. On each such cylinder choose a cheapest prefix from those trits alone. Its residual $y$ is Haar on the whole ring. Among $y,4y+1,16y+5$ exactly two are units. Pick one of those two uniformly. Its conditional law is $U$, since each map preserves Haar measure and a set of units of Haar measure $m$ receives probability $3m/2$. Increasing the last prefix letter by at most four realizes this choice.

Put $\beta=3/(2q\ln 2)$ and $X_0=0$. Since $s_j^*+s_{l-j}^*-s_l^*\le\beta\ln(j+1)$, completing from the chosen unit gives, on $\{\tau=j\}$ with $j\le l$,
$$
 X_l\le 4N+4+(H+\beta)\ln(j+1)+X'_{l-j},
$$
where $X'_{l-j}$ has its ordinary law conditionally on the stopped cylinder. For $j=l$ no completion is needed.

For $0<u<w$ put $M_l=\mathbb E_U e^{u X_l}$. On $\tau>l\ge N$ integrate the cost estimate only up to $H\ln(l+1)$. Adding the contributions from the stopped cylinders gives
$$
 M_l\le 1+\frac{Ku}{w-u}
    +K e^{u(4N+4)}\sum_{j=N}^l(j+1)^{-wH+u(H+\beta)}M_{l-j}.
$$
At $u=0$ the sum of the coefficients, extended to infinity, is less than $1/2$. It stays below one for sufficiently small positive $u$ by convergence of the series in a neighbourhood of zero. Induction from the finitely many $l<N$ now bounds all the moments uniformly. Markov's inequality and Proposition IV.6 finish the proof.

The estimate inside the window remains open.
