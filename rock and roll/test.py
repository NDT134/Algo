import Field
import miller_rabin
import poly_factor
import poly_factor2


def arr_to_poly(p, f):
    for i in range(len(f)):
        f[i] = Field.mod_p(p, f[i])
    f = Field.Polynomial(p, f)
    return f


def test_field(p, f):
    f = arr_to_poly(p, f)
    pw = f.get_deg()
    q = p**pw
    f = Field.Polynomial(p, [Field.mod_p(p, 1), Field.mod_p(p, 0), Field.mod_p(p, 2)])
    elements = []
    for x in range(q):
        lst = [Field.mod_p(p, 0) for i in range(pw)]
        for i in range(pw):
            lst[i] = x % p
            x //= p
        elements.append(Field.Fq(p, f, arr_to_poly(p, lst)))

    print("*", end=" " * (2 * pw + 3))
    print(" ".join(str(elements)))
    for i in range(q):
        print(elements[i], end=": ")
        print(" ".join([str(elements[i] * elements[j]) for j in range(q)]))
    print()


def test_div_poly(p, f, g, h):
    f = arr_to_poly(p, f)
    g = arr_to_poly(p, g)
    h = arr_to_poly(p, h)
    assert f / g == h, "Division error"


def test_div():
    test_div_poly(3, [1, 2, 1], [1, 1], [1, 1])
    test_div_poly(3, [1, 2, 0], [1, 2], [1, 0])
    test_div_poly(5, [1, 0, -1], [1, 1], [1, -1])


def test_gcd_poly(p, f, g, h):
    f = arr_to_poly(p, f)
    g = arr_to_poly(p, g)
    h = arr_to_poly(p, h)
    assert poly_factor.gcd(f, g) == h, (
        f"gcd error {poly_factor.gcd(f, g)} = gcd({f} ,{g}) != {h}"
    )


def test_gcd():
    test_gcd_poly(3, [2, 0, 1], [2, 1], [2, 1])
    test_gcd_poly(3, [2, 0, 1, 2], [1, 1], [1])


def test_mod_poly(p, f, g, h):
    f = arr_to_poly(p, f)
    g = arr_to_poly(p, g)
    h = arr_to_poly(p, h)
    assert f % g == h, f"mod error {f % g} = {f} % {g} != {h}"


def test_mod():
    test_mod_poly(7, [2, 0, 1], [2, 1], [6])
    test_mod_poly(5, [2, 1, 1], [1, 1, 1], [1])


def test_poly_factor(p, f):
    g = f.copy()
    f = arr_to_poly(p, f)
    g = arr_to_poly(p, g)
    poly_list = poly_factor.poly_factor(p, f)

    mul = poly_list[0]
    for x in poly_list[1:]:
        mul *= x
    print(g, ": ", poly_list)
    assert mul == g


def test_factor():
    p = 5
    n = 2
    f = [0 for i in range(p**n + 1)]
    f[p**n] = 1
    f[1] = -1
    test_poly_factor(p, f)
    g = [0 for i in range(2 * p**n + 1)]
    g[2 * p**n] = 1
    g[p**n + 1] = -2
    g[2] = 1
    test_poly_factor(p, g)


def test_poly_factor2(p, f):
    g = f.copy()
    f = arr_to_poly(p, f)
    g = arr_to_poly(p, g)
    poly_list = poly_factor2.poly_factor(p, f)

    mul = poly_list[0]
    for x in poly_list[1:]:
        mul *= x
    print(g, ": ", poly_list)
    assert mul == g


def test_factor2():
    # test_poly_factor2(3, [1, 1])
    # test_poly_factor2(3, [2, 0, 1])
    # test_poly_factor2(3, [1, 0, 1])
    # test_poly_factor2(7, [2, 0, 3, 0, 1])
    # test_poly_factor2(5, [1, 1, 3, 1, 3, 2, 1, 2, 4, 2, 1, 2, 3, 1, 3, 1, 1])
    p = 5
    n = 2
    f = [0 for i in range(p**n + 1)]
    f[p**n] = 1
    f[1] = -1
    test_poly_factor2(p, f)
    g = [0 for i in range(2 * p**n + 1)]
    g[2 * p**n] = 1
    g[p**n + 1] = -2
    g[2] = 1
    test_poly_factor2(p, g)


def test_prime(p, b):
    print(p, b)
    assert miller_rabin.is_prime(p) == b


def test_deter_prime(p, b):
    print(p, b)
    assert miller_rabin.is_prime(p) == b


def test_primes():
    test_prime(5, True)
    test_prime(101, True)
    test_prime(100, False)
    test_prime(1001, False)
    test_prime(41041, False)


def test_deter_primes():
    test_deter_prime(5, True)
    test_deter_prime(101, True)
    test_deter_prime(100, False)
    test_deter_prime(1001, False)
    test_deter_prime(41041, False)


def run_test():
    # test_field(5, [2, 0, 1])
    # test_div()
    # test_gcd()
    # test_mod()
    # test_factor()
    # test_primes()
    test_factor2()


if __name__ == "__main__":
    run_test()
