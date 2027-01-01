"""Independent integer check of the two engineered mark tables in onebit.md.
No genuine Collatz votes are altered in split.txt. These are formal responses.
"""
from collections import Counter
from check import need, walk, label


def put0(d,h,t,v):
    # Role of a k-prefix whose zero-ending vote starts in column t at row 0.
    h[(-t)%(8*d)] += v


def form(L,top):
    d=2**L
    Q=8*d
    A,B=Counter(),Counter()
    t = 0
    # The written test uses the two high-bit differences or one full vote.
    for j,weight in ([(0,1),(2,1),(4,-1),(6,-1)] if top else [(0,1)]):
        y=((d*j-t-d//2)*pow(3,-1,Q))%Q
        B[y]+=weight
        put0(d,A,t-d*j,weight)
        for i in range(L-1):
            u=t+d//2-2**i
            if top:
                put0(d,A,u-d*j,-weight)
            else:
                for alt in range(1,8):
                    put0(d,A,u-d*alt,weight)
    if top:
        for H in A,B:
            need(all(H[y]==-H[(y+4*d)%Q] for y in range(Q)), "top bit only")
    else:
        need(min(A.values())>=0 and min(B.values())>=0, "nonnegative")
        need(sum(A.values())==7*L-6 and sum(B.values())==1, "cost")
    return A,B


def lift_votes(L, A, B):
    # A lift at offset u = t + j*mult depends only on u modulo 8d.
    Q = 8 << L
    votes = [[0, 0] for _ in range(Q)]
    for r, H in enumerate((A, B)):
        scale = pow(3, -r, Q)
        for u, pair in enumerate(votes):
            for y, num in H.items():
                end, bits = walk((y + u*scale) % Q, L)
                if sum(bits) == r:
                    pair[bits[-1]] += num*label(end % 8)
    return votes


def check(L, top):
    d = 2**L
    Q = 8*d
    votes = lift_votes(L, *form(L, top))
    strides = {pow(3, k, Q) for k in range(2*d)}
    need(len(strides) == 2*d and pow(3, 2*d, Q) == 1, (L, "stride cycle"))
    for mult in sorted(strides):
        inverse = pow(mult, -1, d)
        for w in (1, 3, 5, 7):
            def V(a):
                return sum(label((a + mult*z) % 8) for z in range(w))
            expected = [V(i)+V(i+2)-V(i+4)-V(i+6) if top else V(i)
                        for i in range(8)]
            for t in range(Q):
                # Sum all w*d lifts, including the other columns.
                a = b = 0
                for j in range(w*d):
                    x, y = votes[(t + j*mult) % Q]
                    a += x
                    b += y
                j = -t*inverse % d
                i = (t + mult*j)//d % 8
                need(a == b == expected[i] != 0, (L, top, mult, w, t, a, b, expected[i]))
                if top:
                    need(a % 4 == 2, "two mod four")
    print("depth", L, "top bit only" if top else "nonnegative",
          "sites", Q, "all odd widths mod 8,", len(strides), "strides,",
          Q*4*len(strides), "cases")


if __name__=="__main__":
    for depth in range(1,6):
        for method in (False,True):
            check(depth,method)
    print("PASS. Full windows, all lifts.")
