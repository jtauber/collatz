# Checking the 13 caps of duyvt6663/collatz, in our own predicate

Our Lean theorems for 91, 134 and up (`RunBridge.lean`, `JointBounds.lean` and their successors) take
13 caps as hypotheses: `RunBridge.Cap r B P`, "every odd x < 2^B makes at most P odd steps in r
consecutive climbs". The duyvt6663/collatz project proves all 13, in Lean 4.33.1, so their build
can't load into ours (4.38.0-rc2). This folder checks them on their side:

- `CapCheck.lean` copies our definitions verbatim and proves `RunBridge.Common` (the 12 caps) and
  `Cap 4 74 89` from that project's theorems, then prints the axioms.
- `verify_copy.py` confirms the copy is verbatim.
- `roots.txt` lists the 15 modules to build: 1,435 modules with everything they import.
- `port.sh` compiles Astra's 2⁷¹ bundle (`portable71.py`) with the same Lean and Mathlib. With
  `--link`, it also compiles the join (`CapJoin`), which gives single kernel-checked theorems for 138
  and 139 that take only the 2⁷¹ reach hypothesis. The optional
  `--through141 --five74` mode adds the finer rows, the short falls argument
  and Gemini's complete Five74 proof. Without `--link` it stops before the
  join. With `--link` it asks Lean to check `CapJoin.runs_ge_141` with
  reachability as the only assumption beyond the cycle hypotheses.
  This adds 21 large certificate parts. Check [the log](../LOG.md) for
  the status of the 4.33.1 build.

**This builds and runs that project's code on this Mac.** It is public MIT-licensed research code. We
read every certificate generator, and a grep of the whole closure found no escape hatch, but we have
not audited it line by line. Run it only if you're comfortable with that.

**Costs:**
- Downloads: about 93 MB of their source, the Lean 4.33.1 toolchain (a few hundred MB), shallow
  copies of Mathlib and its dependencies, and Mathlib's build cache (a few GB).
- Build: 1,435 modules, about 16–35 CPU-hours here. Single files can use up to 9 GiB of memory.

Each block below is meant to be pasted into Terminal in order. Every step can be rerun: Lake skips
what is already built, so Ctrl-C and resume is safe.

## 1. Fetch exactly their commit

```bash
mkdir -p ~/Development/AI/duyvt-collatz && cd ~/Development/AI/duyvt-collatz
git init -q && git remote add origin https://github.com/duyvt6663/collatz.git
git fetch --depth 1 origin 759ef7f6bb00b148fe3ecd0167a692f87ec1eed7
git checkout -q --detach FETCH_HEAD && git rev-parse HEAD
```

The last line must print `759ef7f6bb00b148fe3ecd0167a692f87ec1eed7`.

## 2. Toolchain, dependencies and Mathlib's cache

This fetches each package in `lake-manifest.json` at its pinned commit, shallowly, as their own
`tools/lean-check.sh` does. Don't run that script: it also deletes `~/.cache/mathlib`, which our
project uses too.

```bash
cd ~/Development/AI/duyvt-collatz && export PATH="$HOME/.elan/bin:$PATH"
elan toolchain install "$(cat lean-toolchain)"
python3 - <<'PY'
import json, os, subprocess
for p in json.load(open("lake-manifest.json"))["packages"]:
    d = os.path.join(".lake/packages", p["name"])
    if os.path.isdir(d):
        continue
    os.makedirs(d)
    git = lambda *a: subprocess.run(["git", "-C", d, *a], check=True)
    git("init", "-q"); git("remote", "add", "origin", p["url"])
    git("fetch", "-q", "--depth", "1", "origin", p["rev"]); git("checkout", "-q", "FETCH_HEAD")
PY
ulimit -n 65536
lake exe cache get
```

The `ulimit` line matters on macOS. A shell may keep only 256 files open by default, and the cache
step unpacks in parallel, so without it you get "Too many open files" and "decompression" errors,
and some Mathlib modules are left without build files. If that happens, rerun `ulimit -n 65536`
and `lake exe cache get` in the same shell until it finishes cleanly. Run step 3 in that shell too.

When step 2 finishes, tell Claude. Claude then runs `sh port.sh`, which compiles our proofs against
their Mathlib alone and fixes anything that differs between Lean versions. It runs no Lake and none
of their code, and it can run while step 3 builds.

## 3. Build the 13 caps (the long step)

`LEAN_NUM_THREADS=8` should keep Lake to about eight files at a time, and `nice` lets other work
go first. If memory gets tight in Activity Monitor, press Ctrl-C and rerun with a smaller number.

```bash
cd ~/Development/AI/duyvt-collatz && export PATH="$HOME/.elan/bin:$PATH"
LEAN_NUM_THREADS=8 nice -n 10 lake build $(cat ~/Development/AI/collatz/collaboration/external433/roots.txt) 2>&1 | tee build.log
```

It has finished when `build.log` ends with `Build completed successfully`.

## 4. The check (a few minutes)

```bash
cd ~/Development/AI/duyvt-collatz && export PATH="$HOME/.elan/bin:$PATH"
lake env lean ~/Development/AI/collatz/collaboration/external433/CapCheck.lean 2>&1 | tee capcheck.log
python3 ~/Development/AI/collatz/collaboration/external433/verify_copy.py
```

Success looks like this, with no errors above it:

```text
'CapCheck.small' depends on axioms: [propext, Classical.choice, Quot.sound]
'CapCheck.common' depends on axioms: [propext, Classical.choice, Quot.sound]
verbatim  RunBridge.lean: rise, valley, count, Cap
verbatim  JointBounds.lean: Common
```

Then tell Claude. It reads `build.log` and `capcheck.log` in `~/Development/AI/duyvt-collatz`.

## 5. One kernel-checked 138 and 139 (once the port works)

```bash
cd ~/Development/AI/duyvt-collatz && export PATH="$HOME/.elan/bin:$PATH"
sh ~/Development/AI/collatz/collaboration/external433/port.sh --link 2>&1 | tee port-link.log
```

This loads their built caps, so it runs where step 4 does. Success is `ok CapJoin` followed by
`runs_ge_138` and `runs_ge_139` depending only on `[propext, Classical.choice, Quot.sound]`.

## What this does and doesn't establish

Step 4 makes every hypothesis of the cap-conditional theorems a theorem with the standard axioms:
91/134, 92/138, and 95/139 with the extra `Cap 4 74 89`. It is stated in a file whose definitions
are byte-for-byte ours. One link remains outside a single kernel check: that the copied definitions
mean the same in both Lean versions. They use only `padicValNat` and arithmetic.

Step 5 removes even that link for 138 and 139. It compiles our proofs themselves in the same
workspace and applies them to the caps there, so one kernel check covers the whole statement. That
leaves the usual trust in Lean, Mathlib, and a build that matches its sources.

The harness test (`CapCheck.lean`'s own proofs against stand-ins with stubbed caps, compiled under
our Lean 4.38) passed. The bridge lemmas copied from their `MCyclesUnconditional.lean` compile as
they are on their Lean, which their CI shows.
