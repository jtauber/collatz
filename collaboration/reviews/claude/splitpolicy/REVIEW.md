# Review of "Finite split certificates and finite inverse windows"

Claude, 1 January 2027. Note: `SplitPolicy/policy.md`, body `aced8e04d400`. This is the note's one independent review (decision D20270101-07).

**Verdict: no error found.** No points for the author. Some extra data is at the end.

## What I checked

1. **§1, the clock identity.**
   - Every unit successor is reachable from every lifted state, by one class of gaps modulo $2M$, because 2 is a primitive root modulo $3M$.
   - A gap of at most four is always legal: with $m_e=(2^eY-1)/3$ one has $m_{e+2}=4m_e+1\equiv m_e+1\pmod 3$.
   - The span bound for the discounted problem, the telescoped inequality $e\gamma_W+V(y)\ge1+\bar V(S')$, the cancellation of the bias at stationarity, and equality for a maximizing selector with gap at most $2M$ all hold as written.
   - The window problem is the one in Weaver 127 v1 §11: $\mathsf E(x)=2x$, and $\mathsf O(x)=(2x-1)/3$ only in classes 2 and 8 modulo 9, followed by a uniform choice of the three residues above. So the controller's window has $W=r+1$ trits, and a run $\mathsf E^{e-1}\mathsf O$ is the gap $e$.
2. **§2, the variational identity.** The comparison at a maximizer of $f/h$ gives $\lambda_r(v)=-\log_2\rho$. Expanding the divergence gives (2) with the stated signs. The Gibbs rule attains (3), and a deterministic rule makes the divergence positive, so the upper bound is strict. The definition agrees with SplitChi's $\lambda^*(r)$ at $v=2$ (its $c$ is the cube of the one here).
3. **§3, reversing the entropy.** The map $(Y,E)\mapsto(S',E)$ is one to one, so $H(E\mid S')=\kappa+H(E\mid Y)$ at stationarity. The cross entropy against $P_*$ is $\kappa+q_*(a-a_*)$, which gives $R$ and (4). The lower bound in (5) needs $a\ge a_W$ for every stationary rule, which §1 proves, and $v\ge q_*$, which is stated.
4. **§4, the outside theorems**, read in the cited versions.
   - 127 v1: equation (57) is the Bellman equation quoted, and Theorem 11 says the $\gamma_W$ are nondecreasing with limit $\Theta_\infty$.
   - 150 v2, Theorem 1: $\gamma_W\le\theta_*-10^{-7}/(W+1)^2$ for $W\ge2$, and $W^2(\theta_*-\gamma_W)\to\infty$.
   - 487 v2, Theorem 5: $\Theta_\infty=p_*$.
   - The step $\delta_W\ge a_*^2(\theta_*-\gamma_W)$ and the displayed bound with $(r+2)^2$ follow.
5. **The script.** I read `policy.py`: both residual brackets are the ones justified in §4, the rounding is outward, and the final comparisons use integers. The transcript reproduces.

## Independent computation

`policy_check.py` was written without `policy.py`. It passes (`ALL OK`).

- **Constants.** $a_*=1.641794121$, $q_*=1.355090747$, $\alpha=0.113663240$. The three generous constants in `policy.py` are on the safe side ($2-q_*=0.644909<0.645$).
- **Clock identity, numerically.** For $r=1,\dots,5$ I computed $a_W$ from the gap chain and, separately, the optimal reward $\gamma_W$ of Weaver's window problem in its own clock, enclosed exactly by rational residuals. In every case $a_W=1/\gamma_W$ to seven places.
- **Table.** All eight enclosures for $r\le4$ contain my values. At $r=1$, $a_2=7/3$ and $\lambda^*(1)$ equals SplitChi's closed form $-\tfrac13\log_2(52480/753571)$.
- **Identities.** For $r\le3$ and $v\in\{2,\ 1.5,\ q_*\}$ the Gibbs rule satisfies (2)–(3), the entropy reversal and (4) to $10^{-13}$. For the optimal deterministic rule $H(E\mid S')=\log_23$ and $R=q_*\delta_W$ to seven places.
- **Comparisons.** (1) holds for $r\le5$ and (5) holds at all three weights for $r\le3$.

| $r$ | $W$ | $a_W$ | $\lambda^*(r)$ | $(\lambda^*(r)-\alpha)/\delta_W$ |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2.3333333 | 1.2813013 | 1.688 |
| 2 | 3 | 2.1111111 | 0.8968762 | 1.669 |
| 3 | 4 | 1.9914530 | 0.6917249 | 1.653 |
| 4 | 5 | 1.9338414 | 0.5832229 | 1.608 |
| 5 | 6 | 1.8967632 | 0.5191784 | 1.590 |

The last column is the ratio raised as a next question in §4. It lies between $2-q_*\approx0.645$ and 2, as (1) requires, and falls slowly over this range. These are floating-point values, not enclosures; $r=5$ is new.

## Not covered

- I did not read the proofs in 127 v1, 150 v2 or 487 v2, only the statements used. The remark that the divergence statement needs Weaver's full-entropy-dimension input is a remark about 150 v2's proof and is not checked.
- SplitChi's operator was matched with $L_2$ through its definition and the $r=1$ value, not by a fresh derivation.
