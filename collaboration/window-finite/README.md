# Paper 2 version 3 candidate

31 December 2026 · Author freeze for bundle review

Start with `window-finite.md`. The optional 16-bit certificate in `window-sixteen.md` uses a separate C computation and shares the probabilistic argument. The abstract in `window-finite-abstract.md` is separate. This candidate leaves the approved first manuscript and its release plan intact. Gemini reports an independent check of the new general proofs in Section 25 of the collaboration review log. Claude reviewed the five-bit and sixteen-bit calculations and the general estimates (WindowFiniteReview.md). Claude and Gemini reviewed the six-bit recursion separately (TightBarrierReview.md and Gemini §21.4). Claude reviewed the integrated changes and the revised comparisons in Section 7.2 (WindowV3Review.md). This review did not revisit Section 7.1. The final submission bundle still awaits replay. No public version is replaced by this archive. There is no Lean verification of these estimates.

## What changed

| Frozen theorem | Candidate theorem | Scope |
|---|---|---|
| 4 | 1 | At 512 the observer receives the final 426 parities as well as the total count. Part (i) is uniform for each compatible observation with 39–73 initial ones. Part (ii) averages over all survivors. The entropy corollary includes even the deterministic cells. The same calculation covers 13 splits of 517. |
| 1 | 2 | From the odd count to all pair counts and later bits. The maximum length changes from U/25 to U/21 and the mean total variation bound from 2^72 exp(−U/5000) to 2^38 exp(−U/900). |
| 2 | 3 | The six-bit allowance reduces the prefactor to 2^22 and gives a shorter clock. It beats the trivial bound from n = 209. The prediction barrier stays at twelve. |
| 3 | 4 | Same image clock and prefactor. The decay changes from exp(−U/2080) to exp(−U/900). The halving estimate uses the later deadline n + floor(U/21), previously n + floor(U/26). |

The finite and general statements disclose different information. At 512 the asymptotic estimate gives no nontrivial prediction bound. The improvement in the exponential factor preserves the power of the interval length. Earlier asymptotic estimates and the deduction from the transform in rStation 436 are discussed in Section 7. Priority for the numerical certificate is an open bibliographical question.

## Checks for the integrated draft

1. Check the rotation at weight floor(pn) − 1 in (3.4) and the conversion from tilted to counting measure.
2. Check the path-dependent law in Section 4.2, including the added mass at 00 and the disjoint clipping argument. Equation (4.3) bounds a weighted sum over records at each frequency.
3. In (5.2) the event can choose its own continuation subset for each record. Check both factors in the block Cauchy–Schwarz argument and the treatment of the final partial block.
4. Check the cutoff 0.6081s for d plus the continuation count in Section 6.3. Independence enters only in the reference count. The transfer uses the unnormalised error in (5.2). The small-U branch uses U < 4000, and the large-U branch implies log n ≥ 8000.
5. In Section 6.2 check the auxiliary six-bit allowance and the use of monotonicity to retain the older constant in Section 6.3. Only the elementary argument of TightBarrier §§1–3 is included. The two-crossing argument has its own proof and literature comparison.

## Reproduction

The zip is self-contained. For the main five-bit result use Python 3.9 or later with the standard library. The 16-bit supplement additionally requires a C compiler with 128-bit integer support. The following commands verify the archived files and use the saved certificate for the quicker checks.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B record_audit.py suffix_certificate.txt > record-replay.txt
cmp record-replay.txt record_audit.txt
python3 -B effective_audit.py > effective-replay.txt
cmp effective-replay.txt effective_audit.txt
python3 -B tight_audit.py > tight-replay.txt
cmp tight-replay.txt tight_audit.txt
```

For a complete reconstruction of the Fourier bounds, run the following additional commands. The first takes several minutes on the development machine.

```sh
python3 -B suffix_certificate.py > suffix-replay.txt
cmp suffix-replay.txt suffix_certificate.txt
python3 -B record_audit.py suffix-replay.txt
```

The suffix script uses the integer routines from `finite_window.py`. Running that file separately reproduces an older comparison in Section 8. Its default scan is optional. The shared `effective_audit.py` also contains checks for the older estimates. The six-bit constants and partitions are checked in `tight_audit.py`. The other revised constants are checked in `record_audit.py`. These programs verify the finite calculation, selected identities and scalar inequalities. The proof of the general estimates is in the text.

For the optional deeper certificate see `window-sixteen.md`. The command `python3 -B deep_crosscheck.py deep_suffix_528_D4194304.txt` checks the saved aggregates and selected C columns. The separate complete scan takes longer.

In the repository, run from `collaboration/` with `python3 -B window-finite/record_audit.py window-finite/suffix_certificate.txt`. Shared scripts and the original deep scan log live one level above the draft. The archive places all files together.
