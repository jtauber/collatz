### 48. Charging the exception to earlier reached cells

The error in §47 is a free probability. We can put a factor of earlier reached mass in front of this bound by looking at just the final $s$ bits of a suitably chosen pair. This will give a test on short blocks of depths. Throughout this section $p=p_*$ and $r=1-p$.

At each length, weight and cell choose the least binary word in lexicographic order read from the final bit to the initial bit, with $0<1$. In each cell counted by $d_j(t)$ choose the least word of each final bit separately. Call this the canonical pair. Each proper prefix of either word is least in its own cell. Indeed, appending bit $e$ carries $y$ at weight $k$ to $(3^e y+e)/2$ modulo $3^{k+e}$. Improving the prefix would preserve the final cell and bit and improve the whole word.

Recall from §§36–37 and 43 that
$$
 M_t=\sum_{j\ge t}p^t r^{j-t}R_j(t),\qquad
 b_t=M_{t-1}-M_t=\frac1p\sum_{j\ge t}p^t r^{j-t}d_j(t).
$$
For $1\le s\le t$ let $b_t[s]$ count just the cells for which the canonical pair passes the tests of §47 on the final $s$ bits, using all suffix lengths between $\sqrt s$ and $s$ with a fixed tolerance in the partition test. This is a local test. Write $B_t^\circ$ as in §47 for the global test, which also restricts the binary time and uses every opposite-final pair.

**Proposition IV.43.** For some $C,c>0$,
$$
            0\le b_t-b_t[s]\le C e^{-c\ln^2 s} M_{t-s}.
$$
Put $h_s=(\ln s)^{1/3}$. Consider the following hypothesis for all sufficiently large dyadic integers $s$ and all multiples $i$ of $s$.
$$
 i\ge s h_s,\qquad M_{i-s}\le e^{h_s} M_i
 \quad\Longrightarrow\quad
 \sum_{t=i+1}^{i+s} b_t[s]\le (1-e^{-h_s/3})M_i .
$$
Under this hypothesis
$$
 \ln(M_{\lfloor n/2\rfloor}/M_n)=O((\ln n)^{2/3}),\qquad
 -\ln M_n=O((\ln n)^{5/3}).
$$
Together with the retained bound of §43, using the global test of §47, this gives positive critical mass and positive coverage at $\lfloor d_n\rfloor$. Conversely positive critical mass implies the short-block hypothesis.

**Proof.** Fix a word $w$ of length $s$ and weight $h$. In cells counted by $d_j(t)$ let $d_j(t;w)$ count those where the canonical arm of the specified last bit ends in $w$. The preceding prefix cell and $w$ determine the final cell. Thus
$$
 d_j(t;w)\le R_{j-s}(t-h),\qquad
 \sum_{j\ge t}p^t r^{j-t}d_j(t;w)
       \le p^h r^{s-h}M_{t-h}\le p^h r^{s-h}M_{t-s}.
$$

In §47 run the proof on the final $s$ bits. There is a set of individual $s$-bit words of free probability $O(e^{-c\ln^2 s})$ containing at least one of the two words in any failure. Indeed the interval and prefix bounds are single-arm events. For the first equal cut the reverse mask argument sums over all orientations from the terminal zero differences, allowing unequal initial counts. After that cut the recursive estimate projects exceptional ordered pairs onto their first arm, and the forward observation test uses unrestricted first-arm bits. The upper cutoff and partition estimates count the possible first-arm words given the two local weights and the integer $g'$ of §47, summed over these parameters. Include the same events with the roles reversed. None of these sets requires any external prefix. Sum the preceding display over this exceptional set and include $1/p$ to get the relative bound.

On a tested block the omitted loss is at most $Cs e^{-c\ln^2 s+h_s}M_i$. The hypothesis therefore gives
$$
                        M_i/M_{i+s}\le e^{h_s/2}
$$
for large $s$. To start the argument use $\ln M_i=o(i)$. Indeed by [3, Theorem 5], with the attribution there to Alex Skryl for optimal cost and Anthony Garcia-Labiad [10] for exact totals, all units are reached at some $j=ai+o(i)$, and $3pr^{a-1}=1$. Taking that term in $M_i$ gives the lower bound. At one fixed large dyadic size there must be a qualifying multiple, since otherwise iteration gives exponential decay. The displayed conclusion implies eligibility at every subsequent multiple.

If this propagation starts at $i_s$, take the first multiple $i_{2s}$ of $2s$ at least $\max(i_s+2s,2s h_{2s})$. The previous two intervals obey the displayed bound, giving eligibility at the new size. Since
$$
      i_{2s}/(2s)\le\max(i_s/(2s)+1,h_{2s})+1,
$$
we have $i_s/s\le h_s+O(1)$ along these scales. The largest dyadic $s\le n/(8h_n)$ covers the interval from $\lfloor n/2\rfloor$ to $n$ by $O(h_n)$ aligned blocks after $i_s$. Monotonicity now gives the first logarithmic estimate and summing over dyadic lengths gives the second.

The error in §47 is consequently $o(M_{t-1}/t)$. The global retained bound therefore implies the full estimate in §43 and gives both positivity conclusions. Conversely, if $\sqrt n M_n$ has a positive limit then $M_{i+s}/M_i\to1$ uniformly for $i\ge s h_s$, proving the hypothesis by telescoping. This proves the proposition.

In particular, under the retained bound with constant $K$, failure of coverage requires arbitrarily large tested blocks losing at least $(1-e^{-h_s/3}-K/h_s)M_i$ to **locally regular but globally discarded** cells. Indeed the global retained contribution is at most $K s M_i/i$. A time outside the global window also counts as a discard.

**A weaker test for the critical mass alone.** In addition to the short-block hypothesis suppose that for some $0<\delta<1/2$ and all large dyadic $n$,
$$
 \sum_{t=n+1}^{2n}\sum_u(at-u)_+ B_t^\circ(u)
                               \ll n^{1/2-\delta}M_n .
$$
Then $L>0$. By the logarithmic estimates this bound passes to $B_t$. Dropping the losses for the last half of the steps gives $\sup_u G_n(u)\ll M_{\lfloor n/2\rfloor}/\sqrt n\le n^{-1/2+o(1)}M_n$ by the geometric local bound. Above $an+(\ln n)^2$ both mass and absolute first moment are $o(M_n)$ by the exponential tilt. For any $0<\epsilon<\delta$ the strip from $an-n^{1/2-\epsilon}$ up to $an+(\ln n)^2$ has mass $o(M_n)$ by the supremum bound. Hence $L_n=\sum_u(an-u)G_n(u)\gg n^{1/2-\epsilon}M_n$, since the negative contribution has magnitude at most $((\ln n)^2+o(1))M_n$. The loss identity gives $L_{2n}\ge(1-O(n^{\epsilon-\delta}))L_n$. Iterating from a sufficiently large index proves the claim. The short-block and weighted bounds remain open, as does amplification to an exponential upper tail.
