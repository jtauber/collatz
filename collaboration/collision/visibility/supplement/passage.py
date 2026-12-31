"""First passage under the tilt. Every boundary decision and count is integral."""
from fractions import Fraction as Q
from itertools import combinations


def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def last_total(n, B):
    # Largest integer d with 3**n / 2**d strictly greater than B.
    return ((3**n * B.denominator-1)//B.numerator).bit_length()-1


def forward(n, B):
    # Number of first-crossing words by time and letter sum.
    stop = {}
    limit = last_total(n,B)
    old = {0:1}
    for k in range(1,n+1):
        m = last_total(k,B)
        new = {}
        acc = 0
        for d in range(k, limit-(n-k)+1):
            acc += old.get(d-1,0)
            if acc == 0:
                continue
            if d <= m:
                stop[k,d] = acc
            else:
                new[d] = acc
        old = new
    return stop


def reversed_words(n,B):
    right = {}
    wrong = {}
    for k in range(1,n+1):
        for d in range(k,last_total(k,B)+1):
            # All possible compositions in reverse order, independently of forward DP.
            for cuts in combinations(range(1,d),k-1):
                min_gain = min(Q(3**i,2**s) for i,s in enumerate(cuts+(d,),1))
                overshoot = Q(3**k,2**d)/B
                if overshoot <= min_gain:
                    right[k,d] = right.get((k,d),0)+1
                if 1 < min_gain:
                    wrong[k,d] = wrong.get((k,d),0)+1
    return right, wrong


def probability(counts):
    return sum(Q(count*3**k,4**d) for (k,d),count in counts.items())


def main():
    n = 10
    differences = 0
    for B in (Q(1), Q(9,8), Q(5,4), Q(3,2), Q(2), Q(9,4), Q(27,8)):
        direct = forward(n,B)
        rev, wrong = reversed_words(n,B)
        check(direct==rev, 'reversal', B)
        check(0 < probability(direct) < 1, 'mass')
        differences += sum(wrong.values())-sum(rev.values())
        print('B', B, 'words', sum(rev.values()), 'passage', probability(rev))
    check(differences>0, 'negative control')
    print('spurious words if overshoot is ignored', differences)
    print('central boundary 3^n / 2^(4n/3)')
    for n in (12, 48, 192, 768, 1536):
        B = Q(3**n,2**(4*n//3))
        counts = forward(n,B)
        v = probability(counts)
        check(0<v<1, 'central mass')
        # Rounding uses only integers to make the transcript platform-independent.
        print(n, '%.0d.%08d' % divmod(round(v*10**8),10**8))
    print('passage PASS')


if __name__ == '__main__':
    main()
