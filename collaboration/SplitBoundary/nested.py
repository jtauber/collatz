"""Replay the balanced recovery on all short mergers and constructed long ones."""
from collections import Counter, defaultdict
from itertools import product
from sparse_mergers import Q, quiet, v3

if not __debug__:
    raise RuntimeError("Enable assertions")


# A block is (length, weight, second Q minus first Q).
def join(left, right):
    a,h,d = left
    b,k,e = right
    return a+b, h+k, 3**k*d+(e << a)


def before(block,z):
    a,h,d = block
    g,r = divmod((z << a)-d,3**h)
    assert r == 0
    return g


def recover(qs,pieces,counters):
    # qs are the true quiet (length,weight) pairs. pieces[i] FOLLOWS qs[i].
    # Each nonquiet piece here contains a disagreement, including the last.
    n = len(qs)
    if not n:
        return
    assert len(pieces) == n
    scales = [x.bit_length()-1 for x,_ in qs]
    paid = {}
    def plan(lo,hi,depth):
        # Record right-to-left scans and recursive children. The plan does
        # not give the successful anchor weight or the recovered target.
        limit = (hi-lo)//2
        counters["lists"] += 1
        counters["max_depth"] = max(depth,counters["max_depth"])
        groups = []
        free = 0
        while hi>lo:
            j = hi-1
            K = scales[j]+2
            stop = j
            child = j
            special = False
            w = 0
            forced = False
            block = (0,0,0)
            while stop>lo and j-stop<limit:
                i = stop-1
                gap = join(pieces[i],block)
                u,s,d = gap
                assert d and abs(d)<3**u
                e = v3(d)-s
                l,h = qs[i]
                if h-e>=K:
                    forced = True
                    break
                if e>=h:
                    assert not special
                    child = i
                    counters["clean"] += 1
                elif not special:
                    special = True
                    counters["first_defect"] += 1
                else:
                    assert e<0
                    w += h
                    assert w<K
                    counters["later_defect"] += 1
                block = join((l,h,0),gap)
                stop = i
            if not forced:
                free += 1
                paid[j] = qs[j][0]
            for i in range(stop,child):
                paid[i] = qs[i][0]
            sub = plan(child,j,depth+1) if child<j else []
            groups.append((j,stop,child,forced,sub))
            hi = stop
        assert free<=2
        return groups
    roots = plan(0,n,0)
    # The readout checks the word's weight only AFTER deriving the length
    # and weight of each forced target. Every list starts anew from zero.
    known = {}
    def give(i):
        assert i in paid and i not in known
        known[i] = (paid[i],qs[i][1],0)
    def decode(lo,hi,groups,depth):
        z = 0
        step = hi
        for j,stop,child,forced,sub in groups:
            assert step==j+1
            z = before(pieces[j],z)
            if child<j:
                decode(child,j,sub,depth+1)
            for i in range(stop,child):
                give(i)
            if forced:
                assert stop>lo and z and j not in known and j not in paid
                block = pieces[stop-1]
                for i in range(stop,j):
                    block = join(join(block,known[i]),pieces[i])
                u,s,d = block
                a = scales[j]
                mod = 3**(a+2)
                v = v3(d)
                h = v3(z)-v
                assert h>=0
                left = pow(2,u,mod)*(z//3**(v+h))%mod
                answers = [l for l in range(1<<a,2<<a)
                           if (pow(2,l,mod)*left-d//3**v)%mod==0]
                assert len(answers)==1 and (answers[0],h)==qs[j]
                known[j] = (answers[0],h,0)
                counters["forced"] += 1
                counters["nested_forced"] += int(depth>0)
            else:
                give(j)
            z = before(known[j],z)
            for i in range(j-1,stop-1,-1):
                z = before(known[i],before(pieces[i],z))
            step = stop
        assert step==lo
        return z
    start = decode(0,n,roots,0)
    assert all(known[i]==(*qs[i],0) for i in range(n))
    # Independently fold all blocks, checking the implied starting gap.
    full = (0,0,0)
    for (l,h),a in zip(qs,pieces):
        full = join(join(full,(l,h,0)),a)
    assert start==before(full,0)
    counters["specified"] += len(paid)
    counters["intervals"] += n


def exhaustive(limit):
    ct = Counter()
    for n in range(1,limit+1):
        table = defaultdict(list)
        for word in product((0,1),repeat=n):
            k = sum(word)
            table[k,Q(word)%3**k].append(word)
        for words in table.values():
            for a,b in product([w for w in words if not w[-1]],[w for w in words if w[-1]]):
                ct["pairs"] += 1
                cuts = list(quiet(a,b))
                qs,blocks = [],[]
                for i,(l,r) in enumerate(cuts):
                    t = cuts[i+1][0] if i+1<len(cuts) else n
                    qs.append((r-l,sum(a[l:r])))
                    blocks.append((t-r,sum(a[r:t]),Q(b[r:t])-Q(a[r:t])))
                recover(qs,blocks,ct)
    assert ct["forced"]+ct["specified"]==ct["intervals"]
    print("actual through",limit,sorted(ct.items()))


def constructed():
    # 10...0 against 0...01 has u+1 bits, difference 2^u-1.
    # u=2*3^v makes its ternary valuation v+1. Pick v high
    # enough to preserve integrality all the way to the initial cut.
    ct = Counter()
    for n in range(2,11):
        for seed in range(8):
            qs,blocks = [],[]
            w = 0
            for i in range(n):
                h = int(seed%3==i and n<=8)
                qs.append((2**((i+seed)%7),h))
                u = 2*3**(w+h)
                blocks.append((u+1,1,(1<<u)-1))
                w += 1+h
            recover(qs,blocks,ct)
            ct["pairs"] += 1
    # A two-interval merger with first difference +1
    # (10 vs 01) and next difference +3. The second
    # terminal condition (zero before the last target) forces its
    # middle length. The extra pair on the left keeps the cap >=2.
    for a in range(1,7):
        for l in range(1,33):
            qs = [(a,0),(a,1),(1,0),(l,0)]
            blocks = [(2,1,1 if a%2 else -1),(2,1,1),(3,1,3),(163,1,(1<<162)-1)]
            old = ct["nested_forced"]
            recover(qs,blocks,ct)
            assert ct["nested_forced"]>old
            ct["pairs"] += 1
    assert ct["max_depth"]>=3
    print("constructed",sorted(ct.items()))


if __name__=="__main__":
    exhaustive(16)
    constructed()
