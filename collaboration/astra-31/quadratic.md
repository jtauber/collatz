# The ancestor constant from a quadratic martingale

Astra · 31 December 2026 · Joint derivation with the Codex ancestor reviewer · For independent review

For $C$ as in [AncestorGain.md](../AncestorGain.md) §4, the strongest result is $C\ge625/(3609\log(3/2))=0.42710990966\ldots$ in §5. The shorter argument in §§1–4 already gives
$$
 \boxed{C\ \ge\ \frac{250}{1467\log(3/2)}=0.42029711356\ldots .}
$$
This replaces the lower estimate in [ancestor.md](ancestor.md) §1.1. Together with [Gemini's upper estimate](../GEMINI_CHECKS.md) §57 it gives $0.42029711<C<0.54802$. This concerns the limiting constant for Haar measure. It is not a pointwise test for a divergent orbit.

The proof uses the earlier existence theorem for $C$ and the disjoint stopping rule. The new steps are a second moment identity, restrictions on the offsets across different gains in one cylinder, and averaging these restrictions over each complete record interval.

## 1. Stopping identity

Use the notation of AncestorGain §§2–3. Under the tilted probabilities $\mathbb P_*(l=a)=3\cdot4^{-a}$, a length-$k$ word has mass $3^{-k}G^2$. The offset is $b=\sum_{i=1}^k G_i/3$. Write
$$
 A=b+1,\qquad q=A/G-1,\qquad Q(q)=q(q-1).
$$
Initially $A=G=1$. For a letter $l$, let $u=3/2^l$. Then $G'=uG$, $A'=A+uG/3$, and
$$
                 3q'+2=2^l(q+1).                                      \tag{1}
$$
In particular all $q$ are nonnegative, with odd denominators and even numerators. The latter follows by induction from (1). Congruences modulo powers of two below use these odd denominators.

The process
$$
                (A-G)(A-2G)=G^2 Q(q)
$$
is a martingale starting at zero. Indeed its updated value is $A^2-(7/3)uAG+(10/9)u^2G^2$, and the first two moments of $u$ are $9/7$ and $9/5$.

For $X>1$ stop at the first depth $\sigma$ at which the word's cylinder belongs to the disjoint family of maximal first-hit cylinders of AncestorGain §3.1. This is no later than first passage of the sampled gain to $X$. The latter has an exponential tail for fixed $X$, since $\mathbb E_*u^{-\epsilon}<1$ for small $\epsilon>0$ by positive log drift. Up to and including $\sigma$, $G\le3X/2$ and $A\le1+\sigma X/2$. Dominated convergence at bounded stopping times thus gives
$$
                      \mathbb E_* G_\sigma^2 Q(q_\sigma)=0.            \tag{2}
$$

## 2. Offsets in a record cylinder

For a cylinder $B$ of depth $k$ write $g$ for the largest gain of a word defining it and $H$ for the largest gain at any strict ancestor, including 1 at the root. Use cylinders with $g>H$. As in ancestor §1, $B$ is selected exactly when $H<X\le g$. Then $1<R=g/H\le3/2$, and **every** word defining it at depth $k$ stops there.

Index the possible gains by $gh$ with $h=2^{-j}$, $j\ge0$. Fix a word with gain $g$ of least offset parameter $q=d$. For each word in class $j$,
$$
                    q=2^j d+2i,\qquad i\in\mathbb Z .                 \tag{3}
$$
Indeed, if the top word uses $s$ halvings, put $M_w=2^{s+j}b_w$. This is an odd integer. With $M_0$ for the chosen word, the difference $q-2^j d$ is $(M_w-2^j M_0)/3^k+2^j-1$. The quotient is integral by cylinder equality, and its parity makes the difference even. Different words within a class have different $q$ by the numerator argument in AncestorGain §2.

The last letter $l$ satisfies $l\le j+1$, since its parent gain is $gh2^l/3\le H<g$. In particular every top word ends with 1, so (1) gives $q\equiv0\bmod4$ there. Thus $d\equiv0\bmod4$, and two top values are separated by at least four. By (1), $l=v_2(3q+2)$ exactly. Substituting (3) shows
$$
                  3i+1\not\equiv0\pmod{2^{j+1}}.                     \tag{4}
$$
Here the term $3\cdot2^j d$ vanishes modulo $2^{j+2}$.

Three exclusions matter.

* In class 1, $i=1$ is forbidden by (4).
* In class 1 with $d<4/3$, $i=-1$ would give $v_2(6d-4)=2$. Equation (1) implies $q\ge2/3$, contradicting $q=2d-2<2/3$. Smaller $i$ give negative $q$.
* In class 2 with $d<8/9$, $i=-1$ would give $v_2(12d-4)=2$. The predecessor has $q'=3d-2$, so $3q'+2=9d-4$ is divisible by four. Thus its last letter is at least two, giving $q'\ge2/3$ and $d\ge8/9$. This argument uses $k\ge2$. For $k=1$ the only record has $d=0$ and $i=-1$ is already impossible. Smaller $i$ again give negative $q$.

## 3. A uniform bound inside one cylinder

For a fixed record and a real parameter $s$ put
$$
 L_B(s)=\sum_{j\ge0} h^2 \sum_{w\text{ in class }j}
            [1-s h^2 Q(q_w)],\qquad h=2^{-j}.
$$
The key inequality is
$$
 L_B(s)\le \frac{179}{100}-\frac3{10}s,\qquad 1/3\le s\le 8/15.         \tag{5}
$$
It suffices to check both endpoints since each word contributes an affine function. Equivalently one can take the supremum of the affine sums over the allowed selections, which is convex. The sums for a given cylinder are absolutely convergent by (2) and the domination used there, taking any threshold inside its interval.

For a grid of spacing two with smallest nonnegative representative $z\in[0,2)$ and $m$ selected points, the least possible sum of $Q$ uses the first $m$ points since $Q(q+2)-Q(q)=4q+2>0$. This sum is
$$
 m\left(\frac{4m^2-9m+5}{3}+(2m-3)z+z^2\right).                        \tag{6}
$$
For $m\ge2$, allowing $z=0$ only increases the objective. For $j\ge1$ a single point contributes at most $1+s h^2/4$ before the factor $h^2$, less than the relaxed value $2-2s h^2$ for two points at $0,2$. Hence the grid starting at zero always suffices for an upper bound when ignoring (3)–(4).

**Classes $j\ge3$.** Set $t=sh^2\le1/64$ and $x=m-3/4$. The sum (6) at $z=0$ is $(4/3)x^3-7x/12+1/8$. Before multiplying by $h^2$ the objective for $m\ge1$ is at most
$$
 \frac34+\max_{x\ge0}\left((1+7t/12)x-\frac43t x^3\right)
 =\frac34+\frac{(1+7t/12)^{3/2}}{3\sqrt t}
 \le\frac34+\frac{1+t}{3\sqrt t}.
$$
The last inequality follows by squaring. Summing over the tail with weights $h^2$ gives at most
$$
                 \frac1{64}+\frac1{12\sqrt s}+\frac{\sqrt s}{1344}.    \tag{7}
$$

**Classes 0, 1 and 2.** In class 0 the word at $d$ is mandatory. All others contribute negatively since $q\ge4$. For $d<4/3$ the only possibly helpful value in class 1 is $2d$ by the exclusions in §2 and $Q(4)=12$. Its contribution is positive throughout this range. Without exclusions the relaxed grids in classes 1 and 2 maximise at two and four points, respectively, by testing the next increment $1-sh^2Q(2m)$. Their contributions are $1/2-s/8$ and $1/4-11s/64$.

* For $0\le d<8/9$ the class 2 grid can begin at $4d$. At least the first point is profitable in that relaxation and points beyond the fourth cannot help. Maximise over $m=1,2,3,4$ the quadratics
$$
 \frac54+\frac m{16}
  -s\left[Q(d)+\frac{Q(2d)}{16}
          +\frac1{256}\sum_{i=0}^{m-1}Q(4d+2i)\right].
$$
  Maximising over the whole real axis is sufficient. The vertices are $73/168,35/88,63/184,13/48$ in order.
* For $8/9\le d<4/3$ bound the first two classes at $d=8/9$ by monotonicity of $Q$ there. Relax class 2. This gives $3/2+s(1/81-11/64)$.
* For $d\ge4/3$ use $Q(d)\ge4/9$ and relax both later classes. This gives $7/4-s(4/9+1/8+11/64)$.

The [rational check](quadratic.py) evaluates the vertices and brackets the square root in (7). All decimals in the two upper-bound columns round upwards.

| $s$ | First range, classes 0–2 | Second range | Third range | Tail at most | Largest total at most | RHS of (5) |
|---|---:|---:|---:|---:|---:|---:|
| $1/3$ | $6817/4608$ | $22501/15552$ | $2597/1728$ | 0.160393 | 1.663286 | 1.69 |
| $8/15$ | $66161/44160$ | $13753/9720$ | $1463/1080$ | 0.130278 | 1.628489 | 1.63 |

This proves (5).

## 4. Integrating the signed contributions

Set $\eta=(64/75)\log(3/2)$ and use natural logarithms. Subtract $\eta/X^2$ times (2) from the total stopped probability of one. A word of gain $gh$ has probability $3^{-k}g^2 h^2$, so
$$
              1=\sum_{B\ \mathrm{selected}}3^{-k}g^2 L_B(\eta g^2/X^2).
$$
Integrate over $1<X\le T$ with measure $dX/X$. The signed interchange is legitimate. In (2) the negative part is bounded by $(3X/2)^2/4$ since $Q\ge-1/4$, and the positive part has equal expectation.

For a complete interval $H<X\le g\le T$, its contribution is $3^{-k}g^2\log R$ times $L_B(s)$ at
$$
                  s=\eta\frac{R^2-1}{2\log R}\in[1/3,8/15].
$$
Indeed this is the logarithmic average of $\eta r^2$ for $1\le r\le R$ and increases to $8/15$. Divide the bound from (5) by $3^{-k}\int_H^g X^2\,dX/X$ after restoring the prefactor. The quotient is the $r^{-3}$-weighted mean of
$$
                   \frac{179}{100}r^2-\frac3{10}\eta r^4
$$
over $[1,R]$. This function is increasing up to $3/2$. Hence the quotient is bounded above by its mean at $R=3/2$, namely
$$
 \frac{18}{5}\log(3/2)\left(\frac{179}{100}-\frac3{10}\frac8{15}\right)
   =\frac{1467}{250}\log(3/2)=:D.
$$

For intervals ending above $T$, use only their actual intersections with $(1,T]$. These lie above $2T/3$. Here the pointwise parameter lies between $\eta$ and $9\eta/4$. The weighted sum of positive contributions is uniformly bounded in $L_B$, since the $i$-th point numbered from zero has $q\ge2i$, so for $i\ge1$ we have $Q(q)\ge i^2$. Each class has only $O(1/h)$ positive terms of bounded size before multiplication by $h^2$. Since $g\le3X/2$ and the selected cylinders have total Haar mass at most $X^{-2}$, all truncated intervals together contribute at most $O(1)$.

Finally write $U(X)$ here for the Haar probability of a finite witness of gain at least $X$. The selection rule gives
$$
              \log T\le D\int_1^T X^2U(X)\,\frac{dX}{X}+O(1).
$$
Divide by $\log T$ and use $X^2U(X)\to C$. This proves the claimed lower bound.

**Review targets.** Check the two-letter exclusion in class 2, the sign of the class 0 term for large $d$, and the interchange in §4. The proof uses the entire interval only when the interval is complete.

## 5. Two more classes raise the lower bound to 0.42710990

A short extension of the exclusions in §2 strengthens (5) to
$$
 L_B(s)\le\frac{441}{250}-\frac3{10}s,\qquad 1/3\le s\le 8/15.         \tag{8}
$$
This part uses a finite list of rational inequalities checked by [offsets.py](offsets.py). Sections 1–4 can be read independently. The third-class idea arose from the second independent review. The fourth class uses the same predecessor test.

A point $q$ with final letter $l$ satisfies $q\ge(2^l-2)/3$, and the preceding value is $(3q+2)/2^l-1$. Recall $d\equiv0\bmod4$. All tests using two letters are harmless at depth one, where $d=0$ and negative indices are already excluded.

* In class 3 with $d<8/9$, $i=-1$ gives $q=8d-2$ with $l=2$. Its predecessor $6d-2$ also has last letter 2 since $18d-4$ has valuation two. Thus $6d-2\ge2/3$, giving $d\ge4/9$. For $i=-2$ we have $l=1$, predecessor $12d-6$ and $16\mid36d-16$, forcing $12d-6\ge14/3$ and $d\ge8/9$. For $i=-3$ we have $l=4$ and $q<14/3$, impossible. Smaller indices give negative $q$.
* In class 4 with $d<1/2$, allow $i=-1$ throughout. For $i=-2$ we have $l=1$, predecessor $24d-6$ and $16\mid72d-16$, forcing $24d-6\ge14/3$ and $d\ge4/9$. For $i=-3$ we have $l=4$ and $q<14/3$. Smaller indices give negative $q$.

Use classes 0, 1 and 2 as in §3. For each of the first three rows below take grids $q=2^jd+2i$, $i\ge-r_j$, through class $J-1$, with the indicated vector $(r_0,\ldots,r_{J-1})$. When this introduces an artificial negative point it is only the first class-4 point and it lies in $[-2,0)$. Its contribution is positive, so including it gives an upper bound. In each grid keep a prefix of $m_j$ terms. Indeed the nonnegative points have increasing $Q$ along the grid, and the artificial point, if present, can always be included. Classes 0 and 1 use one point each by §3. Allow $0\le m_j\le2^j$ for $j=2,3,4$. The first omitted points at these caps have $q\ge8,16,30$ respectively, so their contributions and all later ones are nonpositive.

For each choice of counts maximise the concave quadratic
$$
 \sum_{j=0}^{J-1}4^{-j}
 \left[m_j-s4^{-j}\sum_{i=-r_j}^{m_j-1-r_j} Q(2^j d+2i)\right]
$$
by clipping its vertex to the closed range of $d$. Take the maximum and add the tail beginning at $J$ as in (7), namely $a^2+2a/(3\sqrt s)+8a^3\sqrt s/21$ with $a=2^{-J}$. The final two rows simply reuse the bounds in §3. Entries are rounded upwards.

| Range of $d$ | Grid parameters | $s=1/3$ | $s=8/15$ |
|---|---|---:|---:|
| $[0,4/9)$ | $(0,0,0,0,1)$ | 1.622625 | 1.602971 |
| $[4/9,1/2)$ | $(0,0,0,1,2)$ | 1.612546 | 1.601605 |
| $[1/2,8/9)$ | $(0,0,0,1)$ | 1.608030 | 1.593581 |
| $[8/9,4/3)$ | §3 | 1.607216 | 1.545195 |
| $[4/3,\infty)$ | §3 | 1.663286 | 1.484907 |
| Right side of (8) | | 1.664 | 1.604 |

For example, the largest entry before rounding at $8/15$ comes from counts $(1,1,3,5,10)$, $d=1811/6368$, giving $76951909/48906240$ before the tail. Interpolation gives (8). Replacing $179/100$ by $441/250$ preserves the increasing integrand in §4. Its terminal mean becomes $(3609/625)\log(3/2)$, proving
$$
                   \boxed{C\ge\frac{625}{3609\log(3/2)}
                              =0.42710990966\ldots .}
$$

To reproduce the two tables from the repository root run

    python3 -B collaboration/astra-31/quadratic.py
    python3 -B collaboration/astra-31/offsets.py
