# Musson: mmusson/collatz's measure, vendored

These files are taken from [mmusson/collatz](https://github.com/mmusson/collatz) at commit
`f4f7e3d`, by Michael Musson, under the Apache License 2.0 (copy in [LICENSE](LICENSE)). They
prove

```lean
theorem Collatz.gap_all59 {k L : ℕ} (hk : 0 < k) (h3 : 3^k < 2^L) :
    2^L ≤ 2^172 * k^58 * (2^L - 3^k)
```

an effective lower bound for `2^L − 3^k`, which `Cycles/Measure.lean` uses in place of Rhin's
bound (it is `Cycles.MeasureHyp` word for word). It has two halves:

- **k < 2^167**: the continued fraction of log₂ 3, followed with certified brackets for
  `3^q / 2^p` for 102 steps (`FareyBigCore`, `FareyBigChain`), gives `2^L ≤ 2^170 (2^L − 3^k)`
  for every `k < K1big ≈ 3.15·10⁵⁰` (`FareyBig`, through the Farey-neighbour lemma of `Farey`).
- **k ≥ 2^167**: Padé approximants (Hata/Rhin type, `PadeArith` … `PadeLower`), with a
  Chebyshev-type bound `lcm(1, …, N) ≤ 2^37 (7/2)^N` (`LcmBound`, `LcmCheb`), give the
  irrationality measure `|log 3/log 2 − p/q| ≥ q^−59` for `q ≥ 2^167` (`SignSplit`,
  `SignSplitR`, `TypeIITransfer`, `PadeCheb`), and from it `2^L ≤ 4 k^58 (2^L − 3^k)`
  (`IrrMeasure`). `Gap59` joins the two halves.

## What was changed

Upstream these files sit in a larger project, and several of them also prove results about
Collatz cycles, which import that project's cycle modules (about 12,500 lines in all). Here:

- modules are renamed `X` → `Musson.X`;
- declarations about Collatz cycles are removed, with the imports of cycle modules and
  `open CollatzProof`; what remains is the measure and what it needs;
- `LinForm.lean` keeps only the definition `LinFormHyp` (from upstream
  `papers-lean/laurent-mignotte-nesterenko-1995/LinForm.lean`), and `Gap59.lean` only
  `gap_all59` (from `CycleLenPoly59.lean`);
- edits for Mathlib v4.38.0-rc2 (upstream uses v4.34.0-rc2), listed in `PORT` in
  [vendor.py](vendor.py).

Each file keeps its copyright header and has a notice of these changes below it.
[vendor.py](vendor.py) redoes the whole copy from an upstream checkout:

```bash
python3 Musson/vendor.py /path/to/mmusson-collatz
```

| file | upstream | kept |
|---|---|---|
| `Farey` | `eliahou-1993/Farey.lean` | `farey_bound`, `farey_gap`, `GapBelow`, `gapBelow_of_farey` |
| `FareyBigCore`, `FareyBigChain` | `eliahou-1993/` | all |
| `FareyBig` | `eliahou-1993/FareyBig.lean` | `two_pow_lt_of_br_half`, `K1big`, `gapBelow_K1big` |
| `LinForm` | `laurent-mignotte-nesterenko-1995/LinForm.lean` | `LinFormHyp` |
| `IrrMeasure` | `irrationality-measure-log2-3/IrrMeasure.lean` | `IrrMeasHyp`, `linFormHyp_of_irrMeas`, `linFormHyp_mono_c`, `linFormHyp_mono_K` |
| `TypeIITransfer`, `SignSplit` | `irrationality-measure-log2-3/` | all but the last section (cycles with two runs) |
| `SignSplitR`, `Pade*`, `LcmBound`, `LcmCheb` | `irrationality-measure-log2-3/` | all |
| `Gap59` | `irrationality-measure-log2-3/CycleLenPoly59.lean` | `gap_all59` |
