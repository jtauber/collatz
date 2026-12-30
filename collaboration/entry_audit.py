"""Exact integer checks for the joins and thresholds of LongEntry.lean.

Run with Python 3.9+. The inputs below are upper bounds from proofs. This
checks how the bounds fit together, not the underlying finite searches.
"""
from itertools import accumulate


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def land(e, runs, price):
    return e + 179 * price - 305 * runs


def ceiling(j):
    return (440953 - 37332 + 305 * j) // 179


def next_bits(a):
    return (land(162731, 4, a) + 305) // 306


def high_cost(n):
    h = 1178508152627
    total = sum([10726, 17012, 26989, 42835, 68006, 108024, 171705, 273133,
                 434968, 693437, 1107496])
    require(total == 2954331, total)
    if n > 22:
        total += 6580868259 - 14
    for _ in range(max(n - 51, 0)):
        price = h // 306
        total += price
        h = land(h, 1, price)
    return total


def main():
    e = 306 * 122
    prices = [144, 223, 354, 589, 934]
    rows = zip([125, 203, 333, 563, 905], [4, 4, 4, 3, 3], prices, accumulate(prices))
    print("domain  runs  price  cumulative  exit/306 numerator")
    for bits, runs, price, total in rows:
        require(e <= 306 * bits, (e, bits))
        e = land(e, runs, price)
        print(f"{bits:6}  {runs:4}  {price:5}  {total:10}  {e:18}")
    require(e == 433518 and e <= 440953, e)
    require(sum(prices) + 2970131 == 2972375, sum(prices))
    require([ceiling(j) for j in range(16, 21)] == [2282, 2283, 2285, 2287, 2288],
            "incorrect early ceilings")
    require(ceiling(19) - 721 - 934 == 632, "19-run threshold")
    require(ceiling(20) - 721 == 1567, "20-run threshold")
    for costs, length, exit_e in [([(532, 4, 632), (905, 3, 934)], 19, 440910),
                                  ([(532, 4, 554), (852, 4, 879)], 20, 416798)]:
        e, runs, price = 162731, 12, 721
        for bits, count, charge in costs:
            require(e <= 306 * bits, (e, bits))
            e = land(e, count, charge)
            runs += count
            price += charge
            if charge == 554:
                require(306 * 852 - e == 35, e)
        require(runs == length and price <= ceiling(length), (runs, price))
        require(e == exit_e <= 440953, e)
        print(f"{runs} early runs: {price} odd steps, exit {e}, slack {440953-e}")
    for a, b, c in [(554, 852, 879), (554, 852, 1013), (608, 884, 959)]:
        require(next_bits(a) == b and a + c <= 1567, (a, b, c))
    # With a budget of 1567 the maximum common excess over the two
    # input bit widths is attained at a=608 (a=607 is equally good).
    scores = {a: min(a - 532, 1567 - a - next_bits(a)) for a in range(1568)}
    best = max(scores.values())
    print("largest shared excess", best, [a for a in scores if scores[a] == best])
    # In the tight endpoint comparison one arc pays the late cost,
    # and both pay the early cost, 59, 90, and the incoming allowance.
    low = 2 * (2644 + 59 + 90 + 2972419) + (6580868259 - 14)
    require(low + 1 == 6586818670, low)
    require(high_cost(140) < 5399617844913267584627353565 < 2**94, "restart")
    print("tight endpoint", low, "restart at 140", high_cost(140))


if __name__ == "__main__":
    main()
