"""Nine-rise conditional test. Standard library only, Python 3.10+.

Use --small to compare the pruned join with direct enumeration.
"""
from array import array
from sys import argv
from time import monotonic,sleep


def probe(x, floor, T, B, cap, target):
    """Check all conditions and the actual total. block starts count from zero."""
    y = x
    total = 0
    for i in range(9):
        if y < (B if i>=2 else T if i else floor):
            return False
        a = ((y+1)&-(y+1)).bit_length()-1
        total += a
        if i==6 and total>cap:
            return False
        if i<8:
            y = ((y+1)>>a)*3**a-1
            y //= y&-y
    return total>=target


def replay(x):
    before = False
    odd = blocks = 0
    starts = []
    first = None
    for t in range(4097):
        if x==1 and first is None:
            first = t
        if x%2:
            if not before:
                blocks+=1
                starts.append((x,odd))
            odd+=1
            x = (3*x+1)//2
            before = True
        else:
            x //= 2
            before = False
        if first is not None and blocks>=10:
            return starts[:10],first
    raise AssertionError("unresolved")


def search(n,b,cap,target):
    # First start below 2**n, start 1 at least 2**n, starts 2..8 at least 2**b.
    T,B = 1<<n,1<<b
    floor = 1024
    m = target+3
    assert 10<=n<=b and n<=target and m<=72
    mask = (1<<m)-1
    inv = [pow(3,-i,1<<(m+n)) for i in range(m+6)]
    hits = set()
    direct = full = joined = 0
    shift = m-min(25,n//2+5,m-n+5)
    head = array('I',[0])*(1<<(m-shift))
    # Every right term is divisible by 2**6 at least.
    drop = max(0,m-64)
    keys = array('Q',[0])
    links = array('I',[0])
    bounds = [[(179*S-306*(0 if i==1 else b-n))//305
               for S in range(m+6)] for i in range(9)]

    # All right prefixes with total S5 relaxed to its necessary lower bound
    # and F5 relaxed to 5. The signs in a pair share the same inverse.
    def right(i,S,F,q):
        z = q&mask
        assert z%(1<<drop)==0
        slot = z>>shift
        keys.append(z>>drop)
        links.append(head[slot])
        head[slot] = len(links)-1
        if i>8:
            return
        stop = min(m+5-F,cap+1) if i<=7 else m+5-F
        for a in range(S+1,stop):
            last = bounds[i][a]
            if last<=F:
                continue
            v = inv[a]
            pos = q+(v<<(a+F-5))
            right(9,a,F,pos)
            for f in range(F+1,min(m+5-a,last+1)):
                right(i+1,a,f,pos-(v<<(a+f-5)))

    smin = max(5,(306*(b-n)+305*5+178)//179)
    assert smin+1>=drop
    right(6,smin,5,0)
    print("right",len(keys)-1,flush=True)

    def test(t):
        nonlocal direct
        direct += 1
        x = (t-1)&(T-1)
        if probe(x,floor,T,B,cap,target):
            hits.add(x)

    def left(i,S,F,q):
        nonlocal full,joined
        # The next positive transition may be invisible.
        test(q)
        for a in range(S+1,min(n-F,cap+1)):
            last = bounds[i][a]
            if last<=F:
                continue
            v = inv[a]
            pos = q+(v<<(a+F))
            # The next negative transition may be invisible only if
            # a+f reaches n for some allowed f.
            if a+last>=n:
                test(pos)
            for f in range(F+1,min(n-a,last+1)):
                L = pos-(v<<(a+f))
                if i<5:
                    left(i+1,a,f,L)
                    continue
                full += 1
                if full%1000000==0:
                    # Cooperate with the concurrent checker even where nice is denied.
                    sleep(.15)
                lo = -(L>>f)&mask
                size = T>>f
                first = lo>>shift
                final = ((lo+size-1)&mask)>>shift
                for bucket in ((first,) if first==final else (first,final)):
                    p = head[bucket]
                    while p:
                        Q = keys[p]<<drop
                        if ((Q-lo)&mask)<size:
                            joined+=1
                            x = (L+(Q<<f)-1)&(T-1)
                            if probe(x,floor,T,B,cap,target):
                                hits.add(x)
                        p=links[p]

    left(1,0,0,0)
    print("direct",direct,"full left",full,"joined",joined,"hits",len(hits),flush=True)
    return hits


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for n,b,cap,target in [(13,13,22,17),(15,16,24,19),(17,18,26,22),
                           (19,21,28,24),(20,21,30,25),(21,24,31,26)]:
        want={x for x in range(1025,1<<n,2) if probe(x,1024,1<<n,1<<b,cap,target)}
        assert search(n,b,cap,target)==want
    print("small cases PASS",flush=True)
    if "--small" not in argv:
        start=monotonic()
        hits=search(43,46,59,69)
        for x in sorted(hits):
            steps,t=replay(x)
            assert steps[1][0]>=2**43 and min(y for y,_ in steps[2:9])>=2**46
            assert steps[7][1]<=59 and steps[9][1]>=69
            print("start, seven, nine, hit",x,steps[7][1],steps[9][1],t)
        print("elapsed",monotonic()-start)
        print("PASS")
