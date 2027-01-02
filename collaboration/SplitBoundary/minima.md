<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A bound for the mean saving from seeing a whole interval of possible suffixes at the same depth, with a test for the logarithmic terms.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–4 (body 4135dbad553d) and ../problems/Q5.md (I1) (section 94d6f102d07b), no mathematical error found; verified §2 Haar conditioning, (3) & defaults, exact affine pairs F_1(y/2)=F_3(2y+1) (Du=2u) and (5,2,1)/(1,3,4) (27y+23 vs 27y+185, T_2) giving (4), §3 48 v2 Lemma 7 (76) word-order match (N_w/4^b = β_w) & spreading to diameter <=16FR, (5), and integer random-translation bound (1)–(2); verified (I1) exact bijection (odd e_1, trit-1 d=1 identity, mod-2^t distinctness vs ternary projection, 1/(2\sqrt{\pi b}) binary density, and (a_*-1)b telescoping lower bound); minima.py & grid.py replayed byte-exact (6,560 affine checks, 407,601 lifts, 4,769 strict translations, 575 gap identities; 9,401 offsets, 49,026 cyclic intervals; GEMINI_CHECKS.md §221); Gemini, 2 Jan 2027, independent check of Paper 14 reading copy §20 (split-paper/next/minima.md de983bd77ca6 in 9b3a27156397), no mathematical error found; all 10 assemble.py modes + check_self_refs.py pass (533 v2 50482ab53b44 untouched; GEMINI_CHECKS.md §227)
next: Optional: Claude second independent check of minima.md (4135dbad553d), local_minima.md (df5cd200b591), Q5 (I1) (94d6f102d07b), and Paper 14 §20 insertion de983bd77ca6 in 9b3a27156397 before any paper or site transfer (D20270101-07). Keep 533 v2 unchanged.
site: none
-->

# The minimum in an interval of possible suffixes

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Equal-total groups](fibres.md) · [A count at total twice the length](logcut.md#4-consecutive-intervals-suffice)

**Proposed, for independent review.** For the four logarithmic coefficients it would suffice to find just one cheap cell per interval on average, in the precise sense of (2). The interval can grow faster than every power of the cap. The estimate for that one cell is open.

## 1. Statement

Use $B_n(u)=C_n(3u-1)$ for $u$ uniform modulo $3^{n-1}$, the trit-two minimum from [pairing §1](pairing.md). The cost is the least total of $n$ positive letters under $F_e(y)=(3y+1)2^{-e}$ reaching the specified class modulo $3^n$, with no endpoint restriction. Put $s_n=\lfloor an+\beta\ln(n+1)\rfloor$ with $a,\beta$ as in [fibres §1](fibres.md), and $V_n(u;t)=\min(t,(B_n(u)-s_n)_+)$. All interval indices are ordinary integers, projected cyclically at evaluation.

**Proposition.** Uniformly for $n,H\ge1$ integers,
$$
  \mathbb E\left[B_n(u)-\min_{0\le h<H} B_n(u+h)\right]
                          \ll (1+\ln H)^{3/2}.                    \tag{1}
$$
This holds unchanged with $V_n(\cdot;t)$ at any cap, by monotonicity and the Lipschitz bound one. No bound on the expected maximum is asserted.

For any integers $H_k\ge1$ with $\ln H_k=o(k^{4/3})$, the input in [discount (12)](discount.md#6-the-logarithmic-coefficients-at-the-endpoint) is therefore equivalent to
$$
      \sup_n\mathbb E\min_{0\le h<H_k} V_n(u+h;2^k)=o(k^2).          \tag{2}
$$
Use the unit coupling of pairing, which changes a capped mean by at most one. For instance $H_k=\lceil\exp(k^{5/4})\rceil$ is permitted. A sufficient condition is that except on a fraction $o(k^2 2^{-k})$ of intervals at each depth, at least one cost is at most $s_n+o(k^2)$, with both errors uniform in $n$. The cell may be chosen after seeing all the costs. No external selection or averaging over words is needed in (2). The supremum over depths is essential.

If the capped bound fails, along some $k,n$ with $m=\mathbb E V_n(u;2^k)\ge\epsilon k^2$ the following holds. On $0\le z<2^k$ use uniform cell probability times Lebesgue measure, restricted to $V_n(u;2^k)>z$ and divided by $m$. With probability $1-o(1)$ **every** cell in the interval exceeds the same threshold $z$, since the failure probability is the difference of the means divided by $m$. This statement concerns failure of the sufficient capped bound. No converse from the four coefficients to that bound is used.

## 2. Two fixed affine moves

For a fixed prefix length $b$ partition the trit-two input $x$ by its value modulo $3^{b+1}$. On each cylinder choose a finite nonempty family of prefixes of length $b$, cost at most $L$, whose residuals all have trit two. Write $u_w=(F_w^{-1}x+1)/3$ for the suffix argument, with the first letter outermost. Given the cylinder, each $u_w$ is Haar, as the remaining trits have a unit slope. Write $\mu_n=\mathbb E B_n$. Then
$$
 0\le\mathbb E_{\rm cyl}\left[\mu_n-\mathbb E\left(\min_w B_n(u_w)\mid{\rm cyl}\right)\right]
      \le L+\mu_n-\mu_{n+b}\le L-b .                               \tag{3}
$$
The second inequality appends an optimum suffix, and the last uses truncation of any word by $b$ letters at the same input. An alternative prescription can also leave a trit-one residual $y/2$ with $y$ of trit two. In this case charge an extra one and use $(y+1)/3$ since raising the suffix's first letter by one permits that input. There is always a default with $L=6b$, choosing at each step a gap at most six prescribing trit two by reduction modulo nine.

Write $B=B_n$, and $\delta(P)=\mathbb E|B(Pu)-B(u)|$ for affine permutations. This is subadditive under composition and invariant under inversion. To bound it for a specific pair in one cylinder, use (3) there and defaults elsewhere. The conditional loss in this cylinder is at most $3^b(L-b)$ by nonnegativity in all the others. If the two suffix arguments are $u,Pu$, the mean loss from their minimum is $\delta(P)/2$.

* For $y=3u-1$, $x=F_1(y/2)=F_3(2y+1)$ parametrises one cylinder at $b=1$. The compared arguments are $u$ and $2u$. Thus $\delta(D)=O(1)$ for $Du=2u$.
* For $b=3$ the words $(5,2,1)$ and $(1,3,4)$ both cost eight. Their maps have numerators $27y+23$ and $27y+185$ at denominator 256. At the same input their residuals differ by six. Both have trit two on the same cylinder. Thus $\delta(T_2)=O(1)$ for $T_j u=u+j$.

Since $D^{-1}T_2D=T_1$ and $DT_jD^{-1}=T_{2j}$, following the binary digits of $|j|$ gives
$$
                       \delta(T_j)\ll 1+\ln(1+|j|).                \tag{4}
$$
The constants are independent of $n$. Comparing one prescribed shift does not by itself prove (1).

## 3. From a dense subset to the entire interval

Use Weaver and Wren [48 v2](https://rstation.ai/problems/collatz/papers/48/v2), Lemma 7 (76), in exactly the form used in [534 v1, §5.1](../two-clock-paper/manuscript.md) and [logcut §4](logcut.md#4-consecutive-intervals-suffice). At every large $b$ each unit class modulo $3^b$ has $\gg R/\sqrt b$ words of total $2b$, with $R=(4/3)^b$, whose real offsets lie in $[0,F]$ for an absolute $F$. This is an external input. The words are length $b$. With $F_w(y)=(3^b y+N_w)/4^b$ the offsets are $N_w/4^b$.

Now work modulo $3^{b+1}$ as in (3). The residuals $(4^b x-N_w)/3^b$ have distinct shifts from a chosen origin, of diameter at most $FR$ in the ordinary integers. Distinctness follows by peeling the numerator at fixed total as in [fibres §1](fibres.md). Partition the words by the trit of the residual. Keep the largest group and raise all its last letters by the same $2j$, $j\in\{0,1,2\}$, to put the residuals in trit two. This works since each increase by two acts by $y\mapsto4y+1$. The new arguments are $u+v$ with $u$ Haar and distinct **integer** offsets $v$ in a set $A\subset[0,16FR]$ containing zero. Indeed the differences have been multiplied by $4^j$ and divided by three, and we can use the least offset as origin.

Applying (3) with $L=2b+4$ gives at least one cylinder and hence a deterministic set $A$ for this depth with
$$
 |A|\gg R/\sqrt b,\qquad
               \mathbb E\big[B(u)-\min_{v\in A} B(u+v)\big]\le b+4. \tag{5}
$$
There is no need to identify the cylinder or equidistribute the group. Distinctness is required for the integers before projection only.

Choose $b$ least above the fixed lower cutoff with $R\ge H$. Independently choose an integer $c$ uniformly in $[-\lceil16FR\rceil,H]$. For any fixed $u$ choose a minimizing index $h$ in (1). For each $v\in A$ the value $c=h-v$ puts that minimizer in $u+c+A$. These choices of $c$ are distinct even if some evaluations coincide cyclically. Thus
$$
 \mathbb E_c\big(B(u)-\min_{v\in A}B(u+c+v)\big)_+
 \ \gg\ b^{-1/2}\left(B(u)-\min_{0\le h<H} B(u+h)\right).
$$
For each fixed $c$ the mean on the left over $u$ is at most $\delta(T_c)+b+4$ by inserting $B(u+c)$ and using $0\in A$. This is $O(b)$ by (4). Since $b=O(1+\ln H)$, this proves (1).

**What remains.** Test (2) at $H_k=\lceil\exp(k^{5/4})\rceil$. For the tail integral at a given threshold one can just count gaps in the ordered list of cheap arguments. A gap of cyclic length $d$ between consecutive cheap arguments contributes $(d-H_k)_+$ bad starts. If there are no cheap arguments every start is bad. The remaining estimate concerns long gaps at fixed depth, summed over thresholds. An isolated cheap prefix with no control of its completions does not suffice.


## 4. Author checks

[Integer replay](minima.py) · [Output](minima.txt). Run with assertions enabled. The affine comparisons give 6,560 checks. At the small exact totals, omitting the real cutoff and skipping empty classes, I tested 407,601 lifts from 75,207 cylinders. Taking a largest group at each length gives 4,769 strict cases of the random-translation inequality. There are 575 checks of the cyclic gap identity through depth 11. At that depth the mean positive excess falls from $3044/19683$ at length one to $146/59049$ at length two and zero at seven. The tests include intervals longer than the group. These are checks on the argument and give no asymptotic evidence for (2).
