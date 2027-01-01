"""Exact first-date partition on small examples, including cyclic targets."""


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def next_time(x, B):
    visited = set()
    while x not in visited:
        visited.add(x)
        x = T(x)
        if x in B:
            return len(visited)
    return 0


def earlier(Y):
    return {2*z for z in Y} | {(2*z-1)//3 for z in Y if z%3 == 2}


def check(B):
    D = 1+max(next_time(x,B) for x in B)
    Z = B
    for _ in range(D):
        Z = earlier(Z)-B
    hits = 0
    for x in range(1,8193):
        y, seen, first, witness = x, set(), None, None
        for t in range(81):
            if first is None and y in B:
                first = t
            if y in Z and y not in seen:
                assert witness is None
                witness = (t+D, y)
            seen.add(y)
            if t >= D:
                left = first == t
                right = witness is not None and witness[0] == t
                assert left == right
                hits += left
            y = T(y)
    print(sorted(B), D, len(Z), (81-D)*8192, hits)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("B   D  sites  comparisons  hits")
    for B in ({1}, {2}, {1,2}, {3,9}, {1,3,5}, {1,5,7,11,13,17}, {1,2,4,8,16}):
        check(B)
