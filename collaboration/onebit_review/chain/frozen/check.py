"""Verify the transcript and test the moving-last-one identity independently.
A full replay of the large bins also requires running split.cpp.
"""
from pathlib import Path
from collections import Counter
from itertools import product


def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


def barrier(n):
    k = 0
    while 3**k < 2**n:
        k += 1
    return k


def tied(n):
    k = barrier(n)
    return 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3)


def walk(x, n):
    bits = []
    for _ in range(n):
        bits.append(x % 2)
        x = (3*x+1)//2 if bits[-1] else x//2
    return x, bits


def safe(bits):
    p = 1
    for i, b in enumerate(bits, 1):
        p *= 3**b
        if p < 2**i:
            return False
    return True


def label(y):
    return 1 if sum(walk(y, 3)[1]) < 2 else -1


def direct(n, k, shift):
    # For each concrete input from one B-block, find its zero-state lift.
    B = 2**n
    result = [0]*16
    for x in range(shift, shift+B):
        y, bits = walk(x, n)
        if sum(bits) == k and safe(bits):
            j = (-y*pow(3,-k,8)) % 8
            result[8*bits[-1]+j] += 1
    return result


def direct_words(n, k, shift):
    # Construct positive histories via direct parity lifting, no modular
    # inverse in the lift and no meet in the middle.
    result = [0]*16
    B = 2**n

    def visit(i, a, x, y, b):
        if i == n:
            while x < shift:
                x += B
                y += 3**k
            r = 0
            while y%8:
                y += 3**k
                r += 1
            result[8*b+r] += 1
            return
        for t in (0, 1):
            u = y+3**a*t
            last = u%2
            if (a+last <= k <= a+last+n-i-1 and
                    3**(a+last) > 2**(i+1)):
                visit(i+1, a+last, x+(t << i), (3*u+1)//2 if last else u//2, last)
    visit(0,0,0,0,0)
    return result


def blocks(records,dates):
    # Upper bound on departures in any 2**r consecutive positions using
    # just their forced initial r-bit words and the target count.
    for n in dates:
        B,k=2**n,barrier(n)
        p=[1]
        costs=[1]
        for r in range(1,n+1):
            p=[a+b if 3**j>=2**r else 0
               for j,(a,b) in enumerate(zip([0]+p,p+[0]))]
            costs.append(sum(p[max(0,k-n+r):k+1]))
        for w in [1,3]:
            best=None
            for (nn,shift),v in records.items():
                if nn!=n:
                    continue
                for j in range(8):
                    x=shift+j*B
                    if x%4:
                        continue
                    a,b=[sum(v[8*bit+y]*label((3**k*(j-y+t))%8)
                             for t in range(w) for y in range(8)) for bit in (0,1)]
                    if a*b>=0:
                        continue
                    slack=(min(abs(a),abs(b))-1)//2
                    radius=0
                    for r in range(n,-1,-1):
                        q,slack=divmod(slack,costs[r])
                        radius+=q<<r
                    need(2*radius+4<=8*B,"cyclic run")
                    best=max(best or (0,0,0,0),(2*radius+4,x,a,b))
            need(best is not None,"block")
            print("block",n,w,*best)


def compare_cuts():
    def rows(name):
        data, splits = [], {}
        for line in Path(__file__).with_name(name).read_text().splitlines():
            typ, *v = line.split()
            if typ == "bins":
                splits[int(v[0])] = int(v[2])
                del v[2]
            if typ != "work":
                data.append((typ, v))
        return data, splits
    data, a = rows("split.txt")
    other, b = rows("alternate.txt")
    need(data == other, "two different decompositions disagree")
    need(all((a[n] == 0) != (b[n] == 0) for n in a if n>=10),
         "both decompositions required")
    print("Both decompositions agree on all bins and witnesses.")


def transcript():
    dates, records = [], {}
    wins = set()
    for line in Path(__file__).with_name("split.txt").read_text().splitlines():
        typ, *nums = line.split()
        n, *row = map(int,nums)
        k, B = barrier(n), 2**n
        need(tied(n), "not tied")
        if typ == "date":
            dates.append(n)
            need(k == row[0], "wrong count")
            a = [1]
            for i in range(1,n):
                a = [x+y if j>=barrier(i) else 0
                     for j,(x,y) in enumerate(zip([0]+a,a+[0]))]
            need(row[-2:] == [a[k],a[k-1]], "population")
        elif typ == "bins":
            _, _, d, q, *v = row
            shift = (q*B) >> d
            need(len(v)==16 and min(v)>=0, "bins")
            need(sum(v[:8])==a[k] and sum(v[8:])==a[k-1], "population by last bit")
            if n<=18:
                need(v==direct(n,k,shift), "direct integer walks")
            if n<=29:
                need(v==direct_words(n,k,shift), "direct parity lifts")
            records[n,shift]=v
        elif typ == "win":
            w,x,A,D = row
            v=records[n,x%B]
            def score(z,x0):
                return [sum(v[8*b+j]*label(3**k*(x0//B-j+t) % 8)
                            for t in range(z) for j in range(8)) for b in (0,1)]
            need(score(w,x)==[A,D] and A*D<0, "opposite signs")
            need(score(8-w,x+w*B)==[-A,-D], "complement")
            need(w in (1,3) and (n,w) not in wins, "width")
            wins.add((n,w))
        else:
            need(typ=="work", "unrecognised or missed case")
    need(dates==[n for n in range(5,71) if tied(n)], "date coverage")
    need(wins==set(product(dates,(1,3))), "width coverage")
    print("Exact transcript dates", dates)
    print("Win rows",len(wins),"plus complements. Direct walks through 18, direct lifts through 29.")
    blocks(records,dates)


def identity(n):
    B,k = 2**n,barrier(n)
    Q=8*B
    # Check every eligible complete input lift using actual integers.
    counts=Counter()
    for x in range(Q):
        y,p=walk(x,n)
        if sum(p)!=k or not safe(p) or p[-1]:
            continue
        r = n-1-max(i for i,b in enumerate(p) if b)
        dist = ((1 << (n-1))-(1 << (n-1-r)))*pow(3,-k,Q)
        z,q=walk((x-dist)%Q,n)
        need(z%8==y%8 and safe(q) and q==p[:n-r-1]+[0]*r+[1], "move last one")
        counts[r]+=1
    print("Translated zero-ending lifts",n,sum(counts.values()),"max trailing zeros",max(counts))


if __name__=="__main__":
    compare_cuts()
    transcript()
    for n in [5,10,13]:
        identity(n)
    print("PASS")
