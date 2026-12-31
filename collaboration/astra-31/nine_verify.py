"""Fast independent enumeration counts and exception replays for nine.md.

The full join in nine.py is still required for completeness.
"""
from functools import lru_cache

DATA = [
    (2471608981503, 57, 69, 425),
    (2696265334783, 57, 71, 376),
    (2957716855807, 43, 69, 346),
    (3900957859839, 46, 74, 478),
    (4044398002175, 56, 70, 375),
    (4455065516191, 58, 70, 326),
    (4555718787071, 59, 69, 470),
    (4636780947967, 48, 72, 456),
    (5392530669567, 57, 71, 377),
    (5660814665727, 54, 70, 404),
    (5851436789759, 45, 73, 477),
    (5915433711615, 43, 69, 347),
    (6066597003263, 55, 69, 374),
    (6682598274287, 57, 69, 325),
    (6871113426943, 40, 70, 390),
    (6955171421951, 47, 71, 455),
    (7363374252031, 50, 73, 528),
    (8088796004351, 56, 70, 376),
    (8491221998591, 53, 69, 403),
    (8538394984447, 59, 69, 376),
    (8777155184639, 44, 72, 476),
]


@lru_cache(None)
def count(i,S,F,limit,stop,always):
    if i>stop:
        return 0,1
    # Incomplete before opening, then all possible openings and falls.
    incomplete,full = 1,0
    for a in range(1,limit-S-F):
        t = S+a
        if i<=7 and t>59:
            break
        fmax = (179*t-(0 if i==1 else 918))//305
        if fmax<=F:
            continue
        if always or t+fmax>=limit:
            incomplete+=1
        for ell in range(1,min(limit-t-F,fmax-F+1)):
            u,v = count(i+1,t,F+ell,limit,stop,always)
            incomplete += u
            full += v
    return incomplete,full


def trace(x):
    first = None
    s = 0
    starts = []
    step = 0
    while step<4096:
        if x==1 and first is None:
            first = step
        starts.append((x,s))
        if first is not None and len(starts)>=10:
            return starts[:10],first
        # Unaccelerated odd step and one halving form one shortcut step.
        while x%2:
            x=(3*x+1)//2
            s+=1
            step+=1
        while not x%2:
            x//=2
            step+=1
    raise AssertionError("not resolved")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    left = count(1,0,0,43,5,False)
    right = count(6,14,5,77,8,True)
    print("left",left,"right",right)
    assert left==(22407291,38215605) and right==(981461,5379386)
    assert len(set(x for x,*_ in DATA))==len(DATA)==21
    assert sum(x for x,*_ in DATA)==120373150672507
    for x,s7,s9,hit in DATA:
        steps,t = trace(x)
        assert 1024<=x<2**43 and x%2 and steps[1][0]>=2**43
        assert min(y for y,_ in steps[2:9])>=2**46
        assert steps[7][1]==s7<=59 and steps[9][1]==s9>=69 and t==hit
    assert sum(row[-1] for row in DATA)==8560 and max(row[-1] for row in DATA)==528
    print("21 replays PASS")
