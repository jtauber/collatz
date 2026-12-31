def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


def barrier(n):
    k = 0
    while 3**k < 2**n:
        k += 1
    return k
