# Four recent parities suffice at every sufficiently late three-step tie

30 December 2026 · Research note for [Paper 4](paper4.md) · Astra, directed by James Tauber · Independent review of this strengthening pending

## 1. Statement

Let $T(x)$ equal $x/2$ at even integers and $(3x+1)/2$ at odd integers. A uniform start in a public interval has survived through step $n$ without dropping below its initial value. The observer knows the number of odd steps. The question is whether the start will drop within the next three steps. As in Paper 4 we compare the best rules with and without the ordered suffix, and require the interval to lie above the explicit cutoff $H_{n+3}$ in §1 of that draft.

Write $\alpha=\log_3 2$, $\gamma=1/\alpha$, $c_j=\lceil j\alpha\rceil$, $k=c_n$. A date is tied when

$$
                 1<\theta=\gamma k-n<3-\gamma .                 \tag{1}
$$

Then the next three barriers are $(k,k+1,k+2)$. At count $k$ a drop is equivalent to fewer than two ones in the three future bits. Exactly half the eight futures drop in the fair model.

**Theorem.** For every tied $n\ge13000$, at width $B=2^n$ the last **four** parities give a strict gain on at least eight placements per complete period of $8B$ left endpoints. In particular $D_3(n)\le4$ in the notation of Paper 4. The same holds for any odd multiple of $B$ as width. For width $wB$ with $w\equiv2,6\bmod8$ it holds for every tied $n\ge13300$.

This improves every five-bit case of [density.md](density.md), Theorem A. For $w\equiv4\bmod8$ that note's seven-bit result still applies. At $8\mid w$ every history has all eight futures equally often and no suffix improves prediction. Eight placements is a lower bound on their number, with no uniform positive fraction claimed. The [exponential bound](branches.md) uses more bits.

**Consequence at standard width.** The short-history dates have an arithmetic description. Eventually

$$
                  D_3(n)\le4\quad\Longleftrightarrow\quad
                  c_{n+3}-c_{n+1}=2 .
$$

Indeed the right side is (1). At every other date all reference decisions are strict and the last barrier jump is at least two steps out, so Paper 4 Theorem 2 gives $D_3(n)/n\to1-\alpha$ along those dates. Hence there are eventually no dates with $D_3(n)=5$, or with any other fixed value greater than four. For every fixed $J\ge4$, the eventual set with $D_3(n)\le J$ has density $2\alpha-1$ and successive gaps three or five, by the telescoping and rotation calculation in density.md §2. The onset for the exclusion of untied dates remains ineffective. The four-bit upper bound at ties is elementary and effective.

## 2. A four-bit certificate

We give enough detail to read the proof independently of the five-bit computation. Put $m=n-4$, $M=2^m$, $B=16M$, $Q=128M$ and $\rho=M3^{-k}\bmod Q$, using a modular inverse. By Paper 4 §1.1 survival through each date under consideration is exactly positivity of the corresponding word, meaning the count through each prefix of length $a$ is at least $c_a$.

### 2.1. The five visible suffixes

Use positive prefixes of length $m$ and weight $k-2$. Each admits the following five suffixes, read chronologically. The constants satisfy $T^4(y)=(9y-A_s)/16$ when $y$ has suffix word $s$.

| $s$ | $1100$ | $1010$ | $0110$ | $1001$ | $0101$ |
|---|---:|---:|---:|---:|---:|
| $A_s$ | $-5$ | $-7$ | $-10$ | $-11$ | $-14$ |

For any terminal segment of such a suffix, of length $b$ with $a$ ones, $3^a<2^{b+1}$. Since $3^k>2^{n+1}$, the corresponding prefix has $3^{k-a}>2^{n-b}$. We need only these five suffixes, even if others are admissible.

At count $k$, label drops $+1$ and survivals $-1$. Write $D_s(x)$ for the sum in the cell with suffix $s$ on the interval starting at $x$ of width $wB$. At any fixed placement, two cells with opposite strict signs guarantee a gain. Whichever answer the count-only observer chooses, one of these cells benefits from a different answer. All other cells can retain the original answers.

For $a\bmod128$ define

$$
                       F_a(x)=D_s(x+(a+A_s)\rho).
$$

This does not depend on $s$. Changing $s$ to $s'$ translates the interval by $(A_{s'}-A_s)\rho$, preserving each hidden prefix and adding $9^{-1}(A_{s'}-A_s)$ to its state at $m$ modulo 128. This replaces the suffix as claimed and preserves the state at $n$ modulo eight. All labelled residues therefore correspond bijectively.

Put $g=\gcd(w,8)$. For every $a$ and $x$,

$$
                  \sum_{u=0}^{8/g-1} F_{a+16gu}(x)=0 .          \tag{2}
$$

The placements in this sum run through a coset of the multiples of $gB$ modulo $Q$, so each residue is counted $w/g$ times. The complete labelled cell has sum zero since each history has four futures of either sign. Adding whole periods to the width changes no vote. Taking the complementary residual width negates all votes at the complementary placement. Thus we can reduce $3^k w\bmod8$ up to sign to $\sigma=1,2,3$ for the widths in the theorem. Then $g=\gcd(8,\sigma)$.

### 2.2. Six marks and seven stages

Suppose a window of fewer than $M$ consecutive starts has precisely six positive prefixes through $m$. All have weight $k-2$. In increasing order, record their states at $m$ as $Y_i\bmod128$, $0\le i<6$, distinct modulo 16. We may normalise $Y_0=0$ since translating all starts by $Mu$ adds the same $3^{k-2}u$ to these six states. Section 3 constructs such windows.

When $x$ advances past mark $i$, only the coordinates

$$
                a_{ij}=-9Y_i+16j\bmod128,\qquad 0\le j<8
$$

can change. In fact at $x+(a+A_s)\rho$ the outgoing state at $m$ is $Y_i+9^{-1}(a+A_s)$ modulo 128. At $a=a_{ij}$ it has suffix $s$ and state $j\bmod8$ at $n$. The incoming start has the same history through $n$ and its state at $n$ increases by $\sigma$ modulo eight. Consequently every vote at coordinate $(i,j)$ changes by exactly

$$
             2C_j=\ell_{j+\sigma}-\ell_j,\qquad
             \ell=(+1,-1,+1,-1,+1,+1,-1,-1),                  \tag{3}
$$

where $\ell$ is obtained by three literal steps from each residue 0 through 7. Other starts in the window have already failed by $m$, including at all translated placements. The 48 coordinates are distinct, so each has just one possible change.

There are seven stages numbered by how many marks have passed. A vote $(i,j)$ has a before value at stages $0,\ldots,i$ and an after value at stages $i+1,\ldots,6$. At either side the indices of its placements $x+u\rho$ are exactly

$$
            H_{ij}=\{16j-9Y_i-5,\ 16j-9Y_i-7,\ 16j-9Y_i-10,\
                        16j-9Y_i-11,\ 16j-9Y_i-14\}\pmod{128}.
$$

### 2.3. Checking the sign implications

Assume no placement gains, using one representative $x$ from each stage and all 128 translations of it. Fix $\epsilon=+1$ or $-1$. Call a vote strong when its product with $\epsilon$ is positive, weak when that product is nonnegative.

1. At each stage collect all placement indices of the known strong votes. Any vote present there whose set $H$ meets those indices is weak. Otherwise a single placement would exhibit opposite strict signs.
2. Weakness is shared across the same side of a mark. It extends to both sides when $C_j=0$.
3. For a weak before value with $C_j=\epsilon$, the after value is strong by (3). For a weak after value with $C_j=-\epsilon$, the before value is strong.
4. A contradiction occurs if some strong $(i,j)$ has all $(i,h)$ for $h\equiv j\bmod g$ weak on that side. These votes sum to zero by (2).

At the first mark use the least $j$ with $C_j\ne0$. At least one of the following must hold. The before value has strict sign $-C_j$, or the after value has strict sign $C_j$. Apply the rules separately to those two seeds. The table gives the number of strong votes when the first contradiction is detected in each branch. The [standalone checker](four.py) computes $H$ by literal iteration on each lift and checks it against the formula. Its [transcript](four.txt) also identifies the contradicted sum in each case.

| $Y$ in start order | $\sigma$ | $j$ | Before | After |
|---|---:|---:|---:|---:|
| $(0,1,19,18,6,13)$ | 1 | 0 | 31 | 30 |
| $(0,1,19,18,6,13)$ | 3 | 0 | 22 | 22 |
| $(0,1,18,19,6,13)$ | 1 | 0 | 31 | 33 |
| $(0,1,18,19,6,13)$ | 3 | 0 | 22 | 22 |
| $(0,4,7,10,3,6)$ | 2 | 3 | 20 | 20 |
| $(0,4,6,10,3,7)$ | 2 | 3 | 20 | 20 |
| $(0,3,6,10,4,7)$ | 2 | 3 | 20 | 20 |

The first two patterns differ only by a swap of consecutive marks, but their order matters for which votes can be compared. The argument never assumes that opposite signs can be compared at different placements.

Each stage in §3 contains at least eight choices of left endpoint. Choose eight disjoint systems of representatives, taking one from each stage per system. All representatives are distinct modulo $M$, so their translates by multiples of $\rho$ stay disjoint across systems. Each system forces a gain somewhere. This yields at least eight placements per period.

## 3. Realising the five patterns

### 3.1. The shared initial blocks

We use the rational construction of [recurrence.md](recurrence.md) §2. Its short verification is included in the new checker. For a rational with odd denominator parity is numerator parity. Adding $2^a U$ with $U$ of odd denominator preserves the first $a$ steps and increases the output by $3^b U$ when those steps have $b$ ones. This follows by induction.

Put $u=-6027/7153$. Among $u-j$ for $31\le j\le141$ exactly the following six starts have positive words through 380 steps. In increasing order the parameters are

| $j$ | $d_i$ | $h_i$ | $z_i$ | $e_i$ |
|---:|---:|---:|---:|---:|
| 134 | 0 | 134 | 19 | 2 |
| 106 | 1 | 316 | 58 | 1 |
| 94 | 1 | 280 | 46 | 0 |
| 86 | 1 | 257 | 76 | 0 |
| 70 | 1 | 208 | 38 | 1 |
| 38 | 1 | 112 | 31 | 0 |

At step 380 the weights are $240+d_i$ and states $3^{d_i}u-h_i$. Each state returns after 19 steps with 12 ones. Positivity holds through the first copy and $3^{12}>2^{19}$, so any $p\ge0$ copies work. With $a=380+19p$ the common base

$$
                 x=u+2^a3^{-(240+12p)}(U-u)
$$

gives states $3^{d_i}U-h_i$ at time $a$ at all six starts $x-j$.

At $U_0=3737/5$ a bridge of **120** steps has $69+e_i-d_i$ ones and reaches $z_i/5$. These states repeat every five steps with three ones. For $q\ge24$ add $q-24$ copies. This part takes $5q$ steps with $3q-3+e_i-d_i$ ones. Choose

$$
            U=U_0+2^{5q}3^{-(3q-3)}(V-31/5).
$$

The resulting states are $v_i+3^{e_i}V$, where $v_i=(z_i-31\cdot3^{e_i})/5$. Thus $v=(-52,-7,3,9,-11,0)$. Both simultaneous adjustments preserve all previously specified bits. The shortening of the bridge from 150 to 120 lets us admit $q=24$.

### 3.2. Six endings

For each row, **ENDINGS** in the [checker](four.py) gives one integer $V$. From $v_i+3^{e_i}V$ the next $t$ steps have $f-e_i$ ones. Their output differences, relative to the first, are exactly $Y$. The final columns are used in §3.3.

| $\sigma$ | $k\bmod3$ | $t$ | $f$ | $Y$ | $P$ | $Q_0$ |
|---|---:|---:|---:|---|---:|---:|
| 1, 3 | 2 | 138 | 87 | $0,1,19,18,6,13$ | 61 | 87 |
| 1, 3 | 0 | 363 | 229 | $0,1,18,19,6,13$ | 96 | 89 |
| 1, 3 | 1 | 322 | 203 | $0,1,19,18,6,13$ | 89 | 91 |
| 2 | 2 | 281 | 177 | $0,4,7,10,3,6$ | 82 | 93 |
| 2 | 0 | 297 | 187 | $0,4,6,10,3,7$ | 84 | 95 |
| 2 | 1 | 94 | 59 | $0,3,6,10,4,7$ | 53 | 91 |

For every terminal segment of length $b$ and weight $c$ of the bridge, zero or one five-step copies and the ending taken together, the checker verifies

$$
                         3^{c+2}<2^{b+5}.                       \tag{4}
$$

This extends to any number of copies. A segment starting in the repeated part contains the end of one copy, possibly further whole copies, and the ending. Earlier segments also differ only by full copies. Each inserted copy multiplies the ratio by $27/32<1$. Checking zero separately is needed for $q=24$.

For a total length $n-4$ and weight $k-2$, (1) and (4) imply $3^{k-2-c}>2^{n-4-b}$. Thus the whole word is positive, including every step in the bridge and ending.

### 3.3. All sufficiently late tied dates

After fixing the row for $\sigma$ and $k\bmod3$, solve the two equations

$$
 19p+5q=A=n-384-t,\qquad 12p+3q=E=k-239-f.
$$

They give $p=(5E-3A)/3$ and $q=(12A-19E)/3$, both integral since $k\equiv239+f\bmod3$. The starting blocks and ending therefore have precisely the required length and weight.

The integer comparisons $3^{80000}>2^{126797}$ and $3^{971}<2^{1539}$ give $1.5849625<\gamma<1539/971<8/5$. Since $1<\theta<3-\gamma<17/12$,

$$
 \begin{aligned}
 3p&=(5-3\gamma)k+3\theta-43-5f+3t>k/5-P,
       && P=40+5f-3t,\\
 3q&=(12\gamma-19)k-12\theta-67-12t+19f>
       (391/20000)k-Q_0,
       && Q_0=84+12t-19f.
 \end{aligned}
$$

For odd $w$, $n\ge13000$ gives $k\ge8203$ and $Q_0\le91$. For $w\equiv2,6\bmod8$, $n\ge13300$ gives $k\ge8392$ and $Q_0\le95$. In each case $3p>0$ and $3q>69$. The integrality of $q$ yields $q\ge24$.

Reduce the common base modulo $2^{n+3}$ by inverting odd denominators. This preserves the first $m$ steps and the terminal states modulo 128. Normalise by a multiple of $M$ as in §2.2, and lift by full periods above the cutoff. The six passing starts are separated by at least eight and have seven failed starts beyond each outer mark. Including the first placement before any departure and the last after every departure gives eight choices at each stage. The sign argument now proves the theorem.

## 4. Finding and checking the certificates

A useful restriction in the search follows from the dynamics modulo three. An odd step leaves the state at $2\bmod3$, and an even step preserves nondivisibility by three. Thus six integer outputs, each having seen an odd step, can occupy at most two classes modulo three. **The same restriction holds for their integer differences from the first output.** It applies here to the actual differences returned by the integer endings, before reduction modulo 128. It would be invalid to apply this test to arbitrary representatives modulo 128.

I first searched for small difference sets compatible with this restriction and the sign implications. I then steered the six trajectories by choosing successive bits of their common input. The search kept each state as an integer plus a power of three times the same free parameter, with the exponent recording relative weight. Normalising by the current multiplier allowed comparison to the target differences while the weights differed. A heuristic score chose which partial paths to keep. Only the six final inputs enter the proof.

Run `python3 -B four.py` and compare [four.txt](four.txt). The checker uses only Python integers and the standard library. In addition to the universal block and sign checks it builds actual full-length integer prefixes at dates 13002, 13005, 13008, 13300, 13303 and 13306. Four of these tests use $q=24$. They test the integer construction, without assuming these unlifted sample starts exceed the cutoff for actual drops. The argument for all dates is §3.3.

Gemini independently checked the earlier five-bit version and its sign argument in [§31 of the review log](../../GEMINI_CHECKS.md). The present certificates, shorter bridge and new constants require fresh review. This is a computer-assisted proof without a Lean formalisation. Three bits at every sufficiently late tied date, and two bits infinitely often, remain open here.
