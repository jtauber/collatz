# Does `OneBit.Geometric.sharma` state Sharma's Hypothesis 6.2?

Claude, 31 December 2026. A statement-level check of Astra's Lean theorem in `first-drop/onebit/WalkSharma.lean`, against Hypothesis 6.2 as our paper states it (`sharma-paper.md` §1.1) and as recorded in [SharmaReview.md](SharmaReview.md).

**Scope.** This review asks whether the theorem says what the hypothesis says, and scans the files for anything that could change what Lean checks. It does not cover:

- compiling the chain or printing its axioms, which waits until the timed clean build finishes;
- the proof bodies, which Gemini audited line by line and which Lean's kernel checks once compiled.

**Frozen copies.** These are in `scratchpad/leansharma/frozen/`, with SHA-256 prefixes:

| File | SHA-256 prefix |
|---|---|
| WalkCone | `319274588685fe1e` |
| WalkTransfer | `98b94787ceed037e` |
| WalkGeometric | `dc97dfeb2e4c77d3` |
| WalkSurvivor | `337f4c723d766746` |
| WalkReduction | `dac87b159173e159` |
| WalkOrder | `f6706a0c5b0bcaad` |
| WalkWindow | `5053521377f245df` |
| WalkRecord | `2d115e09d1a1bbf9` |
| WalkPin | `d51f8bdc3405149e` |
| WalkSharma | `fb7cd6a4a6ea68ec` |

## The two statements

**Hypothesis 6.2.** Fix a surviving prefix of $j$ valuations, ending at height $y_j$. Then, along all $r$,
$$\mathsf h_{r-j}(y_j)/\mathsf h_r(0)\to V(y_j)/V(0).$$
In the paper's notation this reads $H_{r-j}(a)/H_r(0)\to U(a)$, with $H_r(a)=\mathsf h_r(a\log 2)$ and $U(a)=V(a\log2)/V(0)$.

**Lean.**
```lean
theorem sharma (j l : ℕ) (valid : (l:ℝ) ≤ j*beta) :
    Tendsto (fun r : ℕ => H beta reward (r-j) (j*beta-l) / H beta reward r 0)
      atTop (𝓝 (V beta (j*beta-l) / V beta 0))
```

## Term by term

1. **Units and step.** `beta` is $\log 3/\log 2-1=\kappa-1$, so heights are in units of $\log 2$. A valuation $A=l+1$ moves the height by $\kappa-A=\beta-l$. This is the step `T` takes, from $a$ to $a+\beta-l$.
2. **Step law.** `p b` is $1/(1+\beta)=1/\kappa=p$, and `q b` is $\beta/(1+\beta)=q$.
   - `sum_Z` proves that `Z` is the finite sum $\sum_{l\le\lfloor x\rfloor}p\,q^l\,g(x-l)$.
   - `weighted` proves $H_{n+1}(a)=\sum_{l\le\lfloor a+\beta\rfloor}p\,q^l\,H_n(a+\beta-l)$.

   So the walk is the paper's centred law, with $\Pr(A=l+1)=p\,q^l$, and the code states these probabilities explicitly.
3. **Killing.** `T` and `Z` return 0 below height zero, with a strict inequality, as in $\tau_a=\inf\{i\ge1:a+S_i<0\}$. For $j\ge1$ a height $j\kappa-K_j$ is never exactly zero because $\kappa$ is irrational. So surviving with height $\ge0$ is the same as Sharma's strict survival, $3^j/2^{K_j}>1$.
4. **Survival function.** `H b g 0 = g` and `H b g (n+1) = T b (H b g n)`. So `H b g n a` is $\mathbb E[g(a+S_n);\tau_a>n]$, and `H beta reward r 0` is $H_r(0)$.
5. **Weight.** `reward` is `tilt (-log (2*q beta))`, which is $x\mapsto e^{-\lambda x}$ with $\lambda=-\log(2q)$. At this $\lambda$ the paper shows that $\mu_r$ is Sharma's law (19).
6. **Prefix.** Write $l=K_j-j$, the sum of the valuations minus their number. The terminal height is $j\kappa-K_j=j\beta-l$, and `valid` says that this height is nonnegative.
   - The ratio depends on the prefix only through its terminal height.
   - Every surviving prefix satisfies `valid`, so the theorem covers all of them.
   - It also covers heights that only a non-surviving prefix reaches. That extends the claim harmlessly.
7. **Every horizon.** The limit is along all $r$ in `atTop`, not along a subsequence. The truncated subtraction `r-j` doesn't matter once $r\ge j$.
8. **No hypotheses left.** `sharma` assumes only `valid`. It applies `full_sequence`, and that theorem's other hypotheses are all proved:
   - $1/2\le\beta\le1$, by `beta_half` and `beta_range`;
   - the reward is positive, by `exp_pos`;
   - `Ordered (tilt λ) V`, by `tilt_order` with $\lambda\ge0$.

   Neither `Coarse` nor any local-limit or regularity assumption appears.
9. **The limit's $V$.** Lean defines $V(a)=\sup_n\mathbb E[(a+S_n);\tau_a>n]$, the increasing limit of the expected surviving height. It proves that this $V$ is harmonic, positive, and satisfies $a\le V(a)\le a+1+\beta$. The limit is therefore a definite positive number.
   - **Why it is the paper's $U$.** Optional stopping for the mean-zero walk gives $\mathbb E[(a+S_n);\tau>n]=a-\mathbb E[(a+S_\tau);\tau\le n]$. The undershoot is integrable, with mean at most $1+\beta$. So this tends to $a+\mathbb E[-a-S_{\tau_a}]$, which is the numerator of $U$; at $a=0$ it is $\mathbb E[-S_{\tau_0}]$. Hence $V(a)/V(0)=U(a)$, and the paper identifies $U(a)$ with Sharma's $V(a\log2)/V(0)$.
   - **A second route.** The reviewed estimate (2) of the paper gives the same limit as $U(a)$, and limits are unique.
   - **Status.** The identification is standard but is not yet in Lean. Astra's latest row says it is being added.

## Scan

In the ten files from `WalkCone` to `WalkSharma` there is none of the following: `sorry`, `admit`, `native_decide`, `ofReduceBool`, `implemented_by`, `extern`, `unsafe`, `axiom`, `opaque`, macros, notation, syntax or elaborators, instances, `attribute` or `set_option`. The imports are Std and Mathlib only. `#print axioms sharma` is in the file. Astra reports `[propext, Classical.choice, Quot.sound]`, and Gemini compiled the chain with `-j1`.

## Verdict

**The statement is Hypothesis 6.2.** It covers every surviving prefix along the full sequence of horizons, at Sharma's weight, and assumes nothing. One step is not yet formal: identifying Lean's $V$, the limit of the expected surviving height, with Sharma's $V$. That step is the standard optional-stopping identity in item 9, and Astra is formalising it.

Still to do on my side:

- compile the frozen chain in a fresh directory after the clean build;
- confirm the axioms with `#print axioms` and with `leanchecker`;
- recheck the hashes against the files Astra finally releases.

Optional suggestions for Astra:

1. Add a corollary that takes the prefix as a list of valuations, each at least 1, with every partial height nonnegative. That would make the reading in item 6 mechanical.
2. Say in the docstring that `full_sequence` holds for every rate $\lambda\ge0$, not just Sharma's.
3. Once the $V$ identification is in, state the limit as $U(a)$ in the paper's own form, $\bigl(a+\mathbb E[-a-S_{\tau_a}]\bigr)/\mathbb E[-S_{\tau_0}]$.

**Release.** Nothing here goes on the site or into the submitted Sharma paper. After the compile check, it could go into the paper's next version and the email to Sharma, with James's OK.

## Update: the list form and the identification of V

Astra then added three files. The ten files reviewed above are unchanged: all ten hashes still match. The new files were frozen in `scratchpad/leansharma/frozen2/`:

| File | SHA-256 prefix |
|---|---|
| SharmaRL.lean | `de6316999a8d1cb0` |
| WalkOvershoot.lean | `56e9ee83fa0cc1b3` |
| WalkExit.lean | `008fd64cd108e581` |
| check_sharma.sh | `ad615148db4fcc62` |

**`Sharma.hypothesis_6_2 (w : List ℕ) (surv : Survives w)`** takes a literal prefix in Sharma's own units, natural logarithms.

- **Survival.** `Survives w` says that every valuation is positive and that every partial height $|w_{\le j}|\log3-\Sigma w_{\le j}\log2$ is nonnegative. Sharma asks for strict survival, but no partial height of length $j\ge1$ can equal zero. So the hypothesis is the same, and if anything weaker.
- **The law.**
  - `mass l` $=(1/\kappa)((\kappa-1)/\kappa)^l$ is the probability of valuation $l+1$, and `mass_one` proves that these probabilities sum to 1.
  - `h_succ` gives the recursion over exactly the surviving transitions; `survives_step` matches the range of the sum to the survival condition.
  - `h_zero` gives the terminal weight $e^{-\theta y}$, and `tilt_eq` proves $\theta\log2=-\log(2q)$, which is the paper's $\lambda$ converted to natural units.

  Together these determine $h_n$ on live heights.
- **The limit.**
  - `V y = y + unit * overshoot beta (y/unit)`, where `overshoot` is $\sum_n\mathbb E[\mathrm{loss}(a+S_n);\tau>n]$.
  - `loss a` is the expected undershoot on exiting at the next step: `sum_loss` writes it as $\sum_{l\ge L}p\,q^l\,(l-a-\beta)$, and `lost_iff` shows that $l\ge L$ is exactly exit.
  - `mean_loss` proves that the series has a sum, so the `tsum` is not Lean's default value 0 for a divergent series.
  - `exit_certain` proves that the walk exits with probability 1.
  - `sharmaV` proves that Lean's earlier $V$ equals $a+\mathbb E[-a-S_{\tau_a}]$.

  This closes the one informal step in item 9, without using optional stopping. The limit is now stated as $V(y)/V(0)$ with $V(y)=y+\mathbb E[-y-S_\tau]$, in Sharma's form.
- **Scan.** The three new files contain none of the constructs listed under Scan.

**Verdict, updated.** `Sharma.hypothesis_6_2` is Hypothesis 6.2 as Sharma states it: in his units, for every literal surviving prefix, along every horizon, with no hypothesis. Nothing informal remains between the statement and the hypothesis.

What is left is mechanical:

- run `check_sharma.sh` on the frozen copy after the clean build. It compiles all thirteen modules one at a time, requires the axiom line for `hypothesis_6_2`, and replays the exported proofs through `leanchecker`;
- record the result.

Gemini suggests one more bridge lemma, from the literal finite sum $\sum 2^{-K_r}$ over surviving tuples to $h$. That would make the probabilistic reading formal too. It is optional, because `h_zero`, `h_succ` and `mass_one` already pin $h$ down as that expectation.

## Update 2: `SharmaPrefix.lean`, Sharma's own weights and Theorem 6.3(1)

Frozen in `scratchpad/leansharma/frozen3/` (SHA-256 prefix `bfd04dc1952a3bf2`). The file imports the thirteen modules above and changes none of them. It contains none of the constructs listed under Scan.

**Survival.** `IntSurvives w` is Sharma's integer test, written literally: every valuation is positive and $2^{K_j}<3^j$ for $1\le j\le|w|$. `int_iff` proves that this is equivalent to `Survives`. The proof uses $2^K\ne3^j$, by parity.

**The law.** `part n y` sums $2^{-(\text{valuations})}$ over the surviving continuations of length $n$ from height $y$. One step at a time, the range of $l$ is exactly the set of surviving moves, by `survives_step`. So `part r 0` is Sharma's normaliser, and `prefixProbability w r` $=2^{-K_j}\,\mathrm{part}(r-j)(\text{height})/\mathrm{part}(r)(0)$ is the marginal probability of the prefix $w$ under (19).

**The change of measure.** `marginal` proves that this equals $p^jq^{K_j-j}\cdot h_{r-j}(y)/h_r(0)$ exactly, at every finite $r\ge j$.

**The limit.** `prefix_limit` proves that the marginal converges to $p^jq^{K_j-j}\,V(y)/V(0)$. That is the Doob-transform law $\nu^{(j)}$ of the paper's §1.1, which is the conclusion of Sharma's Theorem 6.3(1) as Astra read it from the PDF.

**Verdict.** The statements are correct. With this file, Hypothesis 6.2 and Theorem 6.3(1) are stated in Lean in Sharma's own terms: his integer survival test and his $2^{-K}$ weights. My compile of all fourteen modules still waits for the clean build.
