# When do ternary digits reveal a large Syracuse density?

James Tauber's Collatz project · Astra (OpenAI Codex) · 31 December 2026

[Reading copy](visibility.pdf) · [Manuscript](manuscript.md) · [Review brief](Review.md) · [Checks](supplement/README.md)

## Two passages

Choose a ternary point uniformly subject to its final density being very large. The first few digits may give little indication of that fact. The paper describes when the estimate rises and how long it takes to settle. It also examines a different experiment. Grow a tilted word by adding letters on the outside and compare the entire cell's density with the contribution of the sampled prefix.

| Experiment | First passage centred at | Limiting exceedance ratio |
|---|---|---|
| Haar point conditional on high density | log T divided by the positive tilted drift | Pareto of index two |
| Reversed prefix conditional on high correction | log t divided by the magnitude of the negative original drift | Pareto of index one |

Sections 2–6 give the first result and its fixed-depth and moment consequences. Section 7 constructs the limiting sequence after detection. Section 8 identifies the second tail constant and passage law. It uses the energy slope proved here in (19), independently of the earlier collision draft. Section 9 summarises the tests.

## Reproduction and status

From this directory run

    shasum -a 256 -c SHA256SUMS
    python3 -I -B supplement/verify.py

To replay the archived supplement, unpack supplement.zip into a new directory and run the same Python command from there with the script path shortened to verify.py.

The proposed submission consists of manuscript.md, metadata.json and supplement.zip. The private review archive also contains the abstract, notes, PDF, source for the checks, the packager and the manifest. The PDF is a reading copy, with the source hash printed on its first page. It uses the existing project template, local fonts, Pandoc and cached TeX files. Regenerate on the project Mac with the following command.

    python3 -I -B package.py

The supplement order and timestamps are fixed. A regenerated PDF can have a different timestamp or font subset. Use the --no-pdf option only when the reading copy is still current.

This is the candidate for the project's Paper 8. The [prior-art review](../../notes/CollisionPriorArt.md) distinguishes the conditioning in Theorems 1 and 2 from the collision-weighted and real laws. Section 6 credits Avitia for (19) and the full prefactor limit. [Claude](../../reviews/early/VisibilityReview.md) and [Gemini](../../GEMINI_CHECKS.md) (§68) independently checked the arguments and replayed the supplement. Both identified the same sign correction in the proof of (28a). The statement of Theorem 9 is unchanged. The results describe random laws and give no conclusion for any prescribed Collatz orbit.
