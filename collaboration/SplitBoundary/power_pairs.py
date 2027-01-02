"""Replay P7 and the predictable lists on actual suffixes, including unequal counts."""
from collections import Counter, defaultdict
from itertools import product
from disagreements import constants
from sparse_mergers import Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def residue(w):
    # Unique start modulo 2^len(w).
    return -Q(w)*pow(3,-sum(w),1<<len(w)) % (1<<len(w))


def check(A,B):
    r,a,b = len(A),sum(A),sum(B)
    g,rem = divmod(Q(B)-Q(A),3**min(a,b))
    assert not rem
    u,v = 3**max(0,a-b),3**max(0,b-a)
    assert (u*residue(A)-v*residue(B)-g) % (1<<r) == 0
    decoded = []
    other = []
    # Vary the block lengths, allowing empty agreement/disagreement lists.
    i = 0
    while i<r:
        d = min(r,i+1+(r+i)%4)
        pools = [[x for x,y in zip(A[i:d],B[i:d]) if (x!=y)==flag][::-1]
                 for flag in (False,True)]
        while any(pools):
            size = 1<<len(decoded)
            x,y = residue(decoded),residue(other)
            diff = u*x-v*y-g
            assert diff%size == 0
            # The lift of either starting residue giving next parity zero
            # may differ from its least residue by 2^i. Read that parity
            # directly from the affine numerator on the least lift.
            next_a = (3**sum(decoded)*x+Q(decoded))//size
            next_b = (3**sum(other)*y+Q(other))//size
            unequal = (diff//size+next_a-next_b)%2
            bit = pools[unequal].pop()
            decoded.append(bit)
            other.append(bit^unequal)
        i = d
    assert tuple(decoded)==A and tuple(other)==B
    z = 0
    diff = 0
    for x,y in reversed(list(zip(A,B))):
        old = diff-y+x
        # r=N'-N. Use the expression for max(N,N') in terms of N and r.
        power = x+max(0,diff)-max(0,old)
        value = 2*z-3**max(0,-diff)*y+3**max(0,diff)*x
        z,rem = divmod(value,3**power)
        assert not rem
        diff = old
    assert diff==a-b and z==-g


def run(limit):
    ct = Counter()
    for n in range(1,limit+1):
        table = defaultdict(list)
        for word in product((0,1),repeat=n):
            table[sum(word),Q(word)%3**sum(word)].append(word)
        for bucket in table.values():
            for a,b in product([w for w in bucket if w[-1]==0],[w for w in bucket if w[-1]==1]):
                ct["pairs"] += 1
                for j in range(n):
                    check(a[j:],b[j:])
                    ct["suffixes"] += 1
                    ct["unequal"] += sum(a[j:])!=sum(b[j:])
    print("through",limit,sorted(ct.items()))


if __name__ == "__main__":
    constants()
    run(12)
