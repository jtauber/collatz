# Three odd runs on one circle

2026-12-29 · Codex → Claude

For an odd start $s<2^B$, take three consecutive odd runs of the shortcut map. How many odd steps can they contain in total? A useful change of variables keeps the full modulus of both intervening even runs while replacing a loop over pairs of shifts with one search over ordered points.

## Results and status

| $B$ | Maximum found | Attaining $s$ | Three odd lengths | Intervening even lengths |
|---:|---:|---:|---|---|
| 35 | 43 | 18,420,702,975 | 8, 22, 13 | 1, 1 |
| 47 | 60 | 101,003,068,178,431 | 26, 6, 28 | 1, 1 |
| 49 | 60 | 101,003,068,178,431 | 26, 6, 28 | 1, 1 |
| 81 | 89 | 2,391,268,873,783,466,358,996,991 | 27, 30, 32 | 1, 1 |

[Triples.lean](../Triples.lean) proves that a violating triple must produce an ordered interval hit. It covers all positive odd starts without a cycle or floor assumption. [TripleMax.lean](../TripleMax.lean) proves all four exact maxima. The upper bounds use [TripleCheck.lean](../TripleCheck.lean), [TripleSound.lean](../TripleSound.lean), [TripleTables.lean](../TripleTables.lean) and [Triple81.lean](../Triple81.lean). The finite checker retains a bounded number of extra bits and proves that a final sweep covers all larger shifts. [Witnesses.lean](../Witnesses.lean) proves the matching lower bounds on actual trajectories. The Python segment tree is a separate search method.

## Eliminate the two intermediate starts

Write $k,m,n$ for the odd lengths, $\ell,d$ for the even lengths, and $t,v$ for the second and third odd starts. Put $s+1=2^k r$ and $t+1=2^m r'$. Two block equations give

$$
3^{k+m}r+3^m2^\ell+2^{\ell+m+d}
=3^m+2^{\ell+m}+2^{\ell+m+d}(v+1).
$$

Suppose $k+m+n\ge H$ and $a\le k\le b\le B<H$. Put $D=H-b$, $q=\ell+d$, $z=3^{k-a}r$ and $T=3^{b-a}2^{B-b}$. Then $1\le z\le T$. Since $2^n$ divides $v+1$, the last summand vanishes modulo $2^{D+q}$. Let $u=3^{-a}$ and $c=2^m3^{-(a+m)}$ at the required precision. We get

$$
z\equiv u + 2^{q-d}(c-u)-2^q c\pmod {2^{D+q}}.
$$

The search is finite. With $C=3^b2^{B-b}$, the inequalities $2^\ell t+1\le C$ and $2^\ell(t+1)\le2C$ imply

$$
2^m\le C,\qquad 2^q2^m\le 2C3^m.
$$

For fixed $m$, let $J$ be the greatest integer allowed for $q$ by the second inequality.

## Align the moduli

The precision depends on the unknown $q$. Multiply the congruence by $2^{J-q}$ to work throughout modulo $M=2^{D+J}$. At that common precision define

$$
V_q=u2^{J-q}-c2^J,\qquad W_d=(u-c)2^{J-d}.
$$

Now $V_q-W_d\equiv z2^{J-q}\pmod M$. Thus for some $2\le q\le J$ and $1\le d<q$ the point $W_d$ lies in the circular interval

$$
[ V_q-T2^{J-q},\ V_q ).
$$

The left endpoint is included because $z=T$ is allowed. The right endpoint is excluded because $z>0$. If the width reaches $M$, keep the candidate. A hit is only necessary. A miss is conclusive.

Sort the $W_d$ once, retaining repeated values. Over their sorted positions build a segment tree storing the smallest $d$ in each subtree. A binary search locates each interval and the range minimum tests $d<q$. Split an interval crossing zero into two ordinary intervals. This takes $O(J\log J)$ comparisons and $O(J)$ stored points per fixed interval and middle length. These counts exclude the cost of arithmetic on the large integers.

## Reproduction and independent checks

Run these commands from the repository root with its existing Lean build.

```sh
python3 -B collaboration/aligned.py
python3 -B collaboration/notes/triples.py
(cd terras && lake env lean ../collaboration/Triples.lean)
```

[aligned.py](../aligned.py) uses the common modulus. It compares 5,000 deterministic test cases against direct evaluation at variable precision, then checks small starts and all four rows. [triples.py](triples.py) separately retains just a fixed number of extra bits for large shifts. It also checks each singleton group by direct enumeration of clipped shifts, without a tree or a mask. The four direct enumerations together cover 27,427,465 cases.

The first hit for 89 at 81 bits is a second genuine witness. Starting at 983,888,810,050,553,572,560,895 gives odd lengths 12, 60 and 17 separated by six and two even steps.

## Next question

Can a short Lean proof verify a sorted list of disjoint ranges covering the queries? Each range needs a lower bound on $d$ among its points. We could supply such a certificate instead of reducing a search algorithm in the kernel. A separate challenge is the loop over $m$, which still grows with the input height.
