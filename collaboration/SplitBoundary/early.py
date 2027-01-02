"""Early-node check for Q5 (J10). Run with python3 -IB early.py."""
from collections import Counter


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def check(i):
    Q = 2**i
    def state(x):
        k = 0
        for _ in range(i):
            k += x%2
            x = step(x)
        return k,x
    states = [state(x) for x in range(5*Q)]
    R = Counter(k for k,w in {(k,x%3**k) for k,x in states[:Q]})
    for H in (Q, Q+1, 2*Q-1, 3*Q+1):
        for z in range(Q):
            count=Counter(k for k,x in set(states[z:z+H]))
            for k in range(i+1):
                assert H//Q*R[k] <= count[k]
                assert Q*count[k] <= (H+3*Q)*R[k]
    print(i,4*Q,sum(R.values()),"PASS")


print("i nodes occupied weight/cell pairs")
for i in range(1,11):
    check(i)
