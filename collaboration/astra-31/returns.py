"""Two exact ways of computing capped weights and checking all first-return matchings."""
from fractions import Fraction as F


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def forward(B):
    M = [F(0)]*(B+1)
    W = M.copy()
    for a in range(1,B+1):
        gain = F(1)
        path = set()
        x = a
        while x<=B and x not in path:
            path.add(x)
            M[x] = max(M[x],gain/x)
            W[x] = max(W[x],F(1,a))
            gain *= F(3 if x%2 else 1,2)
            x = step(x)
    return M,W


def backward(B,y):
    # All simple inverse paths in the actual finite graph, empty path included.
    best = m = F(1,y)
    stack = [(y,F(1,y),frozenset([y]))]
    while stack:
        x,g,path = stack.pop()
        best = max(best,g)
        m = max(m,F(1,x))
        if 2*x<=B and 2*x not in path:
            stack.append((2*x,g/2,path|{2*x}))
        if x%3==2:
            a = (2*x-1)//3
            if a not in path:
                stack.append((a,3*g/2,path|{a}))
    return best,m


def match(B,weights):
    # Sorted domination at every level strictly above 1/X.
    # This implies the comparison for every common cutoff at least 1/X.
    tests = active = ties = 0
    for X in range(1,B+1):
        up = sorted((weights[z] for z in range(1,X+1,2)
                     if step(z)>X and weights[z]*X>1),reverse=True)
        down = sorted((weights[y] for y in range(X+1,min(2*X,B)+1)
                       if y%2==0 and weights[y]*X>1),reverse=True)
        assert len(up)>=len(down)
        assert all(a>=b for a,b in zip(up,down))
        tests += 1
        active += len(down)
        ties += sum(a==b for a,b in zip(up,down))
    return tests,active,ties


def check():
    tests = vertices = active = ties = 0
    for B in range(1,151):
        a,b = forward(B)
        for y in range(1,B+1):
            assert backward(B,y)==(a[y],b[y])
            vertices += 1
        for weights in (a,b):
            k,i,j = match(B,weights)
            tests += k
            active += i
            ties += j
    print('caps 1..150: vertices, cut and score pairs, matched edges, exact ties',
          vertices,tests,active,ties)


def relax(B):
    # Maximum paths by first arrival. Discounted weights never go up.
    # Start a new path only when its initial weight improves on the incumbent.
    M = [F(0)]*(B+1)
    W = [0]*(B+1)
    for a in range(1,B+1):
        x,g = a,F(1,a)
        while x<=B and g>M[x]:
            M[x] = g
            if x%2:
                g *= F(3*x,3*x+1)
            x = step(x)
        x = a
        while x<=B and not W[x]:
            W[x] = a
            x = step(x)
    return M,[F(0)]+[F(1,a) for a in W[1:]]


def shells():
    for B in (1,9,27,64,256,1000):
        assert relax(B)==forward(B)
    print('all following decimals are illustrative, finite caps only')
    print('cap, octave j, signed raw M and W, excess odd and even M, excess odd and even W')
    for B in (2**13,2**16):
        both = relax(B)
        for j in range(7,B.bit_length()-1):
            raw,tail = [],[]
            for w in both:
                o = e = alt = 0.
                for y in range(2**j+1,2**(j+1)+1):
                    h = max(0.,float(w[y])-y**(-.99))
                    if y%2:
                        o += h
                        alt += float(w[y])
                    else:
                        e += h
                        alt -= float(w[y])
                raw.append(alt)
                tail.extend((o,e))
            print(B,j,*(f'{z:.6f}' for z in raw+tail))


if __name__=='__main__':
    check()
    shells()
