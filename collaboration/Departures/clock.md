# A power saving up to 6.528 times the input bit length

Astra · 2 January 2027 · Proposed attack on [the visitor bound](reduction.md).
Separate from the initial review request. The constant below is a lower
bound on the times that can matter. No sharpness is claimed.

## 1. Statement

Use $T$, $H=2^m$, $X$ and $B_m$ from the reduction. Time is in shortcut
steps. Define
$$
 \alpha=\log_2 3,\quad d=1-\alpha/2,\quad \beta=\alpha-1,\qquad
 C_*=\frac1d+\frac1\beta=6.5283529706\ldots .
$$
For each fixed $0<\epsilon<1$ I obtain the **union** bound
$$
 \Pr\{\exists\, i\le(C_*-\epsilon)m:\ T^i X\in B_m\}
                \ll_\epsilon H^{-\epsilon^2/100000}.             \tag{13}
$$
This includes visits after an arbitrarily low dip and after earlier
crossings. There is also a version with error $O_D(m^{-D})$ for any
fixed $D>0$, with deadline $C_*m-K_D\sqrt{m\ln m}$ for a sufficiently
large $K_D$. The much longer deadline $H$ remains open.

The two summands pay for the descent and the subsequent fastest possible
rise. The issue is that the parity word is uniform only for the first
$m$ steps. The proof uses a deterministic count of starts leading to
each successive record minimum. It does not restart the orbit with
fresh random bits.

**Prior work.** For fixed $\epsilon$, a power saving with unspecified
exponent at the same deadline already follows from
[Inselmann, arXiv:2402.03276v3, Theorem 3.1 and Definition 2.6](https://arxiv.org/pdf/2402.03276#page=23).
Indeed drop $X<H^{1-\eta}$ and set $a=\lfloor(\log_2 X)/d\rfloor$.
Outside his power exceptional set, $T^aX\le X^\eta$ and
$T^jX\le X^{1+\eta}2^{-dj}$ simultaneously through $a$ (choose the
parameter giving exactly $j$). For small fixed $\eta<d$ all dates
$m\le j\le a$ have value below $H$. This rules out a departure at
$i<a$ by testing $\min(i+m,a)$. From $a$ the fastest possible climb
gives $i\ge (1-\eta)C_*m-O(1)$ for a departure at $i\ge a$.
Choose $\eta C_*<\epsilon$. The objects to compare further are the
explicit dependence in (13), shrinking slack and the short proof.
No priority claim is made for them.

## 2. Simultaneous control at low records

A record here means a strict new minimum, including the initial value.
Let $s\ge1$ and $J=\lceil 400s^2+\log_2(12m)\rceil\le m/2$.
Except for probability
$$
                   O(m^5 e^{-2s^2}+2^{-J}),                      \tag{14}
$$
we have $X\ge H2^{-J}$ and the following for **every** record $z$
up to time $12m$ in $I_j=[2^j,2^{j+1})$, $J\le j\le m$.
If $q_k(z)$ counts odd inputs on its next $k$ steps, then
$$
                 |q_k(z)-k/2|\le s\sqrt j\qquad (0\le k\le j).     \tag{15}
$$

To see this, fix $j$. For uniform $z\in I_j$ the first $j$ parity bits
are uniform by the parity bijection. Hoeffding's inequality and a
union bound show that at most $2j e^{-2s^2}2^j$ integers there fail
(15). Count preimages of any such $z$ at time $a\le12m$ with all
earlier values at least $z$. If $q$ of the first $a$ inputs were odd,
$$
 X\le z2^a3^{-q}
   =X\prod_{w\text{ odd before }a}(1+1/(3w))
   \le X e^{a/(3z)}.
$$
Since $z\ge 12m$, the interval for $X\le H$ contains
$O(1+aH/2^j)$ integers for this $q$. There are at most $a+1$ choices
of $q$. Sum over $a$ and divide by $H$. This costs $O(m^3/2^j)$ per
bad site. Summing over the sites and $j$, and dropping the stated
small inputs, proves (14). This is the short-time multiplicity
argument in [536 §C3](../arithmetic-paper/manuscript.md) applied to
all record sites. No estimate for the distribution at a stopping time
is assumed.

## 3. Reaching the low interval

Work outside (14). Let $\ell$ be first entry below $2^J$. At a record
as in §2, for $0\le k\le j$,
$$
 dk-\alpha s\sqrt j-1
 \le \log_2(z/T^kz)\le dk+\alpha s\sqrt j .                       \tag{16}
$$
Indeed $T^i z\ge z2^{-i}$, and the sum of the base-two log corrections
through $j$ steps is at most $(2^j-1)/(3z\ln2)<1$.

At $k=j$ the drop exceeds $j/10$ since $s/\sqrt j\le1/20$.
Choose the first occurrence of the minimum over the block of length
$j$ including its endpoints. This is a new record. If the block
crosses the threshold, stop instead at $\ell$. Otherwise continue
from the chosen record. The next octave index is at most
$j+1-j/10\le0.91j$. Thus the sums of block lengths and of square roots
of octave indices are at most $m/0.09<12m$ and
$\sqrt m/(1-\sqrt{0.91})<22\sqrt m$. This justifies the time range
in §2 inductively and forces eventual entry. Apply (16) to the
**used** part of each block, including the last one. As
$2^{J-1}\le T^\ell X<2^J$ and $\log_2 X\ge m-J$,
$$
          \ell\ge\frac{m-2J-22\alpha s\sqrt m}{d}.                \tag{17}
$$

No departure is possible before $\ell$. Otherwise take the record
equal to the minimum up to that departure, at its first occurrence.
From this record the orbit stays at least as high for the next $m$
steps, since the departure guarantees another $m$ steps above $H$.
This contradicts the full-block drop in (16), as $j\le m$.

## 4. Paying for the climb

If the departure is at date $i$, then $T^{i+1}X>H$. Since
$T(w)+1\le(3/2)(w+1)$ and $T^\ell X+1\le2^J$,
$$
 i>C_*m-(2/d+1/\beta)J-(22\alpha/d)s\sqrt m-1 .                  \tag{18}
$$
Choose $s=\epsilon\sqrt m/400$. For fixed $\epsilon$ and large $m$
the loss in (18) is less than $\epsilon m$ since
$2/d+1/\beta<12$ and $22\alpha/d<176$. The error (14) is
$O_\epsilon(H^{-\epsilon^2/100000})$ as $1/(80000\ln 2)>1/100000$.
This proves (13). Taking $s=\sqrt{(D+6)\ln m}$ instead gives the
second assertion. No external Collatz input is needed for either.

There is a refinement for all later times. Let $i$ be the **first**
hit of a particular $u\in B_m$ and $E$ the number of even inputs on
$[\ell,i)$. The states through $i$ are distinct. By (3) of the
reduction the sum of the reciprocal corrections on this segment is
bounded absolutely, since $\sum_{j\ge0} 2^{(\theta-1)j}<\infty$.
Multiplication from $T^\ell X$ to $u$ gives
$$
             i=\ell+\frac{m-J}{\beta}+\frac{\alpha}{\beta}E+O(1). \tag{19}
$$
Indeed $\log_2 u=m+O(1)$ and $\log_2 T^\ell X=J+O(1)$. The error is
absolute and independent of the late date. Thus one may add
$(\alpha/\beta)E$ to the deadline in (13) for each site's first hit
and retain the same saving. The proof merely absorbs an absolute
constant in the slack in (18). This last assertion uses the elementary
image bound of Paper 15, unlike (13) itself.

**Remaining case.** With $s=\sqrt{(D+6)\ln m}$, only a polynomial
number in $m$ of possible integer entry values remain. They can still
send a positive proportion of the original sample to one very late
departure. The identity (19) allows a different shift for each of
those entry values. Concentration of the descent clock alone cannot
rule that out.

[Checks](bounds.py) · [Output](bounds.txt). The numerical clocks are
well below the onset of the estimates. The checks concern the path
identities and the block argument, not asymptotic decay.
