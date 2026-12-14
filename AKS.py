import math
import Field


def is_prime(n: int) -> bool:
    log2 = int(math.log2(n)) + 1
    for i in range(2, log2):
        if int(float(n) ** (1 / i)) ** i == n:
            return False

    r = 1
    large_ord = False
    while not (large_ord) and r < n - 1:
        r += 1
        large_ord = True
        if n % r == 0:
            return False
        n_mod_r = Field.mod_p(r, n)
        for i in range(1, log2**2):
            if n_mod_r.pw(i) == Field.mod_p(r, 1):
                large_ord = False
                continue

    if r == n - 1:
        return True

    coeff = [0 for i in range(r + 1)]
    coeff[0] = -1
    coeff[r] = 1
    coeff = [Field.mod_p(n, x) for x in coeff]
    poly_mod = Field.Polynomial(n, coeff)
    x = Field.Polynomial(n, [Field.mod_p(n, 1), Field.mod_p(n, 0)])
    x = Field.Polynomial_mod_f(n, poly_mod, x)  # x mod x^r-1
    for i in range(1, int(math.sqrt(r)) * log2):
        constant_poly = Field.Polynomial(n, [Field.mod_p(n, i)])
        constant_poly = Field.Polynomial_mod_f(n, poly_mod, constant_poly)
        if x.pw(n) + constant_poly != (x + constant_poly).pw(n):
            return False

    return True
