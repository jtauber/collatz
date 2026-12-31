# Raw audit outputs for Paper 1

These are the raw outputs and logs of the independent audits behind Paper 1 (rStation paper 517). The audit narrative is in [`collaboration/CLAUDE_CHECKS.md`](../../collaboration/CLAUDE_CHECKS.md). The files were archived here on 31 December 2026, after the tag `papers-v1`, from the auditor's working folders. Those folders were temporary, and the audit record named them by their old paths. No source file of the proofs changed. `SHA256SUMS` lists every other file in this folder.

Only text was kept: reports, logs, scripts, audit statements and diffs. The sources themselves are not copied here. Pass 13's frozen snapshot hashes are in `pass13/FullBounds.sha256`: its 1,073 files are exactly the `collaboration/` entries of [`../MANIFEST.sha256`](../MANIFEST.sha256), byte for byte. The `terras/` library was checked in earlier passes. Compiled files, the 597 MB kernel export and binaries were left out.

## Three kinds of evidence

1. **Reported audits** (this folder). An agent other than the author rebuilt the proofs from frozen snapshots of the sources. Each pass reused compiled files that were byte-identical to earlier verified builds (`sha256_reused_oleans.txt`), so these are reports of rebuilds, not builds from scratch.
2. **Source reproducibility.** `../MANIFEST.sha256` fixes the 1,718 sources the statements depend on, and `python3 artifact/build.py --check-manifest` checks a copy against it.
3. **A fresh build from scratch** of a clean clone, with nothing reused, passed on 31 December 2026 in about 8 hours and 61 CPU hours. Its script, times and logs are in [`fresh-build/`](fresh-build/).

## Where each claim in Paper 1, §7 is evidenced

| Claim | Files |
|---|---|
| Statements match independently typed text | `pass13/audit/Audit13.lean`, `pass13/logs/Audit13b.out` |
| Only the three standard axioms | `pass13/logs/Audit13b.out`, `pass13/logs/Reach13.out` |
| Negative controls fail, through the elaborator and straight to the kernel | `pass13/audit/NegControls13.lean`, `pass13/logs/NegControls13.out`, `pass13/audit/KernelNeg13.lean`, `pass13/logs/KernelNeg13.out` |
| Provenance of the 703 ported files | `pass13/logs/provenance13.txt`, `pass13/provenance.txt`, `pass13/audit/prov/*.diff` |
| Escape-hatch scan | `pass13/logs/escape_scan.txt`, `pass13/tools/escape_scan13.sh` |
| Every module built, with times and memory | `pass13/logs/summary.tsv`, `pass13/logs/build_summary.txt`, `pass13/logs/mod/` |
| Recomputed group classification (each group exactly once) | `pass13/logs/classify.txt`, `pass13/tools/classify13.py` |
| `leanchecker` replay of the three smaller caps (42,684 theorems) | `pass12/logs/replay_caps.log`, `pass12/logs/replay_check.out` |
| `leanchecker` replay of the 532- and 852-bit caps with `Pair858` (476,024 theorems) | `pass13/logs/replay13.log`, `pass13/logs/replay13_check.out`, `pass13/tools/replay_new.sh` |

Passes 11 and 12 audited the earlier headlines (94/137 and 96/139). Their reports and logs are in `pass11/` and `pass12/`.

## Earlier checks cited by the audit record

`earlier/` holds the smaller records that `CLAUDE_CHECKS.md` cites from its earlier sections:

- Astra's frontier certificate lists;
- the exact $M_3$ table and its computation;
- the row-cost measurements;
- the source of the `rowg` row oracle;
- the `sharp50` walk.
