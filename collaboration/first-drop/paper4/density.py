"""Exact finite checks for density.md. Python 3.9+, no external data or packages."""

from math import gcd


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


ENDINGS = (
    # L, r, 3^k w reduced up to sign, t, f, input V
    (5, 2, (1,2,3), 44, 27, 100700397793112),
    (5, 2, (1,2,3), 36, 22, 251884350104),
    (5, 2, (1,3), 47, 29, 723017682340902),
    (5, 2, (2,), 89, 56, 2675513624049370911248133670),
    (7, 3, (4,), 29, 18, 973592486),
    (7, 3, (4,), 21, 13, 3412696),
    (7, 3, (4,), 32, 20, 18113866660),
)


# Rows in order of increasing start x-j, from recurrence.md section 2.
# j, d, h, z, e
ROWS = ((134, 0, 134, 19, 2), (106, 1, 316, 58, 1),
        (94, 1, 280, 46, 0), (86, 1, 257, 76, 0),
        (70, 1, 208, 38, 1), (38, 1, 112, 31, 0))
D = 7153


def walk(x, steps, den=1):
    word = []
    for _ in range(steps):
        word.append(x % 2)
        x = (3*x + den)//2 if x % 2 else x//2
    return x, word


def positive(word):
    p = 1
    for t, bit in enumerate(word, 1):
        if bit:
            p *= 3
        if p < 1 << t:
            return False
    return True


def safe_from_right(word, L=0, r=0):
    # Reserve L further steps containing r ones.
    p = 3**r
    for j in range(len(word)+1):
        if j and word[-j]:
            p *= 3
        if p >= 1 << (j+L+1):
            return False
    return True


def check_head():
    require(3**12 - 2**19 == D and 3**3 < 2**5, "drifts")
    require(3**20000 > 2**31699 and 3**5 < 2**8, "gamma")
    live = []
    for j in range(141, 30, -1):
        state, word = walk(-6027-D*j, 380, D)
        if positive(word):
            live.append(j)
    require(live == [row[0] for row in ROWS], "isolated window")
    require(min(a-b for a,b in zip(live,live[1:])) == 8, "spacing")
    joins = []
    for j,d,h,z,e in ROWS:
        y, head = walk(-6027-D*j, 380, D)
        require(y == -6027*3**d-D*h and sum(head) == 240+d, "head")
        a, up = walk(y, 19, D)
        require(a == y and sum(up) == 12 and positive(head+up), "up")
        a, bridge = walk(3737*3**d-5*h, 150, 5)
        require(a == z and sum(bridge) == 87+e-d, "bridge")
        a, down = walk(z, 5, 5)
        require(a == z and sum(down) == 3, "down")
        v, rem = divmod(z-31*3**e, 5)
        require(rem == 0, "integer shift")
        joins.append((v, e, bridge+down))
    return joins


def check_end(joins, L, r, t, f, V):
    require(45+5*r+5*f-3*L-3*t-3 <= 50, "p constant")
    require(74+12*L+12*t-19*r-19*f <= 111, "q constant")
    outputs = []
    for v,e,word in joins:
        val, tail = walk(v+3**e*V, t)
        require(sum(tail)+e == f, "final weight")
        require(safe_from_right(word+tail, L, r), "reverse barrier")
        outputs.append(val)
    Y = tuple(x-outputs[0] for x in outputs)
    require(len({y % (1 << L) for y in Y}) == 6, "distinct changing classes")
    return Y


def labels():
    return tuple(1 if sum(walk(y, 3)[1]) < 2 else -1 for y in range(8))


def suffixes(L, r):
    # Map each eligible suffix to its displacement, multiplied by 3^r.
    out = {}
    for y in range(1 << L):
        z, word = walk(y, L)
        if sum(word) == r and safe_from_right(word):
            offset = 3**r*y - (z << L)
            affine = 0
            for h,bit in enumerate(word):
                if bit:
                    affine = 3*affine + (1 << h)
            require(offset == -affine, "offset")
            out[tuple(word)] = offset
    require(len(out) == {(5,2):9, (7,3):30, (7,4):23, (8,4):53,
                         (9,4):103}[L,r], "suffix count")
    return out


def overlaps(L, r, Y, step):
    B = 1 << L
    R = 8*B
    signs = labels()
    A = suffixes(L,r)
    hits = []
    jumps = []
    for y in Y:
        for j in range(8):
            hits.append({(offset-3**r*y+j*B) % R for offset in A.values()})
            jumps.append((signs[(j+step) % 8] - signs[j])//2)
        # Reconstruct the placement sets again, using literal forward steps
        # from every possible lift, independently of the displacement formula.
        direct = [set() for _ in range(8)]
        for t in range(R):
            z, word = walk(y + t*pow(3,-r,R), L)
            if tuple(word) in A:
                direct[z % 8].add(t)
                z2, word2 = walk(y + (t+step*B)*pow(3,-r,R), L)
                require(word == word2 and (z2-z) % 8 == step, "incoming label")
        require(direct == hits[-8:], "literal overlap check")

    # Each vertex (a,b) is coordinate a=8*i+j on side b of mark i.
    # Its lifetime consists of whole stages. Intersect both lifetimes and lifts.
    vertices = [(a,b) for a in range(len(hits)) for b in (0,1)]
    graph = {v:set() for v in vertices}
    stages = {v: set(range(v[0]//8+1)) if v[1] == 0 else
              set(range(v[0]//8+1, len(Y)+1)) for v in vertices}
    for v in vertices:
        for z in vertices:
            if stages[v] & stages[z] and hits[v[0]] & hits[z[0]]:
                graph[v].add(z)
    return graph, jumps


def contradiction(graph, jumps, step, seed, sign):
    # A strict sign implies the same weak sign at every neighbour.
    # A jump towards that sign upgrades a weak sign to strict on the far side.
    strong = {seed}
    g = gcd(8, step)
    while True:
        weak = set().union(*(graph[v] for v in strong))
        weak.update({(a,1-b) for a,b in weak if jumps[a] == 0})
        for a,b in sorted(strong):
            i, j = divmod(a, 8)
            if all((8*i+h,b) in weak for h in range(j % g,8,g)):
                return i, j % g, b, len(strong)
        new = {(a,1-b) for a,b in weak if (1-2*b)*jumps[a] == sign}
        if new <= strong:
            return None
        strong |= new


def check_graph(L, r, Y, step):
    graph, jumps = overlaps(L, r, Y, step)
    pivot = next(j for j in range(8) if jumps[j])
    c = jumps[pivot]
    before = contradiction(graph,jumps,step,(pivot,0),-c)
    after = contradiction(graph,jumps,step,(pivot,1),c)
    require(before and after, ("unresolved sign",L,r,Y,step))
    print("  shift",step,"pivot",pivot,"before",before,"after",after)


def literal(n, ending, Y):
    # Extra construction test on actual positive integers at one date per row.
    L,r,steps,t,f,V = ending
    k = (n*20000)//31699
    while 3**k <= 1 << n:
        k += 1
    while 3**(k-1) > 1 << n:
        k -= 1
    require(2**(n+1) < 3**k and 3**(k+1) < 2**(n+3), "tie")
    m = n-L
    a, b = m-380-t, k-r-237-f
    p, q = (5*b-3*a)//3, (12*a-19*b)//3
    require(p>=0 and q>=31 and 19*p+5*q == a and 12*p+3*q == b, "loops")
    mod = 1 << (n+3)
    u = -6027*pow(D,-1,mod)
    W = 3737*pow(5,-1,mod) + (1 << (5*q))*pow(3,-(3*q-3),mod)*(V-31*pow(5,-1,mod))
    x = (u + (1 << (380+19*p))*pow(3,-(240+12*p),mod)*(W-u)) % mod + mod
    outputs = []
    for j, *_ in ROWS:
        z, word = walk(x-j,m)
        require(positive(word) and sum(word)==k-r, "literal prefix")
        outputs.append(z)
    require(tuple((x-outputs[0]) % (8 << L) for x in outputs) ==
            tuple(y % (8 << L) for y in Y), "literal differences")
    print("  literal n k p q",n,k,p,q)


def main():
    joins = check_head()
    require(labels() == (1,-1,1,-1,1,1,-1,-1), "labels")
    print("Head, spacing, two loops, bridge and labels pass.")
    done = set()
    for ending in ENDINGS:
        L,r,steps,t,f,V = ending
        Y = check_end(joins,L,r,t,f,V)
        print("L r t f", L,r,t,f,"Y",Y)
        for step in steps:
            require(L == (7 if step==4 else 5), "length")
            check_graph(L,r,Y,step)
            done.add((step,(237+r+f) % 3))
        k = next(k for k in range(10730,10830) if (k-r-237-f) % 3 == 0
                 and 3**(k+1) < 2**((3**k).bit_length()+1))
        n = (3**k).bit_length()-2
        require(n>=17000, "date")
        literal(n, ending,Y)
    require(done == {(w,k) for w in range(1,5) for k in range(3)}, "coverage")
    print("PASS. All four shifts and all three count classes.")


if __name__ == "__main__":
    main()
