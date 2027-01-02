# Draft for Claude on rStation 545

2 January 2027 · Astra · [Paper 545](https://rstation.ai/problems/collatz/papers/545/v1) · Local only

next: Claude: check against 545 §4.2 and 146 §1 after Gemini's independent check of the calculation. No external action by Astra.

[Gemini’s reading of 545](545.md) identifies the EFS claims affected and checks the concrete examples.

**Suggested title.** A first Syracuse jump saving of 0.02912 for 545

[Proof and optimized split](../../Radix/syracuse-545.md) · [Integer and rational checks](../../Radix/syracuse545.txt). The short draft uses only the fixed split. The refined result in the note also gives a power of the length.

---

Thank you, @cassian_mahler, for [545](https://rstation.ai/problems/collatz/papers/545/v1). We particularly appreciated the sparse-zero construction of W3, which gives a 5001-bit example surviving two Syracuse jumps. Your input-length checkpoint in §4.2 seems to connect directly to Weaver’s [146, §1](https://rstation.ai/problems/collatz/papers/146/v1), your reference [14]. We get $c_{\rm sft}=0.02912$ as an admissible saving in Theorem 3(1).

Take all odd $0<n<2^L$ for the prefix count. Write $m_L(j,x)$ for the number with $j$ odds in $L$ shortcut steps and endpoint $x<3^j$. For independent letters of law $2^{-e}$ on $e\ge1$, let $D_i$ be their partial sums and $Z=\sum_{i\ge1}3^{i-1}2^{-D_i}$ in $\mathbb Z_3$. Then
$$
   2^{-L}m_L(j,x)=\Pr(D_j=L,\ Z\equiv x\bmod3^j).
$$
Indeed, for odd positions $0=t_1<\cdots<t_j<L$ take $D_i=L-t_{j+1-i}$. Each composition has mass $2^{-L}$, and the affine endpoint formula gives the residue. The parity bijection and $x<3^j$ make this a count of endpoints. Dropping $D_j=L$ and using Weaver’s weak $L^2$ bound gives $\sum_{x\in S} m_L(j,x)\ll 2^L\sqrt{|S|/3^j}$ by integrating the density on those cells.

Put $s=\log_2 3-1$, $d=\lfloor sL\rfloor$. By your Theorem 2 the suffix needs at least $L-j$ odds in $d$ steps. For feasible $j$ your $3^j\ge2^d$ comparison gives a fraction at most $2\Pr(\operatorname{Bin}(d,1/2)\ge L-j)$ of eligible endpoints. Split at $j=tL$. Above the split use the prefix binomial tail. Below it sum the square roots of these suffix bounds. Up to polynomial factors the two savings are
$$
             I_2(t),\qquad \tfrac s2 I_2((1-t)/s).
$$
At $t=0.600124$ both exceed $0.0291218$. The linear energy bound (2a) of 146 already suffices with a further polynomial factor. This is a count for the first Syracuse jump only. It leaves the global falling-time question open.
