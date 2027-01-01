"""Exact threshold checks for the integer budgets chosen by bridge.py."""
from fractions import Fraction as F
from bridge import advance, budgets, mix


def layers(n, mass):
    tree = [mass]
    for j in range(n-1, 0, -1):
        m = 3**j
        tree.append([sum(tree[-1][x::m])/3 for x in range(m)])
    tree.append([(tree[-1][1]+tree[-1][2])/2])
    return [[x/tree[-1][0] for x in row] for row in reversed(tree)]


def check(n, rows):
    # Use conditional variances from pair differences.
    cells = []
    for j in range(n):
        m = 3**j
        level = []
        for x, parent in enumerate(rows[j]):
            if not parent:
                continue
            children = rows[j+1][x::m] if j else rows[1][1:]
            k = len(children)
            assert sum(children) == k*parent
            assert min(children)*256 >= parent and max(children) <= 3*parent
            total = sum((a-b)**2 for a in children for b in children)/(2*k*k)
            assert total == sum((a-parent)**2 for a in children)/k
            level.append((parent,total))
        cells.append(level)
    leaves = [v for v in rows[n] if v]
    nonzero = 0
    count = 0
    for i in range(1,17):
        h = F(1,2**i)
        small = F(sum(v <= h/2 for v in leaves),len(leaves))
        large = F(sum(v <= 1536*h for v in leaves),len(leaves))
        energy = F(0)
        for j in reversed(range(n)):
            row = cells[j]
            energy += sum((v for p,v in row if h/3 <= p <= 512*h),F(0))/len(row)
            early = F(sum(p < 2*h for p,v in row),len(row))
            assert small <= F(3,2)*early + energy/(2*h*h)
            assert energy <= (1536*h)**2*large
            count += 1
            nonzero += int(small > 0 and not early)
    return count,nonzero


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    costs = budgets(5)
    row, best = [[F(1)]], [0]
    print("depth budget checks positive_lower_without_initial_term")
    for n in range(1,len(costs)):
        row, best = advance(row, best, costs[n]-costs[n-1], F(1))
        print(n,costs[n],*check(n,layers(n,mix(row,F(1)))))


if __name__ == "__main__":
    main()
