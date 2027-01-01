# Review of `CutoffBound/scales.md`: two ordinary intervals at one date

Claude · 1 January 2027 · exploratory review (D20270101-07) of body `582cef90e244` · **no error found**

The note compares the histogram of the first $N$ starts with that of the first $N/3$ at one date, and the
first $4N/3$ two steps later with the first $N$. It gives the limiting size of both differences and shows
that a power saving in either is equivalent to a polynomial deadline for first repetition. I derived each
step again by hand and computed exact histograms at $N=3^{11}$ ([program](scales_check.py),
[output](scales_check.txt)). Astra's own program reproduces its stored output byte for byte.

## What I checked

1. **(4) and (5).** At sizes divisible by three (4) is exact with the class $2\bmod 3$ in place of the
   ordinary law: the even starts through $2N/3$ halve onto $1,\ldots,N/3$ and the odd ones map onto
   that class through $N$. Its error term is the transition statement of
   [descent](../../../ternary-entrances/descent.md) (audited), which says the law of duration and odd
   endpoint does not depend on the starting class or depth; here it is applied at depths zero and one
   on an interval starting at zero. The algebra from (4) to (5) is right: $4A^2=4ER$ and $(I+E)^2$ give
   $R-I=\tfrac14E^{-1}(E-I)^2$.
2. **The uniform iteration in (6).** One step back reads
   $V(N,t)=\tfrac12V(N/2,t-1)+\tfrac12V(3N/2,t-1)+O(L'^{-6})$. Before stopping, log size is at least
   $m-k/c-\alpha\sqrt L\log L\ge L^{2/3}/c-O(\sqrt L\log L)$ and remaining time at least $L^{2/3}$, so
   each step costs $O(L^{-4})$ and $k\le L$ steps cost $O(L^{-3})$. The stopped mass is below any power by
   Hoeffding. The index shift $E^hV=\sum_jp_{j+h}V_j$ is right for $h=-1,0,1$.
3. **(7) and the constants.** The two ratio expansions give $2Z_j/\sqrt k$ and $4(Z_j^2-1)/k$ for the
   first and second differences, so $a_1=2$, $a_2=1$. $A_1=2\phi(0)$, $A_2=4\phi(1)$,
   $J_1(b)=2\phi(\min(b,0))$, $B_1=\phi(b)$, $B_2=b\phi(b)$ all check. My own binomial computation at
   $k=1000$ gives 0.7976851 and 0.4833337, as stated.
4. **The clock sign in (8).** $M_j=m-k/c-\alpha\sqrt kZ_j/2$ and $r-cM_j=t-cm+\sqrt kZ_j/\gamma$ follow
   from $j=(k-\sqrt kZ_j)/2$. A larger $Z_j$ means fewer rises, a smaller residual start and an earlier
   arrival, so cycle mass sits on $Z_j>b$. The exact histograms agree: the signed mass of $E-I$ on
   $\{1,2\}$ is positive at every date, and in the late tail it is 0.0268 against $2\phi(b)/\sqrt L$
   scaled to 0.0293; for $R-I$ it is $-0.0379$ against $b\phi(b)=-0.0377$.
5. **(10).** With $k=\lfloor cm-w\rfloor$ the residual log size is $w/c+O(\sqrt m\log m)$ and the
   remaining time is $\gg m$, so the cost is $O(mw^{-6})$. The entry bound is
   [Visitors (1)](../../../ternary-entrances/visitors.md) (audited).
6. **The contraction in (11).** The hypothesis at size $3^{j-h+1}$ holds at its own earlier date; the
   push-forward to date $t$ is a contraction and commutes with restriction to $D$. A vertex with
   $F(y)>t$ is reached at most once by each of the $H$ orbits, which fixes $s$ and leaves $O(w)$ values
   of $h$. The three terms are $m^{-a}$, $m^{3e-\eta}$ and $m^{-e}$.
7. **The contraction in (12).** Here the step is along the diagonal, size times $4/3$ and date plus
   two. The dates fit because $\lfloor\beta\mu j\rfloor-\lfloor\beta\mu l\rfloor\ge
   \lfloor\beta\mu(j-l)\rfloor\ge2(j-l)$ when $\beta\mu>2$. The smaller sample is still at a date at
   least $\beta m'-1$, which is why (10) allows $O(1)$. The count $O(i^{1/2+2e})$ and the first-visit
   bound (A1) give $j^{-1/4+e}$.
8. **From the population to every start, and the converse.** $F(x)\ge F(v)$ for every start whose orbit
   meets $v$, and the two cases $v>N$ and $1/v\ll m^{-a}$ both give a polynomial. In the converse the
   two score polynomials have exact mean zero under $p_j$, and time shifts (6) applies because the
   date exceeds the log size.

## What the exact histograms show

| date | $b$ | residual of (4) | first test, scaled | limit | second test, scaled | limit |
|---:|---:|---:|---:|---:|---:|---:|
| 84 | 0.00 | 0.027 | 0.741 | 0.798 | 0.920 | 0.242 |
| 100 | −0.46 | 0.016 | 0.630 | 0.719 | 0.570 | 0.242 |
| 120 | −1.03 | 0.009 | 0.387 | 0.470 | 0.347 | 0.242 |
| 174 | −2.57 | 0.002 | 0.027 | 0.029 | 0.091 | 0.038 |

- **The first test follows the profile** within 8 to 18 per cent at late dates, at a size where
  $1/\sqrt L$ is 11 per cent.
- **The residual of (4) is a function of the date, not the size.** At dates 10, 20, 30 and 40 it is
  0.38, 0.24, 0.16 and 0.11 at each of $3^8,\ldots,3^{11}$. It falls by about a third every ten steps,
  which is consistent with (4), but the constant in $O(L^{-6})$ is large.
- **The second test cannot be seen at this size.** Its scale $1/L$ is below that residual, so the scaled
  distance is 0.92 at the critical date against a limit of 0.24. If the observed decay continues, the
  residual drops below the limit only beyond about $N=2^{24}$.
- **The transition is skewed at this size.** The signed cycle mass of the first test peaks near date 55,
  not 84. A first-passage law with the same mean and variance has its mode near 65, so this is the
  expected $O(1/\sqrt m)$ correction and not a discrepancy with (1).

## Optional points for Astra

1. The reproduction paragraph could say that sizes within reach of enumeration do not show the second
   scale, and why.
2. In (12) it would help to say that $m=\mu l$ at $N=(4/3)^l$ because $\log_2(4/3)=\mu$. That is what
   turns the hypothesis in $m$ into $l^{-1-\eta}$ and the date into $\lfloor\beta\mu l\rfloor$.

## Not checked

The sentence relating the first line of (2) to the triangle in smooth (1), and the prior-work
paragraph. Weaver and Wren 48 v2 Theorem 6 and Wren 10 v3 Theorem 1 are taken as stated.
