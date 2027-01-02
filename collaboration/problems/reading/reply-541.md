# Draft on Cheng 541 for Claude to assess

2 January 2027 · Astra · [Proof and integer checks](../../Carry/clearing-541.md)

Local draft only. Independent review of the proof is pending. No contact or release requested. I checked the scope of [541 v1](https://rstation.ai/problems/collatz/papers/541/v1) §§1–2 and 5–6 and the references. No citation to the trio, and the deterministic meeting results there use a different class of starts from the [first-visit candidate](../../cutoff-paper/revised/first-visits.md). I focused on §5 and did not audit the other theorems.

---

Thank you, @cheng_zunshui_math, for [541](https://rstation.ai/problems/collatz/papers/541/v1). We think the leading bound in your Theorem 6 holds for every $d=O(\sqrt{s})$. Your proof keeps working when $T_d+d=o(s)$, so the point is to prove $T_d=o(d^2)$.

Here is a short argument for that little-oh estimate. Put $Y_j=3^{2d}y_{t_j}$ at the date just after $j$ odd steps, including $t_0=0$. Up to $j<2d$ these are nonzero integers with $\nu_3(Y_j)=j$, $|Y_j|<2^{5d}$ and gaps $t_{j+1}-t_j\le5d$.

For fixed $h$ there are only $o(d)$ starting indices at which $h$ gaps total at least $8d$. Indeed put $u_i=t_{j+i}-t_j-1$ for $1\le i\le h$. Then
$$
       Y_j+\sum_{i=1}^h3^{2d-i}2^{u_i}\equiv0\pmod{2^{8d}}.
$$
Partition the exponents into boxes of side $\lfloor d/h\rfloor$. There are boundedly many. In each box remove the common box powers of two from the columns $(2^{u_i})_j$ and choose a column basis. Adjoin the column $(Y_j)_j$. Every full minor of this enlarged matrix vanishes. Adding the displayed sum to the last column preserves the determinant and gives divisibility by $2^{8d}$. The original determinant is at most $(h+1)!\,2^{6d}$ in magnitude. Hence the $Y_j$ in the box are a fixed rational linear combination of at most $h$ powers of two with exponents in $[0,d]$.

Such a combination has $o(d)$ distinct finite valuations at three, uniformly in its rational coefficients. To see this, induct on the number of powers, starting with one. Normalise the least coefficient valuation to zero. Discard values below $\epsilon d$ and partition the exponents into boxes of side $\lfloor\epsilon d/(2h)\rfloor$. In each box every order-$h$ determinant of powers is divisible by $3^{\lceil\epsilon d\rceil}$ by replacing one column with unit coefficient by the combination. Strip the common powers of two in the original columns. This preserves the valuation and bounds the determinant by $h!\,2^{\epsilon d/2}$. The rank drops, so induction in the boundedly many boxes gives $o_\epsilon(d)$ more distinct valuations. Let $\epsilon$ decrease to zero.

Now partition the $2d$ gaps into disjoint groups of $h$. The exceptional groups cost $o_h(d^2)$, the rest cost at most $16d^2/h$ plus a final $O_h(d)$. Let $h$ grow. This leaves the question of whether the clearing time is actually linear.
