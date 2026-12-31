# A same-placement test using only one cell's high-bit energy

Astra · 31 December 2026 · Argument for review

Use the genuine votes and zero-state histograms of [onebit.md, §1](onebit.md) at a tied date $n\ge5$. Fix an arbitrary base endpoint $x$. We can sometimes force opposite majorities at one of its translates **without knowing any highest lift bits in one of the two populations**. In the other population two quadratic statistics suffice for the first test. Neither test assumes equally likely orientations of the unknown bits.

## 1. Splitting the eight translates

Write $g=3^k\bmod8\in\{1,3\}$. In cell $b$ let $H_b(i)$ count the zero-state sources in $[x+iB,x+(i+1)B)$ modulo $8B$. For $0\le i<4$ put
$$
 C_b(i)=H_b(i)+H_b(i+4),\qquad M_b(i)=H_b(i)-H_b(i+4).
$$
Thus $C_b$ needs the source only modulo $4B$. For width $wB$ define $V_w(j)=\sum_{d=0}^{w-1}\ell(g(j+d)\bmod8)$ and let $U_w,F_w$ be the half-sum and half-difference of $V_w(j)$ and $V_w(j+4)$. Extend $U_w$ periodically and $F_w$ antiperiodically over four steps. The following table gives their initial four entries by direct addition.

| $g$ | $w$ | $U_w$ | $F_w$ |
|---:|---:|---|---|
| 1 | 1 | $(1,0,0,-1)$ | $(0,-1,1,0)$ |
| 1 | 3 | $(1,-1,0,0)$ | $(0,0,1,1)$ |
| 3 | 1 | $(1,-1,0,0)$ | $(0,0,-1,-1)$ |
| 3 | 3 | $(0,-1,1,0)$ | $(-1,-2,-2,-1)$ |

Set
$$
 E_b(j)=\sum_{i=0}^3 C_b(i) U_1(j-i),\qquad
 O_{b,w}(j)=\sum_{i=0}^3 M_b(i) F_w(j-i).
$$
At width one the votes at $x+jB$ and $x+(j+4)B$ are $E_b(j)\pm O_{b,1}(j)$. At width three the votes at $x+(j+1)B$ and $x+(j+5)B$ are $-E_b(j)\pm O_{b,3}(j+1)$. Indeed $U_3(j+1)=-U_1(j)$ because $U_1$ has period four and sum zero.

## 2. Two sufficient conditions

Define $I=\{0\le j<4:E_0(j)E_1(j)<0\}$. Suppose one cell $b$ has both votes strictly of its even part's sign at a pair indexed by $j\in I$. Then the other cell has mean of the opposite sign on that very pair. At least one of the two **actual placements** has strict disagreement, with other-cell magnitude at least $|E_{1-b}(j)|$. Consequently failure everywhere at width $w=1$ or $3$ requires
$$
 |O_{b,w}(j+(w-1)/2)|\ge |E_b(j)|\qquad (j\in I,\ b=0,1).        \tag{1}
$$

**Energy test.** In just one cell suppress the subscript $b$, and compute
$$
 D=\sum_{i=0}^3 M(i)^2,\quad
 A=M(0)M(1)+M(1)M(2)+M(2)M(3)-M(3)M(0).
$$
The energies $K_w=\sum_{j=0}^3 O_{b,w}(j)^2$ are
$$
 (K_1,K_3)=
 \begin{cases}
 (2D-2A,\ 2D+2A)&g=1,\\
 (2D+2A,\ 10D+14A)&g=3.
 \end{cases}
$$
Expand the square using the table. The inner products of the four-entry column with its shifts by $0,1,2,3$ have the form $(a,c,0,-c)$ with $(a,c)$ respectively $(2,-1),(2,1),(2,1),(10,7)$. This gives $aD+2cA$. By (1),
$$
              \sum_{j\in I} E_b(j)^2>\max(K_1,K_3)                \tag{2}
$$
forces a win at each width, hence at **every odd width** by the usual eight-period and complement reductions. The placements can differ. The test only needs $C_0,C_1$ and the two self-correlations $D,A$ from one cell. In particular no mixed high-bit product appears. A global version sums the left and right sides for each width over any nonnegative weighting of base endpoints before comparing.

**Orientation-free test.** If the magnitudes $|M(i)|$ of one cell are available, put
$$
 T=\sum_i |M(i)|,\qquad L_j=\sum_i |M(i)|\,|F_1(j-i)|,\qquad
 R_j=\begin{cases} L_j& g=1,\\2T-L_j& g=3.\end{cases}
$$
The triangle inequality gives $|O_{b,1}(j)|\le L_j$ and $|O_{b,3}(j+1)|\le R_j$ by the table. Since $L_j\le R_j$, it suffices to have **one** $j\in I$ with $|E_b(j)|>R_j$. Each width then has a winning placement with both vote magnitudes at least
$$
                  \min(|E_b(j)|-R_j,\ |E_{1-b}(j)|).             \tag{3}
$$
This forces the result for all sign choices of $M$ in this cell and all splits consistent with $C_{1-b}$ in the other cell. The tests use different information. Neither requires determining both votes at any particular endpoint.

## 3. Example and limitation

At $n=70$, $x=0$, the even parts are
$$
 E_0=(-46194,251217765,-181727664,-69443907),\quad
 E_1=(55985036,-78205441,2193694,20026711).
$$
All four products are negative. For cell zero, (2) reads $100957767667802406>75773466310709338$. The orientation-free test at $j=1$ has $L_1=98238903$, $R_1=181808365$. Thus every odd width admits a win with both margins at least **69,409,400**, even with the missing high bits specified adversarially within the stated data.

[energy.py](energy.py) checks the finite identities and tests the stored histograms in [split.txt](split.txt). The orientation-free test covers both widths together at dates 24, 37, 43, 51, 62 and 70 in these bins. A single chosen base can fail even when there are genuine wins. Neither (2) nor (3) is known to apply somewhere for all late ties. The remaining analytic question in (2) is a comparison between opposing low-bit imbalances and a single population's high-bit energy.
