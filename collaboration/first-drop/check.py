"""End-to-end integer assertions for the stated theorems.

Use python3 -B check.py. All probability thresholds are exact fractions.
"""
from decisions import decision_check
from cuts import report
from sliding import run
from rolling import rolling
from verify import n, N, s, H, lower, active, Q, up, check, descent_check, read_errors, HERE


def obstruction():
    # 333 consecutive ones followed by 195 consecutive zeros.
    q = pow(3**333,-1,2**195)
    x = 2**333*q-1
    y = x
    for j in range(1,529):
        check(y%2 == int(j <= 333), ("parity",j))
        y = (3*y+1)//2 if y%2 else y//2
        check((y<x) == (j == 528), ("actual descent",j))
    check(lower[527] == 333 and lower[528] == 334, "reference needs all zeros")
    print("Explicit obstruction checked for 179 bits. x =",x)


def certificates():
    descent_check()
    obstruction()
    future = rolling()
    caps, margins, ties, clocks, bad = future
    close, fail = run(future)
    check(len(margins) == len(close) == 490 and len(ties) == 22 and not fail,
          "all strict majority states")
    check(all(i!=n for i,j,k in ties), "no ties at 512")
    check(all(clocks[n,j] == (None if j < 517 else 324 if j < 525 else 325)
              for j in range(n+1,N+1)), "medians")
    check(min(bad)==74, "426-bit history range")
    ratios = {(i,j,k):r for r,i,j,k,l,v,m in close}
    check(ratios.pop((512,524,325)) < Q("0.016037")/Q(17,1024), "tight case")
    check(max(ratios.values()) < Q("0.961"), "other cases")
    results = report()
    common, adaptive, maximal, graph, exact, bound, survivors, cost, mult, joint, prices = results
    check(caps[16]==prices[16], "cap agreement")
    check(Q("1.61529e-11") < Q(survivors,2**n) < Q("1.61530e-11"), "survival")
    check(common < Q("0.003093") and adaptive < Q("0.003227"), "time TV")
    check(common*Q(survivors,2**n) < Q("5e-14"), "unconditional TV")
    p, e = 1-exact({N+1}), bound({N+1})
    check(Q("0.438192") < p-e and p+e < Q("0.443281"), "drop probability")
    for d in mult[324]:
        if exact({d}):
            check(bound({d}) < Q("0.01565")*exact({d}), ("relative date",d))
    # Mode for the 100-bit disclosure at 512. Bound all individual words at
    # once via a mixture of the fine cells with the same intermediate count.
    live = [[0]*a+[1]+[0]*(86-a) for a in active]
    from verify import P
    for j in range(87,413):
        for v in live:
            v[:] = [x+y for x,y in zip([0]+v,v+[0])]
            v[:lower[j]] = [0]*lower[j]
    for ell in range(lower[412],334):
        weights = [v[ell]*P[a] for a,v in zip(active,live)]
        check(H*sum(w*caps[16][a] for w,a in zip(weights,active))
              < Q("0.072")*sum(weights), ("modal mixture",ell))
    for k in range(324,334):
        win = 514 if k==324 else 529
        best = mult[k][win]
        other = max(c for d,c in mult[k].items() if d!=win)
        check(best*928 > other*1072, ("mode",k))
    first, gains, fair, errors, safe, rows = decision_check(results)
    check(first == {"any deadline":74,"by 528":77,"mode":77}, "fine cells")
    check(gains['any deadline'] < Q("4.80e-8") and gains['by 528'] < Q("6.74e-9")
          and gains['mode'] < Q("5.05e-9"), "best possible extra gain")
    for name,lo,hi in [('by 528','0.767478','0.772566'),('mode','0.576945','0.582774')]:
        check(Q(lo)*survivors < fair[name]+safe-errors[name] and
              fair[name]+safe+errors[name] < Q(hi)*survivors, ("accuracy",name))
    freq = {a: Q(sum(joint[a].values()),survivors) for a in active}
    check(sum(v for a,v in freq.items() if a>73) < Q("0.000013561"), "tail 73")
    check(sum(v for a,v in freq.items() if a>76) < Q("0.000000133"), "tail 76")
    check(max(H*caps[16][a] for a in active if a<=73) < Q("0.023736"), "word error")
    mean = sum(freq[a]*caps[16][a] for a in active)
    check(H*mean/2 < Q("0.007822"), "mean TV")
    check(max(H*cost[k,16]*survivors/sum(joint[a].get(k,0) for a in active)
              for k in graph) < Q("0.015645"), "count-only width")
    print("All stated bounds passed.")


if __name__ == "__main__":
    certificates()
