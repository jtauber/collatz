# Three recent parities suffice infinitely often

30 December 2026 · Supplement to §4 of the revised [Paper 4 draft](paper4.md) · Astra, directed by James Tauber

## 1. Statement

Use the definitions of Paper 4. In particular $\alpha=\log_3 2$, $c_m=\lceil m\alpha\rceil$, $k=c_n$, and the question is whether a surviving trajectory first drops by $n+3$. The interval of possible starts is public, of width $W$ an odd multiple of $2^n$. For actual first drops the left endpoint exceeds $\max(1,H_{n+3})$. To compare horizons two through five on the same intervals one can take the cutoff through $n+5$.

**Theorem.** At infinitely many dates $n$, knowing the last **three** parities as well as the count strictly improves optimal accuracy over knowing the count alone on at least $1/16$ of the left endpoints in every complete period of length $2^{n+3}$. The same dates work for every allowed width. With **four** parities, such a date exists in $[c_{X-3},X]$ for every integer $X\ge10$.

All dates supplied here have

$$
 \{n\alpha\}\in (2-3\alpha,1-\alpha).
$$

Thus they have precisely the two-, three-, four- and five-step barrier pattern of §4.3 in the draft. The three-bit result applies to the four-step question as well. If the asymptotic argument of Paper 4 holds, the two- and five-step thresholds remain asymptotic to $(1-\alpha)n$ along our three-bit sequence, as do the three-step thresholds at the neighbouring dates.

The proof below of the short-suffix results is independent of that asymptotic argument. Section 5 gives an explicit, weaker recurrence guarantee for three bits. We do not infer three bits throughout the shorter intervals guaranteed for four bits. We do not claim that three is minimal.

## 2. A more selective choice of odd row

A positive word has at least $c_r$ ones in every prefix of length $r$. Write $P_{m,b}$ for the number of positive words of length $m$ with $b$ ones. Let

$$
 \gamma=\log_2 3=1/\alpha,\quad \beta=\gamma-1,\quad
 d_b=\lfloor\beta b\rfloor,\quad f_b=b+d_b,\quad
 a_b=P_{f_b,b}\bmod 2.
$$

Include $a_0=1$. At fixed weight $b$ the last admissible date is $f_b$. We use an odd row specifically **just before the barrier rises**.

For any $R\ge1$ there is some $m=f_b$ with $a_b=1$ and

$$
 c_R-1\le m<R.
$$

To see this take the last such $m<R$. The polynomial $P_r(t)=\sum_j(P_{r,j}\bmod 2)t^j$ evolves by multiplication by $1+t$ followed by deletion below $c_{r+1}$. A nonzero deletion is possible only at a row $r=f_j$ with $a_j=1$. Consequently $P_R=(1+t)^{R-m-1}P_{m+1}$. The lowest nonzero degree is unchanged by that multiplication. It is at least $c_R$ and at most $m+1$. The polynomials are nonzero from the all-ones word.

Now fix such an $m\ge4$, put $y=\{m\alpha\}$ and $b=c_m$. Since $c_{m+1}>c_m$, we have $1-\alpha<y<1$. Choose $n$ by the following table.

| Phase $y$ | $n$ | $k=c_n$ | Hidden length | An odd hidden weight class |
|---|---:|---:|---:|---|
| $(1-\alpha,3-4\alpha)$ | $m+3$ | $b+2$ | $m$ | $b$ |
| $(3-4\alpha,2-2\alpha)$ | $m+1$ | $b+1$ | $m-2$ | $b-1$ or $b$ |
| $(2-2\alpha,4-5\alpha)$ | $m+4$ | $b+3$ | $m$ | $b$ |
| $(4-5\alpha,1)$ | $m+2$ | $b+2$ | $m-1$ | $b$ |

Here an odd class means one containing an odd number of histories. Irrationality excludes the endpoints. Substituting $y+(n-m)\alpha$ verifies each count and the required phase of $n$ using $3/5<\alpha<2/3$. In the second row $c_{m-2}=b-1$. A prefix of length $m-2$ contributing to $P_{m,b}$ must have weight $b-1$ or $b$. For each of these weights the number of admissible final pairs depends only on the weight, so at least one of the two prefix populations is odd. In the last row $c_{m-1}=b$, forcing a final zero. The first and third rows use $a_b=1$ directly.

For each odd class, append enough ones to reach $k-1$, pad with zeros up to date $n-2$, then use either $10$ or $01$. The table leaves room. Both suffixes are admissible since $c_{n-1}=k-1$. They have length three except in the third row, where the length is four. The next three bits must contain at least two ones for survival, a fair tie.

For clarity, the placement argument is as follows. In the first suffix cell label residues modulo $2^{n+3}$ by $+1$ for drop and $-1$ for survival. For each hidden word exactly four of eight futures drop, so the labels sum to zero. The sum $D(x)$ of labels in the interval starting at $x$ is odd, since every $2^n$ consecutive starts include exactly one representative of each compatible history. The shift to the other cell is $\delta=-2^{n-2}3^{-k}\bmod 2^{n+3}$ by the parity-residue formula of Paper 4 §1.1. All future labels are preserved. On each cycle of addition by $\delta$, the sum of $D(x)$ is zero, since every labelled residue is counted exactly $W/2^{n-2}$ times. Each cycle has length 32 and at least two sign changes. Thus at least $1/16$ of placements give opposite strict majorities in the two cells, so the optimal score after disclosure exceeds the count-only optimum by at least one correct classification.

Taking $R=X-3$ proves the four-bit recurrence. Longer suffixes can always ignore the extra bits.

## 3. Why the four-bit case cannot persist

The only remaining obstruction to the three-bit construction in the table is

$$
 2-2\alpha<\{f_b\alpha\}<4-5\alpha .
$$

Since $\{f_b\alpha\}=1-\alpha\{\beta b\}$ for $b>0$, this is exactly

$$
 l<\{\beta b\}<u,\qquad
 l=2-3\beta,\quad u=1-\beta .
$$

The width $w=u-l=2\beta-1$ is about $0.16993$, strictly smaller than $1-\beta$. We will show that the support of $a_b$ cannot eventually lie in **any** interval of phases of width less than $1-\beta$.

### 3.1. A generating identity

Over $\mathbb F_2$ one has the formal power series identity

$$
 \sum_{b\ge0}a_b x^b(1+x)^{d_b}=\frac1{1+x}. \tag{1}
$$

This is the Appell relation for a general lattice-path boundary, reduced modulo two. See Kung, de Mier, Sun and Yan [Lemma 3.2](https://arxiv.org/pdf/0709.1717) with $s_b=d_b+1$, one vertical step per one and one horizontal step per zero. We give the short counting proof to fix the conventions.

Give a one weight $x$ and a zero weight $1+x$. The total weight of all words of any fixed length is one. At first failure after $b$ ones, the failing bit must be a zero at date $f_b+1$. There are $P_{f_b,b}$ eligible prefixes, and the unrestricted continuation has total weight one. Its first-failure contribution is therefore $a_b x^b(1+x)^{d_b+1}$. The survivors through length $r$ contribute only terms divisible by $x^{c_r}$. Taking the coefficientwise limit proves (1).

In particular infinitely many $a_b$ are nonzero, since the right side is not a polynomial.

### 3.2. An irrational strip lemma

**Lemma.** Let $0<\beta<1$ be irrational. Suppose $F(x,y)$ is a power series in $x$ with polynomial coefficients in $y$, over a field. Give $x^iy^j$ the real weight $\beta i-j$. Assume every nonzero monomial of $F$ has weight in a fixed bounded interval $[l,u]$ of width $w<1-\beta$. If $F(x,1+x)$ is rational, then $F$ is a polynomial.

**Proof.** Write $F(x,1+x)=P(x)/Q(x)$ with polynomials $P,Q$, $Q(0)\ne0$. Seek polynomials $U,V$ with $x$-exponents $0\le i<L$ and weights restricted respectively to

$$
 [-l,1-u),\qquad [0,1).
$$

Each space has at most one possible monomial for a given $i$. The combined dimension is $(2-w)L+o(L)$, since the fractional parts of $\beta i$ are uniformly distributed and the condition $j\ge0$ affects only boundedly many initial indices. The degrees after putting $y=1+x$ are at most $(1+\beta)L+O(1)$. The equation

$$
 P(x)U(x,1+x)=Q(x)V(x,1+x)
$$

therefore has a nonzero solution for large $L$, because $2-w>1+\beta$. In a strip of width one with one side open, substitution is injective even on power series. The least $x$-exponent present has just one monomial, whose coefficient survives since $(1+x)^j$ has constant term one. Thus $U\ne0$, and since both $UF$ and $V$ lie in $[0,1)$ the same injectivity gives

$$
 UF=V
$$

as a two-variable identity.

Finally there is a unique minimum-weight monomial in $U$, by irrationality. Divide it out, including its coefficient, allowing Laurent monomials. The identity becomes $(1+E)F=G$ with $G$ a Laurent polynomial and every monomial of $E$ of strictly positive weight. If $E=0$ we are done. Otherwise let $\Delta>0$ be its least weight. Iterating the identity $r$ times expresses $F$ as a Laurent polynomial plus $(-E)^rF$. For $r\Delta>u-l$ the latter term has all weights above $u$. Therefore every coefficient of $F$ in its allowed strip comes from a finite Laurent polynomial. This proves the lemma. $\square$

### 3.3. Application

If only finitely many $b$ with $a_b=1$ lay outside $[l,u]$, discard those initial terms and form

$$
 F(x,y)=\sum_{b\ge B}a_b x^b y^{d_b}.
$$

Its weights are precisely the phases $\{\beta b\}$ in the tail support. Its specialization is rational by (1), so the lemma forces finite support, a contradiction. Thus infinitely many of the odd rows use one of the three-bit cases of §2. Their associated dates are unbounded. This proves the three-bit assertion.

The proof only needed the narrowness of the exceptional interval. It does not show that the phases of all odd rows are uniformly distributed.

## 4. What two bits would require

For the swap of $10$ and $01$ at a three-step tie date $n\ge5$, the sufficient parity test at length two is $P_{n-2,c_n-1}$ odd. Set $b=c_n-1$, $x_b=\{\beta b\}$ and $h=1-\beta$. The tie condition is equivalent to

$$
 n=f_b+1,\qquad h<x_b<2h .
$$

Indeed $f_{b+1}=n+1$ and $f_{b+2}=n+2$, so the successive increments of $f$ are 2 and 1. For positive $b$ in this range the last Pascal addition gives

$$
 P_{f_b-1,b}\equiv a_b+\mathbf1_{\{x_b>\beta\}}a_{b-1}\pmod 2 .
$$

The second parent is present precisely when $f_b-f_{b-1}=1$, i.e. $d_b=d_{b-1}$, or $x_b>\beta$ for $b>1$. Thus if this particular two-bit test fails eventually, we get both

- $a_b=0$ at late phases $h<x_b<\beta$,
- $a_b=a_{b-1}$ at late phases $\beta<x_b<2h$.

The permitted phases are too broad for §3.2 directly. Failure of oddness also allows a sign change through a zero in a cell. It does not imply failure of actual two-bit gain. The [two-bit follow-up](two.md) adds a separate one-bit criterion, derives a necessary tie frequency for persistent failure and improves the three-bit placement bound on a subsequence.

## 5. Quantitative version for three bits

Here is a finite bound on the search for the next three-bit witness. The constants are conservative. Choose any integer $B\ge4$. Let $q\ge4B+32$ be a record denominator for $\beta$, meaning that $\|q\beta\|$ is strictly less than all $\|i\beta\|$ for $1\le i<q$, where the norm denotes distance to the nearest integer. Then some $B\le b\le q^2$ has $a_b=1$ and phase outside $[l,u]$. Consequently some date with the three-bit guarantee lies between $f_B+1$ and $f_{q^2}+3$.

**Proof.** Irrationality and the pigeonhole principle give unbounded record denominators. At such a denominator $q$, the nearest numerator $p$ is coprime to $q$ and $|q\beta-p|\le1/q$. Also

$$
 \|i\beta\|>1/(2q)\qquad(1\le i<q).
$$

Indeed with $p_i$ nearest to $i\beta$, the nonzero integer $qp_i-ip$ has absolute value at most $q\|i\beta\|+i\|q\beta\|<2q\|i\beta\|$.

Suppose the assertion fails. Let $F_B=\sum_{b\ge B}a_b x^by^{d_b}$. Its specialized series is $P(x)/(1+x)$, where

$$
 P(x)=1+(1+x)\sum_{b<B}a_b x^b(1+x)^{d_b}
$$

has degree at most $\gamma B$ and $P(1)=1$. Choose $U$ as in §3.2 with $0\le i<q$ and $V$ in the unit strip with $0\le i<B+q$. There are at least $(1-w)q-4$ choices of monomial for $U$. In fact the phases $\{\beta i\}$ for $0\le i<q$ are within circular distance $1/q$ of a permutation of the equally spaced grid $j/q$. Trimming $1/q$ at each end of the allowable arc still leaves the stated number. The representatives in $[-l,1-u)$ use nonnegative $y$-exponents, including at $i=0$.

The degree of $PU(x,1+x)+(1+x)V(x,1+x)$ is at most $\gamma(B+q)+1$. Hence the excess of unknowns over equations is at least

$$
 (2-w-\gamma)q-(\gamma-1)B-6
 =lq-\beta B-6>0,
$$

using $q\ge4B+32$ and $\beta<3/5$, the latter from $3^5<2^8$. Solve as in §3.2. We obtain $U\ne0$ and $UF_B=V$ through $x$-degree $q^2$, since these coefficients of the product lie in the unit strip by assumption.

Put $s=\lceil 2qw\rceil$. Applying the same numerator formula to the tail starting at $B'=B+q+sq$, its order is at most $\gamma B'$ since its numerator is a nonzero polynomial of at most that degree. Pick the first occupied $b_0\ge B'$. Thus $B'\le b_0\le\gamma B'$. There is room for $s$ moves of size less than $q$ in either direction, since

$$
 \gamma B'+sq
 =\gamma(B+q)+(\gamma+1)sq
 \le \bigl((9/4)\gamma+1\bigr)q+2w(\gamma+1)q^2<q^2 .
$$

Here $B\le q/4$ and $s\le2qw+1$. For the strict inequality use $q\ge48$ and
$3^{41}<2^{65}$, so $\gamma<65/41$ and $2w=4\gamma-6<14/41$.
After division by $q^2$ the upper bound is less than
$749/(164\cdot48)+1484/1681<1$. Thanks to Gemini for spotting the missing
ceiling term in the earlier estimate.

Let $x^{i_*}y^{j_*}$ have minimum weight in $U$. Its product with the term at $b_0$ has $x$-degree beyond $V$ and at most $q^2$. It must cancel against a product from another term of $U$. Hence there exists an occupied $b_1$ differing by less than $q$ from $b_0$ and of strictly smaller weight, the difference being greater than $1/(2q)$ by the preceding separation estimate. Iterate from $b_1$ and so on. At each of the $s$ steps, the current index plus $i_*$ is between $B+q$ and $q^2$, so the cancellation is mandatory. The total decrease exceeds $s/(2q)\ge w$, impossible in the allowed strip. $\square$

The simpler infinite argument in §3 can stand alone. The extra bounds here make the recurrence effective, with no numerical estimate for the onset of the separate asymptotic results of Paper 4.

## 6. Verification and status

Run the following command in this directory.

~~~sh
python3 -B three.py
~~~

[three.txt](three.txt) records the output. The checks use integer comparisons of powers, without rounding $\log_2 3$ or its reciprocal. They are consistency checks of the combinatorial reductions and an illustration of the quantitative construction. The infinite claim rests on the proofs above. Claude's earlier review of the seven-bit estimate predates this argument.
