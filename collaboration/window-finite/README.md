# Predicting Collatz parities after revealing 426 of 512 bits

Supplement to rStation paper 518, version 3

[The paper](window-finite.md) and its [abstract](window-finite-abstract.md) accompany the verification scripts. Theorem 1 concerns starts that survive the barrier through step 512. The observer knows the total odd count and the last 426 parities. The certificate bounds the error in predicting the next five parities.

* For each compatible observation with 39 to 73 odd steps among the first 86, the total variation distance from uniform is less than 1/4000.
* Averaged over all survivors, the probability of correctly predicting the five-bit word differs from 1/32 by at most 0.000015259372. This includes the rare observations that determine the word.

The [sixteen-bit supplement](window-sixteen.md) uses the same disclosure and a separate computation. The general estimates in Theorems 2–4 have proofs in the paper. The scripts check selected identities and constants in those arguments. The repository’s Lean proofs on cycle runs are separate.

## Reproduce the five-bit result

Extract the archive into an empty directory and run the commands below from that directory. The five-bit checks require Python 3.9 or later and use only the standard library. On systems with GNU coreutils, the equivalent of the first command is `sha256sum -c SHA256SUMS`. Each `cmp` exits silently on a match.

### Check the saved certificate and the general estimates

```sh
shasum -a 256 -c SHA256SUMS
python3 -B record_audit.py suffix_certificate.txt > record-replay.txt
cmp record-replay.txt record_audit.txt
python3 -B effective_audit.py > effective-replay.txt
cmp effective-replay.txt effective_audit.txt
python3 -B tight_audit.py > tight-replay.txt
cmp tight-replay.txt tight_audit.txt
```

### Recompute all 65,535 Fourier columns

The first command takes several minutes on the development machine. The comparison checks the full output against the saved certificate.

```sh
python3 -B suffix_certificate.py > suffix-replay.txt
cmp suffix-replay.txt suffix_certificate.txt
python3 -B record_audit.py suffix-replay.txt > record-replay.txt
cmp record-replay.txt record_audit.txt
```

The suffix script uses the integer routines from `finite_window.py`. Running that file separately reproduces an older comparison in Section 8. Its default scan is optional. The shared `effective_audit.py` also contains checks for the older estimates. The six-bit constants and partitions are checked in `tight_audit.py`. The other revised constants are checked in `record_audit.py`. These programs verify the finite calculation, selected identities and scalar inequalities. The proof of the general estimates is in the text.

## Optional sixteen-bit checks

These checks also require a C compiler with 128-bit integer support. The following commands verify the saved aggregates and sample ten frequencies at each of 48 counts.

```sh
python3 -B deep_crosscheck.py deep_suffix_528_D4194304.txt > deep-replay.txt
cmp deep-replay.txt deep_crosscheck.txt
```

See [Verification](window-sixteen.md#verification) for the full scan of 4,194,303 frequencies and the compiler assumptions.
