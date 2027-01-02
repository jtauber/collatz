"""Small grouped triple budgets by independent modular arithmetic."""


def obstruction(B, H, L, groups, pair):
    for j in range(groups):
        a, b = 1+j*B//groups, (j+1)*B//groups
        D = H-b
        P = D+L
        M = 1 << P
        T = 3**(b-a) << (B-b)
        u = pow(3, -a, M)
        for m in range(1, pair-a+1):
            assert m <= D
            c = (pow(3, -a-m, M) << m) % M
            shifts = [(u+((c-u) << ell)) % M for ell in range(1, P+1)]
            if min(shifts) <= T:
                return a, b, m, P
            for q in range(2, P-m):
                target = (c << q) % M
                mask = (1 << (D+min(q, L)))-1
                for i in range(q-1):
                    if (shifts[i]-target) & mask <= T:
                        return a, b, m, q
    return None


if __name__ == "__main__":
    for groups in (22, 24, 27, 30, 33):
        for L in (5, 9, 12):
            hit = obstruction(131, 153, L, groups, 145)
            print(groups, L, hit)
            if hit is None:
                break
