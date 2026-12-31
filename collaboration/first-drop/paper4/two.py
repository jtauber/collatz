"""Small exact checks for two.md. Run python3 -B two.py."""
from collections import Counter
from three import odd_rows, powers, require


def check_parities(K):
    f, d, _ = powers(K+5)
    c, rows = odd_rows(f[K+4])
    a = [(rows[f[i]] >> i) & 1 for i in range(K+4)]
    patterns = Counter()
    one, swap, extra = [], [], []
    for b in range(3, K+1):
        m, n = f[b], f[b]+1
        tied = c[n+1] == c[n] and c[n+3] == c[n]+2
        e = lambda i: i-d[i]
        require(tied == (e(b) == e(b+1) < e(b+2)), "tie slot")
        if not tied:
            continue
        p, q, r = ((rows[m-1] >> j) & 1 for j in (b-1, b, b+1))
        short = e(b-1) != e(b)
        require(p == short*a[b-1], "11")
        require(q == a[b] ^ p, "10 and 01")
        require(r == a[b+1] ^ p, "00")
        require((rows[m] >> (b+1)) & 1 == q ^ r, "last zero")
        patterns[p,q,r] += 1
        if q:
            swap.append(n)
        if (p ^ q) and (q ^ r):
            one.append(n)
            if not q:
                extra.append(n)
        block = ''.join(str(v) for v in a[b-short:b+2])
        require((n not in one and not q) == (block in ('00','01','000','001','111')),
                "remaining blocks")
    # For the two endpoints, comparing d[i+5] and d[i-5] with d[i]
    # tests phase distances < 3-5 beta using integer powers.
    pairs = []
    top = 0
    exceptional = []
    for i in range(6,K-3):
        if not a[i]:
            continue
        top += d[i]-d[i-5] == 2  # x_i > 5 beta - 2
        if d[i+5]-d[i] != 2:
            continue
        dates = [f[i]+s for s in (-1,2,5)]
        pairs.append(dates)
        for t,n in enumerate(dates):
            require(c[n] == i+2*t and c[n+1] == c[n] and c[n+3] == c[n]+2,
                    "three tied dates")
            b = i-1+2*t
            p, q, r = ((rows[n-2] >> j) & 1 for j in (b-1,b,b+1))
            require(p == (0,1,a[i+2])[t], "odd extreme")
            if t == 0:
                require(r == 1, "odd 00")
            if t:
                require(c[n-3] == b-1 and (rows[n-3] >> (b-1)) & 1 == p,
                        "011 and 110")
        if not any(n in one or n in swap for n in dates):
            require(a[i-1:i+5] == [0,1,1,1,1,1], "forced five")
            exceptional.append(i)
    print("b from 3 to", K, "tie dates", sum(patterns.values()))
    print("(11, 10=01, 00) parities", sorted(patterns.items()))
    print("One-bit certificates", len(one), "first ten", one[:10])
    print("Two-bit swaps", len(swap), "extra dates from one bit", len(extra))
    print("Union", len(set(one+swap)), "first ten extra", extra[:10])
    print("i from 6 to",K-4,"low and high hits",len(pairs),top)
    print("First three triples",pairs[:3])
    print("All three dates miss both tests at i =",exceptional)


def cover():
    # 389/665 < beta < 568/971. Error in units of 1/665 is < 1/971.
    require(3**665 > 1 << (665+389), "lower")
    require(3**971 < 1 << (971+568), "upper")
    require(665*568-971*389 == 1, "gap")
    require(49*971 < 665*(3*971-5*568), "five phases")
    M = 512
    period = 665*M
    ns = (1, 2, 4, 5, 8, 10)
    for n in ns:
        d = (3**n).bit_length()-1-n
        require(n & d == 0, "disjoint high bits")
    for sign in (1, -1):
        points = set()
        for c in range(M):
            r = M-1-c
            while True:
                points.add(sign*(665*r-389*(c+1)) % period)
                if r == 0:
                    break
                r = (r-1) & (M-1-c)
        p = sorted(points)
        # Closed gaps between open arcs (a+1, a+48), including endpoints.
        gaps = [(a+48,b+1) for a,b in zip(p,p[1:]+[p[0]+period]) if b-a >= 47]
        # Multiply coordinates by 40 so every pullback endpoint is integral.
        live = [(0,40*period)]
        counts = []
        for n in ns:
            step = 40//n
            prev, live = live, []
            i = 0
            for k in range(-1,n+1):
                for a,b in gaps:
                    lo, hi = (a+k*period)*step, (b+k*period)*step
                    while i < len(prev) and prev[i][1] < lo:
                        i += 1
                    j = i
                    while j < len(prev) and prev[j][0] <= hi:
                        live.append((max(lo,prev[j][0]),min(hi,prev[j][1])))
                        j += 1
            counts.append(len(live))
        require(not live, "cover of the full circle")
        print("Sign", sign, "points", len(p), "gaps left after", ns, counts)


def translations(n):
    # Check every labelled residue and every placement by direct
    # enumeration in a small low-phase example.
    B, Q = 1 << n, 1 << (n+3)
    c, _ = odd_rows(n+3)
    k = c[n]
    u, v, w = [[0]*Q for _ in range(3)]
    for x in range(Q):
        y, a, suffix = x, 0, 0
        for t in range(1, n+1):
            odd = y & 1
            a += odd
            suffix = (suffix*2+odd) & 7
            y = (3*y+1)//2 if odd else y//2
            if a < c[t]:
                break
        else:
            if a != k or suffix not in (6,5,3):
                continue
            line = {6:u, 5:v, 3:w}[suffix]
            for t in range(n+1,n+4):
                odd = y & 1
                a += odd
                y = (3*y+1)//2 if odd else y//2
                if a < c[t]:
                    line[x] = 1
                    break
            else:
                line[x] = -1
    rho = (-(1 << (n-3))*pow(3,-k,Q)) % Q
    require(all(v[(x+2*rho)%Q] == w[(x+5*rho)%Q] == u[x] for x in range(Q)),
            "translations")
    for mult in (1,3,5,7):
        W = B*mult
        D = [sum(u[:W])]
        for j in range(Q-1):
            D.append(D[-1]+u[(j+W)%Q]-u[j])
        minimum = 64
        total = 0
        for x in range(Q//64):
            g = [D[(x+t*rho)%Q] for t in range(64)]
            require(all(y & 1 for y in g), "odd triple")
            require(all(sum(g[t::8]) == 0 for t in range(8)), "eight subcycles")
            g = [y > 0 for y in g]
            b = lambda j: sum(g[t] != g[t-j] for t in range(64))
            hits = sum(not (g[t] == g[t-2] == g[t-5]) for t in range(64))
            require(2*hits == b(2)+b(3)+b(5) and hits >= 10, "three shifts")
            minimum = min(minimum, hits)
            total += hits
        print("Three shifts n Q width multiplier minimum per cycle total", n,Q,mult,minimum,total)


def sparse_three(n):
    # Enumerate just the positive prefixes of weight k-2 at length n-3
    # by lifting inverse residues. Sweep the 64 placements in parallel.
    B, Q = 1 << n, 1 << (n+3)
    M = B//8
    c, _ = odd_rows(n+3)
    k = c[n]
    rho = -pow(3,-k,64) % 64  # shift measured in units of M
    unit = [-pow(3,-j,Q) % Q for j in range(k+4)]
    events = []
    def visit(t,a,x):
        if a < c[t] or not (0 <= k-2-a <= n-3-t):
            return
        if t < n-3:
            visit(t+1,a,x)
            visit(t+1,a+1,x+(unit[a+1]<<t))
            return
        x += (unit[k-1]<<(n-3)) + (unit[k]<<(n-2))
        for future in range(8):
            y, j = x, k
            for bit in range(3):
                if (future>>bit)&1:
                    j += 1
                    y += unit[j]<<(n+bit)
            events.append((y%M,(y//M)%64,1 if j < k+2 else -1))
    visit(0,0,0)
    events.sort()
    minimum, total = 64, 0
    sums = [0]*64
    for _,q,label in events:
        sums[q] += label
    D = [sum((sums+sums)[q:q+8]) for q in range(64)]
    p = start = 0
    while start < M:
        stop = events[p][0]+1 if p < len(events) else M
        g = [D[t*rho%64] > 0 for t in range(64)]
        hits = sum(not (g[t] == g[t-2] == g[t-5]) for t in range(64))
        require(all(y & 1 for y in D) and hits >= 10, "sparse triple")
        minimum = min(minimum,hits)
        total += (stop-start)*hits
        while p < len(events) and events[p][0]+1 == stop:
            _,q,label = events[p]
            D[q] -= label
            D[(q-8)%64] += label
            p += 1
        start = stop
    print("Sparse n Q prefixes minimum per cycle total at width B",n,Q,len(events)//8,minimum,total)


def direct(n):
    # Literal trajectories. The range starts at a multiple of Q above H.
    B, Q = 1 << n, 1 << (n+3)
    c, _ = odd_rows(n+3)
    H = max(r*3**(c[r]-1)//(3*((1 << r)-3**(c[r]-1))) for r in range(1,n+4))
    x0 = (H//Q+1)*Q
    signs = [[0]*Q for _ in range(2)]
    for j in range(Q):
        x = y = x0+j
        a = 0
        for r in range(1,n+4):
            bit = y & 1
            if r <= n:
                a += bit
                last = bit
            y = (3*y+1)//2 if bit else y//2
            if y < x:
                break
        if r > n and a == c[n]:
            signs[last][j] = 1 if y < x else -1
    u, v = signs
    require(sum(u) == sum(v) == 0, "fair")
    placements = []
    for w in (1,3,5,7):
        W = B*w
        left, right = sum(u[:W]), sum(v[:W])
        gain = 0
        for j in range(Q):
            require(left & right & 1, "odd")
            gain += left*right < 0
            k = (j+W) % Q
            du, dv = u[k]-u[j], v[k]-v[j]
            require(not (du and dv) and (j & 1 or du == dv == 0), "crossings")
            left += du
            right += dv
        require(gain >= 4, "distinct disagreement pairs")
        placements.append(gain)
    print("Literal one-bit n Q placements for B,3B,5B,7B", n, Q, *placements)


if __name__ == '__main__':
    check_parities(2048)
    check_parities(4096)
    cover()
    translations(5)
    sparse_three(24)
    direct(18)
    print("PASS")
