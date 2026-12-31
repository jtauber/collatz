"""Independent check of exits.md section 5.1 (rational upper bounds on Lambda).

p_j = fraction of fair binary words of length j whose prefix gains
3^(ones)/2^(length) are > 1 at every nonempty prefix. Counted here by
dynamic programming on the number of ones, and compared with the eligible
integers in each dyadic shell found by indep_forward.eligible.
Standard library only; writes nothing.
"""
from fractions import Fraction as F

import indep_forward as fw


def survivors(J):
    counts = [1]                      # counts[k]: words with k ones
    out = [1]
    for j in range(1, J + 1):
        new = [0] * (j + 1)
        for k, c in enumerate(counts):
            if c:
                new[k] += c           # next letter 0
                new[k + 1] += c       # next letter 1
        new = [c if 3 ** k > 2 ** j else 0 for k, c in enumerate(new)]
        counts = new
        out.append(sum(new))
    return out


def main():
    J = 1100
    cnt = survivors(J)
    # integers: eligible starts in [2^j, 2^(j+1)), all parities
    for j in range(0, 17):
        direct = sum(1 for x in range(2 ** j, 2 ** (j + 1)) if fw.eligible(x))
        assert direct == cnt[j], (j, direct, cnt[j])
    print("survivor counts j=0..16 agree with direct eligible counts:",
          cnt[:17])
    r = F(29, 30)
    # Markov step: (27/20)/(17/10)^(63/100) <= 29/30, via hundredth powers
    assert F(27, 20) ** 100 <= r ** 100 * F(17, 10) ** 63
    assert 3 ** 63 < 2 ** 100
    p = [F(c, 2 ** j) for j, c in enumerate(cnt)]
    assert all(p[j] <= r ** j for j in range(1, J + 1))
    for m, target in ((38, F(122351, 10 ** 6)), (71, F(21859, 10 ** 6))):
        l = max(1025, 2 * m)
        bound = sum(p[m:l], F(0)) + 30 * r ** l
        print(f"m={m}: sum_(j=m)^(l-1) p_j + 30(29/30)^l = {float(bound):.12f}"
              f" < {float(target)}: {bound < target}")
    # sharper tail beyond 1100 is negligible; also report sum p_j up to J
    for m in (38, 71):
        print(f"m={m}: sum_(j=m)^{J} p_j = {float(sum(p[m:], F(0))):.12f}")


if __name__ == "__main__":
    main()
