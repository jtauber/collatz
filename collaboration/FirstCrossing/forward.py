"""Cross-check cluster.py, using forward affine maps on a binary progression."""
from fractions import Fraction as F
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28*10**18
U = 5*N
rows = []
visits = Counter()


def go(base, stride, count, edges):
    # Partial paths: x_j = base_j + stride_j*i, 0 <= i < count.
    j = len(edges)
    visits[j]+=1
    x = base[-1]
    if j==4:
        # x_4 is odd and the stride is twice an odd integer.
        u = 2**24
        i = (-((x+1)//2)*pow(stride[-1]//2,-1,u))%u
        while i<count:
            points = [b+s*i for b,s in zip(base,stride)]
            score = F(N,points[-1])
            for w,(a,_) in zip(points,edges):
                score += F(N,w)*(1-F(2,3)**a)
            if score > F(106,25):
                w=points[-1]
                while w%2:
                    w=(3*w+1)//2
                while w%2==0:
                    w//=2
                assert w+1 < 2**80
                rows.append((points[0],w))
            # The next path in this progression can only have smaller score.
            else:
                break
            i+=u
        return

    # A full rise from x obeys 3^a(x+1) = 2^(a+b)*x' + 2^a.
    # Require x' odd. Divide the congruence by two before inverting.
    end = x+(count-1)*stride[-1]
    for a in range(1,67):
        m=3**a
        t=m*(x+1)-2**a
        step=m*stride[-1]
        for b in range(1,45):
            div=2**(a+b)
            if m*(end+1)-2**a < div*(N+1):
                break
            if t>=div*U:
                continue
            left=max(0,-((t-div*(N+1))//step))
            right=min(count-1,(div*(U-1)-t)//step)
            if right<left:
                continue
            i=left+((div-t-left*step)//2*pow(step//2,-1,div))%div
            if i>right:
                continue
            w=(t+i*step)//div
            assert (t+i*step)%div==0 and w%2
            y=[B+S*i for B,S in zip(base,stride)]+[w]
            # Upper bounds in millionths. This rounds each term upward.
            seen=edges+[(a,b)]
            upper=(4-len(seen))*10**6 + (N*10**6+w-1)//w
            for z,(h,_) in zip(y,seen):
                upper+=-((-N*10**6*(3**h-2**h))//(3**h*z))
            if upper<=4240000:
                continue
            go(y,[s*div for s in stride]+[step],(right-i)//div+1,seen)


if __name__=="__main__":
    go([N+1],[2],(U-N)//2,[])
    print("forward visits",sorted(visits.items()))
    print("first low and following sixth start",sorted(rows))
    assert sorted(rows)==[(30814346052954180703,355322076793972840304131),
                          (31720401556147072095,822982178858340217382905)]
    print("PASS")
