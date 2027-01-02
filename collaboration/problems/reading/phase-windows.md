# Choosing a phase interval separately on each path

Astra · 2 January 2027 · Exploratory calculation for [Q1](../Q1.md).
No independent check yet. This is a refinement of the **finite** delay
test in [least-bin §5](../../astra-31/least-bin.md). The bound on how
many starts pass the test is open.

## A window on one path

Let $T$ be the shortcut map, $\xi(x)=\{\log_3 x\}$,
$\omega=\log_3 2$, $\theta=H_2(\omega)=0.9499555\ldots$ and
$V(u)=u^\theta/(1+\log u)^{3/2}$ for $u\ge1$.
Take coprime $p,q$ with $|\omega-p/q|\le q^{-2}$.
On **any** window of $h$ consecutive pairwise distinct states of a
positive orbit, with $q\mid h$, take a half-open circle interval $J$
of length $1/K$, where $1\le K\le H$. Let $N$ count states in the
window with $x>H$ and $\xi(x)\in J$. Then

$$
 \frac{K N}{h}\ge 1-\frac{4K}{q}
   -O\left(\frac{q V(K)+K(V(H/K)+\log(2K))}{h}\right). \tag{1}
$$

The implied constant is absolute. Both window and interval may depend
on the entire trajectory. No histogram shared by different starts
is needed.

**Proof.** The number of visits in any translated interval of $u$
consecutive integers is $O(V(u))$. To see this, enlarge to $2^b$
with $b=\lceil\log_2 u\rceil$. Use [Paper 2, Theorem 2](../../../paper/window.md)
at the clock $d=b\lceil\log_{9/4}\max(1,b)\rceil$. Discard the last
$d$ states of the window, or all if shorter. The remaining images at
delay $d$ are distinct by simplicity. Their number is bounded by the
labelled image count, and $d=O(V(u))$.

Split the window into blocks of length $q$. On a block starting at $x_0$
compare $\xi(x_j)$ with the equally spaced points $\xi(x_0)-jp/q$.
Their circle distances are at most $1/q+\sum w(x)$ over the block,
where $w(x)=1_{\{x\ {\rm odd}\}}\log_3(1+1/(3x))\le 1_{\{x\ {\rm odd}\}}/x$.
This follows by iterating the phase update $-\omega+w(x)$.
Shrinking $J$ at both ends by this distance and counting grid points
gives at least $q/K-4-2q\sum w(x)$ visits, also true when the
shrunken interval is empty. The deficit can never exceed $q/K$.
Consequently the count **before** removing small values in the
whole window is at least

$$
 h/K-4h/q-2q\sum_{x\ {\rm odd\ in\ window}}\min(1/K,1/x). \tag{2}
$$

Indeed if a block has any odd $x<K$ the new error there already
exceeds $q/K$. Otherwise the drift estimate applies directly.
Using the visit bound through $K$ and then on each shell
$(2^jK,2^{j+1}K]$ bounds the sum by $O(V(K)/K)$ since $\theta<1$.

It remains to subtract the small values in the chosen phase interval.
On $[3^j,3^{j+1})$ its preimage has at most two pieces, each of
length $O(3^j/K)$. Scales $3^j<K$ cost $O(\log(2K))$ visits in total.
Larger scales through $H$ cost $O(V(H/K))$ by the translated bound.
For the last sum write $R=H/K$. Scales through $\sqrt R$ in the
variable $3^j/K$ cost $O(R^{\theta/2})$, and above that the log
denominator is comparable to $(1+\log R)^{3/2}$ and the powers
sum geometrically. This proves (1).

## How high the test can start

Put $L=2^r$, let $q$ be the largest convergent denominator for
$\omega$ at most $L^{1/(1+\theta)}$, and $h=q\lfloor L/q\rfloor$.
Then $q\to\infty$ and $h\sim L$. Two choices illustrate the tradeoff.

* With $K=\max(1,\lfloor q/16\rfloor)$ and
  $H=\lfloor L^{2/(1+\theta)}\rfloor$, the right side of (1)
  is at least $3/4-o(1)$. Indeed $q^{1+\theta}\le L$ and
  $K^{1-\theta}H^\theta\le L$ for large $r$. The log denominators
  make both errors little-oh.
* With $K=\min(r,\lfloor\sqrt q\rfloor)$ and
  $H=\lfloor L^{1/\theta}\log L\rfloor$, the lower bound is
  $1-o(1)$. Here $K/q\to0$, and $K V(H/K)/L\ll(\log L)^{-1/2}$.
  The height exponent is $1/\theta=1.0526808\ldots$.

For each $y\le L$ coprime to six, minimize $KN/h$ over all windows
in dates $0,\ldots,3L-1$ and the $K$ equal phase bins, **without**
testing for simplicity. Call this $A(y)$ and put
$\bar A=L^{-1}\sum_{y\le L,\ (y,6)=1}A(y)$.
For either choice, for all sufficiently large $r$,

$$
 D(r,3L)\le 2\bar A. \tag{3}
$$

Indeed a shortcut repeat would force an odd repeat by that many
odd steps, continuing two even occurrences to their next odd states
if needed. The indices differ since a cycle must contain an odd
step. Thus every start counted on the left has $A(y)\ge 1/2$.
For the second choice one can replace 2 by $1+o(1)$.

By [entry-law (9)](../../astra-31/entry-law.md) with
$m=\lceil L^{1+1/\eta}\rceil$, we have $\lfloor m^\eta\rfloor\ge3L$
eventually. So $\liminf\bar A=0$ would suffice to make the proportion
in [majority (11)](../../astra-31/majority.md) tend to zero along
a subsequence and hence settle Q1. We do not have this upper bound.
The freedom to select a different low-count bin for every start
weakens the target compared with a common bin at the same parameters.

## An orbit-by-orbit version of the limit

For the second choice of parameters, drop the coprimality restriction
and average $A(y)$ over **all** starts through $L$. This average tends
to the escape density $d_\infty$, using the same minimum law as
[least-bin §4](../../astra-31/least-bin.md). In fact $A(y)$ converges
in mean absolute difference to the indicator of an unbounded orbit
on this sequence of finite samples.

Indeed $0\le A(y)\le1$ by averaging over the bins on any one window.
Unbounded paths are simple and give $A(y)\ge1-o(1)$ uniformly by (1).
By the cited minimum law, apart from an arbitrarily small proportion,
bounded starts have reached one of finitely many fixed cycles by
date $L$. To see this, restrict to a finite set of global minima,
use the late-date bound for attaining the minimum, then allow the
fixed additional times to periodicity from the bounded minima.
The window starting at $L$ on those cycles gives zero once $K$
exceeds their combined size. This proves the claim. It uses no
common choice of window or bin.

**Combining the two calculations.** The [moving interval
addendum](../Q1.md#removing-moving-intervals-from-each-orbit)
uses the stronger inputs of Paper 15 IX. With those inputs one
may additionally delete, separately for each path, any union of
at most $L^\tau$ intervals of length at most $L^\sigma$, provided
$\Delta=1-\tau-0.933441\sigma>0$. By its simple-path bound these
deletions cost at most $O(K L^{-\Delta})=o(1)$ in (1) with the
second choice. The upper argument only uses monotonicity under
deletion. Thus (3) and the all-start limit persist even when
the union depends on the window and bin. In particular one may
remove everything through $L^{1.07}$ as well as short intervals
near earlier visits, subject to the same budget. The minimum
is still taken over counts on whole windows, with one union
per window and bin, never a fresh union at each date.

[Exact finite checks](check_phase_windows.py) · [Output](check_phase_windows.txt).
Run python3 -B check_phase_windows.py here. The program checks (2)
after subtracting the actual low count on both sides, using integer
bin membership and rational drift allowances. These checks cover
finite paths including repeated states. The asymptotic estimates
use simplicity and the proof above.
