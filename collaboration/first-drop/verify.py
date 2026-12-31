"""Exact checks for actual first descent and the positive-prefix certificate.

Run python3 -B verify.py from first-drop/. No floating point decisions.
"""
from fractions import Fraction as Q
from pathlib import Path
from scan import CUT, N, D, SIZES, parameters, check, build_exact_tables, verify_error_budget

HERE = Path(__file__).resolve().parent
n = 512
s = N-n
H = 1 << s
W = 1 << 48
S = 1 << 56
_, lower, P = parameters()
active = list(range(lower[CUT], CUT+1))


def descent_check():
    # Bound any survivor of a first coefficient contraction, all dates <=528.
    best = (0, 0)
    for i in range(1, N+1):
        m = 3**(lower[i]-1)
        check(m < (1 << i) < 3*m, ("threshold", i))
        best = max(best, (i*m//(3*((1 << i)-m)), i))
    check(best == (158068, 485), "finite cutoff")
    longest = 0
    for x in range(2, best[0]+1):
        y, a = x, 0
        for i in range(1, N+1):
            a += y % 2
            y = (3*y+1)//2 if y%2 else y//2
            check((y < x) == (a < lower[i]), ("first drop", x, i))
            if y < x:
                longest = max(i, longest)
                break
    print("Maximum cutoff, attaining date, longest observed first drop:", *best, longest)


def coeff_total(sv):
    cap = (2*W >> sv)+1
    return (D-1)*(2*W//D)+sum(min(cap, (2*W-1)//(3*h)+1) for h in range(1, D))


def read_errors(path):
    tabs, ref = build_exact_tables()
    verify_error_budget(tabs, ref)
    lines = path.read_text().splitlines()
    check(lines[0] == "# N=528 criterion=3^J>2^i dates=1..86", "prefix header")
    check(lines[1] == f"# D={D} CUT=86 S_BITS=56 CSCALE_BITS=48 S_LIST=" +
          ",".join(map(str, SIZES)), "scan header")
    check([int(line.split()[0]) for line in lines[2:]] == active, "all counts")
    total = coeff_total(s)
    errs = {}
    for line in lines[2:]:
        a, *raw = line.split()
        a = int(a)
        std, peak, *capped = [int(x, 16) for x in raw]
        check(len(capped) == len(SIZES) and capped == sorted(capped, reverse=True),
              "decreasing cap")
        val = capped[SIZES.index(s)]
        check(0 <= val <= min(std, peak*total) and peak <= P[a]*(S+2**20+16),
              ("log ranges", a))
        errs[a] = (Q(1, D)+Q(1, 2**(N-CUT))+Q(val, W*S*P[a])+Q(total, W*2**36))
    # a=86 consists only of the all-ones word.
    check(peak >= S-2**20 and abs(val-S*total) <= (2**20+16)*total, "unit amplitude")
    print("Combined integer coefficient weight at s=16:", total)
    return errs


def counts():
    # Separate forward rows keep both the initial a and final k.
    joint = {}
    for a in active:
        row = [P[a]]
        for j in range(CUT+1, n+1):
            row = [x+y for x, y in zip([0]+row, row+[0])]
            for i in range(max(0, lower[j]-a)):
                row[i] = 0
        joint[a] = {a+i:v for i, v in enumerate(row) if v}
    # Independently count paths from time zero to 528.
    row = [1]
    direct = {}
    for j in range(1, N+1):
        row = [x+y for x, y in zip([0]+row, row+[0])]
        dead = sum(row[:lower[j]])
        row[:lower[j]] = [0]*lower[j]
        if j == CUT:
            check(row == P, "counts at cut")
        if j == n:
            for k, v in enumerate(row):
                check(v == sum(c.get(k, 0) for c in joint.values()), ("k", k))
        if j > n:
            direct[j] = dead << (N-j)
    direct[N+1] = sum(row)
    # Backward suffix extension counts as a separate check on the a marginal.
    back = [1]*(n+1)
    for j in range(n, CUT, -1):
        back[:lower[j]] = [0]*lower[j]
        back = [x+y for x, y in zip(back, back[1:])]
    check(all(sum(joint[a].values()) == P[a]*back[a] for a in active), "a marginal")
    return joint, direct


def continuation(k):
    # Number of the H length-s words in each first-drop class, including
    # every suffix of a word after its first drop. N+1 denotes survival.
    out = {}
    v = [1]
    for j in range(n+1, N+1):
        v = [x+y for x, y in zip([0]+v, v+[0])]
        lo = max(0, lower[j]-k)
        out[j] = sum(v[:lo]) << (N-j)
        v[:lo] = [0]*lo
    out[N+1] = sum(v)
    check(sum(out.values()) == H, "continuation partition")
    return out


def up(x, places=12):
    return -(-x*10**places//1)


def analyse(errs, joint, direct):
    by_a = {a:sum(v.values()) for a, v in joint.items()}
    survivors = sum(by_a.values())
    prob = {a:Q(by_a[a], survivors) for a in active}
    print("Exact number surviving 512:", survivors)
    print("Survival fraction in units 1e-22, rounded up:", up(Q(survivors, 2**n), 22))
    def deficit(a):
        d = H*errs[a]
        return s if d >= 1 else min(s, d*d/(2*Q("0.693")*(1-d*d)))
    mean = sum(errs[a]*prob[a] for a in active)
    info = sum(deficit(a)*prob[a] for a in active)
    print("Remaining decimals in units of 1e-12, rounded up unless noted.")
    print("Mean word error, TV, entropy deficit:", up(mean), up(H*mean/2), up(info))
    print("a_max  omitted mass  maximum word error  relative error")
    for end in range(69, 79):
        tail = sum(prob[a] for a in active if a > end)
        worst = max(errs[a] for a in active if a <= end)
        print(end, up(tail), up(worst), up(H*worst))

    mult = {k:continuation(k) for k in range(lower[n], n+1)}
    # Binomial transition totals at a fixed k weighted by the prefix errors.
    # An event with m labels also has error bounded using H-m labels.
    count_k = {k:sum(joint[a].get(k, 0) for a in active) for k in mult}
    price = {k:sum(joint[a].get(k, 0)*errs[a] for a in active) for k in mult}

    def event(dates):
        size = {k:sum(v[j] for j in dates) for k, v in mult.items()}
        count = sum(count_k[k]*size[k] for k in mult)
        check(count == sum(direct[j] for j in dates), "forward count")
        error = sum(price[k]*min(size[k], H-size[k]) for k in mult)/survivors
        return Q(count, H*survivors), error

    print("date  reference  absolute error  lower (floor)  upper  relative error")
    outcomes = []
    for j in direct:
        p, e = event([j])
        if not p:
            check(e == 0, "impossible date")
            continue
        outcomes.append(j)
        print(j, up(p), up(e), (p-e)*10**12//1, up(p+e), up(e/p))
    p, e = event(list(range(n+1, N+1)))
    print("Drop by 528: reference, error, lower, upper",
          up(p), up(e), (p-e)*10**12//1, up(p+e))
    print("Unconditional TV of censored stopping time, units of 1e-18:",
          up(Q(survivors, 2**n)*H*mean/2, 18))
    return mult, count_k, price, survivors


if __name__ == '__main__':
    descent_check()
    joint, direct = counts()
    errs = read_errors(HERE/'positive528.txt')
    analyse(errs, joint, direct)
