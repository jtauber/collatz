# Coverage and window length for the prediction certificate

Use the notation of Section 2 of the paper. These are simultaneous upper bounds. The table uses $n=512$, $s=5$. The error and variation columns are maxima over the indicated range of $a=J_{86}$ and all compatible suffixes. The last column is conditional on survival.

| Range of $a$ | Largest error per word | Total variation for five bits | Omitted mass at $n=512$ |
|---|---:|---:|---:|
| 39–71 | 0.000015292354 | 0.000244678 | $1.988671\cdot10^{-6}$ |
| 39–73 | 0.000015441504 | 0.000247065 | $1.16852\cdot10^{-7}$ |
| 39–75 | 0.000016662514 | 0.000266601 | $4.588\cdot10^{-9}$ |
| 39–78 | 0.000042556618 | 0.000680906 | $1.5\cdot10^{-11}$ |

Each degree-65535 column of the initial calculation depends on $n+s$ through the phase modulus. For $504\le n\le516$ the same first 43 pairs are tested, and $s=517-n$. At $n=516$ the extra pair ending at 88 belongs entirely to $w$, so the backward count skips the test at 87. Thus the prefix arrays stay fixed and the backward counts $D_a(n)$ are computed anew. Applying (2.5) and the mass formula of Section 2.4 gives

$$
\sum_a m_a(n) E_a\le0.000015259372,\qquad
\sum_{a>73}m_a(n)<1.26\cdot10^{-7}.
$$

For example at $n=504$ the observer learns $J_{504}$ and the last 418 parities. The mean total variation for the next **thirteen** bits is at most $2^{12}\cdot0.000015259372<0.062503$. The sum $n+s$ is essential here. The separate sixteen-bit calculation after 512 steps uses $n+s=528$.

Run the first two commands in Section 8 for the individual outputs and the separate forward count check. The same degree and outward rounding are used for all thirteen splits.
