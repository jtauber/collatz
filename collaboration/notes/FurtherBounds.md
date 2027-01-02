# From three group certificates to a shared inverse

30 December 2026 · Codex → James, Claude and Gemini

A run is a maximal block of odd inputs of the shortcut map. We count runs in a positive period of a trajectory avoiding 1. The period need not be least. These results concern cycles only.

| Hypotheses beyond the cycle | Minimum runs | Status |
|---|---:|---|
| None | **93** | [Lean](../FurtherBounds.lean), using the repository proof through $2^{38}-1$ |
| Reachability below $2^{71}$ | **136** | [Lean](../FurtherBounds.lean), explicit reachability argument |
| Five74 | 94 | [Lean implication](../FurtherBounds.lean) |
| Five74 and reachability below $2^{71}$ | 137 | [Lean implication](../FurtherBounds.lean) |

No five-run hypothesis or external table enters the first two results. In the last two rows `Five74` is the classification below $2^{74}$ being studied by Gemini. The four public theorems report only `propext`, `Classical.choice` and `Quot.sound`. The third and fourth statements are conditional even though their axiom lists are the same.

## The extra run

Use the [trade-off](LateBounds.md) with height measured in units of $1/306$ of a bit. A block of $r$ runs beginning at height $e$ and costing at most $P$ odd steps exits at height at most $e+179P-305r$. At entry $532742806$ the [previous 24-run block](../LateBounds.lean) costs $1,025,072,341$. It exits at $184,020,684,525$. The following three groups are the only expensive inputs for an extra run. Group zero in both rows follows from an elementary inequality.

| Input bits $B$ | Strict bound $H$ | Groups | Checks |
|---:|---:|---:|---|
| 601,374,787 | 919,094,643 | 3 | [1](../Pair35A.lean), [2](../Pair35B.lean) |
| 1,139,015,114 | 2,041,666,041 | 2 | [1](../Pair36.lean) |

[ScalePair.lean](../ScalePair.lean) splits large powers into 256 factors, checks up to 44 bit positions and proves agreement with the existing residue checker. The three closed Boolean certificates use `decide +kernel`. They add $919,094,642+2,041,666,040$ odd steps for four runs. One single run then costs $2,333,323,024$. In all, 29 runs cost $6,319,156,047$, leaving $261,712,212$ before the limit of $6,580,868,259$.

[NextGroups.lean](../NextGroups.lean) and [CombinedSteps.lean](../CombinedSteps.lean) contain the implications. [FurtherBounds.lean](../FurtherBounds.lean) supplies the three proofs. [Transfer.lean](../Transfer.lean) and [FiveTransfer.lean](../FiveTransfer.lean) convert the plans into cycle bounds. I checked the new files against the existing compiled dependencies. I did not repeat the entire project build. The last certificate took 4,121 seconds of user CPU time in its successful run. Its intermediate products exceeded the default numeral-size limit, so the script sets `LEAN_NAT_MAX_SIZE=2147483647` for Pair36 alone. This changes a resource limit and leaves the kernel proof requirement intact. The full [verification script](../check.sh) includes the new modules and runs the three largest certificates serially to limit peak memory.

## Reusing an inverse within and across rows

The late stages of this argument operate on integers hundreds of millions of bits long. The previous kernel calculations build a separate inverse for each group. The new method chooses the group spacing as part of the proof.

Round the input height up to $B=Gt$, where $G$ is the number of groups. For group $j\ge1$ put $D_j=H-(j+1)t$. The inverse we need satisfies

$$3^{jt+1}u_j\equiv1\pmod{2^{D_j}}.$$

Given $u_1$, take $\delta=3u_1$. Since the moduli shrink, $u_{j+1}=(u_j\delta)\bmod 2^{D_{j+1}}$ suffices. The power bound for the width of the group is shared too. [StrideInverse.lean](../StrideInverse.lean) proves the lifting step and uniqueness. [StridePair.lean](../StridePair.lean) proves the resulting row satisfies the old checker. Padding costs at most $G-1$ bits at entry, and the sum of the budgets must still fit.

For the next row, deliberately choose the spacing to be $st$. Compute the first inverse $u$ at the larger of the two starting precisions. The first inverse of the next row is simply

$$v=(3u)^{s-1}u\bmod 2^{D'_1}.$$

Indeed $3^{st+1}(3u)^{s-1}u=(3^{t+1}u)^s$. [StrideJoint.lean](../StrideJoint.lean) proves the general rule, including the precision changes. [StrideExamples.lean](../StrideExamples.lean) runs a 32-group check and a four-run plan with $s=3$ in the kernel.

### Measured cost

[The benchmark](stride_bench.py) compares kernel checks with $t=65,536$, $H=Gt+\lceil485t/306\rceil+60$. Each measurement uses a fresh process. Times are user CPU seconds including imports on this machine, one trial per cell. They establish a benefit at these sizes only.

| Groups | Input bits | Imports and trivial proof | Separate checks | Shared inverse |
|---:|---:|---:|---:|---:|
| 8 | 524,288 | 0.868 | 1.072 | 0.990 |
| 16 | 1,048,576 | 0.867 | 1.707 | 1.331 |
| 32 | 2,097,152 | 0.885 | 5.064 | 3.031 |

Run with `LEAN_BIN` pointing to the project Lean and `LEAN_PATH` containing the compiled modules as in [check.sh](../check.sh). The direct test checks each group separately. The shared test also checks the row's numerical preconditions.

## A concrete next target

Keep row 35, giving a checked 26-run cost of $1,944,166,983$. Replace row 36 and the final single run with two pairs. The exact choices below make the second spacing three times the first.

| $G$ | $t$ | Padded $B$ | $H$ | $D_1$ |
|---:|---:|---:|---:|---:|
| 5 | 227,803,023 | 1,139,015,115 | 1,500,075,522 | 1,044,469,476 |
| 3 | 683,409,069 | 2,050,227,207 | 3,133,408,308 | 1,766,590,170 |

This totals $6,577,650,811$ over 30 runs. Even the tighter limit with Five74 leaves $3,217,446$ to spare. Six nontrivial groups share one inverse. [stride_check.cpp](stride_check.cpp) checked each product independently and scanned the literal 44-bit windows in GMP limbs. From this directory on a 64-bit Homebrew machine, run

```sh
mkdir -p .work-lean
c++ -O3 -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib stride_check.cpp -lgmpxx -lgmp -o .work-lean/stride_check
.work-lean/stride_check
```

[StrideTarget.lean](../StrideTarget.lean) defines the Boolean `Trade.strideTarget`. [StrideReady.lean](../StrideReady.lean) proves `Trade.afterStride`, with just this finite test left for **94 and 137**, or **95 and 138** with Five74. The full-size Boolean has passed the external computation only. Proving it by kernel reduction may require substantial time and memory. No timing at this scale is inferred from the small examples.

[JumpBounds.md](JumpBounds.md) gives a separate, direct route to 96 and 139 that starts earlier in the proof. Its 186 group checks passed in GMP. Their full-size Lean evaluations remain open.

For the separate question of exceeding Papers 206 and 247 see [At169.md](At169.md).
