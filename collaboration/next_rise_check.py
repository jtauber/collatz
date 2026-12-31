"""Verify the stored witness lists and arithmetic of NextRise.lean.

This reads existing finite search output. It does not certify completeness.
"""
import re
from pathlib import Path
from five_rise_audit import WITS_203_225, WITS_329_356

SOURCE = Path(__file__).with_name("NextRise.lean").read_text()


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def trace(x):
    # Direct shortcut steps, independent of the grouped rise calculation.
    y = x
    rises = 0
    odds = 0
    first = None
    for i in range(4096):
        if y == 1 and first is None:
            first = i
        odd = y % 2
        if rises < 5:
            odds += odd
        y = (3*y + 1)//2 if odd else y//2
        if odd and y % 2 == 0:
            rises += 1
    require(first is not None and rises >= 5 and y <= 2, ("escape", x))
    return odds, first


def witnesses(bits, price, recorded):
    code = SOURCE.split(f"def exceptions{bits} :", 1)[1].split("def complete", 1)[0]
    entries = [int(x, 16) for x in re.findall("0x[0-9a-f]+", code)]
    expected = {x for x in recorded if x < 2**bits and recorded[x] > price}
    require(set(entries) == expected and len(entries) == len(expected), "witness list")
    for x in entries:
        steps, first = trace(x)
        require(steps == recorded[x] and x % 2, ("odd steps", x))
        print(f"{bits} bits: {steps} odd steps in first five rises, first hit 1 at {first}")


def route(price, third):
    h = 306*122
    n = k = 0
    margins = []
    for bits, runs, cost in [(122, 5, 145), (202, 5, price), third,
                              (532, 4, 554), (852, 4, 879)]:
        margins.append(306*bits-h)
        h += 179*cost-305*runs
        n += runs
        k += cost
    return n, k, h, margins


if __name__ == "__main__":
    witnesses(202, 225, WITS_203_225)
    witnesses(329, 356, WITS_329_356)
    for gate, result in [
        ((333, 4, 354), (22, 2157, 416725, [0, 50, 1386, 134, 108])),
        ((329, 5, 356), (23, 2159, 416778, [0, 50, 162, 81, 55])),
    ]:
        row = route(225, gate)
        require(row == result and min(row[3]) >= 0 and row[1] <= 2288 and row[2] <= 440953, row)
        require(min(route(226, gate)[3]) < 0, "negative control")
        print("runs, odd steps, exit, spare height units:", row)
    print("PASS. Witnesses and joins only. Exhaustiveness remains open in Lean.")
