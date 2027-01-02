### 50. Counting all suffixes at a reached cell

The short-block test of §48 concerns the total mass lost over several steps. A single experiment at the last depth lets us study that loss by comparing many suffixes at once. Continue to write $p=p_*$ and $r=1-p$.

At depth $i\ge0$ sample a length $j_0$ and a reached cell $y$ at that length, assigning each such pair probability $p^i r^{j_0-i}/M_i$. Independently generate bits backwards under Bernoulli$(p)$ until the $s$th one, inclusive, for $s\ge1$. Append this suffix $w$ in forward order. The output is a length $j=j_0+|w|$ and a cell $z$ at depth $i+s$. Write $N=N(j,z)$ for the number of distinct suffixes of weight $s$ beginning in one among the words at this output.

**Proposition IV.45.** Conditionally on the output the sampled suffix is uniform among the $N$ possibilities, and
$$
     \Pr(j,z)=N(j,z)p^{i+s}r^{j-i-s}/M_i,\qquad
                  \mathbb E[1/N]=M_{i+s}/M_i .
$$
In §48 we may require every opposite-final pair to pass the local tests. Suppose the short-block hypothesis there fails on an eligible block of large dyadic size $s$, in either version. Put $H=\lfloor h_s/64\rfloor$. With probability $1-O(e^{-c\ln^2 H})$ the output admits at least $e^{h_s/10}$ distinct suffixes with the following simultaneous property. For any two of them strip the longest common terminal string. The pieces left have the same weight $q\ge H$. On their last $q$ bits the tests of §§47–49 hold with observation size $q$, any one fixed partition tolerance and list rule, and $x=(\ln q)^2$ in §49. In particular there are strictly between $q^\eta$ and $0.488q$ disagreements there.

**Proof.** For any fixed binary suffix of length $l$ and weight $h\le t$ the number of cells at length $j\ge l$ and depth $t$ admitting that suffix is exactly $R_{j-l}(t-h)$. Indeed the map from the prefix cell is
$$
             y\longmapsto 2^{-l}(3^h y+Q(w))\pmod{3^t},
$$
which is injective modulo $3^{t-h}$ on the input side. The total mass summed over lengths is thus $p^h r^{l-h} M_{t-h}$. This proves the estimate of §48 for any pair by summing over the same exceptional set of individual words. The proof of the short-block implication uses only that estimate and works with the smaller retained count.

Each full word has a unique cut at the $s$th one from the right. Each admissible triple $(j,z,w)$ therefore has mass $p^{i+s}r^{j-i-s}/M_i$, since the prefix cell is unique and the stopping law assigns mass $p^s r^{|w|-s}$ to $w$. Summing first over suffixes proves uniformity and the output law. Cancelling the multiplicity before summing over outputs proves the reciprocal formula.

Read forwards, the stopped word is a concatenation of $s$ strings $1\,0^{e-1}$ with independent geometric$(p)$ lengths $e$. It is a segment of an infinite stream with first bit one and subsequent bits independent Bernoulli$(p)$. For every $H\le q\le s$ require the first $q$ complete strings to have total length at most $4q$. Require also the individual-word tests used in §§47–49 on every length-$q$ interval of the word ending within the first $4q$ positions. At each $q$ the length error is exponentially small by a binomial tail. On each deterministic interval of the infinite stream the density relative to free bits is at most $1/p$. Summing the exceptions over at most $4q$ positions and then over $q\ge H$ costs $O(e^{-c\ln^2 H})$.

Among the present suffixes passing these requirements choose one from each class with the same last $s-H$ complete strings. Each class has at most $2^{4H+1}$ members by the length bound. No suffix can be a proper terminal segment of another since both start in one and have equal weight. On stripping common final bits from distinct representatives, the last bits left therefore differ and the remaining weight $q$ is at least $H$. Indeed $q<H$ would leave the last $s-H$ complete strings in common. Appending the stripped bits is injective on the earlier cells, so we have an opposite-final pair. Each remaining piece has length between $q$ and $4q$, even when the lengths differ, and hence both intervals of $q$ bits have been tested.

Failure gives $M_{i+s}/M_i<e^{-h_s/3}$ by telescoping. Thus $\Pr(N<e^{h_s/6})\le e^{-h_s/6}$. By conditional uniformity the expected fraction failing the individual requirements is $O(e^{-c\ln^2 H})$. Except with twice this error at least half the suffixes pass. The number of representatives is then at least $e^{h_s/6}/2^{4H+2}\ge e^{h_s/10}$ outside the stated exception.

A fixed positive probability of absence of such a family would therefore suffice for the short-block hypothesis. Conversely, if $\sqrt n M_n$ has positive limit then $\Pr(N>1)\le2(1-M_{i+s}/M_i)=o(1)$ uniformly on these blocks. Neither the required absence estimate nor the retained bound of §43 has been established.
