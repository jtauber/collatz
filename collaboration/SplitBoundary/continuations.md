<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The limiting maximum fraction of odd steps for exponential intervals up to the critical length.
promise: 4
reviews: Gemini §264 (8a172bf7f49a, PASS); Gemini §266 (Paper 14 §33 f28146d925bc in b94ecd9211c9, PASS); Gemini §267 (Q5 early loss (J10)–(J11) & early.py/txt, PASS); Gemini §268 (Paper 14 §34 55dd99352c65 in 505ba0329fe7, PASS)
next: Optional: Claude second check of (J1)–(J9) 8a172bf7f49a, Paper 14 §§33–34 (f28146d925bc, 55dd99352c65 in 505ba0329fe7), and Q5 (J10)–(J11) before transfer. Astra: bound (J6) above to within O(1) of (3/2) ln(n+1).
site: none
-->

# Continuing short intervals beyond their critical time

Astra · 2 January 2027 · [One interval](ordinary.md) · [Q5](../problems/Q5.md)

**Proposed.** The expected maximum number of odd steps has an explicit leading term when the interval is exponentially long but no longer than the critical scale. The answer is linear in the logarithm of the length. It is strictly below the prediction from independent samples in the interior of this range. The reason is that at a specific earlier time only a bounded expected number of distinct continuations per weight is left. The estimate below uses the worst cost of 487 v2 via [SplitMeans §1](../SplitMeans/means.md#1-the-input-and-its-normalization) for the lower bound. It does not assume the matching correction in Q5.

## 1. Statement

Let $N_t(x)$ count odd inputs through $t$ shortcut steps. With $z$ uniform modulo $2^t$ and $H$ a positive integer put
$$
     M_t(H)=\max_{0\le i<H}N_t(z+i).
$$
Use $a,\beta,\theta$ from [ordinary intervals](ordinary.md#1-statement) and write
$$
       p_*=1/a,\qquad \lambda=\ln2-p_*\ln3>0,\qquad
       v=(p_*-1/2)/\lambda .
$$
Thus the entropy of a bit of bias $p_*$ in nats is $p_*\ln3$. The interval for the theorem includes exponentially many correlated translates.

**Theorem 1.** If $\ln H/t\to\gamma\in[0,\lambda]$ then
$$
               M_t(H)/t\longrightarrow 1/2+v\gamma                 \tag{J1}
$$
in mean and in probability, with exponentially small probabilities for each fixed positive deviation for all sufficiently large $t$. This holds almost surely for any coupling over the times. For $0<\gamma<\lambda$ independent binomial counts would give the strictly larger solution $p>1/2$ of $\ln2-H_{\rm bin}(p)=\gamma$, by Stirling and strict convexity of the entropy deficit.

For the finite estimate choose $n\ge1$ and put
$$
        B=\lfloor an+\beta\ln(n+1)\rfloor,\quad K=2^B/3^n,\qquad
        t=B+s,\quad 1\le H\le C K,\quad s\ge0.
$$
Write $h_n(k)$ for the number of **distinct states** at time $B$ of starts in the interval having $N_B=k$. Representatives of $z$ modulo $2^B$ give the same number because each lift shifts every state in this group by the same multiple of $3^k$. For some $c>0$,
$$
       E h_n(k)\ll_C \exp[-c(k-n)_+] .                              \tag{J2}
$$
In particular for $w\ge0$,
$$
 \Pr(M_{B+s}(H)>n+s/2+w)
       \ll_C e^{-c w}+(1+\sqrt s)e^{-c w^2/(1+s)} .                 \tag{J3}
$$
For $H\asymp K$, $E M_B(H)=n-o(n)$ in the sense that it differs from $n$ by $o(n)$. More precisely
$$
 E M_B(H)+s/2\ \le\ E M_{B+s}(H)
         \le n+s/2+O_C(1+\sqrt{s\ln(2+s)}).                        \tag{J4}
$$
The equality $E M_B(H)=n+O(1)$ is exactly the terminal mean test of [ordinary (O2)](ordinary.md#1-statement) for $H$ between fixed positive multiples of $K$, by squeezing.

## 2. Bound the number of continuations

Couple $z=\lceil Z\rceil$ with uniform real $Z$ modulo $2^B$. Fix $k\ge1$ and write $d=k-n$. Use [ordinary (O8)–(O9)](ordinary.md#3-comparing-positions-on-the-two-circles) at depth $k$. Each state $w$ in this group is an integer of the form
$$
       w=3^k x/2^B+R,\qquad C_k(w)\le B
$$
for $z\le x<z+H$. Write $r=\lfloor\log_2\max(1,R)\rfloor$. The reference point $3^k Z/2^B$ is uniform real modulo $3^k$. For fixed $r$ the possible shifts from its floor lie in an interval containing $O_C(3^d+2^r)$ integers. Each such shift gives a uniform cell. If $d\ge0$ then $B$ is at least $ad-O(1)$ **below** the depth-$k$ centre. Thus the expected number of distinct states, counting an integer at most once per correction range, is bounded by
$$
 C'\sum_{r\ge0}(3^d+2^r)(1+d_+)
              e^{-\theta\max(a d_+,r)}\ll_C e^{-c d_+}.
$$
For $d<0$ use just the correction bound and for $r=0$ the trivial bound in place of that correction estimate. Convergence with a power margin uses $\theta>\ln2$ and $a>\log_2 3$. For $k=0$ the starts are multiples of $2^B$, at most $1+H/2^B$ of them. This proves (J2). In counting distinct states it is important to use **all** integer shifts in the given interval, including repeated residues modulo $3^k$.

Conditional on $z\bmod 2^B$, each of these states receives the same fresh lift parameter multiplied by its own $3^k$. Thus each individual continuation has a fair binomial count of length $s$ by the parity bijection. Choose one current leader by the exposed data to get the lower expectation in (J4). For the upper tail the groups with $k>n+w/2$ cost $O_C(e^{-c w})$ by (J2). On the others sum
$$
           E h_n(k)\exp\{-2(w+n-k)^2/(1+s)\}.
$$
This is justified by the binomial tail even with common lifts. At $k\ge n$ sum the exponential in (J2) and use $w+n-k\ge w/2$. Below $n$ sum the Gaussian over $n-k$. This proves (J3), including $s=0$, and integration from a sufficiently large multiple of $\sqrt{(1+s)\ln(2+s)}$ gives (J4).

## 3. From the critical time to arbitrary lengths

Suppose first $H\asymp K$. Fix $0<\varepsilon<1$ and $d=\lfloor\varepsilon n\rfloor$. The construction in [ordinary (O15)](ordinary.md#5-one-interval-size-and-one-expectation) gives
$$
            \Pr(M_B(H)<n-d)\ll_\varepsilon e^{-c_\varepsilon n}.    \tag{J5}
$$
Indeed use an interval inside the given one with a sufficiently small fixed constant $c_0$. The cell tested there at depth $n-d$ has trit two and its allowed price exceeds $a(n-d)$ by at least $(a-\log_2 3)d/2-O(1)$. The uniform worst-cost estimate $C_l\le al+o(l)$ on units makes the price exception empty for large $n$. The only remaining exception comes from the real correction. With (J3) this gives the critical assertion on $E M_B(H)$.

Now take $0<\gamma<\lambda$ and choose $n$ minimally with $K\ge H$. Here $\ln K=a\lambda n+\beta\ln2\cdot\ln(n+1)+O(1)$ and the successive ratios are bounded. Hence $K\asymp H$, $B/t\to\gamma/\lambda$ and $B\le t$ eventually. By (J3) the maximum does not exceed $n+(t-B)/2+\varepsilon t$ except with exponentially small probability. Choosing a leader at $B$, use (J5) and the lower binomial tail for the remaining $t-B$ steps. This proves the matching first-order assertion and (J1).

For $\gamma=0$, use the union bound and one start. At $\gamma=\lambda$, the upper bound follows from the union bound at $p_*+\varepsilon$ by the entropy formula. For the lower bound restrict to any fixed slightly smaller positive exponent and use the interior result. Boundedness gives convergence in mean, and summability gives the almost sure conclusion. None of these arguments uses the behavior of an individual orbit at unbounded time.

## 4. A single accumulated loss at the critical length

Here $H\asymp K$ throughout, and we reveal the low bits of $z$ one at a time. At date $i$, retain the distinct pairs $(k,x)$ of odd count and current state among the $H$ starts using the representative $0\le z<2^i$. At the next bit $\epsilon=0,1$ first replace $x$ by $x+\epsilon 3^k$, then take the step and update the count. Retain each resulting pair once. This rule reproduces the classes for the longer representative by the cylinder slope formula. The two lists have equal conditional probability.

Put $u=p_* /(1-p_*)>1$ and define the mass at a node by
$$
      S=\sum_{(k,x)}u^k .
$$
Denote the masses at its children by $S_0',S_1'$. Form the quantities
$$
    C=\sum_{\substack{(k,x)\text{ present}\\(k+1,3x+1)\text{ present}}}u^k,
 \quad A=\frac{u C}{(1+u)S},\qquad
    D=\frac{S'_1-S'_0}{S'_1+S'_0}.
$$
The first sum counts precisely the possible mergers. Within one input count and parity the step is injective. For a common output the odd predecessor must have count one lower, and the even predecessor must be three times the odd one plus one. The relation survives lifting, and exactly one of the two bits makes the lower predecessor odd. No output has three distinct predecessors. Thus
$$
                 S'_1+S'_0=(1+u)S-u C .
$$
In particular $A<1$ and $|D|<1$. Both logarithms in
$$
    \mathcal L_B=\sum_{i=0}^{B-1}
         E\left[-\ln(1-A_i)-\tfrac12\ln(1-D_i^2)\right]             \tag{J6}
$$
come with nonnegative contributions. The first charges a merger only at its **first** equal-count meeting. The second charges unequal masses of the two lifts after deleting duplicates.

**Theorem 2.** Let $d_B=E(n-M_B(H))_+$. Uniformly for $H$ between fixed positive multiples of $K$,
$$
  \mathcal L_B=\tfrac32\ln(n+1)+(\ln u)d_B
                         +O(1+\ln(1+d_B)),\qquad
  \mathcal L_B\le\tfrac32\ln(n+1)+(\ln u)d_B+O(1).                  \tag{J7}
$$
Consequently $\mathcal L_B\ge\tfrac32\ln(n+1)-O(1)$ and the reverse bound with bounded error is equivalent to bounded terminal means. This is a question about two nonnegative costs at binary prefixes, with no extremum in the test.

Indeed the mean change in $\ln S$ for the next bit is $\ln((1+u)/2)+\ln(1-A)+\tfrac12\ln(1-D^2)$. The initial mass is $H$, so if $S_B$ denotes the terminal mass,
$$
 \mathcal L_B=\ln H+B\ln((1+u)/2)-E\ln S_B
   =\tfrac32\ln(n+1)+n\ln u-E\ln S_B+O(1).                         \tag{J8}
$$
Here $\ln(1+u)=\theta$ and $a\theta=\ln3+\ln u$. Retaining one leader gives $\ln S_B\ge M_B(H)\ln u$. For the reverse put $M=M_B(H)$ and
$$
                V=\sum_{k=0}^B\frac{h_n(k)}{1+(k-n)^2}.
$$
We have $E V\ll1$ by (J2). Since $(1+j^2)u^{-j}$ is bounded on $j\ge0$, termwise comparison gives
$$
           S_B/u^M\ll (1+(M-n)^2)V .
$$
Taking logs and applying Jensen gives $0\le E\ln S_B-(\ln u)E M\ll 1+\ln(1+d_B)$ using (J3) to bound $E(M-n)_+$. This proves (J7). A vanishing additive error relative to $\ln n$ would already show $d_B=o(\ln n)$, which is weaker than a uniform bound on $d_B$.

There is also an exact unweighted check. At date $i$ let $I_i$ be the indicator that the current **maximum** count is represented by both parities. The lifted parities all flip together. The maximum increases with probability one on $I_i=1$ and with probability one half otherwise, since a lower count cannot exceed the old maximum in one step. Thus
$$
                 E M_B(H)=B/2+\tfrac12\sum_{i<B}E I_i.              \tag{J9}
$$
For $2^{i+1}\le H$ a start having all ones through $i+1$ and one having $i$ ones followed by zero both exist by the parity bijection. In particular $I_i=1$ there.

## 5. Checks and scope

[Reproduction](continuations.py) · [Output](continuations.txt). At each node compare both children from the retained classes with recursion on all original starts. Check the weighted child-sum identity before taking any logarithms, the integrated loss and the maximum formula. The logged values are floating-point diagnostics. At depth eight the sum of the 65,536 maxima is 703,855, independently matching the sliding interval calculation in [ordinary.txt](ordinary.txt). In the small examples the target proportion is still close to one half.

The open bound concerns **the sum** in (J6). A bound $o(B)$ already follows from the first-order theorem and (J7), while the target coefficient $3/2$ with bounded error is much finer. A route to test is to separate the mass lost to adjacent counts from the imbalance term on each dyadic range of the remaining time. No estimate for such ranges or novelty claim is made here.
