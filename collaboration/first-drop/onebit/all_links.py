"""Finite algebra in all_links.md. Standard library only, no input files."""
from collections import Counter
from itertools import product


def need(v, message):
    if not v:
        raise ArithmeticError(message)


def walk(x, n):
    w = []
    for _ in range(n):
        w.append(x % 2)
        x = (3*x + 1)//2 if x % 2 else x//2
    return x, w


ell = [1 if sum(walk(x, 3)[1]) < 2 else -1 for x in range(8)]
packets = {4: [(1, 1), (1, 0), (1, 0), (-1, 1), (-1, 1),
               (-1, -1), (0, -1), (0, -1)],
           3: [(1, 1), (1, 0), (0, 1), (0, 0), (0, 0),
               (-1, 0), (0, -1), (-1, -1)]}


def vectors():
    for g,w in product((1, 3), repeat=2):
        gap = 4 if g == w else 3
        packet = packets[gap]
        v = [ell[g*j % 8] for j in range(8)]
        delta = [v[(j+w) % 8] - v[j] for j in range(8)]
        steps = [(-delta[j]//2, delta[(j+gap) % 8]//2) for j in range(8)]
        need(Counter(steps) == Counter(packet), "directed pair")
        differences = {(a-c, b-d) for (a,b), (c,d) in product(steps, repeat=2)}
        need({(1,0), (-1,0), (0,1), (0,-1)} <= differences, "integer tuning")
        print("stride", g, "width", w, "vectors", steps)
        u = v = 0
        for a,b in packet:
            u += a
            v += b
            need(min(u,v) >= 0, "packet excursion")
        need(u == v == 0, "neutrality")
        # Give each arm a physical order, then cross from the cut outwards.
        for direction in (1, -1):
            order = packet if direction == 1 else packet[::-1]
            score = other = 0
            for i in (range(8) if direction == 1 else range(7,-1,-1)):
                a,b = order[i]
                score -= direction*2*a
                other += direction*2*b
                need(direction*score <= 0 <= direction*other, "both arms")
            need(score == other == 0, "packet cancels")
        knots = [1,-1,-1,-1,-1,1,1,1] if gap==4 else [1,-1,-3,-1,1,1,1,1]
        for d in (16,32,64,128):
            scores = []
            for l in range(8*d+1):
                i,j = divmod(d+2*l-1,2*d)
                scores.append((2*d-j)*knots[i%8]+j*knots[(i+1)%8])
            need(all(sum(scores[k:8*d:d])==0 for k in range(d)), "column sums")
            need(all(scores), "nonzero boundaries")
            need([(i,x+y) for i,(x,y) in enumerate(zip(scores,scores[1:]))
                  if x*y<0]==[(0,0),(gap*d,0)], "crossing times")
    auto = [sum(ell[i]*ell[(i+j) % 8] for i in range(8)) for j in range(8)]
    need(auto == [8,-4,0,0,0,0,0,-4], "autocorrelation")


def last_five():
    for x, word, t in [(4, "00101", 1), (13, "10010", 3)]:
        y, b = walk(x, 5)
        need("".join(map(str,b)) == word, "tail")
        need(sum(b) == 2 and b.index(1) == 3-t, "weight and family")
        need(all(3**sum(b[-i:]) < 2**(i+1) for i in range(1,6)),
             "suffix barrier")
        print("tail", x, word, y, "t", t)


def shifts(n, k):
    B, Q = 1 << n, 8 << n
    g, inv = 3**k % 8, pow(3,-k,Q)
    need(2*B < 3**k and 3**(k+1) < 8*B, "tie")
    links = 0
    for z in range(3, B, 4):
        y, word = walk(z, n)
        if word[-1] == 0 or sum(word) != k:
            continue
        if not all(3**sum(word[:i]) > 1 << i for i in range(1,n+1)):
            continue
        seen = set()
        for r in range(n-k+1):
            if r > 0 and word[-1-r]:
                break
            shift = ((B//2 - (B >> (r+1)))*inv) % Q
            need(shift % (1 << (k-1)) == 0 and shift % B not in seen,
                 "single visit")
            seen.add(shift % B)
            a, moved = walk(z+shift, n)
            target = word.copy()
            target[-1] = 0
            target[-1-r] = 1
            need(moved == target and a % 8 == y % 8, "member translation")
            for rotation,w in product(range(8), (1,3)):
                idx = (inv*y+rotation) % 8
                for tr in (0,4 if w==g else 3):
                    old = ell[(a+g*(rotation+tr)) % 8]
                    new = ell[(a+g*(rotation+tr+w)) % 8]
                    need(new-old == ell[g*(idx+tr+w) % 8] - ell[g*(idx+tr) % 8],
                         "assigned directed change")
            links += int(r > 0)
    print("date", n, "nontrivial links", links)


if __name__ == "__main__":
    vectors()
    last_five()
    for args in [(5,4), (10,7), (13,9), (18,12)]:
        shifts(*args)
    print("PASS (finite checks only)")
