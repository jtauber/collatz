# Differential Sharded Kernel Replay (`collaboration/DiffReplay/`)

Canonical index-independent Merkle-DAG diff and differential sharded verifier for Lean `v4.38.0-rc2` `leanexport` NDJSON exports (format 3.2.0).

> **Scope & Status:** Lives in its own standalone folder so `collaboration/ShardedReplay/` remains completely frozen while pass 16 uses it. Uses `collaboration/ShardedReplay/checker/.lake/build/bin/sharded-checker` read-only and requires zero edits to any Lean file or toolchain binary. Pure Python stdlib (`< 1.5 GB` peak RAM even on 2.5–3.0 GB exports). **All 13/13 positive & adversarial negative-control self-tests PASS.**

## Contents

| File | Role |
|---|---|
| `export_diff.py` | `export_diff.py OLD NEW`: single-pass streaming canonical Merkle-DAG SHA-256 hasher and diff (`--out-list`, `--out-json`, `--stats`, `--always-kahn`). Produces 32-byte structural hashes per declaration completely independent of `in`/`il`/`ie` index numbering and file declaration ordering (with exact Kahn topological fallback when non-self forward references occur), and lists every theorem of `NEW` that `OLD` does not hold with an identical Merkle-DAG hash (`human\t["Foo","bar"]` format). |
| `verify_diff.py` | Standalone independent differential verifier (`--old-export`, `--old-manifest`/`--old-shard`, `--new-export`, `--new-manifest`/`--new-shard`, `--require-decl`, `--always-kahn`). Re-verifies `OLD` completely from scratch (export integrity, standard axioms + pinned shapes, acyclicity, cryptographic `START` bindings, 100% theorem coverage), audits `NEW` completely (export integrity, standard axioms + pinned shapes, zero dangling/unsafe refs, `--require-decl`, full acyclicity), computes exact Merkle-DAG equality between `OLD` and `NEW`, and requires every fresh/changed theorem of `NEW` (plus at least one passing `NEW` shard whenever `NEW` has any fresh/changed non-theorem) to pass kernel replay in `NEW`'s shards. |
| `diff_replay.py` | Driver (`run` and `self-test` subcommands): diffs `OLD` vs `NEW`, partitions ONLY the fresh/changed theorems of `NEW` into LPT-balanced shards (using optional `--costs`), replays them in parallel via unmodified `sharded-checker`, writes `fresh_thms.list`, `manifest.json`, and `summary.tsv`, and invokes `verify_diff.py`. |
| `SHA256SUMS` | SHA-256 manifest of all files in this directory. |

## Usage

### 1. List fresh/changed theorems between two exports (`OLD` → `NEW`)

```bash
python3 -B collaboration/DiffReplay/export_diff.py \
  /path/to/headline16.export \
  /path/to/headline17.export \
  --out-list /path/to/fresh17.list \
  --out-json /path/to/diff17.json \
  --stats
```

### 2. Differential sharded replay of `NEW` against passed `OLD`

```bash
python3 -B collaboration/DiffReplay/diff_replay.py run \
  --old-export /path/to/headline16.export \
  --old-manifest /path/to/pass16_replay/manifest.json \
  --new-export /path/to/headline17.export \
  --out-dir /path/to/pass17_diff_replay \
  --shards 4 \
  --jobs 4 \
  --nice 10 \
  --costs /path/to/costs.tsv \
  --progress-interval 600 \
  --status-interval 600 \
  --require-decl NineCert.runs_ge_105_at_38 \
  --require-decl NineCert.runs_ge_106_at_38
```

Pass `--dry-run` to generate `fresh_thms.list`, `shard_XX.list`, and `manifest.json` without executing shards.

### 3. Standalone independent verification of a completed differential replay

```bash
python3 -B collaboration/DiffReplay/verify_diff.py \
  --old-export /path/to/headline16.export \
  --old-manifest /path/to/pass16_replay/manifest.json \
  --new-export /path/to/headline17.export \
  --new-manifest /path/to/pass17_diff_replay/manifest.json \
  --require-decl NineCert.runs_ge_105_at_38 \
  --require-decl NineCert.runs_ge_106_at_38 \
  --always-kahn
```

### 4. Run the 13-test adversarial self-test suite (~5s)

```bash
python3 -B collaboration/DiffReplay/diff_replay.py self-test --nice 15
```

## Soundness Proof

Let $E_{\mathrm{old}}$ and $E_{\mathrm{new}}$ be `leanexport` NDJSON exports (format 3.2.0) audited by `verify_diff.py`.

1. **Canonical Merkle-DAG hash.** For every acyclic safe export $E$, define $M_E(c) \in \{0,1\}^{256}$ for every safe constant $c$ inductively in topological order of the supernode DAG $G_E$ (where every `thm`, `def`, `opaque`, `axiom`, `quot` is a singleton supernode and every `inductive` block is an atomic supernode):
   - Every Lean `Name` is hashed recursively from its canonical component list (`str`/`num`); every `Level` is hashed from its level AST and canonical `Name` hashes.
   - Every `Expr` occurring in supernode $u$ is hashed bottom-up over all kernel-relevant AST fields (`bvar`, `sort`, `const`, `app`, `lam`, `forallE`, `letE`, `proj`, `natVal`, `strVal`, `byteArrayVal`, `mdata` with resolved name hashes), omitting kernel-invisible binder metadata (`lam`/`forallE` binder name and `binderInfo`, `letE` binder name and `nondep`) whose emitted values in `lean4export` vary with expression-sharing traversal order, and committing at every external `const(c, us)` or `proj(T, ...)` ($c, T \notin u$) to both its canonical `Name` hash and $M_E(c)$ (and for self-references inside an atomic `inductive` block, committing to `SELF` and its canonical `Name` hash).
   - Every declaration supernode $u$ hashes its kind, exact canonical `Name`s, `levelParams`, expression hashes, `safety`, `hints`, `all`, `quot.kind`, and all inductive `types`/`ctors`/`recs`/`rules`/flags; each member $m$ of an atomic `inductive` block receives $M_E(m) = \mathrm{SHA256}(\texttt{"IM\textbackslash 0"} \mathbin{\|} H_{\mathrm{block}}(u) \mathbin{\|} H_{\mathrm{name}}(m))$.
   - Because $M_E$ depends only on canonical names and bottom-up AST + dependency digests, $M_E(c)$ is completely invariant to `in`/`il`/`ie` index numbering and declaration ordering. Up to SHA-256 collision, $M_{E_{\mathrm{new}}}(c) = M_{E_{\mathrm{old}}}(c)$ holds if and only if $c$ and its **entire transitive dependency subgraph** in $E_{\mathrm{new}}$ and $E_{\mathrm{old}}$ are structurally identical (same names, `levelParams`, types, values, `hints`, `safety`, `inductive` blocks, `quot`s, and standard axioms).
2. **Full verification of `OLD` and structural/acyclicity audit of `NEW`.** `verify_diff.py` re-verifies $E_{\mathrm{old}}$ and its shards from scratch (exact `START` cryptographic bindings, standard axioms `{propext, Classical.choice, Quot.sound}` with pinned standard type shapes, zero dangling/unsafe refs, acyclicity, 100% theorem coverage). By the `ShardedReplay` soundness theorem, every safe declaration in $E_{\mathrm{old}}$ has a valid Lean kernel derivation from `{propext, Classical.choice, Quot.sound}` alone. `verify_diff.py` independently audits $E_{\mathrm{new}}$ for structural integrity, pinned standard axioms, zero dangling/unsafe refs, `--require-decl` presence, and acyclicity of $G_{\mathrm{new}}$.
3. **Strong induction on $G_{\mathrm{new}}$.** Let $v_0, \dots, v_{m-1}$ be a topological ordering of $G_{\mathrm{new}}$:
   - If $v_j$ is a non-theorem: either at least one `NEW` shard accepted (checking every non-theorem in $E_{\mathrm{new}}$ unchanged from $v_0, \dots, v_{j-1}$), or $M_{E_{\mathrm{new}}}(v_j) = M_{E_{\mathrm{old}}}(v_j)$ (transferring its verified derivation verbatim from $E_{\mathrm{old}}$).
   - If $v_j$ is a theorem with $M_{E_{\mathrm{new}}}(v_j) = M_{E_{\mathrm{old}}}(v_j)$ and $v_j \in \mathrm{Thms}(E_{\mathrm{old}})$: its entire transitive dependency cone is structurally identical to $E_{\mathrm{old}}$, where it has a valid derivation from `{propext, Classical.choice, Quot.sound}` alone.
   - If $v_j$ is a fresh/changed theorem: coverage guarantees an accepting shard $S_i$ of $E_{\mathrm{new}}$ containing $v_j$; all dependencies of $v_j$ precede $v_j$ in $G_{\mathrm{new}}$ and hold by the induction hypothesis with identical `levelParams` and `type` in $S_i$, so Lean's kernel acceptance of $S_i$ yields a valid derivation of $v_j$ from `{propext, Classical.choice, Quot.sound}` alone.

Therefore every theorem in $E_{\mathrm{new}}$ is kernel-verified from `{propext, Classical.choice, Quot.sound}` alone.

## Self-Test Results (`diff_replay.py self-test --nice 15` — `13/13 PASS`)

| # | Test | Result |
|---|---|---|
| 1 | Valid differential replay (`Ext` over `Base`: `43` reused, `4` fresh + `--always-kahn`) | **PASS** |
| 2 | Index-scrambling (`in`/`il`/`ie` shifted) & non-topological declaration reversal invariance (`100%` bit-identical Merkles, `kahn-toposort`, valid diff replay) | **PASS** |
| 3 | Zero-fresh fast path (`OLD == NEW` passes with 0 shards) & new-`def`-only export (0-shard rejected; 1 empty-list shard passes checking non-theorems) | **PASS** |
| 4 | Negative control: tampered `natVal` literal (`501 → 502`) in fresh theorem rejected by owning `NEW` shard | **PASS** |
| 5 | Negative control: changed `def helper` invalidates syntactically unchanged dependent old theorems (`capBase`, `baseMain`) while keeping unrelated `aux1` reused | **PASS** |
| 6 | Negative control: mutated `def.hints` (`regular → opaque`) invalidates dependent theorems | **PASS** |
| 7 | Negative control: one fresh theorem (`capExt`) omitted from `NEW` shards rejected by `verify_diff.py` | **PASS** |
| 8 | Negative control: incomplete `OLD` manifest (omitted `capBase`) rejected by `verify_diff.py` | **PASS** |
| 9 | Negative control: mismatched `OLD` export vs `OLD` manifest/logs rejected by `verify_diff.py` | **PASS** |
| 10 | Negative control: split 2-theorem cycle in `NEW` (`CycleA ↔ CycleB`: both shards accept individually; `verify_diff.py` rejects with cycle trace) | **PASS** |
| 11 | Negative control: extra axiom (`forbiddenAx`) & look-alike 1-component `«Classical.choice»` in `NEW` both rejected | **PASS** |
| 12 | Negative control: post-hoc swapped `NEW` shard lists with forged manifest rejected (`START shard_list_sha256` mismatch) | **PASS** |
| 13 | Binder-metadata invariance: renaming all `lam`/`forallE`/`letE` binders and flipping `binderInfo` & `letE.nondep` yields 100% bit-identical Merkles and identical diff replay | **PASS** |
