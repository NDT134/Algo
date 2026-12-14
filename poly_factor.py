import random

random.seed(0)
import Field


def gcd(f: Field.Polynomial, g: Field.Polynomial) -> Field.Polynomial:
    a = g.get_deg()
    b = f.get_deg()
    if g.get_deg() < f.get_deg():
        f, g = g, f
    if f.get_deg() == -1:
        return g
    h = g % f
    return gcd(g % f, f)


def random_mod_p(p: int):
    return Field.mod_p(p, random.randint(0, p - 1))


def poly_factor(p: int, f: Field.Polynomial):
    factor_dict = []
    d = f.get_deg()

    # create the polynomial x
    x_poly = Field.Polynomial(p, [Field.mod_p(p, 0), Field.mod_p(p, 1)])
    if f.coefficients[0].zero():
        factor_dict.append(x_poly)
        f.coefficients = f.coefficients[1:]
    f.get_deg()

    q = 1
    for n in range(1, d + 1):
        x_poly_mod = Field.Polynomial_mod_f(p, f, x_poly)
        q = p**n
        fn = gcd(
            f, x_poly_mod.pw(q - 1).poly + Field.Polynomial(p, [Field.mod_p(p, -1)])
        )  # only the factors from degree n
        if fn.get_deg() <= 0:
            continue

        # make fn be with starting coefficient 1
        inverse = (fn.coefficients[fn.get_deg()]).inv()
        for i in range(fn.get_deg() + 1):
            fn.coefficients[i] *= inverse

        random_arr = [random_mod_p(p) for _ in range(n)] + [Field.mod_p(p, 1)]
        random_poly = Field.Polynomial(p, random_arr)
        x_poly_mod = Field.Polynomial_mod_f(p, random_poly, x_poly)
        while random_arr[0].zero() or any(
            gcd(
                random_poly,
                x_poly_mod.pw(p**i - 1).poly
                + Field.Polynomial(p, [Field.mod_p(p, -1)]),
            ).get_deg()
            > 0
            for i in range(1, n)
        ):
            random_arr = [random_mod_p(p) for _ in range(n)] + [Field.mod_p(p, 1)]
            random_poly = Field.Polynomial(p, random_arr)
            x_poly_mod = Field.Polynomial_mod_f(p, random_poly, x_poly)
        irr_poly = random_poly
        # we will build polynomial mod fn with coefficients in Fq = (F mod irr_poly)

        while fn.get_deg() > n:
            # g is fn over Fq
            g_coefficient = []
            for i in range(len(fn.coefficients)):
                g_coefficient.append(
                    Field.Fq(
                        p,
                        irr_poly,
                        Field.Polynomial(p, [fn.coefficients[i]]),
                    )
                )
            g = Field.Polynomial(p, g_coefficient)
            fn_fq = g
            while g.get_deg() > 1:
                # x is the regular polynomial x (when 0,1 in Fq)
                x = Field.Polynomial_mod_f(
                    p,
                    g,
                    Field.Polynomial(
                        p,
                        [
                            g.coefficients[0].create_num(0),
                            g.coefficients[0].create_num(1),
                        ],
                    ),
                )

                # random arr of length n
                random_arr = [random_mod_p(p) for _ in range(n)]
                # random element in Fq
                random_element = Field.Fq(p, irr_poly, Field.Polynomial(p, random_arr))
                # random constant polynomial in Fp[Fq]
                random_constant = x.create_constant(random_element)

                # taking gcd with the power, if non trivial
                h = gcd(
                    (
                        Field.Polynomial_mod_f(
                            p,
                            g,
                            Field.Polynomial(p, [g.coefficients[0].create_num(-1)]),
                        )
                        + (x + random_constant).pw((q - 1) // 2)
                    ).poly,
                    g,
                )
                if h.get_deg() > 0:
                    g = h
            # alpha = -g[0]/g[1]
            minus_alpha = g.coefficients[0] * (g.coefficients[1]).inv()
            x = Field.Polynomial_mod_f(
                p,
                fn_fq,
                Field.Polynomial(
                    p,
                    [
                        g.coefficients[0].create_num(0),
                        g.coefficients[0].create_num(1),
                    ],
                ),
            )
            factor = x + x.create_constant(minus_alpha)
            for i in range(n - 1):
                minus_alpha = minus_alpha.pw(p)
                factor *= x + x.create_constant(minus_alpha)

            # make the factor Fq[x] -> Fp[x]
            factor = factor.poly
            for i in range(factor.get_deg() + 1):
                if factor.coefficients[i].poly.get_deg() != -1:
                    factor.coefficients[i] = factor.coefficients[i].poly.coefficients[0]
                else:
                    factor.coefficients[i] = Field.mod_p(p, 0)
            fn /= factor
            while (f % factor).zero():
                factor_dict += [factor]
                f /= factor
        if fn.get_deg() == n:
            factor = fn
            while (f % factor).zero():
                factor_dict += [factor]
                f /= factor
    return factor_dict
