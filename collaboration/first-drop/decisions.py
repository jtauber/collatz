"""Uniform classification guarantees from the cyclic boundary certificate."""
from cuts import report, weight, budget
from verify import n, N, H, lower, active, Q, up, check


def decision_check(results):
    common, adaptive, maximal, graph, exact, bound, survivors, cost, mult, joint, caps = results
    # Code 529 means no new drop by 528. There are ten possible actual dates.
    censor = N+1
    ks = list(graph)
    dates = [d for d in mult[ks[0]] if any(mult[k][d] for k in ks)]
    check(dates == [514,516,517,519,520,522,524,525,527,528,529], "outcomes")
    print("Conditional medians and modes, uniform over every translate and observation")
    print("k, median rule, mode rule, last consecutive a certified for each, and for drop by 528")
    # Group losses aggregate advantages over count-only prediction rules.
    gains = {t:Q(0) for t in ("any deadline","by 528","mode")}
    by_k = {}
    fair_acc = {t:Q(0) for t in ("by 528","mode")}
    rule_errors = {t:Q(0) for t in fair_acc}
    first_bad = {t:87 for t in gains}
    for k in ks:
        law = mult[k]
        threshold = {324:517, 325:525}.get(k, censor)
        mode = 514 if k == 324 else censor
        def enc(sub):
            m = sum(law[j] for j in sub)
            return Q(m,H), *budget(m,weight(graph[k],sub))
        def error(ev):
            _, r, b = ev
            return r*caps[b][a]
        deadlines = {d:enc({j for j in dates if j <= d}) for d in range(n+1,N+1)}
        outcomes = {d:enc({d}) for d in dates}
        first = {t:87 for t in gains}
        cover = sum(joint[a].get(k,0) for a in active)
        totals = {t:Q(0) for t in gains}
        for a in active:
            mass = joint[a].get(k,0)
            if not mass:
                continue
            # Lower bound on success of the rule minus each competing decision.
            margins = {d: (2*ev[0]-1)*(1 if d>=threshold else -1) - 2*error(ev)
                       for d,ev in deadlines.items()}
            win = outcomes[mode]
            mode_margin = min(win[0]-error(win)-v[0]-error(v)
                              for d,v in outcomes.items() if d != mode)
            cell = {"any deadline":min(margins.values()), "by 528":margins[N], "mode":mode_margin}
            for t, val in cell.items():
                if val <= 0:
                    first[t] = min(first[t],a)
                    first_bad[t] = min(first_bad[t],a)
                totals[t] += mass*min(1,max(0,-val))
            for t, ev in (("by 528",deadlines[N]), ("mode",win)):
                fair_acc[t] += mass*(ev[0] if t=="mode" or k<=325 else 1-ev[0])
                rule_errors[t] += mass*error(ev)
        for t in gains:
            gains[t] += totals[t]/survivors
        by_k[k] = (first,totals,cover)
        print(k, threshold, mode, first["any deadline"]-1, first["mode"]-1, first["by 528"]-1)
    # For larger k no future word can cross. Every decision is deterministic.
    guaranteed = survivors-sum(row[2] for row in by_k.values())
    for t in fair_acc:
        p = (fair_acc[t]+guaranteed)/survivors
        e = rule_errors[t]/survivors
        print(t, "reference accuracy and guaranteed interval x1e12",
              up(p), (p-e)*10**12//1, up(p+e))
    print("All mass, advantage and risk figures below rounded up in units of 1e-12")
    for t in gains:
        bad = sum(sum(joint[a].values()) for a in active if a>=first_bad[t])
        bad_k = sum(sum(joint[a].get(k,0) for a in active if a>=first[t])
                    for k,(first,_,_) in by_k.items())
        print(t, "through", first_bad[t]-1, "tail", up(Q(bad,survivors)),
              "k-specific tail", up(Q(bad_k,survivors)), "advantage", up(gains[t]))
    return first_bad, gains, fair_acc, rule_errors, guaranteed, by_k


if __name__ == "__main__":
    decision_check(report())
