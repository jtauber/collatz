# Maximum ancestor gain and first exits in the Collatz graph

## Reproduction

Use Python 3.10 or later with the standard library. Run these commands from the directory containing this file. The programs require no network access or input data. They run sequentially on one core. Keep `exits.py` and `scales.py` in the same directory.

~~~sh
set -e
shasum -a 256 -c SHA256SUMS
for name in moments records exits scales
do
    python3 -I -B "$name.py" > "$name.replay"
    diff -u "$name.txt" "$name.replay"
done
~~~

On systems with GNU coreutils, `sha256sum -c SHA256SUMS` also works. The supplied transcripts were generated with Python 3.14.6. A successful run of each program ends in `PASS`. No optimisation flag should be used, since the finite tests use assertions.

## What to check

| Program | Section | Check |
|---|---|---|
| `moments.py` | 2.2 | Propagate each strict record to the next ternary depth. Each row gives the depth, number of new records, exact increment in the second moment and an upper bound in billionths for its ratio to the limiting drift factor. |
| `records.py` | 3.2–3.3 | Recover suffix restrictions on competing words. Cover the admissible intervals using integer bounds for the quadratic. Enclose the logarithms by rational series and check both terms of the final lower bound. |
| `exits.py` | 7 | Compare forward and reverse first exits, propagate eligible roots through mergers, check the occupation decomposition, enclose the integral and bound unused root weights. |
| `scales.py` | 8 | Compare the short list with the union of inverse congruence classes. Compare the lengths of those classes in the Haar model with a separate recursion. Compute distances by ranks and again by counts above each level. |

The upper and lower bounds on $C$ use only integer and rational comparisons. The two suffix calculations check all 329,026 candidate restrictions, including those in residues that the main calculation can reject at once. The first uses $q$ and consumes low bits at every step. The second keeps the initial residue of $Z=q+1$ and reconstructs each preceding value as $(3^t Z-A)/D$. It reads the cumulative power of two from the full numerator at the original precision.

In both calculations, stopping at the last available bit gives necessary inequalities for the unknown final letter. The interval cover needs only these inequalities. In `records.py` the ceiling printed for each cover rounds upwards. The two final reciprocals round down. The proof uses the smaller lower bound. In `moments.py` the last comparison uses a lower bound for $\log(729/256)/3$.

The depth-12 enclosure for $B$ uses $H\le2$. The separate line labelled `using 178` assumes the external bound for $H$ cited in §7.3. The survival calculation bounds a possible excess under a supplied verification threshold. It does not check reachability below that threshold. These inequalities are checked before rounding for display.

The remaining decimal tables are diagnostic. The occupation examples in §7.6 run until a repeated odd vertex, with a guard that would abort rather than assume convergence. The finite comparisons in §8 test the identities and error bounds on the selected caps. They cannot establish an asymptotic result or rule out an unbounded orbit.
