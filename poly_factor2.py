import random

random.seed(0)
import Field


def gcd(f: Field.Polynomial, g: Field.Polynomial) -> Field.Polynomial:
    if g.get_deg() < f.get_deg():
        f, g = g, f
    if f.get_deg() == -1:
        return g
    return gcd(g % f, f)


def random_mod_p(p: int):
    return Field.mod_p(p, random.randint(0, p - 1))


def poly_factor(p: int, f: Field.Polynomial) -> list:
    n = f.get_deg()
    q = p**n
    odd = q - 1
    v2 = 0
    while odd % 2 == 0:
        odd //= 2
        v2 += 1

    x = 1

    for _ in range(10):
        random_arr = [random_mod_p(p) for _ in range(n)]
        random_poly = Field.Polynomial_mod_f(p, f, Field.Polynomial(p, random_arr))
        g = gcd(f, random_poly.poly)
        if n > g.get_deg() > 0:
            return poly_factor(p, g) + poly_factor(p, f / g)

        one = Field.Polynomial_mod_f(p, f, Field.Polynomial(p, [Field.mod_p(p, 1)]))
        minus_one = Field.Polynomial_mod_f(
            p, f, Field.Polynomial(p, [Field.mod_p(p, -1)])
        )

        random_poly = random_poly.pw(odd)
        i = 0
        while i < v2 and random_poly != one:
            random_poly2 = random_poly * random_poly  # random_poly2 = random_poly^2
            if random_poly2 == one and random_poly != minus_one:
                g = gcd(f, (random_poly + one).poly)
                if n > g.get_deg() > 0:
                    return poly_factor(p, g) + poly_factor(p, f / g)
            random_poly = random_poly2
            i += 1
    return [f]
