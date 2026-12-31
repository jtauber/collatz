import sys, time
sys.set_int_max_str_digits(0)
for s in sys.argv[1:]:
    n = int(float(s)); k = int(n/1.5849625007)
    a = 3**k; b = a + 12345
    reps = 1
    while True:
        t0 = time.process_time()
        for _ in range(reps): c = a*b
        t = time.process_time()-t0
        if t > 0.5 or reps >= 1 << 16: break
        reps *= 4
    print(f'{{"impl": "python", "nbits": {a.bit_length()}, "mul_s": {t/reps:.6g}, "reps": {reps}}}', flush=True)
