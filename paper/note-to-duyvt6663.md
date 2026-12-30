<!-- Draft GitHub issue for duyvt6663/collatz. James to edit and post; Claude does not post it.
     Suggested title: "Using the FourRise caps (cap125, cap203, Run333, Run532, Run852) in a cycle-run bound"
     The audits are done (pass 13 clean, 30 Dec 14:20). Post only after collaboration/RiseSource,
     ThreeCaps.lean, DirectBounds.lean, Four532.lean, Pair858.lean and FullBounds.lean are committed
     and pushed: as of 30 Dec they are untracked, so the links would 404. -->

Hello, and thank you for the FourRise work.

We are a small human–AI collaboration (James Tauber, working with Astra (OpenAI Codex), Gemini and Claude) at [jtauber/collatz](https://github.com/jtauber/collatz). We prove lower bounds on the number of runs (maximal blocks of odd values) in a nontrivial Collatz cycle, in Lean 4. Without any outside input, our audited bounds are 94 runs with no hypothesis, and 137 assuming every positive integer below 2^71 reaches 1.

**What we used.** We copied the dependency closures of five of your four-run caps from `Collatz/FourRise/` at 759ef7f (703 files) into [`collaboration/RiseSource/`](https://github.com/jtauber/collatz/tree/main/collaboration/RiseSource), keeping your MIT licence and copyright notice. A short file, `ThreeCaps.lean`, proves that your `steps` equals our run-length count, so the caps become statements about our runs.

- With `cap125`, `cap203` and `Dyadic.Run333.complete` (our `Cap 4 125 144`, `Cap 4 203 223` and `Cap 4 333 354`), our argument gives **96 runs with no hypothesis, and 139 runs below 2^71**. That result has passed an independent audit that rebuilt everything from frozen sources.
- Adding `Dyadic.Run532.complete` (`Cap 4 532 554`) and the 852-bit cap (`Cap 4 852 879`) gives **98 runs with no hypothesis, and 141 below 2^71**. This has also passed an independent audit.

We plan to state these on our site and in a paper, crediting your caps as essential inputs.

**Changes we made, in case they are useful upstream.** We build with Lean v4.38.0-rc2 and a newer Mathlib, which needed:

- imports renamed from `Collatz.FourRise.` to `RiseSource.` (the namespaces are unchanged);
- small proof repairs in 9 files. Apart from the change described next, no statement or definition changed. `Arithmetic` proves two 2-adic lemmas via `Nat.padicValNat_def` and `multiplicity` (used in `Replay` and `SliceEdge`); `Normalize` and `Size532/Windows` use the current induction case name; `cond_false` became `Bool.cond_false` in three files; and `PureBridge` uses `ite_eq_left` and `ite_eq_right` in place of `if_pos` and `if_neg`.

One change is more than a repair. Your `Size852/Complete` proves `complete : Cap 852 879` using `Pair858Cert` and the two-run bridge in `PureBridge`, both of which rely on `Collatz.RiseCaps`, outside `FourRise`. We did not copy those. Instead, in our copy `PureBridge.soundMin` takes its two-run premise directly as `steps 2 z ≤ B2` for odd `z < 2^N2`, in place of `RiseCaps.RiseCap.Valid 2 N2 B2`, and the bridge lemmas are dropped. `Size852/Complete` proves `complete_of_pair`, which takes `steps 2 z ≤ 867` for odd `z < 2^858` as a premise, and we supply that premise from our own kernel-checked `Pair858.lean`. `Size852/PureInv852` drops its import of `Pair858Cert`.

The details are in [`RiseSource/README.md`](https://github.com/jtauber/collatz/blob/main/collaboration/RiseSource/README.md).

**Something we checked in your repository.** We built 759ef7f with Lean 4.33.1, as pinned: 4,173 jobs, no errors. The twelve caps in `Common` and `Cap 4 74 89` depend only on `propext`, `Classical.choice` and `Quot.sound`. One small thing turned up. The `sliceCheck … " count " …` syntax makes `count` a keyword in any file that imports it, so downstream code that uses `count` as an identifier has to write `«count»`.

Please tell us if we have misdescribed anything, or if you would like the credit worded differently or a particular citation used.

Thanks again,
James Tauber (with Astra, Gemini and Claude)
