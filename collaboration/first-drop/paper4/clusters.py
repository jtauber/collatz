"""Search for local witnesses to gain. Recheck all results independently."""
import random
from three import odd_rows
from heapq import nsmallest


def seed_starts(r, size, rng, c):
    pool = []
    for _ in range(5000):
        x = z = rng.randrange(1 << r) | 3
        a = 0
        for t in range(1,r+1):
            a += z&1
            z = (3*z+1)//2 if z&1 else z//2
            if a < c[t]:
                break
        else:
            if a >= c[r]+2:
                pool.append((x,a,z))
    rng.shuffle(pool)
    out = []
    for x,a,z in pool:
        if all(abs(x-y)>500 for y,_,_ in out):
            out.append((x,a,z))
            if len(out)==size:
                return map(tuple,zip(*sorted(out)))
    raise RuntimeError("seed pool")


def beam(n, size, width, seed, c, stop, r=18):
    rng = random.Random(seed)
    b = c[n]-1
    m = n-2
    P = [1]
    for j in range(b):
        P.append(3*P[-1])
    starts, aa, zz = seed_starts(r,size,rng,c)
    paths = [(0.,0,aa,zz)]
    for t in range(r+1, stop+1):
        pool = []
        rem = m-t
        low = max(c[t], b-rem)
        target = min(c[t]+9,b - rem*.53)
        for _,x,a,z in paths:
            for bit in (0,1):
                y = tuple(w+P[j] for w,j in zip(z,a)) if bit else z
                u = tuple(j+(w&1) for w,j in zip(y,a))
                if min(u)<low or max(u)>b:
                    continue
                v = tuple((3*w+1)//2 if w&1 else w//2 for w in y)
                if len(set(zip(u,v))) != size: continue
                score = sum((target-j)**2 for j in u)+rng.random()*1.5
                pool.append((score,x+(bit<<(t-1)),u,v))
        if not pool:
            return starts,t,[]
        paths = nsmallest(width,pool)
    return starts,t,paths



def mask(k,z,multiplier=1):
    # At placement x+t*delta the state at n-2 shifts by -t/3.
    g = [1,-1,1,-1,1,1,-1,-1]
    result = 0
    for t in range(32):
        y = (z-t*11)%32
        if y%4 != 1:
            continue
        j = (3*y+1)//4
        if g[j%8]!=g[(j+multiplier*pow(3,k,8))%8]:
            result |= 1<<t
    return result


def search(n,size=12,width=24,seed=1,cap=190000,L=50,pattern=0):
    # Modes 1 and 2 require S or S-prime, 3 allows either. Adding 3
    # requires exactly eight marked seeds. Unselected starts need a
    # separate check over the chosen interval (see recurrence.py).
    import subprocess
    if pattern not in range(7):
        raise ValueError("pattern must be 0 through 6")
    m = n-2
    if not (8 <= size <= 15 and 15 < L <= 59 and m-L>18 and 1 <= width <= 1<<(64-L)):
        raise ValueError("invalid beam or tail parameters")
    c, rows = odd_rows(n+3)
    odd = tuple(rows[m] >> j & 1 for j in (c[n]-2,c[n]-1,c[n]))
    if c[n+1] != c[n] or c[n+3] != c[n]+2 or not (odd[0] if pattern else odd in [(1,0,0),(0,0,1)]):
        raise ValueError("need a tied date with one odd extreme")
    starts,t,paths = beam(n,size,width,seed,c,stop=m-L)
    if not paths:
        print("beam exhausted",t)
        return
    k = c[n]
    b = k-1
    multiplier = 1 if k%2 else 3
    data = [k,size,L,cap,1 if odd[0] else -1]
    data.extend(b-c[m-r] for r in range(L+1))
    data.extend(pow(3,b-j,1<<64) for j in range(65))
    data.extend(mask(k,z,multiplier) for z in range(32))
    data.append(len(paths))
    for _,x,a,y in paths:
        for j,z in zip(a,y):
            data.extend([b-j,z%(1<<64)])
    ans = subprocess.check_output(['./.tail_search',str(pattern)],input=' '.join(map(str,data)),text=True)
    if ans:
        row,extra=divmod(int(ans),1<<L)
        base = paths[row][1] + (extra << t)
        from local import check
        lo, hi = -(1<<15), (1<<18)+(1<<15)-1
        if not pattern:
            check(n,lo,hi,base)
        print(n,lo,hi,hex(base),sep="\t")
        return base,starts


if __name__ == '__main__':
    import sys
    search(*map(int,sys.argv[1:]))
