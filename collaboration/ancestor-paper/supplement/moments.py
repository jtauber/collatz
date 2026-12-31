"""Upper certificate by keeping only strict improvements over shorter words."""
from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def increments(n):
    # All gains as integers in units 2^(-scale).
    scale = (3**n).bit_length()
    one = 1 << scale
    past = [{0:one}]
    modulus = 1
    for k in range(1,n+1):
        modulus *= 3
        inv = [pow(2,-ell,modulus) for ell in range(scale+1)]
        candidates = {}
        for z,g in past[-1].items():
            h = 3*g
            for ell in range(1, (h//one).bit_length()+1):
                if (h >> ell)<=one:
                    break
                check(h % (1<<ell)==0, "gain precision")
                y = (3*z+1)*inv[ell] % modulus
                if h>>ell > candidates.get(y,0):
                    candidates[y] = h>>ell
        records = {}
        change = 0
        for y,g in candidates.items():
            z = y
            q = modulus
            for j in range(k-1,-1,-1):
                q //= 3
                z %= q
                old = past[j].get(z)
                if old is not None:
                    if g > old:
                        records[y] = g
                        change += (g-old)*(g+old)
                    break
        del candidates
        past.append(records)
        yield k, len(records), F(change,modulus*one**2)


def main():
    x = F(473,985)
    lower = 2*sum(x**i/i for i in range(1,81,2))/3
    prev = F(1)
    for k,n,inc in increments(18):
        check(0 < inc <= prev, "monotonicity")
        if k<=2:
            check(inc == (F(5,12),F(197,576))[k-1],"hand values")
        print(k,n,inc, "upper in billionths", -(-inc*10**9//lower))
        prev = inc
    check(inc/lower<F(54802,100000),"upper bound")
    print("PASS")


if __name__ == "__main__":
    main()
