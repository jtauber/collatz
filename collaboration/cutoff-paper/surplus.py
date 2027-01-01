"""Both directions of the unmatched mass in the m=16 example."""
from collections import Counter


def shift(y):
    return (3*y+1)//2 if y%2 else y//2


n = 2**16
before, after = Counter(), Counter()
for x in range(4*n//5+1,n+1):
    y = x
    for _ in range(160):
        y = shift(y)
    before[y] += 1
    after[shift(y)] += 1

assert sum(before.values())==sum(after.values())==13108
assert [before[i] for i in (1,2,4)]==[6179,6806,41]
assert [after[i] for i in (1,2)]==[6806,6220]
for day,delta in ((160,before-after),(161,after-before)):
    outside = sum(v for x,v in delta.items() if x>2)
    assert (delta[1],delta[2],outside)==((0,586,123) if day==160 else (627,0,82))
    assert sum(delta.values())==709
    print(day,'surplus at 1, at 2, outside, total:',delta[1],delta[2],outside,sum(delta.values()))
