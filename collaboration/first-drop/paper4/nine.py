"""An earlier lower-phase tie, n=13964. Requires seven.py and nine.hex."""
from pathlib import Path
from seven import check, signs, walk


def example():
    n, k = 13964, 8811
    m = n-3
    x = int(Path(__file__).with_suffix(".hex").read_text(), 16)
    check((1 << (n+1)) < 3**k and 4*3**k < 9 << n and 3**(k+1) < 1 << (n+3),
          "lower-phase tie")
    check(k % 2 == 1 and x % (1 << 42) == 0 and x > 8192, "shift and prefilter")
    power, limit, row = 1, [0], 1
    for t in range(1, m+1):
        a = limit[-1]
        if power < (1 << t):
            power *= 3
            a += 1
        limit.append(a)
        row = (row ^ (row << 1)) & (-1 << a)
    check(limit[-1] == k-2 and (row >> (k-2)) & 7 == 0, "all populations even")
    marks = []
    for j in range(-8192, 73728):
        # The signed j has the correct first 42 bits. At step 42 add
        # (x / 2^42) * 3^a, where a is the weight so far.
        if j % 4 != 3:
            continue
        y, word = walk(j, 42)
        if any(sum(word[:h]) < limit[h] for h in range(1, 43)):
            continue
        a = sum(word)
        y += (x >> 42)*3**a
        for t in range(43, m+1):
            if y % 2:
                y = 3*y+1
                a += 1
            y //= 2
            if a < limit[t] or a > k-1:
                break
        else:
            if a == k-1:
                marks.append((j, y % 64))
    print("positive prefixes of weight k-1", marks)
    check(len(marks) == 9, "mark count")
    # Translate marks by 1, shifting sites by -3 so the covered coset
    # becomes 0 mod 8. The argument in seven.md only uses the two ends.
    path = (42, 40, 37, 35, 32, 30, 27, 24, 22, 19, 16, 13, 10, 8, 5, 2, 0, 61, 59, 57, 54)
    signs([y+1 for _, y in marks], {3: [(a-3) % 64 for a in path]})
    width = min(marks[0][0]+8193, 73728-marks[-1][0])
    check(width == 8220 and 8192+73728 < 1 << m, "disjoint endpoint pairs")
    print("n k", n, k, "at least", width, "wins per period at standard width")


if __name__ == "__main__":
    example()
