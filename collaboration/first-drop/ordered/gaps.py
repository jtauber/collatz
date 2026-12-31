"""Materialise Theorem 2 at every target in several signed intervals."""
from certificate import UP, DOWN, walk, need, tail_safe
from examples import schedule, seeds, back


def entry(g):
    """Fixed reduction followed by the 19-step path from one to nine."""
    blocks = []
    while g > 1:
        if g % 2 == 0:
            s, f, u = 1, 0, 0
        else:
            s, f = 2, 1
            u = 1 if g % 4 == 1 else 2
        y, left, _ = walk(u, s)
        z, right, _ = walk(u+g, s)
        need(left == right == f and 0 < z-y < g, "gap decrease")
        g = z-y
        blocks.append((s, f, u))
    return blocks+[(19, 12, 11755)]


def floor_alpha(n):
    k = (n*971)//1539
    while 3**(k+1) <= 1 << n:
        k += 1
    return k


def first_input(blocks):
    # Both trajectories start at the residue of the first prescribed
    # input and that residue plus the current gap, respectively.
    residue, size = 0, 1
    for s, f, u in reversed(blocks):
        v, a, _ = walk(u, s)
        need(a == f, "joining weight")
        residue = u + (((residue-v)*pow(3,-f,size) % size) << s)
        size <<= s
    return residue


def materialise(signed_gap, R, extra, initial):
    first = entry(abs(signed_gap))
    e, f = sum(i for i,_,_ in first), sum(j for _,j,_ in first)
    steps = 60+19*((16*R+4)//5)+e+240+extra
    k = f+floor_alpha(steps-e)-2
    tail = schedule(2*R)
    t = steps-e-sum(i for i,_ in tail)-3
    v = k-f-sum(j for _,j in tail)
    p, q = 8*v-5*t, 7*t-11*v
    need(t >= 240 and min(p,q)>0, "length and middle counts")
    need(8*(2*p+q) >= t, "middle choices at least 2^(t/8)")
    starts = set()
    for z in range(-R, R+1):
        gap = 8*z if signed_gap > 0 else -8*z
        links = []
        for i,j in reversed(tail[3:]):
            gap, pair = back(i,j,gap)
            links.append(pair)
        pairs = initial[gap]+links[::-1]
        suffix = [(i,j,(-a*pow(3,-j,1 << i)) % (1 << i))
                  for (i,j),(a,_) in zip(tail,pairs)]+[(3,0,0)]
        for choice in (0,1):
            blocks = first+[(11,7,UP[choice])]*p+[(8,5,DOWN[choice])]*q+suffix
            x = first_input(blocks)+(1 << steps)+max(0,-signed_gap)
            key = x % (1 << steps)
            need(key not in starts, "distinct starts")
            starts.add(key)
            a, i, w = walk(x, steps)
            b, j, h = walk(x+signed_gap, steps)
            need(b-a == z and i == j == k, "direct final gap and weight")
            need(tail_safe(w,1) and tail_safe(h,1), "all suffixes")
    print(signed_gap, R, steps, k, p, q, len(starts))


if __name__ == "__main__":
    seeds3 = seeds()
    print("input-gap radius time weight p q distinct-residues")
    for args in [(1,1,0), (2,2,1), (-3,5,0), (9,10,3),
                 (-73,16,30), (100003,32,1), (2**80+1,9,14)]:
        materialise(*args, seeds3)
    print("PASS. Both signs, zero gaps, common counts and every suffix.")
