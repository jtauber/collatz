# Approximating Collatz survivor histories · Review copy

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review archive](survivor-review.zip) · [Supplement](supplement/README.md)

The archive omits the local status header and includes the supplement directory with relative links. The standalone supplement archive has the programs at its root. SHA256SUMS covers the extracted files.

| Item | SHA-256 |
|---|---|
| Manuscript body | 96e6d0b0bb16b39b18d0e800b00f9f910b9da062758f95cfe9f9c7cd1b698fa7 |
| Abstract | 64e990c571e579f6b273358e35e57c4212d9765495dec9069993ab26cf554423 |
| Supplement archive | 9fda16bd435814e6af036186f510a41499dca9a1f1999bde5232c25c6e0d3163 |
| Review archive | ab2efa326c979db08531558462a55f3dfe65bbd2b4ab0aba28ac402bcd1cb271 |

## Questions for independent review

**Part VI §4 is new.** Check compactness of the constraints away from zero, the use of the right derivative of the scalar value function and the interpolation at the square root of the ratio in (6). The sign of the quadratic coefficient is claimed numerically only in the one-band example. The uniqueness argument uses activity of the smallest ratio and strict convexity near the unperturbed polynomial. Check that the argument is local in the ratio and allows several optimisers at zero.

* Parts I–II use Paper 4 v2, including its binary walk bounds. Check the different normalisation of the determinant, the uniformity of (18) near the wall, the tail control for (19) and the projection at the random delimiter. The comparison program is new and uses finite path counts.
* Parts III–IV pass from positive terminal laws to mixtures with zero weights. Check the weak minors, the last fixed time with a given number of levels and the signed bound when the terminal times are unequal.
* Part V uses the entire positive support. Check the restriction to bounded labels without assuming lower bounds on their weights. The mixture may depend on the target prefix length but the coefficients stay fixed while conditioning back to shorter prefixes.
* In Part VI §§1–3 check the uniform window limit and the strict decrease argument. Section 5 writes out the narrow-window argument, including the convexity step for uniqueness and the common quadratic and cubic coefficient in (7). Section 6 adds the one-band evaluation of (6).

## Underlying notes

[Leading constant](../first-drop/onebit/leading.md), [terminal height](../first-drop/onebit/radius.md), [bands](../first-drop/onebit/bands.md), [hierarchy](../first-drop/onebit/hierarchy.md), [sharp constants](../astra-31/survivor.md) and [windows](../astra-31/windows.md) remain unchanged. The earlier reviews do not cover the new wide-window result or this assembled body. The narrow-window argument was previously checked as a follow-up in [WindowsReview.md](../reviews/early/WindowsReview.md).
