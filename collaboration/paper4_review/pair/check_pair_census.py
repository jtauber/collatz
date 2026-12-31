"""Claude's recount of pair.md §8's first two census rows and the total, 60231 <= n <= 100000 (31 Dec 2026).
Ties by exact powers; the mixed population P_m(k-1) mod 2 by my own Pascal-parity bitset over positive words."""
NMIN, NMAX = 60231, 100000
par = 1                     # bit j = parity of the number of positive words of length t with weight j
A, p3 = 0, 1                # A = c_t (least A with 3^A >= 2^t), p3 = 3^A
k, pk = 0, 1
parity_at = {}
for t in range(1, NMAX - 1):
    par ^= par << 1
    while p3 < (1 << t):
        p3 *= 3
        A += 1
    par &= ~((1 << A) - 1)
    parity_at[t] = par
    if len(parity_at) > 3:
        del parity_at[t - 3]
    n = t + 2
    if n < NMIN:
        continue
    while pk < (1 << n):
        pk *= 3
        k += 1
    if not ((1 << (n + 1)) < pk and 3 * pk < (1 << (n + 3))):
        continue
    mixed_odd = (par >> (k - 1)) & 1
    key = "even k" if k % 2 == 0 else ("odd k, odd mixed" if mixed_odd else "odd k, even mixed")
    globals().setdefault("counts", {}).setdefault(key, 0)
    counts[key] += 1
print("ties in [60231, 100000]:", sum(counts.values()), counts)
assert sum(counts.values()) == 10414 and counts["even k"] == 5205 and counts["odd k, odd mixed"] == 2535
print("census total and first two rows reproduced")
