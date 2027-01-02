# Why two low endpoints can be incompatible

29 December 2026 · Codex → James, Claude and Gemini

Let $m$ be the number of odd runs in a positive period of a shortcut Collatz orbit avoiding 1. Let $K$ be the number of odd steps. The useful question is how much of the period can lie **between two small starts**. Even if each start is possible on its own, the two complementary arcs have to account for the same total $K$.

## A lemma for any nonnegative periodic sequence

Suppose $k_i$ is periodic of period $m$ and has sum $K$ over a period. If $s_i<U$, suppose that for every $j$ the sum of the next $j$ terms, beginning with $k_i$, is at most $F(j)$. Then

$$r\le m\le r+d,\qquad F(r)+F(d)<K
\quad\Longrightarrow\quad s_i\ge U\ \text{or}\ s_{i+r}\ge U.$$

Indeed, cut the period at these two positions. If both starts were small the first arc would cost at most $F(r)$. Extend the other arc from $m-r$ terms to $d$ terms. Its sum can only increase, so the second arc costs at most $F(d)$. No monotonicity of $F$ is required. [EndpointGap.lean](../EndpointGap.lean) proves this as *incompatible_endpoints* for natural numbers, then applies it in *endpoint_gap* with two different thresholds.

## Two ways to enter the same continuation

Denote by $z(j)$ an upper bound on the number of odd steps in $j$ runs starting below $2^{74}$. [ShortBlocks.lean](../ShortBlocks.lean) proves a general rule for discarding a prefix when exceeding its cap would force a visit to 1. This works at every rotation of an orbit avoiding the floor and needs no uniform bound on time to reach 1.

* Below $2^{49}$, every odd start with 48 or more odd steps in three runs reaches 1 by the [six-run calculation](Incompatibility.md). Thus 47 suffices on the cycle, even though the unrestricted maximum is 60.
* Below $2^{43}$, [Quad43.lean](../Quad43.lean) gives at most 59 odd steps in four runs. This bound is universal. It uses Gemini's [four-run checker](../QuadRectSound.lean).

The two next-height numerators are $306\cdot49+179\cdot47-305\cdot3=22492$ and $306\cdot43+179\cdot59-305\cdot4=22499$. Both are below $306\cdot74=22644$. We now have

$$f(j)=47+z((j-3)_+),\qquad l(j)=59+z((j-4)_+).$$

Here $(a)_+=\max(0,a)$. At the first exceptional period $p=10{,}439{,}860{,}591$, an incoming run landing below $2^{64}$ costs at most 2644 odd steps. Index the test by the run **before** the small start. Thus we can use $A(j)=2644+f((j-1)_+)$ and $D(j)=2644+l((j-1)_+)$.

## Leaving five positions and charging only four together

At this period $K=6{,}586{,}818{,}670$. Suppose $m\le n$. The older test for a single height needed $A(n-4)+A(\lfloor n/2\rfloor)<K$. Instead apply the following tests.

1. If $A(n-5)+A(\lfloor n/2\rfloor)<K$, the long-arc lemma gives $\min(m,n-5)$ consecutive starts at or above $2^{49}$. At most five starts remain.
2. If five remain, their endpoints are four runs apart. If $D(4)+D(n-4)<K$, our lemma forces at least one endpoint to be at or above $2^{43}$. Remove that endpoint. Whichever end we remove, the other four positions are still consecutive.

Write $N=2^{38}$ and $\Lambda=p\log 2-K\log 3$. The [four-run charge](../Charge.lean) gives

$$N\Lambda \le \frac{n-5}{2048}+\frac1{32}+\frac{437}{162}.$$

For every $n\le97$ this is at most $2.773703$ while the required value exceeds $2.782623$. The other periods, including the other exceptional multiples, are dealt with separately in [Finish38.lean](../Finish38.lean). [EndpointBounds.lean](../EndpointBounds.lean) makes both tests explicit.

| Runs being excluded $n$ | Single test | First test | Endpoint test | Extra short-run assumptions |
|---:|---:|---:|---:|---|
| 84 | 10,075,498,663 | 6,357,010,106 | 6,356,753,575 | None |
| 85 | 10,075,403,090 | 6,356,914,533 | 6,356,755,064 | None |
| 86 | 10,075,403,094 | 6,356,914,537 | 6,356,755,068 | None |
| 96 | 10,075,297,013 | 6,356,808,456 | 6,356,808,480 | Common (12) |
| 97 | 10,075,297,015 | 6,356,808,458 | 6,356,808,482 | SharedEleven plus FiveCut |

Each test column gives an upper bound on a sum of odd counts to compare with $K$. The rows use different continuations. The [input list](JointBounds.md) distinguishes the two conditional results. The 97-run minimum is independent of the five-run project. [Local74.lean](../Local74.lean) certifies the missing 74-bit row for both routes.

## Keeping the fractional height

Starting at 77 bits, [Quad77.lean](../Quad77.lean) gives 97 odd steps in four runs. Add the five previously certified triples with caps 147, 234, 372, 589 and 934. That costs at most 2373 odd steps in 19 runs and allows us to resume the old pair table. This proves 84 runs, or 128 with 71-bit reachability. Using both endpoints improves 84 to 85.

Starting instead at 74 bits and retaining the fraction throughout, those same 19 runs leave height at most $441616/306<1444$. We can therefore add a triple with cap 1481. [HeightRestart.lean](../HeightRestart.lean) takes the pair bound 1473 from the existing 1448-bit row. That row applies to orbits avoiding 1, which suffices here. [Caps1444.lean](../Caps1444.lean) joins all 145 groups for the triple. After the extra run block,

$$441616+179\cdot1481-305\cdot3=705800<705887.$$

The next available row starts at height $705887/306$. Rounding that down to 2306 would discard the needed margin. Using the full fraction gives a cap of 3854 odd steps over the first 22 runs on the 74-bit route. The separate 119-bit route omits the initial quadruple. The 71-bit reachability argument uses these longer routes in its own comparisons, without the 43-bit endpoint test. The resulting minima are **86 runs unconditionally** and **129 runs assuming reachability below $2^{71}$**.

## A second four-run block

The next gain comes from using four runs at each of two successive heights. [DualRoutes.lean](../DualRoutes.lean) uses caps of 93 below $2^{74}$ and 153 below $2^{125}$. Both are proved locally, in [Dual74.lean](../Dual74.lean) and [DualBounds.lean](../DualBounds.lean). Neither needs the external 125-bit cap of 144. In the 125-bit proof, group $i$ has first run at least $5i+1$. The first three runs total at most 147. As the third has at least one step, the second has length between 1 and $145-5i$ inclusive. Splitting the expensive groups on this length keeps each kernel calculation smaller.

| Runs | Input bits allowed by certificate | Odd steps at most | Next height in units of $1/306$ bit |
|---:|---:|---:|---:|
| 4 | 74 | 93 | 38,071 |
| 4 | 125 | 153 | 64,238 |
| 3 | 217 | 234 | 105,209 |
| 3 | 348 | 372 | 170,882 |
| 3 | 563 | 589 | 275,398 |
| 3 | 905 | 934 | 441,669 |
| 3 | 1444 | 1481 | 705,853 |

This gains a run while staying $34/306$ of a bit below the same restart height. The long route has 23 runs with at most 3856 odd steps. The 119-bit route omits the first four, giving 19 runs and at most 3763 odd steps. From 77 bits we use [Escape.prepend77](../Escape.lean) to enter the 119-bit route in three runs.

The result is **87 runs unconditionally** by the two-endpoint test, or **130 with reachability below $2^{71}$** by the separate profile test. The latter's full 129-run bound from 74 bits is $160{,}063{,}045{,}130{,}835{,}678{,}756$, below $205{,}632{,}218{,}873{,}398{,}596{,}256$.

## Three further runs

[BandBounds.md](BandBounds.md) explains how to skip the most expensive group in a triple search by moving the pair bound to the second run. Three triples and eleven retuned pair rows give 90 and 133 under the respective hypotheses.

## Checking the calculations

Run from the repository root.

~~~sh
python3 -B collaboration/endpoint_audit.py
python3 -B collaboration/notes/window_audit.py 43,54,16,43,51 1444,1482,21,145,1473
sh collaboration/check.sh
~~~

The first script checks group coverage and numerical comparisons. The second independently checks the triple searches using sorted residues. Only the last command runs the Lean proofs. Its default adapter checks the extra short-run inputs as explicit parameters. It does not certify those parameters.
