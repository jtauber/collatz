"""Supplement to eight.py. Five uniform lower-phase classes, four partial.

Set i=k-2, m=n-2, r=(118*m-187*(i+4)) % 9. Here m=floor(gamma*i)+1.
The threshold in each class is 3**c / 2**s. To apply the construction,
compare it to 3**(i+1) / 2**m using integer cross multiplication.
"""
import sys

from eight import (ENDINGS, E, J, ONSET, V0, Y, Z, bridge, check, examples, head,
                   phase, votes, walk)

LOWER = {
    0: (708, 447,
        1260862859858170361952978290482004219058616721086340598308764107625414116682678090633838852786537063712816209650188186720278771114870241042950678419531396079929969694686489006991439727276059137382775239502583533111),
    1: (645, 407,
        98118331960395210992532006586028340331146083256592599667826173561195941360279583493111455500829135468782606464543437103334488799394763979029470277303718135443729061112276745705942172259292938239),
    4: (889, 561,
        1933408208050950432196351199510860195409471847751110585259257361560554015657117517331003947803548874399019358866525247324990731925912824942460622639138617089180578846865988490937593209637400505565673117293638508137009951864654871887686211119421660326288475699488460343),
    6: (878, 554,
        713923555985895455725121996802990561325784144985457825431842387337139180035504880939926870272559743766762885861798036820512394911079479480737226250028743232599923564110805232893313678324630357295815782510819558978693998878593840305013401445404951724013731262627839),
    7: (839, 529,
        3080283276742902246905239743270683554574043845231995214711584724877964847429825923711003972303613179608923550081769534502953397094205937656586896355594334996087101604110377368034453333266369117069652760299456511636324750397444147552889990655278215290943),
}


def worst(r):
    t, f, v = LOWER.get(r, ENDINGS[r])
    d = 118*t-187*f
    check(d % 9 == r and d <= 79 and 8*f-5*t <= 50, "class")
    origin = walk(V0[0]+3**E[0]*v, t)[0]
    c, s, p = 0, 0, 1
    for q in range(8, 14):
        for a, j in enumerate(J):
            b = phase(a, q)
            z, w = walk(196675+1053*j, 8*q, 1053)
            check(z == 81*Z[b] and sum(w) == 5*q-3+E[b], "join")
            y, end = walk(V0[b]+3**E[b]*v, t)
            check(y-origin == Y[b] and sum(end)+E[b] == f, "marks")
            power, odds = 1, 0
            for length, bit in enumerate(reversed(w[64:]+end), 1):
                power *= 3 if bit else 1
                odds += bit
                if power << s > p << length:
                    c, s, p = odds, length, power
    return c, s


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--examples"]):
        raise SystemExit("usage: python3 -B eight_lower.py [--examples]")
    origin = head()
    bridge()
    votes()
    check(3**665 > 1 << 1054 and 3**971 < 1 << 1539, "gamma")
    check(73*ONSET > (9*314+23)*971, "p > 314")
    check(17*ONSET > (9*8+748+79)*665, "q > 8")
    uniform = set()
    thresholds = []
    for r in range(9):
        c, s = worst(r)
        thresholds.append((c, s))
        if 3**(c+1) <= 1 << (s+3):
            uniform.add(r)
        print("r c s", r, c, s)
    check(uniform == set(LOWER), "uniform classes")
    if sys.argv[1:]:
        examples(origin, [LOWER.get(r, ENDINGS[r]) for r in range(9)], thresholds)
    print("PASS. Lower-phase uniform classes", sorted(uniform))
