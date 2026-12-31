"""Four recent parities at every sufficiently late tie. Python 3.9+, stdlib only."""

from math import gcd


# Shifts up to sign, t, f, V, differences in source order, sample tied date.
ENDINGS = (
    ((1, 3), 138, 87, 1130959176633964255209337635390382857169566,
     (0, 1, 19, 18, 6, 13), 13002),
    ((1, 3), 363, 229, 115117653427816924129766234022567908308660139418784726874297104493742596510137872580393311522673826546810792606,
     (0, 1, 18, 19, 6, 13), 13008),
    ((1, 3), 322, 203, 12675512435776093951495804019277865297057076340541207171926867943993280847073941917520799253090035,
     (0, 1, 19, 18, 6, 13), 13005),
    ((2,), 281, 177, 17319271048322728931910647328703748212366469818235986207885687092170078134404338239654,
     (0, 4, 7, 10, 3, 6), 13306),
    ((2,), 297, 187, 1713796552754890868371646994086647374572786603487826043724465634613103273522289576399947942,
     (0, 4, 6, 10, 3, 7), 13303),
    ((2,), 94, 59, 86715858914741976938356230310,
     (0, 3, 6, 10, 4, 7), 13300),
)
# j, d, h, z, e in source order
ROWS = ((134, 0, 134, 19, 2), (106, 1, 316, 58, 1),
        (94, 1, 280, 46, 0), (86, 1, 257, 76, 0),
        (70, 1, 208, 38, 1), (38, 1, 112, 31, 0))
D = 7153


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def walk(y, t, den=1):
    word = []
    for _ in range(t):
        word.append(y % 2)
        y = (3*y + den)//2 if y % 2 else y//2
    return y, word


def positive(word):
    scale = 1
    for j,b in enumerate(word,1):
        if b:
            scale *= 3
        if scale < 1 << j:
            return False
    return True


def safe_backwards(word, r, length):
    p = 3**r
    for h in range(len(word)+1):
        if h and word[-h]:
            p *= 3
        if p >= 1 << (length+1+h):
            return False
    return True


def head():
    check(3**12-2**19 == D and 3**3 < 2**5, "drifts")
    check(3**80000 > 2**126797 and 3**971 < 2**1539, "slope bounds")
    live = [j for j in range(141,30,-1) if positive(walk(-6027-D*j,380,D)[1])]
    check(live == [r[0] for r in ROWS], "isolated window")
    check(min(a-b for a,b in zip(live,live[1:])) == 8, "spacing")
    joins = []
    for j,d,h,z,e in ROWS:
        y, prefix = walk(-6027-D*j,380,D)
        check(y == -6027*3**d-D*h and sum(prefix) == 240+d, "head")
        a, up = walk(y,19,D)
        check(a==y and sum(up)==12 and positive(prefix+up), "up")
        a, bridge = walk(3737*3**d-5*h,120,5)
        check(a==z and sum(bridge)==69+e-d, "120-step bridge")
        a, down = walk(z,5,5)
        check(a==z and sum(down)==3, "down")
        v, rem = divmod(z-31*3**e,5)
        check(rem==0, "integer shift")
        joins.append((v,e,bridge,down))
    print("Window, 19-step loop, 120-step bridge, 5-step loop pass.")
    return joins


def verify_ending(joins, shifts, t, f, V, Y):
    outs = []
    for v,e,bridge,down in joins:
        val, tail = walk(v+3**e*V,t)
        check(sum(tail)+e == f, "final weight")
        for copies in (0,1):
            check(safe_backwards(bridge+down*copies+tail,2,4), "reverse barrier")
        outs.append(val)
    check(tuple(y-outs[0] for y in outs)==Y, "output differences")
    check(len({y%16 for y in Y})==6, "classes must be distinct")
    check(len({y%3 for y in Y})<=2, "modulo three filter")
    k0 = 8392 if shifts==(2,) else 8203
    n0 = 13300 if shifts==(2,) else 13000
    check(n0*971 > (k0-1)*1539, "count threshold")
    # 3p > k/5 - P, 3q > (391/20000)k - Q.
    P = 40 + 5*f - 3*t
    Q = 84 + 12*t - 19*f
    check(P <= 96 and k0 > 5*P, "p bound")
    check(Q <= (95 if shifts==(2,) else 91), "q constant")
    check(391*k0 > (69+Q)*20000, "q >= 24")
    print("t f",t,f,"count mod 3",(239+f)%3,"P Q",P,Q,"Y",Y)


def lifts(Y, step):
    # Derive all lift sets and vote changes from literal forward iteration.
    # This avoids using the affine translation formula to build the graph.
    offsets = {(1,1,0,0):-5, (1,0,1,0):-7, (1,0,0,1):-11,
               (0,1,1,0):-10, (0,1,0,1):-14}
    words = {tuple(walk(x,4)[1]) for x in range(16)}
    check(len(words)==16 and {s for s in words if sum(s)==2 and
                               safe_backwards(s,0,0)} == set(offsets), "suffixes")
    def label(z):
        return 1 if sum(walk(z,3)[1])<2 else -1
    change = [(label(j+step)-label(j))//2 for j in range(8)]
    hits = {}
    inv = pow(9,-1,128)
    for i,y in enumerate(Y):
        for j in range(8):
            hits[i,j] = set()
        for u in range(128):
            src = y+u*inv
            z,s = walk(src,4)
            s = tuple(s)
            if s not in offsets:
                continue
            j = z%8
            z2,s2 = walk(src+16*step*inv,4)
            check(tuple(s2)==s and (z2-z)%8==step, "lift change")
            check(label(z2)-label(z)==2*change[j], "label")
            check(9*src-16*z==offsets[s], "affine translation")
            hits[i,j].add(u)
        for j in range(8):
            check(hits[i,j]=={(16*j-9*y+a)%128 for a in offsets.values()}, "lifts")
    return hits, change


def force(hits, change, step, side):
    # Retain seven separate stage rows. At each stage collect the actual
    # placement indices of known strict votes, then look for weak signs.
    pivot = next(j for j in range(8) if change[j])
    sign = (2*side-1)*change[pivot]
    strict = {(0,pivot,side)}
    g = gcd(8,step)
    while True:
        placements = [set() for _ in range(7)]
        for i,j,b in strict:
            for stage in range(7):
                if (stage>i)==b or change[j]==0:
                    placements[stage].update(hits[i,j])
        weak = set()
        for (i,j),indices in hits.items():
            for stage,S in enumerate(placements):
                if indices & S:
                    weak.add((i,j,int(stage>i)))
                    if change[j]==0:
                        weak.add((i,j,int(stage<=i)))
        for i,j,b in sorted(strict):
            if all((i,q,b) in weak for q in range(j%g,8,g)):
                return i,j%g,b,len(strict)
        new = {(i,j,1-b) for i,j,b in weak if (1-2*b)*change[j]==sign}
        check(bool(new-strict), "no contradiction at pivot")
        strict.update(new)


def literal(n,t,f,V,Y):
    # Rebuild actual integer starts at the stated sample date.
    k = (971*n)//1539
    while 3**k <= 1 << n:
        k += 1
    check(3**(k-1)<2**n and 2**(n+1)<3**k and 3**(k+1)<2**(n+3), "tie")
    A,E = n-384-t,k-239-f
    p,q = (5*E-3*A)//3,(12*A-19*E)//3
    check(p>=0 and q>=24 and 19*p+5*q==A and 12*p+3*q==E, "loop counts")
    mod = 1 << (n+3)
    u = -6027*pow(D,-1,mod)
    U = (3737*pow(5,-1,mod) + (1<<(5*q))*pow(3,-(3*q-3),mod)
         *(V-31*pow(5,-1,mod)))%mod
    x = (u + (1<<(380+19*p))*pow(3,-(240+12*p),mod)*(U-u))%mod + mod
    states = []
    for j,*_ in ROWS:
        z, word = walk(x-j,n-4)
        check(positive(word) and sum(word)==k-2, "literal prefix")
        states.append(z)
    check(tuple((v-states[0])%128 for v in states)==tuple(y%128 for y in Y), "literal Y")
    print("  sample n k p q",n,k,p,q)


def main():
    joins = head()
    coverage = set()
    for shifts,t,f,V,Y,n in ENDINGS:
        verify_ending(joins,shifts,t,f,V,Y)
        for step in shifts:
            hits,change = lifts(Y,step)
            branches = [force(hits,change,step,b) for b in (0,1)]
            print("  shift",step,"before",branches[0],"after",branches[1])
            coverage.add((step,(239+f)%3))
        literal(n,t,f,V,Y)
    check(coverage=={(s,c) for s in (1,2,3) for c in range(3)}, "coverage")
    print("PASS. Four parities for shifts 1, 2, 3 in all three count classes.")


if __name__=="__main__":
    main()
