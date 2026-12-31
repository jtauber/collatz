"""Integer certificates for labelled Collatz image counts at finite clocks.

Run with Python 3.9+. No nonstandard libraries. See FiniteCover.md.
"""


def check(ok, where):
    if not ok:
        raise ValueError(where)


def cover(w, U):
    """Cover w consecutive integers by translated intervals with known prices."""
    best = w
    cost = 0
    while w:
        b = w.bit_length()-1
        if w != 1 << b:
            best = min(best, cost+U[b+1])
        cost += U[b]
        w -= 1 << b
    return min(cost, best)


def layers(N, depth):
    """Two profiles for unrestricted sources and sources coprime to 3."""
    plain = [1 << n for n in range(N+1)]
    unit = [w-w//3 for w in plain]
    widths = []
    z = 1
    while z <= 1 << N:
        a = len(widths)
        w = z + (z >> a) if a else 1
        if w > 1 << N:
            break
        widths.append(w)
        z *= 3
    for _ in range(depth):
        # The zero-odd class costs 1. Every positive weight ends off 3Z.
        lookup = [cover(w, unit) for w in widths]
        fresh = [1]
        sparse = [1]
        P = Q = [1,0]
        for n in range(1,N+1):
            length = 1 << n
            count = length - length//3
            P = [length]+[x+y for x,y in zip(P,P[1:])]+[0]
            Q = [count]+[min(count,x+y) for x,y in zip(Q,Q[1:])]+[0]
            paid = 0
            x = min(plain[n],2*fresh[-1])
            y = min(unit[n],2*sparse[-1])
            # Low counts below k are paid by interval covers, the rest by tails.
            for k, (w, c) in enumerate(zip(widths, lookup),1):
                if w > length:
                    break
                paid += c
                x = min(x, paid+P[k])
                y = min(y, paid+Q[k])
            fresh.append(x)
            sparse.append(y)
        plain, unit = fresh,sparse
        yield plain,unit


def half_tail(n):
    """Count all length-n words that could avoid halving a source >=2^q."""
    q = n//2
    P = [1]
    power = [3**k for k in range(n+1)]
    for i in range(1,n+1):
        P = [P[0]] + [x+y for x,y in zip(P,P[1:])] + [P[-1]]
        # 3^k/2^i + ((3/2)^k-1)/2^q >= 1/2 after clearing 2^(i+q)
        for k in range(i+1):
            if (power[k] << q) + ((power[k]-(1<<k)) << (i-k)) >= 1 << (i+q-1):
                break
            P[k] = 0
    return min(1 << n, sum(P)+(1<<q)-1)


def small_check():
    """Compare both families with direct iteration on small translated intervals."""
    tables = list(layers(10,5))
    intervals = 0
    for n in range(1,11):
        bound = half_tail(n)
        size = 1 << n
        for start in list(range(65)) + [size-1, 5*size+1, 3**40-15]:
            initial = list(range(start, start+size))
            y = initial.copy()
            k = [0]*size
            avoid = [x != 0 for x in initial]
            for j,(plain,unit) in enumerate(tables,1):
                for _ in range(n):
                    for i, a in enumerate(y):
                        k[i] += a % 2
                        y[i] = (3*a+1)//2 if a % 2 else a//2
                        avoid[i] &= 2*y[i] >= initial[i]
                if j == 1:
                    check(sum(avoid) <= bound, ("halving", n, start))
                labels = set(zip(y,k))
                off3 = {(y[i],k[i]) for i in range(size) if initial[i] % 3}
                check(len(labels) <= plain[n], ("all", n, start, j))
                check(len(off3) <= unit[n], ("off 3Z", n, start, j))
            intervals += 1
    print(f"Direct comparison passed on {intervals} small translated intervals.")


def main():
    small_check()
    ns = (64,128,256,512,1024,2048)
    savings = [
        (3,5,10,19,37,73),
        (3,7,13,25,48,95),
        (4,7,14,27,52,102),
        (4,7,14,27,53,104),
        (4,8,14,28,54,105),
        (7,12,19,34,61,113),
    ]
    halving = {n:half_tail(n) for n in ns}
    for n, b in zip(ns, savings[-1]):
        check(halving[n] < 1 << (n-b), ("half", n))
    print("n:                 ", *ns)
    print("halving bits saved:", *savings[-1])
    for j,(plain,unit) in enumerate(layers(max(ns),5),1):
        for n,b in zip(ns,savings[j-1]):
            check(plain[n] < 1 << (n-b), ("cover", j, n))
        print(f"at {j}n, bits saved:  ", *savings[j-1])
    check(plain[512]*10**12 < 3501*(1 << 512), "512 pp trillion")
    check(halving[512]*10**15 < 55358*(1 << 512), "512 pp quadrillion")
    print("512-bit labelled bound at 2560 steps:", plain[512])
    print("512-bit halving-failure bound at 512 steps:", halving[512])


if __name__ == "__main__":
    main()
