"""Finite checks for the prefix switches, directions, and actual exceptional sets."""
from functools import lru_cache
from check import barrier, label, walk, safe, tied, need


def response(n,D,w):
    k,u=barrier(n),barrier(n)-2
    m,d=n-D,1<<D
    c=[barrier(i) for i in range(m,n+1)]
    stride=pow(3,u,8*d)
    # First form one-lift contributions. Sum wd entries by sliding.
    atom=[]
    for j in range(8*d):
        y,b=walk(j*stride%(8*d),D)
        ok=sum(b)==2 and all(u+sum(b[:i])>=c[i] for i in range(D+1))
        atom.append(tuple(label(y%8)*int(ok and b[-1]==t) for t in (1,0)))
    def coordinate(b):
        v=sum(z[b] for z in atom[:w*d])
        out=[]
        for i,z in enumerate(atom):
            out.append(v)
            v+=atom[(i+w*d)%(8*d)][b]-z[b]
        return out
    F=list(zip(*map(coordinate,(0,1))))
    V=[tuple((a-b)//2 for a,b in zip(z,F[(i+4*d)%(8*d)])) for i,z in enumerate(F)]
    # V indexed by a=j*stride. A step j->j+1 is the one-lift change.
    dirs={}
    for i,z in enumerate(V):
        need(tuple(-x for x in z)==V[(i+4*d)%(8*d)],"top flip")
        v=tuple(b-a for a,b in zip(z,V[(i+1)%(8*d)]))
        need(v[0]*v[1]==0,"single axis")
        for b in (0,1):
            if (1-2*b)*v[b]>0:
                dirs[b]=[(i+1)%(8*d),(i+4*d)%(8*d)]
    need(len(dirs)==2,"both signed directions")
    marks=dirs[0]+dirs[1]
    result=[sum(V[i][b] for i in marks) for b in (0,1)]
    need(result[0]>0>result[1],"strictly incomparable")
    return len(V)


def assignments(n,D,w):
    # D=0: one independent top flip per final-one family, so ALL final-one
    # translations hold, including the ones beyond any fixed suffix depth.
    B,k=1<<n,barrier(n)
    g=pow(3,k,8)
    rows=[]
    for z in range(3,B,4):
        y,bits=walk(z,n)
        if sum(bits)!=k or not safe(bits):
            continue
        if D:
            key=z%(B>>D) if sum(bits[-D:])==2 else None
        else:
            key=tuple(i for i,a in enumerate(bits) if a)[:-1]
        rows.append((z,bits[-1],y%8,key))
    groups={v for z,b,y,v in rows if v is not None}
    index={v:i for i,v in enumerate(sorted(groups))}
    masks=(1<<len(index))
    need(masks<=1<<30,"enumeration limit")
    split=min(15,len(index))
    right=1 << (len(index)-split)
    full=(1<<right)-1
    pool={i:full for i in range(1<<split)}
    tests=0
    def classes(values):
        # Integer bit j records the right-hand assignment j.
        out={0:1}
        for i,x in enumerate(values):
            prev=out.copy()
            for a,S in prev.items():
                out[a+x]=out.get(a+x,0)|(S<<(1<<i))
        need(sum(out.values())==full,"partition")
        return out
    # At a given cut, pair the votes with the +4B translate. Use
    # precomputed subset sums, so each assignment needs two lookups.
    def sums(values):
        out=[0]
        for x in values:
            out += [a+x for a in out]
        return out
    def V(y):
        return sum(label((y+g*i)%8) for i in range(w))
    # Integer cuts after each eligible departure and at each block start
    # exhaust the entire step function, including wraparound.
    for z0 in [0]+[z+1 for z,b,y,key in rows]:
        if not pool: break
        for t in range(4):
            if not pool: break
            v=[0,0]
            other=[0,0]
            weights=[[0]*len(index) for _ in range(2)]
            for z,b,y,key in rows:
                a=y+g*(t+(z<z0))
                x,h=V(a),V(a+4)
                v[b]+=x
                other[b]+=h
                if key is not None:
                    weights[b][index[key]]+=h-x
            L,R=(sums(vs[:split]) for vs in weights)
            left,rightsets=(classes(vs[split:]) for vs in weights)
            @lru_cache(None)
            def allow(a,b):
                return sum(U&V for x,U in left.items() for y,V in rightsets.items()
                           if (v[0]+a+x)*(v[1]+b+y)>=0
                           and (other[0]-a-x)*(other[1]-b-y)>=0)
            for i in list(pool):
                remain=pool[i]&allow(L[i],R[i])
                if remain: pool[i]=remain
                else: del pool[i]
            allow.cache_clear()
            tests+=1
    need(pool.get(0,0)&1==0,"actual table")
    return len(index),masks,sum(v.bit_count() for v in pool.values()),tests


def run():
    trials=marks=0
    for n in filter(tied,range(10,71)):
        for D in range(3,min(9,n-barrier(n)+2)+1):
            for w in (1,3):
                marks+=response(n,D,w)
                trials+=1
    print("response problems",trials,"marks",marks)
    print("n D width switches assignments failures paired_cuts_tested")
    for n,D in [(5,0),(10,0),(10,3),(13,4),(13,3)]:
        for w in (1,3):
            print(n,D,w,*assignments(n,D,w),flush=True)
    print("PASS")


if __name__=="__main__":
    run()
